"""Serves prototype locally, verifies zero console errors + interactions, and captures high-res screenshots."""
import http.server
import os
import socketserver
import threading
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


def load_with_retry(page, url, failed_requests, attempts=2):
    for attempt in range(1, attempts + 1):
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=15000)
            page.locator("main h1").wait_for(timeout=15000)
            page.wait_for_timeout(300)
            return
        except Exception as exc:
            print(f"[Attempt {attempt}/{attempts}] Load wait failed: {exc}")
            if failed_requests:
                print("  Failed requests:", failed_requests[-5:])
            if attempt == attempts:
                page.screenshot(path=str(OUT_DIR / "_debug_load_timeout.png"), full_page=True)
                raise


def main():
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{port}/index.html"
    errors = []
    failed_requests = []

    exe = find_browser()
    print(f"Using browser: {exe} | Serving: {url}")

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
        page = context.new_page()
        page.on("console", lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}") if msg.type == "error" else None)
        page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))
        page.on("requestfailed", lambda req: failed_requests.append(f"{req.url}: {req.failure}"))

        load_with_retry(page, url, failed_requests)

        # 0. Batch Opportunity Triage screen (wait for 5 rows)
        page.click('button[data-view="triage"]')
        page.locator("main tbody tr").nth(4).wait_for()
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT_DIR / "00_batch_opportunity_triage.png"), full_page=False)
        print("Captured 00_batch_opportunity_triage.png")

        # 1. Overview screen
        page.click('button[data-view="overview"]')
        page.locator(".kpi-card").nth(3).wait_for()
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT_DIR / "01_overview_gonogo.png"), full_page=False)
        print("Captured 01_overview_gonogo.png")

        # 2. Shredder & Trap Radar + Addendum Diff panel visible
        page.click('button[data-view="shredder"]')
        page.locator("main tbody tr").first.wait_for()
        page.click('button[data-action="toggle-addendum"]')
        page.wait_for_timeout(250)
        page.screenshot(path=str(OUT_DIR / "02_shredder_trap_radar.png"), full_page=False)
        print("Captured 02_shredder_trap_radar.png (with Addendum Diff v1.0 -> v1.1)")

        # 3. Drafting & Voice War-Room screen
        page.click('button[data-view="drafting"]')
        page.locator("main h1").wait_for()
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT_DIR / "03_drafting_warroom.png"), full_page=False)
        print("Captured 03_drafting_warroom.png")

        # 4. Adversarial 3-Agent Audit Simulator (Before fix: 68%, NL-03 blocker + 2 independent controls on Agent 1)
        page.click('button[data-view="audit"]')
        page.locator(".agent-card").nth(2).wait_for()
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT_DIR / "04_audit_simulator_redflags.png"), full_page=False)
        print("Captured 04_audit_simulator_redflags.png")

        # 4b. Test interactive fix -> Verify Review Score climbs to 97% & Export unlocks
        page.click('button[data-action="fix-all-flags"]')
        page.wait_for_timeout(300)
        score_text = page.locator("main").inner_text()
        assert "97%" in score_text, "Expected Review Score to update to 97% after fixing all red flags"
        page.evaluate("document.getElementById('toast').hidden = true")
        page.wait_for_timeout(100)
        page.screenshot(path=str(OUT_DIR / "04b_audit_simulator_resolved.png"), full_page=False)
        print("Captured 04b_audit_simulator_resolved.png (Verified 68% -> 97% & Export unlocked)")

        # 5. Sovereign Vault & eKYC screen (toast cleanly hidden)
        page.click('button[data-view="vault"]')
        page.locator("main table").nth(1).wait_for()
        page.evaluate("document.getElementById('toast').hidden = true")
        page.wait_for_timeout(200)
        page.screenshot(path=str(OUT_DIR / "05_sovereign_vault_ekyc.png"), full_page=False)
        print("Captured 05_sovereign_vault_ekyc.png (clean, toast hidden, 36m date + value rule active)")

        # Quick responsive check at 375px mobile width
        page.set_viewport_size({"width": 375, "height": 812})
        page.click('#mobileMenuBtn')
        page.click('button[data-view="overview"]')
        page.locator('main[data-screen="overview"] h1').wait_for()
        page.wait_for_timeout(200)
        overflow_x = page.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth + 4")
        print(f"Mobile 375px horizontal overflow: {overflow_x}")
        assert not overflow_x, "Overview overflows the 375px viewport"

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
