"""Real screenshots and browser smoke tests; requires optional Playwright."""
import os, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as directory:
    env = dict(os.environ, ORBITPOST_DATA=directory)
    proc = subprocess.Popen([sys.executable, str(root / "server.py"), "--no-browser"], env=env)
    try:
        for _ in range(40):
            try:
                urllib.request.urlopen("http://127.0.0.1:8765/", timeout=1).close()
                break
            except OSError:
                time.sleep(.25)
        else:
            raise RuntimeError("Server did not start")
        out = root / "screenshots"
        out.mkdir(exist_ok=True)
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1440, "height": 1000})
            page.goto("http://127.0.0.1:8765/")
            page.get_by_text("No posts yet.", exact=False).wait_for()
            page.screenshot(path=str(out / "desktop-dark.png"))
            page.locator("#post").fill("Hello from OrbitPost!")
            page.get_by_label("Bluesky", exact=True).check()
            page.get_by_role("button", name="Save draft").click()
            page.get_by_text("Drafts saved.").wait_for()
            page.get_by_text("Bluesky · Draft", exact=True).wait_for()
            page.reload()
            page.get_by_text("Bluesky · Draft", exact=True).wait_for()
            page.locator("#post").fill("Sample draft: Write once. Publish everywhere.")
            page.get_by_label("X", exact=True).check()
            page.locator("#compose").screenshot(path=str(out / "composer.png"))
            page.locator("#queue").screenshot(path=str(out / "calendar.png"))
            page.locator("#channels").screenshot(path=str(out / "connections.png"))
            page.get_by_role("button", name="Switch theme").click()
            page.evaluate("window.scrollTo(0,0)")
            page.screenshot(path=str(out / "desktop-light.png"))
            page.set_viewport_size({"width":390,"height":844})
            page.screenshot(path=str(out / "mobile.png"), full_page=True)
            browser.close()
    finally:
        proc.terminate()
        proc.wait(timeout=10)
