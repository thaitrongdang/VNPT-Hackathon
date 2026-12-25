"""Serves prototype locally, verifies zero console errors + interactions, and captures high-res screenshots."""
import http.server
import os
import socketserver
import threading
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PROTO_DIR = ROOT / "prototype"
OUT_DIR = ROOT / "assets" / "screenshots"
OUT_DIR.mkdir(parents=True, exist_ok=True)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(PROTO_DIR), **kwargs)

    def log_message(self, format, *args):
        pass


def find_browser():
    for path in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(path):
            return path
    return None


def main():
    httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}/index.html"
    errors = []

    exe = find_browser()
    print(f"Using browser: {exe} | Serving: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page = context.new_page()
        page.on("console", lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))

        page.goto(url, wait_until="networkidle")
        page.wait_for_timeout(600)

        # 0. Batch Opportunity Triage screen
        page.click('button[data-view="triage"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "00_batch_opportunity_triage.png"), full_page=False)
        print("Captured 00_batch_opportunity_triage.png")

        # 1. Overview screen
        page.click('button[data-view="overview"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "01_overview_gonogo.png"), full_page=False)
        print("Captured 01_overview_gonogo.png")

        # 2. Shredder & Trap Radar screen
        page.click('button[data-view="shredder"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "02_shredder_trap_radar.png"), full_page=False)
        print("Captured 02_shredder_trap_radar.png")

        # 3. Drafting & Voice War-Room screen
        page.click('button[data-view="drafting"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "03_drafting_warroom.png"), full_page=False)
        print("Captured 03_drafting_warroom.png")

        # 4. Adversarial 3-Agent Audit Simulator (Before fix: 68%)
        page.click('button[data-view="audit"]')
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "04_audit_simulator_redflags.png"), full_page=False)
        print("Captured 04_audit_simulator_redflags.png")

        # 4b. Test interactive fix -> Verify Survival Score climbs to 97%!
        page.click('button[data-action="fix-all-flags"]')
        page.wait_for_timeout(350)
        score_text = page.locator("main").inner_text()
        assert "97%" in score_text, "Expected Survival Score to update to 97% after fixing all red flags"
        page.evaluate("document.getElementById('toast').hidden = true")
        page.wait_for_timeout(100)
        page.screenshot(path=str(OUT_DIR / "04b_audit_simulator_resolved.png"), full_page=False)
        print("Captured 04b_audit_simulator_resolved.png (Verified 68% -> 97% transition)")

        # 5. Sovereign Vault & eKYC screen (toast cleanly hidden!)
        page.click('button[data-view="vault"]')
        page.evaluate("document.getElementById('toast').hidden = true")
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT_DIR / "05_sovereign_vault_ekyc.png"), full_page=False)
        print("Captured 05_sovereign_vault_ekyc.png (clean, toast hidden)")

        # Quick responsive check at 375px mobile width
        page.set_viewport_size({"width": 375, "height": 812})
        page.click('button[data-view="overview"]', force=True)
        page.wait_for_timeout(200)
        overflow_x = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 4")
        print(f"Mobile 375px horizontal overflow: {overflow_x}")

        browser.close()

    httpd.shutdown()
    if errors:
        print("ERRORS DETECTED:")
        for e in errors:
            print("  ", e)
        raise SystemExit(1)
    print("ALL PROTOTYPE CHECKS PASSED WITH 0 CONSOLE/PAGE ERRORS!")


if __name__ == "__main__":
    main()
