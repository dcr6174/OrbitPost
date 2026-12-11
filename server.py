"""OrbitPost: dependency-free, single-user local workspace."""
import json, os, re, secrets, threading, time, uuid, webbrowser
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
import extras, binascii
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get("ORBITPOST_DATA", str(Path.home() / ".orbitpost")))
PORT = 8765
ORIGIN = f"http://127.0.0.1:{PORT}"
NONCE = secrets.token_urlsafe(32)
LOCK = threading.RLock()
CONFIG = {}
PENDING = {}
CALLBACK = ORIGIN + "/oauth/callback"
DIRECT = {"Discord": 2000, "Telegram": 4096, "LinkedIn": 3000, "X": 280}
ASSISTED = {"X", "LinkedIn", "Bluesky", "Threads", "Mastodon", "Facebook", "Instagram", "YouTube", "TikTok", "Reddit", "Pinterest"}
PLATFORMS = sorted(set(DIRECT) | ASSISTED)
STATE = {"jobs": [], "paused": True}
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None
OPENER = build_opener(NoRedirect())
def save():
    DATA.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp = DATA / "workspace.tmp"
    tmp.write_text(json.dumps(STATE, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, DATA / "workspace.json")
def load():
    global STATE
    path = DATA / "workspace.json"
    if path.exists():
        STATE = json.loads(path.read_text(encoding="utf-8"))
    STATE["paused"] = True
    for job in STATE["jobs"]:
        if job["status"] == "Sending":
            job["status"] = "Needs review"
            job["note"] = "Interrupted during delivery. Check the platform before sending again."
    save()
def now():
    return datetime.now(timezone.utc).isoformat()
def timestamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("Time zone required")
    return d.timestamp()
def validate_config(platform, token, target):
    if platform not in DIRECT or not isinstance(token, str) or not isinstance(target, str):
        raise ValueError("Unsupported connection.")
    token, target = token.strip(), target.strip()
    if not token or len(token) > 8192 or any(c in token for c in "\r\n"):
        raise ValueError("Enter a valid credential.")
    if platform == "Discord":
        if not re.fullmatch(r"https://discord\.com/api/webhooks/\d+/[\w.-]+", token):
            raise ValueError("Use the HTTPS webhook URL copied from Discord.")
    elif platform == "Telegram":
        if not re.fullmatch(r"\d+:[\w-]+", token) or not re.fullmatch(r"-?\d+|@[\w]+", target):
            raise ValueError("Enter a bot token and chat ID or channel username.")
    elif platform == "LinkedIn":
        if not re.fullmatch(r"urn:li:person:[\w-]+", target):
            raise ValueError("Enter your member URN, beginning urn:li:person:")
    return {"token": token, "target": target}
def send(platform, text, cfg, media=None):
    token, target = cfg["token"], cfg["target"]
    headers = {"Content-Type": "application/json", "User-Agent": "OrbitPost/0.1"}
    if platform == "Discord":
        url = token + "?wait=true"
        payload = {"content": text, "allowed_mentions": {"parse": []}}
    elif platform == "Telegram":
        url = "https://api.telegram.org/bot" + token + "/sendMessage"
        payload = {"chat_id": target, "text": text}
    elif platform == "LinkedIn":
        url = "https://api.linkedin.com/v2/ugcPosts"
        headers.update({"Authorization": "Bearer " + token, "X-Restli-Protocol-Version": "2.0.0"})
        payload = {"author": target, "lifecycleState": "PUBLISHED",
                   "specificContent": {"com.linkedin.ugc.ShareContent": {"shareCommentary": {"text": text}, "shareMediaCategory": "NONE"}},
                   "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"}}
    elif platform == "X":
        url = "https://api.x.com/2/tweets"
        headers["Authorization"] = "Bearer " + token
        payload = {"text": text}
    else:
        raise ValueError("No direct connector")
    body = json.dumps(payload).encode()
    if media:
        if platform == "Discord":
            payload["attachments"] = [{"id": 0, "filename": media["name"]}]
            body, headers["Content-Type"] = extras.multipart({"payload_json": json.dumps(payload)}, "files[0]", media)
        elif platform == "Telegram":
            url = "https://api.telegram.org/bot" + token + "/sendPhoto"
            body, headers["Content-Type"] = extras.multipart({"chat_id": target, "caption": text}, "photo", media)
        else:
            raise ValueError("Direct media not supported for this platform")
    req = Request(url, data=body, headers=headers, method="POST")
    with OPENER.open(req, timeout=20) as response:
        body = response.read(65536)
        if platform == "Telegram" and not json.loads(body).get("ok"):
            raise RuntimeError("Telegram did not confirm delivery")
        if not 200 <= response.status < 300:
            raise RuntimeError("Delivery not confirmed")
def worker():
    while True:
        time.sleep(2)
        with LOCK:
            if STATE["paused"]:
                continue
            job = next((j for j in STATE["jobs"] if j["mode"] == "direct" and j["status"] == "Scheduled" and timestamp(j["due"]) <= time.time() and j["platform"] in CONFIG), None)
            if not job:
                continue
            cfg = CONFIG[job["platform"]].copy()
            job["status"] = "Sending"
            save()
        try:
            send(job["platform"], job["text"], cfg, job.get("media"))
            status, note = "Published", "Platform confirmed delivery."
        except HTTPError as e:
            status, note = "Needs review", f"Platform returned HTTP {e.code}. Check credentials, permissions, quota and platform before retrying."
        except Exception:
            status, note = "Needs review", "Delivery could not be confirmed. Check the platform before retrying to avoid duplicates."
        with LOCK:
            job.update(status=status, note=note, completed=now())
            save()
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def reply(self, status, body, kind="application/json"):
        raw = json.dumps(body, ensure_ascii=False).encode() if kind == "application/json" else body
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
        self.end_headers()
        self.wfile.write(raw)
    def allowed(self):
        return self.headers.get("Host") == f"127.0.0.1:{PORT}"
    def do_GET(self):
        if not self.allowed():
            return self.reply(403, {"error": "Open OrbitPost using its launcher."})
        if urlsplit(self.path).path == "/oauth/callback":
            query = parse_qs(urlsplit(self.path).query)
            with LOCK:
                entry = PENDING.pop(query.get("state", [""])[0], None)
            try:
                platform, token, target = extras.exchange(entry, query, CALLBACK)
                cfg = validate_config(platform, token, target)
                with LOCK:
                    CONFIG[platform] = cfg
                    STATE["paused"] = True
                    save()
                message = "Connected. Review your queue before resuming."
            except Exception:
                message = "Connection failed or cancelled. Check app permissions, callback and credentials."
            return self.reply(200, ("<!doctype html><meta charset='utf-8'><title>OrbitPost</title><h1>OrbitPost</h1><p>" + message + "</p><a href='/#channels'>Return to workspace</a>").encode(), "text/html; charset=utf-8")
        if self.path == "/api/state":
            with LOCK:
                return self.reply(200, {"jobs": [{**j, "media": ({k:v for k,v in j["media"].items() if k != "data"} if j.get("media") else None)} for j in STATE["jobs"]], "paused": STATE["paused"], "configured": sorted(CONFIG), "nonce": NONCE})
        if re.fullmatch(r"/api/media/[0-9a-f]{32}", self.path):
            with LOCK:
                job = next((j for j in STATE["jobs"] if j["id"] == self.path.rsplit("/",1)[1]), None)
                media = job.get("media") if job else None
                if media:
                    import base64
                    return self.reply(200, base64.b64decode(media["data"]), media["type"])
            return self.reply(404, {"error": "Image unavailable"})
        static = {"/": ("index.html", "text/html; charset=utf-8"), "/style.css": ("style.css", "text/css; charset=utf-8"), "/app.js": ("app.js", "application/javascript; charset=utf-8"), "/logo.svg": ("logo.svg", "image/svg+xml")}
        if self.path in static:
            filename, kind = static[self.path]
            return self.reply(200, (ROOT / "web" / filename).read_bytes(), kind)
        return self.reply(404, {"error": "Not found"})
    def do_POST(self):
        if not self.allowed() or self.headers.get("Origin") != ORIGIN or not secrets.compare_digest(self.headers.get("X-OrbitPost", ""), NONCE):
            return self.reply(403, {"error": "Refresh the local workspace."})
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 4 * 1024 * 1024 or self.headers.get_content_type() != "application/json":
                raise ValueError("Invalid request.")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Invalid request.")
            if self.path == "/api/ai":
                try:
                    return self.reply(200, {"text": extras.generate(data)})
                except Exception:
                    return self.reply(400, {"error": "Start Ollama and download the selected local model first."})
            with LOCK:
                if self.path == "/api/oauth/start":
                    return self.reply(200, {"url": extras.begin(data, CALLBACK, PENDING)})
                if self.path == "/api/connect":
                    platform = data.get("platform")
                    if STATE["jobs"] and any(j["platform"] == platform and j["status"] in ("Scheduled", "Sending") and j["mode"] == "direct" for j in STATE["jobs"]):
                        STATE["paused"] = True
                    CONFIG[platform] = validate_config(platform, data.get("token"), data.get("target", ""))
                elif self.path == "/api/disconnect":
                    CONFIG.pop(data.get("platform"), None)
                    STATE["paused"] = True
                elif self.path == "/api/pause":
                    if type(data.get("paused")) is not bool:
                        raise ValueError("Invalid pause setting.")
                    STATE["paused"] = data["paused"]
                elif self.path == "/api/jobs":
                    text = data.get("text", "")
                    platform, mode = data.get("platform"), data.get("mode")
                    due = data.get("due", now())
                    draft = data.get("draft") is True
                    if not isinstance(text, str) or not text.strip() or len(text) > 4096:
                        raise ValueError("Write a post of 1–4096 characters.")
                    if platform not in PLATFORMS or mode not in ("direct", "assisted"):
                        raise ValueError("Choose a channel and publishing mode.")
                    if mode == "direct" and (platform not in DIRECT or len(text) > DIRECT[platform] or (not draft and platform not in CONFIG)):
                        raise ValueError("Connect the platform and check the character limit.")
                    if mode == "assisted" and platform not in ASSISTED:
                        raise ValueError("This channel requires direct publishing.")
                    timestamp(due)
                    media = extras.media_check(data.get("media"))
                    if media and mode == "direct" and (platform not in ("Telegram", "Discord") or (platform == "Telegram" and len(text) > 1024)):
                        raise ValueError("Direct images require Discord or Telegram")
                    STATE["jobs"].insert(0, {"id": uuid.uuid4().hex, "text": text.strip(), "platform": platform, "mode": mode, "due": due, "status": "Draft" if draft else "Scheduled", "note": "", "created": now(), "media": media})
                elif self.path == "/api/job-action":
                    job = next((j for j in STATE["jobs"] if j["id"] == data.get("id")), None)
                    if not job or job["status"] == "Sending":
                        raise ValueError("Job not available.")
                    action = data.get("action")
                    if action == "delete":
                        STATE["jobs"].remove(job)
                    elif action == "done" and job["mode"] == "assisted":
                        job.update(status="Marked posted", note="Manually confirmed by you.", completed=now())
                    elif action == "reschedule" and job["status"] in ("Draft", "Scheduled"):
                        due = data.get("due")
                        timestamp(due)
                        job["due"] = due
                    elif action == "schedule" and job["status"] == "Draft":
                        if job["mode"] == "direct" and job["platform"] not in CONFIG:
                            raise ValueError("Connect the platform first.")
                        job.update(status="Scheduled", due=now())
                    else:
                        raise ValueError("Action unavailable.")
                else:
                    return self.reply(404, {"error": "Not found"})
                save()
            return self.reply(200, {"ok": True})
        except (ValueError, TypeError, KeyError, OverflowError, AttributeError, binascii.Error):
            return self.reply(400, {"error": "Invalid details or unavailable action. Check the channel, credentials, text and date."})
        except Exception:
            return self.reply(500, {"error": "Local operation failed. Check workspace storage."})
def main():
    try:
        server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print("OrbitPost is already running, or port 8765 is occupied. Open " + ORIGIN)
        return
    try:
        load()
    except Exception:
        server.server_close()
        raise
    threading.Thread(target=worker, daemon=True).start()
    print("OrbitPost is running at " + ORIGIN + "\nKeep this window open for scheduled publishing. Ctrl+C stops the app.")
    if "--no-browser" not in __import__("sys").argv:
        threading.Timer(0.5, lambda: webbrowser.open(ORIGIN)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
if __name__ == "__main__":
    main()
