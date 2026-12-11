"""Optional local AI, OAuth and image helpers. No credentials on disk."""
import base64, hashlib, json, re, secrets, time, uuid
from urllib.parse import urlencode
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None
OPENER=build_opener(NoRedirect())
LOCAL=build_opener(ProxyHandler({}),NoRedirect())
OAUTH={
    "X":("https://x.com/i/oauth2/authorize","https://api.x.com/2/oauth2/token","tweet.read tweet.write users.read"),
    "LinkedIn":("https://www.linkedin.com/oauth/v2/authorization","https://www.linkedin.com/oauth/v2/accessToken","openid profile w_member_social")
}
def begin(data, callback, pending):
    p,client,secret=data.get("platform"),data.get("client_id",""),data.get("client_secret","")
    if p not in OAUTH or not isinstance(client,str) or not client.strip() or len(client)>512 or not isinstance(secret,str) or len(secret)>512:
        raise ValueError("Invalid OAuth details")
    if p=="LinkedIn" and not secret.strip():
        raise ValueError("LinkedIn requires a client secret")
    state,verifier=secrets.token_urlsafe(32),secrets.token_urlsafe(48)
    for key in list(pending):
        if pending[key]["expires"]<time.time() or pending[key]["platform"]==p:
            pending.pop(key,None)
    pending[state]={"platform":p,"client":client.strip(),"secret":secret.strip(),"verifier":verifier,"expires":time.time()+600}
    auth,_,scope=OAUTH[p]
    params={"response_type":"code","client_id":client.strip(),"redirect_uri":callback,"scope":scope,"state":state}
    if p=="X":
        params.update(code_challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode(),code_challenge_method="S256")
    return auth+"?"+urlencode(params)
def exchange(entry,query,callback):
    if not entry or entry["expires"]<time.time() or "error" in query or not query.get("code"):
        raise ValueError("Invalid or expired authorization")
    p=entry["platform"]
    params={"grant_type":"authorization_code","code":query["code"][0],"redirect_uri":callback,"client_id":entry["client"]}
    if p=="X":
        params["code_verifier"]=entry["verifier"]
    else:
        params["client_secret"]=entry["secret"]
    req=Request(OAUTH[p][1],data=urlencode(params).encode(),headers={"Content-Type":"application/x-www-form-urlencoded"},method="POST")
    with OPENER.open(req,timeout=25) as r:
        token=json.loads(r.read(65536))["access_token"]
    target=""
    if p=="LinkedIn":
        req=Request("https://api.linkedin.com/v2/userinfo",headers={"Authorization":"Bearer "+token})
        with OPENER.open(req,timeout=20) as r:
            target="urn:li:person:"+json.loads(r.read(65536))["sub"]
    return p,token,target
TYPES={"image/png":"png","image/jpeg":"jpg","image/webp":"webp"}
MAX_MEDIA=2*1024*1024
def media_check(media):
    if media is None:
        return None
    if not isinstance(media,dict) or media.get("type") not in TYPES or not isinstance(media.get("data"),str) or len(media["data"])>((MAX_MEDIA+2)//3)*4:
        raise ValueError("Invalid image or too large")
    raw=base64.b64decode(media["data"],validate=True)
    kind=media["type"]
    valid=(kind=="image/png" and raw.startswith(b"\x89PNG\r\n\x1a\n")) or (kind=="image/jpeg" and raw.startswith(b"\xff\xd8\xff")) or (kind=="image/webp" and raw.startswith(b"RIFF") and raw[8:12]==b"WEBP")
    if not valid or len(raw)>MAX_MEDIA:
        raise ValueError("Invalid image")
    return {"type":kind,"data":media["data"],"name":"orbitpost-"+uuid.uuid4().hex[:12]+"."+TYPES[kind]}
def multipart(fields,field,media):
    boundary="orbitpost"+secrets.token_hex(16)
    chunks=[]
    for key,value in fields.items():
        chunks.append((f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n').encode())
    chunks.append((f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; filename="{media["name"]}"\r\nContent-Type: {media["type"]}\r\n\r\n').encode())
    chunks.extend([base64.b64decode(media["data"],validate=True),f"\r\n--{boundary}--\r\n".encode()])
    return b"".join(chunks),"multipart/form-data; boundary="+boundary
def generate(data):
    model,prompt=data.get("model",""),data.get("prompt","")
    if not isinstance(model,str) or not re.fullmatch(r"[\w./:-]{1,150}",model) or model.endswith("-cloud") or ":cloud" in model or not isinstance(prompt,str) or not 1<=len(prompt.strip())<=4096:
        raise ValueError("Choose an installed local model and enter a prompt")
    req=Request("http://127.0.0.1:11434/api/generate",data=json.dumps({"model":model,"prompt":"Write a concise social media draft. Output the draft only.\n"+prompt,"stream":False,"options":{"num_predict":512}}).encode(),headers={"Content-Type":"application/json"},method="POST")
    with LOCAL.open(req,timeout=120) as response:
        result=json.loads(response.read(1024*1024))
    return str(result["response"]).strip()[:4096]
