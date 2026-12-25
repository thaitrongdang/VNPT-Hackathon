"""Renders both VN and EN HTML proposals into print-perfect A4 PDFs with running headers/footers via headless Chrome."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from build_proposal_vn import build_vn_html
from build_proposal_en import build_en_html

ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT / "assets" / "html_build"
OUT_DIR = ROOT / "submission_round1"
BUILD_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)


def find_browser():
    for path in [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]:
        if os.path.exists(path):
            return path
    return None


def render_pdf(page, html_str: str, html_path: Path, pdf_path: Path, header_label: str):
    html_path.write_text(html_str, encoding="utf-8")
    page.goto(html_path.as_uri(), wait_until="networkidle")
    page.wait_for_timeout(500)
    page.pdf(
        path=str(pdf_path),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
    )
    print(f"Rendered {pdf_path.name} ({pdf_path.stat().st_size:,} bytes)")


def main():
    exe = find_browser()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        page = browser.new_page()
        render_pdf(
            page,
            build_vn_html(),
            BUILD_DIR / "proposal_vn.html",
            OUT_DIR / "01_AegisBid_OS_Proposal_VN.pdf",
            "Proposal Vòng 1 (Tiếng Việt)",
        )
        render_pdf(
            page,
            build_en_html(),
            BUILD_DIR / "proposal_en.html",
            OUT_DIR / "02_AegisBid_OS_Proposal_EN.pdf",
            "Round 1 Proposal (English Edition)",
        )
        browser.close()


if __name__ == "__main__":
    main()
