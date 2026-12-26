"""Interactive and responsive UI checks in addition to the business regression suite."""
from functools import partial
from http.server import ThreadingHTTPServer
from threading import Thread

from playwright.sync_api import expect, sync_playwright

from test_prototype_e2e import A, B, PROTO, QuietHandler, find_browser


def check_workspace(page, url):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("requestfailed", lambda request: errors.append(request.url))
    page.set_default_timeout(5000)
    page.goto(url)
    locate = page.locator

    def go(view):
        if locate("#mobileMenuBtn").is_visible():
            locate("#mobileMenuBtn").click()
        locate(f'nav button[data-view="{view}"]').click()
        expect(locate("main")).to_have_attribute("data-screen", view)
        expect(locate('nav [aria-current="page"]')).to_have_attribute("data-view", view)

    def act(name):
        locate(f'[data-action="{name}"]').first.click()

    expect(locate(".worklist .action-row")).to_have_count(4)
    locate('[data-filter="all"]').click()
    expect(locate(".worklist .action-row")).to_have_count(6)
    locate('[data-filter="todo"]').click()
    act("add-valid-contract")
    expect(locate(".worklist .action-row")).to_have_count(3)
    act("open-summary")
    expect(locate("dialog")).to_contain_text("2/2")
    page.keyboard.press("Escape")
    expect(locate('button[data-action="open-summary"]')).to_be_focused()
    act("open-letter")
    expect(locate("dialog")).to_contain_text(A)
    locate("#modalCloseBtn").click()
    locate('[data-check="staff"]').click()
    expect(locate('#staff > button')).to_be_focused()
    locate('#staff > button').click()
    go("overview")
    expect(locate(".worklist .action-row")).to_have_count(2)
    locate('[data-check="KT-14"]').click()
    expect(locate("#draft-KT-14")).to_be_in_viewport()
    act("confirm-kt14-sample")
    draft = locate('[data-draft-edit="KT-14"]')
    draft.fill("Nội dung đã cập nhật & đối chiếu.")
    go("shredder")
    locate('[data-search="shredder"]').fill('ZZZ-404')
    expect(locate("#requirementDetail")).to_have_count(0)
    go("drafting")
    expect(draft).to_have_value("Nội dung đã cập nhật & đối chiếu.")
    locate("#activeTenderSelect").select_option(B)
    locate('[data-req-id="YT-09"]').click()
    expect(locate("#requirementDetail h2")).to_contain_text("YT-09")
    go("overview")
    expect(locate(".worklist .action-row")).to_have_count(4)
    locate("#activeTenderSelect").select_option(A)
    expect(locate(".worklist .action-row")).to_have_count(1)
    go("triage")
    locate('[data-triage-filter="GO"]').click()
    expect(locate("tbody tr")).to_have_count(2)
    locate('[data-search="triage"]').press_sequentially("can tho")
    expect(locate("tbody tr")).to_have_count(1)
    expect(locate("tbody tr")).to_contain_text(B)
    locate('[data-search="triage"]').fill("")
    locate('[data-triage-filter="all"]').click()
    go("vault")
    locate('[data-search="vault"]').fill("Pham")
    expect(locate(".vault-table").first.locator("tbody tr")).to_have_count(1)
    locate('[data-search="vault"]').fill("")
    print("PASS  Task filters, shortcuts, dialog focus, tender isolation, draft editing and search")

    page.reload()
    for width in (320, 375, 430, 650, 768, 944, 1060, 1280, 1440):
        page.set_viewport_size({"width": width, "height": 850})
        for view in ("overview", "shredder", "drafting", "audit", "vault", "triage"):
            go(view)
            page.evaluate("document.fonts.ready")
            overflow = page.evaluate("document.documentElement.scrollWidth - innerWidth")
            assert overflow == 0, (width, view, overflow)
            if view == "overview":
                for tid in (B, A):
                    locate("#activeTenderSelect").select_option(tid)
                    overlap = page.evaluate("""() => {
                      const box = s => document.querySelector(s).getBoundingClientRect()
                      const score = box('.dial')
                      const title = box('h1 span')
                      const meta = box('.hero-meta span:last-child')
                      return title.right > score.left && title.top < score.bottom ||
                             meta.right > score.left && meta.top < score.bottom
                    }""")
                    assert not overlap, (width, tid, "dial overlap")
            if view == "shredder" and width == 375:
                locate('[data-select-req="KT-14"]').click()
                expect(locate("#requirementDetail h2")).to_be_in_viewport()
                locate("#mobileMenuBtn").click()
                page.keyboard.press("Escape")
                expect(locate("#mobileMenuBtn")).to_have_attribute("aria-expanded", "false")
        print(f"PASS  Six screens at {width}px")
    assert not errors, errors


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=str(PROTO))) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=find_browser(), headless=True)
        try:
            check_workspace(browser.new_page(), f"http://127.0.0.1:{server.server_port}/")
        finally:
            browser.close()
            server.shutdown()
