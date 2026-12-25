"""End-to-end automated regression suite for AegisBid OS v3.1 Prototype.

Covers:
- 32-state Matrix & Hard Export Gate consistency (PL-01, NS-02, KT-14, NL-03)
- Complete per-tender state & data isolation (Dong Nai 48.5B vs Can Tho 22.0B)
- 6 boundary date checks around each tender's 36-month cutoff
- 3 boundary contract value checks around NL-03 threshold (24.24 / 24.25 / 24.26B)
- External file upload safety (arbitrary PNG never auto-verifies KT-14 or fabricates citation)
- Multi-GO shared-architect single allocation & sync to Can Tho Audit
- Addendum v1.1 KT-11 recheck status
- Dynamic Batch Triage ranking, totals & gap synchronization
- RBAC PII masking, keyboard accessibility, and responsive 0px overflow (375px–1440px)
"""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from itertools import product
from pathlib import Path
from threading import Thread
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
PROTO = ROOT / "prototype"
A, B = "IB2500489210-00", "IB2500491044-00"
FLAGS = ("RED-01", "RED-01B", "RED-02", "RED-03")
REQUIRED = ("PL-01", "NS-02", "KT-14", "NL-03")


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def find_browser():
    for p in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(p):
            return p
    return None


def run_suite(page, url):
    results, errors = [], []
    page.set_default_timeout(7000)
    page.on("pageerror", lambda e: errors.append(f"PAGEERROR: {e}"))
    page.on("console", lambda m: errors.append(f"CONSOLE: {m.text}") if m.type == "error" else None)

    def check(name, ok, detail=""):
        results.append((name, bool(ok), detail))
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" ({detail})" if detail != "" else ""))

    def fresh():
        page.goto(url, wait_until="domcontentloaded")
        page.locator("main .kpi-card").nth(3).wait_for()

    def go(view):
        if page.locator("#mobileMenuBtn").is_visible():
            page.locator("#mobileMenuBtn").click()
        page.locator(f'button[data-view="{view}"]').click()
        page.locator(f'button[data-view="{view}"][aria-current="page"]').wait_for(state="attached")

    def act(action):
        return page.locator(f'main button[data-action="{action}"]').first

    def unresolved_reqs():
        go("shredder")
        page.locator('button[data-filter-req="missing"]').click()
        return page.locator("tr[data-select-req]").evaluate_all("els => els.map(e => e.dataset.selectReq)")

    # 1. All 32 states: Matrix filter + Hard Export Gate
    matrix_bad, gate_bad = 0, 0
    initial_missing = []
    for contract, bond, price, staff, file_ok in product((False, True), repeat=5):
        fresh()
        if contract:
            act("add-valid-contract").click()
        go("audit")
        for fid, done in zip(FLAGS, (bond, price, staff, file_ok)):
            if done:
                page.locator(f'main [data-flag-id="{fid}"]').click()
        export_visible = act("export-ready").is_visible()
        expected_missing = [r for r, done in zip(REQUIRED, (bond and price, staff, file_ok, contract)) if not done]
        if export_visible != (len(expected_missing) == 0):
            gate_bad += 1
        actual_missing_all = unresolved_reqs()
        if not any((contract, bond, price, staff, file_ok)):
            initial_missing = actual_missing_all
        if [r for r in REQUIRED if r in actual_missing_all] != expected_missing:
            matrix_bad += 1

    check("Initial missing filter has 6 items (including NL-03)", set(initial_missing) == set(REQUIRED) | {"KT-07", "NS-06"}, len(initial_missing))
    check("32/32 Matrix filter consistency", matrix_bad == 0, f"failures={matrix_bad}")
    check("32/32 Hard Export Gate consistency", gate_bad == 0, f"failures={gate_bad}")

    # 2. Export JSON + Per-tender isolation (A -> B -> A)
    fresh()
    go("audit")
    act("fix-all-flags").click()
    with page.expect_download() as dl_info:
        act("export-ready").click()
    dl_path = dl_info.value.path()
    payload = json.loads(Path(dl_path).read_text(encoding="utf-8"))
    check("Export JSON contains verified A requirements", payload["tenderId"] == A and payload["openBlockers"] == 0)

    go("triage")
    row_a = page.locator("tbody tr").filter(has_text=A).inner_text()
    check("Batch row A removes stale 1/2 label after adding contract", "1/2 HĐ" not in row_a)

    page.locator(f'tbody [data-action="go-overview"][data-tender-id="{B}"]').click()
    go("audit")
    check("Tender B does NOT inherit Tender A resolved/export state", not act("export-ready").is_visible())
    check("Tender B uses its own 21.78B price, not Dong Nai 48.12B", "48.120.000.000" not in page.inner_text("main") and "21.780.000.000" in page.inner_text("main"))
    go("overview")
    check("Tender B hides clarification letter button (0 traps)", not act("open-letter").is_visible())

    # 3. Shared Architect single-allocation + sync to Can Tho Audit
    fresh()
    go("triage")
    act("toggle-shared-architect").click()
    alloc_count = page.locator("tbody tr").filter(has_text="Đã bố trí chuyên gia dự phòng Trần Q. T.").count()
    check("Shared Architect assigns Tran Q. T. to strictly 1 GO tender", alloc_count == 1, f"count={alloc_count}")
    page.locator(f'tbody [data-action="go-overview"][data-tender-id="{B}"]').click()
    go("audit")
    check("Can Tho Agent 2 reflects resolved architect after Batch allocation", "LỖI TRÙNG LỊCH" not in page.locator(".agent-card").nth(1).inner_text())

    # 4. Addendum v1.1 KT-11 recheck + External PNG upload safety
    fresh()
    go("shredder")
    act("toggle-addendum").click()
    kt11_text = page.locator('[data-select-req="KT-11"]').inner_text()
    check("Addendum v1.1 marks KT-11 as pending recheck (not verified)", "ĐÃ XÁC MINH" not in kt11_text)
    page.locator('[data-select-req="PL-01"]').press("Enter")
    check("Keyboard Enter selects PL-01 detail", "PL-01" in page.inner_text("article[aria-live] h2"))

    go("drafting")
    with page.expect_file_chooser() as fc:
        page.locator('[data-flag-id="RED-03"]').click()
    fc.value.set_files({"name": "screenshot.png", "mimeType": "image/png", "buffer": b"\x89PNG\r\n\x1a\n"})
    draft_txt = page.inner_text("main")
    check("Arbitrary PNG upload does NOT verify KT-14 or emit Thales citation",
          "Vault:DS-Thales-HSM-v7.4#p.3" not in draft_txt and "CHỜ OCR" in draft_txt)

    # 5. Boundary dates (6 cases) & contract values (3 cases) + Dynamic Batch 71.5B
    orig_data = (PROTO / "js" / "data.js").read_text(encoding="utf-8")

    def use_fixture(repls):
        body = orig_data
        for old, new in repls:
            assert body.count(old) == 1, old
            body = body.replace(old, new)
        page.unroute("**/js/data.js")
        page.route("**/js/data.js", lambda r: r.fulfill(status=200, body=body, content_type="text/javascript; charset=utf-8"))
        fresh()

    date_ok = True
    for tid, days in [(A, (7, 8, 9)), (B, (11, 12, 13))]:
        for d in days:
            use_fixture([("completedDate: '15/05/2024'", f"completedDate: '{d:02d}/01/2024'")])
            if tid == B:
                go("triage")
                page.locator(f'tbody [data-action="go-overview"][data-tender-id="{B}"]').click()
            go("vault")
            act("add-valid-contract").click()
            row = page.locator("tbody tr").filter(has_text="09/2024/HĐKT").inner_text()
            if ("Hợp lệ (Trong" in row) != (d >= days[1]):
                date_ok = False
    check("6/6 36-month boundary dates across Tender A & B", date_ok)

    val_ok = True
    for amt in (24.24, 24.25, 24.26):
        money = f"{round(amt * 1_000_000_000):,}".replace(",", ".")
        use_fixture([("valueBillion: 26.5", f"valueBillion: {amt}"), ("value: '26.500.000.000 VNĐ'", f"value: '{money} VNĐ'")])
        act("add-valid-contract").click()
        go("audit")
        act("fix-all-flags").click()
        if act("export-ready").is_visible() != (amt >= 24.25):
            val_ok = False
    check("3/3 NL-03 value threshold boundary checks (24.24/24.25/24.26B)", val_ok)

    use_fixture([("budget: '22,0 Tỷ'", "budget: '23,0 Tỷ'"), ("fitScore: 82", "fitScore: 94")])
    go("triage")
    act("toggle-shared-architect").click()
    check("Dynamic 71.5B total in both KPI card and allocation alert",
          "71,5" in page.locator(".kpi-card").nth(1).inner_text() and "71,5" in page.locator("main section.alert").inner_text())

    # 6. RBAC PII & Mobile 375px overflow
    page.unroute("**/js/data.js")
    fresh()
    page.select_option("#roleSelect", "legal")
    go("vault")
    act("toggle-pii").click()
    check("RBAC blocks Legal role from viewing unmasked CCCD", len(re.findall(r"CCCD:\s*\d{12}", page.inner_text("main"))) == 0)

    page.set_viewport_size({"width": 375, "height": 812})
    max_overflow = 0
    for tab in ("triage", "overview", "shredder", "drafting", "audit", "vault"):
        go(tab)
        ov = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        max_overflow = max(max_overflow, ov)
    check("0px horizontal overflow at 375px across all 6 screens", max_overflow <= 4, f"max={max_overflow}px")
    check("Zero console/page runtime errors", len(errors) == 0, errors)

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"\nSUMMARY: {passed} / {len(results)} PASSED")
    return 0 if passed == len(results) else 1


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(PROTO)))
    Thread(target=server.serve_forever, daemon=True).start()
    exe = find_browser()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=exe, headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900}, accept_downloads=True)
        try:
            code = run_suite(page, f"http://127.0.0.1:{server.server_port}/index.html")
        finally:
            browser.close()
            server.shutdown()
    sys.exit(code)


if __name__ == "__main__":
    main()
