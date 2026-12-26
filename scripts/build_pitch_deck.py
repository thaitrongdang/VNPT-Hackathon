"""Builds a 14-slide widescreen Executive Pitch Deck v4.1 (.pptx) for AegisBid OS.

Unified Brand Identity (1-to-1 with prototype/logo.svg, prototype/mesh.svg & tokens.css):
  - Obsidian Dark (#0E0E0E) for Cover, Product Hero/Walkthrough (Slides 3-6), Sprint Climax (13) & Closing Band
  - Clean Editorial Paper (#FFFFFF / #FAFAFD) for Data, Charts, Tables & Architecture (Slides 2, 7-12, 14)
  - Electric Sovereign Indigo (#405BFF) & Luminous Periwinkle (#8595FF) + Emerald (#059669)
  - Boxless editorial typography, hairline #DEDFE7 table rules, 3x Retina brand logo/mesh & SVGs,
    and 280 DPI re-themed analytical charts — 100% consistent with Proposal & Excel Model.
"""
import os
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from proposal_styles import (  # noqa: E402
    ai_pipeline_svg,
    architecture_svg,
    brand_logo_svg,
    brand_mesh_svg,
)

ROOT = SCRIPT_DIR.parent
SHOT_DIR = ROOT / "assets" / "screenshots"
CHART_DIR = ROOT / "assets" / "charts"
OUT_DIR = ROOT / "submission_round1"
CHART_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = OUT_DIR / "03_AegisBid_OS_Executive_Deck.pptx"

# Unified AegisBid Brand Tokens (from prototype/styles/tokens.css)
C_BG_DARK = RGBColor(14, 14, 14)        # #0E0E0E Obsidian Dark
C_PANEL_DARK = RGBColor(22, 22, 28)     # #16161C Subtle dark panel
C_LINE_DARK = RGBColor(42, 42, 50)      # #2A2A32 Dark hairline border
C_MUTED_DARK = RGBColor(173, 173, 184)  # #ADADB8 Muted text on dark
C_SUB_DARK = RGBColor(214, 216, 232)    # #D6D8E8 Secondary text on dark

C_WHITE = RGBColor(255, 255, 255)       # #FFFFFF
C_PAPER = RGBColor(250, 250, 253)       # #FAFAFD Light tint
C_CODE_LIGHT = RGBColor(244, 245, 250)  # #F4F5FA Stripe-style editorial code strip
C_INK = RGBColor(21, 22, 29)            # #15161D Primary obsidian ink
C_SUB = RGBColor(86, 89, 102)           # #565966 Secondary slate text
C_HAIR = RGBColor(222, 223, 231)        # #DEDFE7 Hairline rule

C_INDIGO = RGBColor(64, 91, 255)        # #405BFF Electric Sovereign Indigo (on light)
C_PERI = RGBColor(133, 149, 255)        # #8595FF Luminous Periwinkle (on dark)
C_INDIGO_BG = RGBColor(238, 241, 255)   # #EEF1FF Subtle indigo highlight

C_EMERALD = RGBColor(5, 150, 105)       # #059669
C_MINT = RGBColor(110, 231, 183)        # #6EE7B7 (emerald on dark)
C_CORAL = RGBColor(252, 165, 165)       # #FCA5A5 (danger on dark)
C_RED = RGBColor(220, 38, 38)           # #DC2626

FONT = "Segoe UI"
FONT_MONO = "Consolas"
TOTAL_SLIDES = 14

plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False


def _find_browser() -> str | None:
    for path in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(path):
            return path
    return None


# ============================================================================
# RETINA 3X BRAND ASSETS & RE-THEMED VECTOR DIAGRAM RENDERERS
# ============================================================================
def render_brand_and_svg_assets() -> tuple[Path, Path, Path, Path, Path]:
    """Render Cover Hero (A Logo + Mesh), Footer Logo Marks, and both Retina 3x SVGs."""
    cover_hero = CHART_DIR / "brand_cover_hero.png"
    logo_dark = CHART_DIR / "brand_logo_dark.png"
    logo_light = CHART_DIR / "brand_logo_light.png"
    pipe_png = CHART_DIR / "deck_ai_pipeline_vi.png"
    arch_png = CHART_DIR / "deck_architecture_vi.png"

    logo_svg = brand_logo_svg()
    logo_svg_light = logo_svg.replace('fill="#fff"', 'fill="#15161d"')
    mesh_svg = brand_mesh_svg()

    cover_html = f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#0e0e0e;width:540px;height:410px;position:relative;overflow:hidden;}}
.mesh{{position:absolute;inset:-10px -25px -10px -15px;opacity:0.75;}}
.mesh svg{{width:100%;height:100%;display:block;}}
.logo{{position:absolute;left:50%;top:50%;transform:translate(-48%,-52%);width:225px;height:214px;}}
.logo svg{{width:100%;height:100%;display:block;filter:drop-shadow(0 12px 32px rgba(64,91,255,0.28));}}
</style></head><body>
<div class="mesh">{mesh_svg}</div>
<div class="logo">{logo_svg}</div>
</body></html>"""

    def wrap_logo(svg_str: str, bg: str) -> str:
        return f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
*{{margin:0;padding:0}}body{{background:{bg};width:64px;height:60px;display:flex;align-items:center;justify-content:center;}}
svg{{width:56px;height:53px;display:block;}}</style></head><body>{svg_str}</body></html>"""

    def wrap_diagram(svg_markup: str, width_px: int) -> str:
        return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ffffff;width:{width_px}px;font-family:"Be Vietnam Pro","Segoe UI",Arial,sans-serif;padding:4px;}}
svg{{display:block;width:100%;height:auto;}}
</style></head><body><div id="wrap">{svg_markup}</div></body></html>"""

    exe = _find_browser()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        page = browser.new_page(viewport={"width": 1100, "height": 900}, device_scale_factor=3)

        page.set_viewport_size({"width": 540, "height": 410})
        page.set_content(cover_html, wait_until="networkidle")
        page.wait_for_timeout(150)
        page.screenshot(path=str(cover_hero))

        page.set_viewport_size({"width": 64, "height": 60})
        page.set_content(wrap_logo(logo_svg, "#0e0e0e"), wait_until="networkidle")
        page.screenshot(path=str(logo_dark))

        page.set_content(wrap_logo(logo_svg_light, "#ffffff"), wait_until="networkidle")
        page.screenshot(path=str(logo_light))

        page.set_viewport_size({"width": 1100, "height": 900})
        page.set_content(wrap_diagram(ai_pipeline_svg("vi"), 980), wait_until="networkidle")
        page.wait_for_timeout(300)
        page.locator("#wrap").screenshot(path=str(pipe_png))

        page.set_content(wrap_diagram(architecture_svg("vi"), 860), wait_until="networkidle")
        page.wait_for_timeout(300)
        page.locator("#wrap").screenshot(path=str(arch_png))

        browser.close()

    return cover_hero, logo_dark, logo_light, pipe_png, arch_png


# ============================================================================
# 5 RE-THEMED 280 DPI MATPLOTLIB CHARTS (#15161D + #405BFF + #059669)
# ============================================================================
def generate_time_motion_chart() -> Path:
    path = CHART_DIR / "deck_time_motion.png"
    stages = [
        "5. Kiểm toán trước nộp",
        "4. Tìm chứng từ & Soạn KT*",
        "3. Rà hạn chế & Công văn",
        "2. Đọc E-HSMT, OCR & Diff",
        "1. Sàng lọc & Go/No-Go",
    ]
    manual = [8.0, 20.0, 6.0, 12.0, 6.0]
    ai_tgt = [3.0, 11.0, 2.0, 3.8, 1.0]
    pcts = ["-62,5%", "-45,0%", "-66,7%", "-68,3%", "-83,3%"]

    y = np.arange(len(stages))
    h = 0.34
    fig, ax = plt.subplots(figsize=(6.3, 3.55), dpi=280)
    ax.barh(y + h / 2, manual, h, label="Thủ công hiện tại (52,0h)", color="#b8bccb", edgecolor="none")
    ax.barh(y - h / 2, ai_tgt, h, label="Mục tiêu AegisBid OS (20,8h · -60%)", color="#405bff", edgecolor="none")

    ax.set_yticks(y)
    ax.set_yticklabels(stages, fontsize=9.1, fontweight="bold", color="#15161d")
    ax.set_xlim(0, 25.5)
    ax.set_xlabel("Giờ công / 01 bộ E-HSDT 186 trang", fontsize=8.4, color="#565966")
    ax.set_title("Time-Motion: 52,0h → 20,8h (-60% · Thận trọng: 26,0h / -50%)", fontsize=9.3, fontweight="bold", color="#15161d", pad=9, loc="left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#dedfe7")
    ax.spines["bottom"].set_color("#dedfe7")
    ax.xaxis.grid(True, linestyle="--", alpha=0.45, color="#dedfe7")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.4, colors="#565966")

    for i in range(len(stages)):
        m_vi = f"{manual[i]:.1f}".replace(".", ",")
        a_vi = f"{ai_tgt[i]:.1f}".replace(".", ",")
        ax.text(manual[i] + 0.35, y[i] + h / 2, f"{m_vi}h", va="center", fontsize=8.2, color="#565966", fontweight="bold")
        ax.text(ai_tgt[i] + 0.35, y[i] - h / 2, f"{a_vi}h  ({pcts[i]})", va="center", fontsize=8.3, color="#059669", fontweight="bold")

    ax.legend(loc="lower right", frameon=True, facecolor="#fafafd", edgecolor="#dedfe7", fontsize=7.9)
    fig.text(0.02, 0.01, "*Khâu 4 giữ 55% thời gian kỹ sư Solutions Architect cho thiết kế giải pháp & phê duyệt người.", fontsize=7.2, color="#565966", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_arr_chart() -> Path:
    path = CHART_DIR / "deck_arr_growth.png"
    fig, ax = plt.subplots(figsize=(6.0, 3.3), dpi=280)
    years = ["Năm 1 · 2027\n(80 DN)", "Năm 2 · 2028\n(260 DN)", "Năm 3 · 2029\n(650 DN)"]
    vals = [6.05, 21.23, 56.51]
    colors = ["#8595ff", "#405bff", "#15161d"]
    bars = ax.bar(years, vals, color=colors, width=0.46, edgecolor="none")
    ax.set_title("Dự phóng Tăng trưởng Doanh thu Định kỳ (ARR · Tỷ VNĐ)", fontsize=10.4, fontweight="bold", color="#15161d", pad=12)
    ax.set_ylim(0, 69)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#dedfe7")
    ax.spines["bottom"].set_color("#dedfe7")
    ax.tick_params(colors="#565966", labelsize=9.0)
    ax.yaxis.grid(True, linestyle="--", alpha=0.45, color="#dedfe7")
    ax.set_axisbelow(True)

    usds = ["~$238K", "~$836K", "~$2,22M"]
    for bar, v, u in zip(bars, vals, usds):
        v_vi = f"{v:.2f}".replace(".", ",")
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.8, f"{v_vi} Tỷ\n({u})", ha="center", va="bottom", fontsize=9.1, fontweight="bold", color="#15161d")

    ax.annotate(
        "", xy=(0.76, 30.5), xytext=(0.24, 19.5),
        arrowprops=dict(arrowstyle="->", color="#405bff", lw=1.45, connectionstyle="arc3,rad=-0.22"),
    )
    ax.text(0.42, 32.0, "3,5x", fontsize=8.6, fontweight="bold", color="#405bff", ha="center")
    ax.annotate(
        "", xy=(1.76, 58.0), xytext=(1.24, 37.0),
        arrowprops=dict(arrowstyle="->", color="#15161d", lw=1.45, connectionstyle="arc3,rad=-0.20"),
    )
    ax.text(1.40, 53.8, "2,7x", fontsize=8.6, fontweight="bold", color="#15161d", ha="center")
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_capacity_chart() -> Path:
    path = CHART_DIR / "deck_capacity_2496.png"
    labels = ["Mục tiêu\n(96 gói · 20,8h)", "Thận trọng\n(72 gói · 26,0h)", "Hiện tại\n(48 gói · 52,0h)"]
    used = [1996.8, 1872.0, 2496.0]
    spare = [499.2, 624.0, 0.0]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(6.1, 2.55), dpi=280)
    bar_colors = ["#405bff", "#405bff", "#15161d"]
    ax.barh(y, used, height=0.50, color=bar_colors, label="Giờ công thực dùng lập hồ sơ (gồm +24–48 gói mới)")
    ax.barh(y, spare, left=used, height=0.50, color="#059669", label="Giờ công suất DƯ THỰC (0% tính trùng — duy nhất quy đổi)")

    ax.axvline(2496, color="#dc2626", linestyle="--", linewidth=1.25)
    ax.text(2472, 2.48, "Trần 2.496h/năm", color="#dc2626", fontsize=7.8, fontweight="bold", ha="right")

    ax.text(1248, 2, "2.496,0h (100% trần · 0h dư)", ha="center", va="center", color="white", fontsize=8.3, fontweight="bold")
    ax.text(936, 1, "1.872,0h làm 72 gói (75%)", ha="center", va="center", color="white", fontsize=8.3, fontweight="bold")
    ax.text(1872 + 312, 1, "+624h\n280,8 Tr", ha="center", va="center", color="white", fontsize=7.5, fontweight="bold")
    ax.text(998, 0, "1.996,8h làm 96 gói (80%)", ha="center", va="center", color="white", fontsize=8.3, fontweight="bold")
    ax.text(1996.8 + 249.6, 0, "+499,2h\n224,6 Tr", ha="center", va="center", color="white", fontsize=7.3, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.7, fontweight="bold", color="#15161d")
    ax.set_xlim(0, 2620)
    ax.set_ylim(-0.55, 2.82)
    ax.set_title("Quỹ Giờ Công 2.496h/năm (Không Tính trùng Giờ Tái đầu tư)", fontsize=9.4, fontweight="bold", color="#15161d", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#dedfe7")
    ax.spines["bottom"].set_color("#dedfe7")
    ax.tick_params(axis="x", labelsize=8.0, colors="#565966")
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=1, frameon=False, fontsize=7.6)
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_gm_chart() -> Path:
    path = CHART_DIR / "deck_gm_sensitivity.png"
    loads = ["6 gói/tháng\n(Tiêu chuẩn)", "8 gói/tháng\n(Mục tiêu)", "10 gói/tháng\n(Tải cao)"]
    gms = [81.06, 74.75, 68.43]
    cogs = [1.14, 1.52, 1.89]
    colors = ["#059669", "#405bff", "#8595ff"]

    fig, ax = plt.subplots(figsize=(5.5, 2.42), dpi=280)
    bars = ax.bar(loads, gms, color=colors, width=0.44)
    ax.set_ylim(0, 108)
    ax.set_xlim(-0.55, 2.82)
    ax.axhline(70, color="#565966", linestyle=":", linewidth=1.15)
    ax.text(2.35, 72.8, "Chuẩn\nSaaS 70%", fontsize=7.2, fontweight="bold", color="#565966", ha="left", va="bottom")
    ax.set_title("Độ nhạy Biên Gộp Gói Pro (6 Tr/tháng · COGS ~189,4k/gói)", fontsize=9.3, fontweight="bold", color="#15161d", pad=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#dedfe7")
    ax.spines["bottom"].set_color("#dedfe7")
    ax.yaxis.grid(True, linestyle="--", alpha=0.45, color="#dedfe7")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8.4, colors="#565966")

    for bar, g, c in zip(bars, gms, cogs):
        g_vi = f"{g:.2f}%".replace(".", ",")
        c_vi = f"{c:.2f}".replace(".", ",")
        ax.text(bar.get_x() + bar.get_width() / 2, g + 2.4, f"{g_vi}\n(COGS {c_vi} Tr)", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#15161d")
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_risk_chart() -> Path:
    path = CHART_DIR / "deck_risk_reduction.png"
    risks = [
        "R-07 · Sprint 4 ngày & OSS",
        "R-06 · Ngôn ngữ Công văn",
        "R-05 · OCR mờ & Phụ lục v1.1",
        "R-04 · Dữ liệu PII (NĐ 356)",
        "R-03 · Rò rỉ Bí mật Giá thầu",
        "R-02 · Pháp lý Lỗi thời",
        "R-01 · Ảo giác AI & Cổng Xuất",
    ]
    pre = [16, 12, 16, 16, 20, 20, 20]
    post = [3, 2, 4, 2, 3, 3, 3]
    y = np.arange(len(risks))

    fig, ax = plt.subplots(figsize=(6.45, 3.25), dpi=280)
    for i in range(len(risks)):
        ax.plot([post[i], pre[i]], [y[i], y[i]], color="#dedfe7", linewidth=2.8, zorder=1)
    ax.scatter(pre, y, color="#dc2626", s=82, zorder=3, label="Rủi ro gốc (TB: 17,1 / 25)")
    ax.scatter(post, y, color="#059669", s=82, zorder=3, label="Sau kiểm soát (TB: 2,9 / 25 · -83,3%)")

    for i in range(len(risks)):
        ax.text(pre[i] + 0.55, y[i], f"{pre[i]}", va="center", ha="left", fontsize=8.3, fontweight="bold", color="#dc2626")
        ax.text(post[i] - 0.55, y[i], f"{post[i]}", va="center", ha="right", fontsize=8.3, fontweight="bold", color="#059669")

    ax.set_yticks(y)
    ax.set_yticklabels(risks, fontsize=8.7, fontweight="bold", color="#15161d")
    ax.set_xlim(0, 23.2)
    ax.set_ylim(-0.6, 6.6)
    ax.set_xlabel("Điểm mức độ nghiêm trọng (Xác suất × Tác động, thang 25)", fontsize=8.0, color="#565966")
    ax.set_title("Quản trị 7 Rủi ro Trọng yếu: Giảm 83,3% Mức độ Rủi ro Trung bình", fontsize=9.7, fontweight="bold", color="#15161d", pad=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#dedfe7")
    ax.spines["bottom"].set_color("#dedfe7")
    ax.xaxis.grid(True, linestyle="--", alpha=0.45, color="#dedfe7")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.1, colors="#565966")
    ax.legend(loc="upper center", bbox_to_anchor=(0.46, -0.22), ncol=2, frameon=True, facecolor="#fafafd", edgecolor="#dedfe7", fontsize=7.9)
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


# ============================================================================
# EDITORIAL PPTX PRIMITIVES (BOXLESS + HAIRLINE RULES + ZERO SHADOWS)
# ============================================================================
def strip_shadow(shape):
    shape.shadow.inherit = False
    spPr = shape._element.spPr
    for tag in ("a:effectLst", "a:effectDag"):
        old = spPr.find(qn(tag))
        if old is not None:
            spPr.remove(old)
    style = shape._element.find(qn("p:style"))
    if style is not None:
        eff = style.find(qn("a:effectRef"))
        if eff is not None:
            eff.set("idx", "0")


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color=None, border_color=None, border_pt=0.75, shape=MSO_SHAPE.RECTANGLE):
    sh = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill_color is not None:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_color
    else:
        sh.fill.background()
    if border_color is not None:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    strip_shadow(sh)
    return sh


def add_text(slide, x, y, w, h, text, size=11, bold=False, color=C_INK, align=PP_ALIGN.LEFT, font_name=FONT, italic=False, space_after=2):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    for idx, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = line
        r.font.name = font_name
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=10, color=C_INK, lead_color=C_INK, bullet_color=C_INDIGO, space_after=6, bullet="▪"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.02)
    tf.margin_top = tf.margin_bottom = Inches(0.01)
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        r0 = p.add_run()
        r0.text = f"{bullet} "
        r0.font.name = FONT
        r0.font.size = Pt(size)
        r0.font.bold = True
        r0.font.color.rgb = bullet_color
        if lead:
            r1 = p.add_run()
            r1.text = f"{lead}: "
            r1.font.name = FONT
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = lead_color
        r2 = p.add_run()
        r2.text = body
        r2.font.name = FONT
        r2.font.size = Pt(size)
        r2.font.color.rgb = color
    return tb


def add_dark_screenshot(slide, x, y, w, img_path: Path, label_text: str, label_color=C_PERI):
    """Places a dark Focus UX screenshot cleanly onto Obsidian dark slide with ultra-subtle hairline frame."""
    add_text(slide, x, y, w, 0.24, label_text, size=8.8, bold=True, color=label_color)
    img_y = y + 0.30
    img_h = w * (900 / 1440)
    slide.shapes.add_picture(str(img_path), Inches(x), Inches(img_y), width=Inches(w))
    # Subtle hairline border frame (zero clunky chrome bar)
    add_rect(slide, x, img_y, w, img_h, fill_color=None, border_color=C_LINE_DARK, border_pt=0.75)
    return img_y + img_h


def set_cell_hairline_borders(cell, top_hex=None, bottom_hex="DEDFE7", width_emu=6350):
    """Applies clean editorial horizontal hairline borders and strips heavy default cell borders."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        old = tcPr.find(qn(tag))
        if old is not None:
            tcPr.remove(old)
    # Remove left & right vertical borders for sleek editorial feel
    tcPr.append(parse_xml(f'<a:lnL {nsdecls("a")} w="0"><a:noFill/></a:lnL>'))
    tcPr.append(parse_xml(f'<a:lnR {nsdecls("a")} w="0"><a:noFill/></a:lnR>'))
    if top_hex:
        tcPr.append(parse_xml(f'<a:lnT {nsdecls("a")} w="{width_emu}"><a:solidFill><a:srgbClr val="{top_hex}"/></a:solidFill></a:lnT>'))
    else:
        tcPr.append(parse_xml(f'<a:lnT {nsdecls("a")} w="0"><a:noFill/></a:lnT>'))
    if bottom_hex:
        tcPr.append(parse_xml(f'<a:lnB {nsdecls("a")} w="{width_emu}"><a:solidFill><a:srgbClr val="{bottom_hex}"/></a:solidFill></a:lnB>'))
    else:
        tcPr.append(parse_xml(f'<a:lnB {nsdecls("a")} w="0"><a:noFill/></a:lnB>'))


def style_table_cell(cell, text, size=9.0, bold=False, color=C_INK, fill=None, align=PP_ALIGN.LEFT, bottom_hex="DEDFE7", top_hex=None):
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.09)
    cell.margin_right = Inches(0.09)
    cell.margin_top = Inches(0.045)
    cell.margin_bottom = Inches(0.045)
    if fill is not None:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    else:
        cell.fill.background()
    set_cell_hairline_borders(cell, top_hex=top_hex, bottom_hex=bottom_hex)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color


def add_header(slide, slide_num, eyebrow, title, subtitle="", dark=False, logo_path: Path = None):
    set_bg(slide, C_BG_DARK if dark else C_WHITE)
    eyebrow_c = C_PERI if dark else C_INDIGO
    title_c = C_WHITE if dark else C_INK
    sub_c = C_MUTED_DARK if dark else C_SUB
    foot_c = C_MUTED_DARK if dark else C_SUB
    num_c = C_PERI if dark else C_INDIGO

    add_text(slide, 0.55, 0.24, 11.5, 0.24, eyebrow.upper(), size=8.6, bold=True, color=eyebrow_c)
    add_text(slide, 0.55, 0.49, 12.2, 0.46, title, size=21, bold=True, color=title_c)
    if subtitle:
        add_text(slide, 0.55, 0.96, 12.2, 0.28, subtitle, size=10.3, color=sub_c)

    # Editorial footer with subtle A logo mark
    if logo_path is not None:
        slide.shapes.add_picture(str(logo_path), Inches(0.55), Inches(7.12), height=Inches(0.18))
        add_text(slide, 0.80, 7.11, 9.5, 0.24, "AegisBid OS v4.0  ·  VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!  ·  Team Hustler", size=8.2, color=foot_c)
    else:
        add_text(slide, 0.55, 7.11, 9.5, 0.24, "AegisBid OS v4.0  ·  VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!  ·  Team Hustler", size=8.2, color=foot_c)
    add_text(slide, 11.4, 7.11, 1.38, 0.24, f"{slide_num:02d} / {TOTAL_SLIDES:02d}", size=8.6, bold=True, color=num_c, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)


# ============================================================================
# BUILD 14-SLIDE UNIFIED OBSIDIAN-INDIGO EDITORIAL PITCH DECK v4.1
# ============================================================================
def main():
    print("Rendering unified brand hero, Retina 3x SVGs & 280 DPI charts...")
    cover_hero, logo_dark, logo_light, pipe_png, arch_png = render_brand_and_svg_assets()
    tm_chart = generate_time_motion_chart()
    arr_chart = generate_arr_chart()
    cap_chart = generate_capacity_chart()
    gm_chart = generate_gm_chart()
    risk_chart = generate_risk_chart()

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ========================================================================
    # SLIDE 1: OBSIDIAN DARK COVER WITH REAL A LOGO & DOTTED WAVE MESH
    # ========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_BG_DARK)
    # Hero A Logo + Dotted Mesh composited cleanly on upper-right
    s1.shapes.add_picture(str(cover_hero), Inches(8.25), Inches(0.12), width=Inches(4.95))

    add_text(s1, 0.72, 0.50, 7.5, 0.26, "VNPT AI HACKATHON 2026  ·  TRACK 1 – THE DREAMER  ·  TOPIC 06", size=9.6, bold=True, color=C_PERI)
    add_text(s1, 0.68, 0.92, 7.8, 1.05, "AegisBid OS", size=54, bold=True, color=C_WHITE)
    add_text(s1, 0.72, 2.08, 8.2, 0.36, "Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI", size=14.8, bold=True, color=C_WHITE)
    add_text(s1, 0.72, 2.45, 8.2, 0.30, "Sovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS", size=12.6, color=C_MUTED_DARK)

    add_text(s1, 0.72, 3.04, 8.5, 0.95,
             "Giải pháp AI cho Chủ đề 06 (Giải thưởng riêng G-AsiaPacific): Tăng 1,5x–2,0x sản lượng gói thầu chất lượng & nâng cao tỷ lệ thắng thầu mà không tăng nhân sự — giữ 100% bí mật đơn giá và hồ sơ năng lực trên hạ tầng VNPT Cloud ATTT Cấp 3 & AWS Private VPC.",
             size=11.4, color=C_SUB_DARK)

    # Boxless Editorial KPI Row (matching Khoa's iconic Slide 1!)
    kpis = [
        ("1,5x – 2,0x", "Mục tiêu 48 → 72–96 hồ sơ/năm\ntrên cùng quỹ giờ 2.496h"),
        ("72% – 89%", "Khác biệt trên riêng 9 năng lực\nlõi thuần đấu thầu"),
        ("5 VNPT AI", "P0: SmartReader, SmartBot+\nP1: Voice, eKYC, SmartUX"),
        ("10,6x – 18,8x", "Lợi ích ròng/phí dự phóng\n(0% tính trùng · 0,6–1,0 th)"),
    ]
    for i, (val, lbl) in enumerate(kpis):
        x = 0.72 + i * 3.06
        add_text(s1, x, 4.30, 2.86, 0.50, val, size=24, bold=True, color=C_PERI)
        add_text(s1, x, 4.86, 2.86, 0.58, lbl, size=9.6, color=C_SUB_DARK)

    # Clean boxless trust strip
    add_text(s1, 0.72, 5.74, 4.20, 0.26, "Focus UX Prototype: 19/19 E2E · 32/32 Cổng Xuất · 9 Độ rộng", size=8.6, bold=True, color=C_WHITE)
    add_text(s1, 5.18, 5.74, 3.80, 0.26, "Đấu thầu 2026: Luật 22/2023 · NĐ 214 · TT 79/2025", size=8.6, bold=True, color=C_WHITE)
    add_text(s1, 9.28, 5.74, 3.55, 0.26, "PII: Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP", size=8.6, bold=True, color=C_WHITE)

    add_rect(s1, 0.72, 6.22, 12.02, 0.012, C_LINE_DARK)
    add_text(s1, 0.72, 6.40, 9.8, 0.28, "Đội thi Hustler: Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ", size=10.2, bold=True, color=C_WHITE)
    add_text(s1, 0.72, 6.72, 9.8, 0.26, "Hồ sơ Song ngữ: Proposal VN (14 trang) · Proposal EN (14 trang) · Executive Deck (14 slide) · Excel Model (6 sheet)", size=9.2, color=C_MUTED_DARK)
    add_text(s1, 10.9, 6.42, 1.84, 0.34, "12 / 2026", size=11, bold=True, color=C_PERI, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)

    # ========================================================================
    # SLIDE 2: MARKET REALITY & TIME-MOTION (BOXLESS EDITORIAL LIGHT)
    # ========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, 2, "MARKET REALITY & TIME-MOTION", "Thị trường 1,435 triệu tỷ VNĐ đang nghẽn vì 52h thủ công & lỗi loại trực tiếp", "Số liệu chính thức e-GP 2025 (Báo Đấu thầu / Dân Trí) & phân rã giờ công thực tế của 01 bộ E-HSDT CNTT 186 trang", dark=False, logo_path=logo_light)

    stats = [
        ("99,99%", "Gói thầu qua mạng e-GP (2025)\n106.113 gói e-GP (~1,2 triệu tỷ)", C_INK),
        ("220.360", "Nhà thầu / 96.290 chủ đầu tư\nCạnh tranh tăng 2,29 → 2,78/gói", C_INK),
        ("75.500+ DN", "Doanh nghiệp công nghệ số VN\nNhóm SI/Cloud khan hiếm SA nhất", C_INK),
        ("20% – 50%+", "Tỷ lệ bị loại ở vòng kỹ thuật\ntrên gói CNTT & thiết bị phức tạp", C_INDIGO),
    ]
    for i, (v, l, clr) in enumerate(stats):
        x = 0.55 + i * 3.12
        add_text(s2, x, 1.44, 2.95, 0.48, v, size=25, bold=True, color=clr)
        add_text(s2, x, 1.98, 2.95, 0.56, l, size=9.6, color=C_SUB)

    add_rect(s2, 0.55, 2.68, 12.23, 0.012, C_HAIR)

    # Left: 4 Structural Bottlenecks (boxless!)
    add_text(s2, 0.55, 2.88, 5.70, 0.34, "4 Nút thắt Cấu trúc dưới Pháp lý 2025–2026", size=13.5, bold=True, color=C_INK)
    add_text(s2, 0.55, 3.24, 5.70, 0.24, "Luật 22/2023 · NĐ 214/2025 · TT 79/2025/TT-BTC & Luật 91/2025 · NĐ 356/2025", size=8.8, bold=True, color=C_INDIGO)
    add_bullets(s2, 0.55, 3.58, 5.65, 3.28, [
        ("Loại trực tiếp do lỗi định lượng", "Lệch giá Webform↔PDF, bảo lãnh thiếu ngày, hợp đồng ngoài mốc 36 tháng hoặc dưới ngưỡng giá trị, nhân sự trùng lịch đa gói."),
        ("Tranh chấp chuyên gia giữa 2 gói GO", "Cùng lúc mở 2 gói hấp dẫn nhưng phụ thuộc 1 Kiến trúc sư trưởng buộc đội thầu phải bỏ bớt cơ hội."),
        ("Phụ lục scan & sửa đổi sát hạn", "Tiêu chí hạn chế ẩn trong bảng scan mờ; khi có Phụ lục sửa đổi E-HSMT phải rà lại toàn bộ 200 trang dễ sót ngưỡng SLA."),
        ("Rủi ro chủ quyền với AI công cộng", "Suy diễn sai thông số rủi ro gian lận thầu; đẩy giá thầu & CCCD ra nước ngoài vi phạm khung Luật 91/2025 & NĐ 356/2025."),
    ], size=9.8, color=C_INK, lead_color=C_INK, bullet_color=C_INDIGO, space_after=7)

    # Right: Time-Motion Chart (boxless!)
    s2.shapes.add_picture(str(tm_chart), Inches(6.55), Inches(2.86), width=Inches(6.22))
    add_text(s2, 6.62, 6.46, 6.10, 0.44, "Phân rã 52h làm đầu vào mô hình tài chính Vòng 1; đo kiểm thực nghiệm bằng phép thử đổi chéo 10 hồ sơ ẩn danh ở Vòng 2.", size=8.6, italic=True, color=C_SUB)

    # ========================================================================
    # SLIDE 3: PRODUCT OVERVIEW — DARK OBSIDIAN HERO + 4 BOXLESS MODULES
    # ========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, 3, "SOLUTION OVERVIEW", "AegisBid OS: 1 Hệ điều hành Có Chủ quyền, 6 Màn hình Đồng bộ Theo Mã Gói", "Giao diện Focus UX (đã kiểm thử 19/19 E2E · 32/32 cổng xuất · 9 độ rộng 320–1440px) kết hợp 5 dịch vụ VNPT AI", dark=True, logo_path=logo_dark)

    add_dark_screenshot(s3, 0.55, 1.44, 6.72, SHOT_DIR / "01_overview_gonogo.png", "aegisbid.vnptcloud.vn/tenders/IB2500489210-00/overview  ·  Dữ liệu mô phỏng")
    add_text(s3, 0.55, 6.12, 6.72, 0.72, "Màn hình Tổng quan (Hero Focus UX): Đồng hồ phù hợp 86/100, nút phát Tóm tắt Audio 90s cho Giám đốc và 4 Việc cần xử lý 1-click đồng bộ trạng thái (Single Source of Truth) xuyên suốt 6 màn hình.", size=9.6, color=C_SUB_DARK)

    # Right: 4 Clean Boxless Modules (zero title/pill collisions!)
    mods = [
        ("01 · SOVEREIGN CAPABILITY VAULT", "SmartReader · VNPT eKYC",
         "Kho HĐ tương tự, Datasheet & lịch 4 nhân sự; eKYC chuyên gia liên danh; ẩn danh CCCD theo RBAC chuẩn NĐ 356/2025."),
        ("02 · BATCH TRIAGE & ADDENDUM DIFF", "SmartReader · SmartBot+ TT 79/2025",
         "Xếp hạng lô 5 gói, phân 2 KTS độc lập cho 2 gói GO; khoanh đúng 2/7 điều khoản đổi khi có Phụ lục v1.1 & dựng công văn."),
        ("03 · CITATION-LOCK & WAR-ROOM", "SmartBot+ · SmartVoice STT/TTS",
         "Soạn thuyết minh bắt buộc gắn thẻ [File#Page]; tách tệp ngoài chờ OCR chống bịa; họp War-Room đồng bộ 3 đầu việc."),
        ("04 · ADVERSARIAL 3-AGENT AUDIT", "Deterministic Python · SmartUX SDK",
         "Giả lập Tổ Chấm thầu 3 Agent; kiểm 100% mốc 36 tháng, giá trị NL-03, Webform↔PDF & khóa cứng Cổng Xuất JSON."),
    ]
    for i, (title, tag, desc) in enumerate(mods):
        y = 1.44 + i * 1.38
        add_text(s3, 7.66, y, 5.10, 0.26, title, size=10.6, bold=True, color=C_WHITE)
        add_text(s3, 7.66, y + 0.27, 5.10, 0.22, tag, size=8.8, bold=True, color=C_PERI)
        add_text(s3, 7.66, y + 0.53, 5.10, 0.72, desc, size=9.5, color=C_SUB_DARK)

    # ========================================================================
    # SLIDE 4: LIVE PROTOTYPE 1/3 (DARK OBSIDIAN)
    # ========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, 4, "LIVE PROTOTYPE · 1/3  (DỮ LIỆU MÔ PHỎNG)", "Sàng lọc Lô (2 Gói GO · 2 KTS Độc lập) & Theo dõi Phụ lục Sửa đổi v1.0 → v1.1", "Tách hoàn toàn trạng thái theo từng mã gói (state.byTender): Đồng Nai 48,5 Tỷ ∥ Cần Thơ 22,0 Tỷ không trộn dữ liệu", dark=True, logo_path=logo_dark)

    add_dark_screenshot(s4, 0.55, 1.42, 5.95, SHOT_DIR / "00_batch_opportunity_triage.png", "aegisbid.vnptcloud.vn/tenders  ·  Batch Opportunity Triage")
    add_dark_screenshot(s4, 6.83, 1.42, 5.95, SHOT_DIR / "02_shredder_trap_radar.png", "aegisbid.vnptcloud.vn/review  ·  Rà soát Điều khoản & Phụ lục v1.1")

    add_text(s4, 0.55, 5.56, 5.95, 0.28, "1. Batch Triage & Giải xung đột 2 gói GO cùng quý", size=11.0, bold=True, color=C_WHITE)
    add_bullets(s4, 0.55, 5.88, 5.95, 1.05, [
        ("Tự xếp hạng & cộng tổng GO", "5 gói → 2 GO (70,5 Tỷ), 1 có điều kiện, 2 loại."),
        ("Phân bổ 2 KTS tách biệt", "Phạm Q. B. giữ Đồng Nai; phân công Trần Q. T. (eKYC) cho Cần Thơ để không bỏ gói."),
    ], size=9.5, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=4)

    add_text(s4, 6.83, 5.56, 5.95, 0.28, "2. Rà soát TT 79/2025 & Phụ lục Sửa đổi (v1.0 → v1.1)", size=11.0, bold=True, color=C_WHITE)
    add_bullets(s4, 6.83, 5.88, 5.95, 1.05, [
        ("Khoanh đúng 2/7 điều khoản đổi", "KT-11 nâng SLA 99,98% (hạn 04/01/2027) & NL-03; giữ nguyên 5 dòng không đổi (-71% công rà lại)."),
        ("Dự thảo Công văn trung lập", "Dẫn Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC, mời Pháp chế đối chiếu."),
    ], size=9.5, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=4)

    # ========================================================================
    # SLIDE 5: LIVE PROTOTYPE 2/3 (DARK OBSIDIAN)
    # ========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, 5, "LIVE PROTOTYPE · 2/3  (DỮ LIỆU MÔ PHỎNG)", "Soạn thảo Khóa nguồn (Citation Lock), War-Room & Kho Năng lực Chuẩn NĐ 356/2025", "Chống suy diễn trích dẫn khi tải tệp ngoài chưa OCR và ẩn danh PII tự động theo vai trò RBAC", dark=True, logo_path=logo_dark)

    add_dark_screenshot(s5, 0.55, 1.42, 5.95, SHOT_DIR / "03_drafting_warroom.png", "aegisbid.vnptcloud.vn/drafting  ·  Soạn Thuyết minh & Việc sau Cuộc họp")
    add_dark_screenshot(s5, 6.83, 1.42, 5.95, SHOT_DIR / "05_sovereign_vault_ekyc.png", "aegisbid.vnptcloud.vn/vault  ·  Kho Năng lực, eKYC & Kiểm soát RBAC")

    add_text(s5, 0.55, 5.56, 5.95, 0.28, "3. Citation-Locked Drafting & SmartVoice War-Room", size=11.0, bold=True, color=C_WHITE)
    add_bullets(s5, 0.55, 5.88, 5.95, 1.05, [
        ("Bắt buộc gắn thẻ nguồn [File · Trang]", "KT-11 hiện nút xác nhận SLA 99,98%; tải ảnh PNG ngoài ở KT-14 giữ 'Chờ OCR', tuyệt đối không sinh trích dẫn mẫu."),
        ("Đồng bộ 3 đầu việc họp", "SmartVoice tóm tắt cuộc họp & gắn thẳng Action vào Ma trận yêu cầu."),
    ], size=9.5, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=4)

    add_text(s5, 6.83, 5.56, 5.95, 0.28, "4. Kho Năng lực: Kiểm toán NL-03 & Bảo vệ PII (NĐ 356/2025)", size=11.0, bold=True, color=C_WHITE)
    add_bullets(s5, 6.83, 5.88, 5.95, 1.05, [
        ("Lịch 4 nhân sự rõ ràng", "Phạm Q. B. (Đồng Nai) ∥ Trần Q. T. eKYC (Cần Thơ); kiểm NL-03 đủ cả mốc 36 tháng (08/01/2024) & ≥ 24,25 Tỷ."),
        ("Kiểm soát RBAC theo Luật 91/2025", "Chặn vai trò Pháp chế xem CCCD & tự động che mờ lại (001090***825) khi đổi vai trò."),
    ], size=9.5, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=4)

    # ========================================================================
    # SLIDE 6: LIVE PROTOTYPE 3/3 — HARD EXPORT GATE (DARK OBSIDIAN)
    # ========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, 6, "LIVE PROTOTYPE · 3/3  —  HARD PASS/FAIL EXPORT GATE", "Kiểm toán Phản biện 3 Agent: Khóa cứng Cổng Xuất (0/5 → 5/5 Kiểm tra Đạt)", "Tách độc lập 5 điều kiện bắt buộc khỏi điểm rà soát; còn dù chỉ 1 lỗi chặn thì tuyệt đối không cho xuất hồ sơ", dark=True, logo_path=logo_dark)

    add_dark_screenshot(s6, 0.55, 1.42, 5.80, SHOT_DIR / "04_audit_simulator_redflags.png", "aegisbid.vnptcloud.vn/audit  ·  TRƯỚC XỬ LÝ: 0/5 ĐẠT (68% · KHÓA XUẤT)", label_color=C_CORAL)
    add_dark_screenshot(s6, 6.98, 1.42, 5.80, SHOT_DIR / "04b_audit_simulator_resolved.png", "aegisbid.vnptcloud.vn/audit  ·  SAU XỬ LÝ: 5/5 ĐẠT (97% · MỞ XUẤT JSON)", label_color=C_MINT)

    add_text(s6, 6.40, 3.30, 0.52, 0.44, "→", size=24, bold=True, color=C_PERI, align=PP_ALIGN.CENTER)

    add_text(s6, 0.55, 5.50, 5.80, 0.28, "TRƯỚC: 0/5 KIỂM TRA ĐẠT — CỔNG XUẤT KHÓA (68% · 32/32 TỔ HỢP)", size=10.0, bold=True, color=C_CORAL)
    add_bullets(s6, 0.55, 5.82, 5.80, 1.08, [
        ("Tách độc lập 1A & 1B", "Bảo lãnh thiếu 12 ngày (138 < 150 ngày) & lệch giá Webform↔PDF 15 triệu VNĐ."),
        ("Chặn NL-03, KTS & KT-14", "Thiếu HĐ ≥ 24,25 Tỷ trong 36 tháng, trùng KTS trưởng & tệp ngoài chưa OCR."),
    ], size=9.4, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_CORAL, space_after=4)

    add_text(s6, 6.98, 5.50, 5.80, 0.28, "SAU: 5/5 KIỂM TRA ĐẠT — MỞ KHÓA XUẤT BÁO CÁO JSON (97%)", size=10.0, bold=True, color=C_MINT)
    add_bullets(s6, 6.98, 5.82, 5.80, 1.08, [
        ("Đóng đủ cả 5 điều kiện bắt buộc", "Bảo lãnh 155 ngày, khớp giá 48,12 Tỷ, đủ 2/2 HĐ NL-03, tách KTS & đủ nguồn KT-11/14."),
        ("Đồng bộ toàn hệ thống", "Tự cập nhật Tổng quan, Rà soát, Gói thầu & cho tải tệp Kiểm toán (.json) theo mã gói."),
    ], size=9.4, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_MINT, space_after=4)

    # ========================================================================
    # SLIDE 7: AI ENGINE ARCHITECTURE (LIGHT EDITORIAL — ZERO OVERLAP FIX!)
    # ========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, 7, "AI ENGINEERING  ·  HYBRID NEURO-SYMBOLIC DESIGN", "Pipeline AI Lai 5 Chặng: Tách Rời Tư duy Ngôn ngữ (LLM) khỏi Kiểm chứng Số học (Python)", "Không nhồi 186 trang vào 1 prompt đơn lẻ — phân rã đúng cấu trúc Tổ Chuyên gia Chấm thầu với khóa nguồn 3 bước", dark=False, logo_path=logo_light)

    # Top: Re-themed Retina 3x AI Pipeline SVG (boxless!)
    s7.shapes.add_picture(str(pipe_png), Inches(0.55), Inches(1.32), width=Inches(12.23))
    add_rect(s7, 0.55, 3.80, 12.23, 0.012, C_HAIR)

    # Bottom: 3 Editorial Columns (with clean Stripe-style code strip — GUARANTEED ZERO OVERLAP!)
    # Column 1: 3-Agent Split
    add_text(s7, 0.55, 3.96, 3.88, 0.28, "1. Hội đồng 3 Agent + Supervisor (0 LLM)", size=10.8, bold=True, color=C_INDIGO)
    add_bullets(s7, 0.55, 4.30, 3.88, 2.55, [
        ("Agent 1 (Pháp lý & Giá)", "Legal KB (Đ44 & TT 79/2025) + tách lỗi 1A bảo lãnh & 1B lệch Webform↔PDF."),
        ("Agent 2 (NL-03 & Nhân sự)", "Kiểm 36 tháng + giá trị tối thiểu + đồ thị trùng lịch KTS đa gói."),
        ("Agent 3 (Kỹ thuật & Diff)", "Hybrid RAG (pgvector+BM25+RRF) + Phụ lục v1.1 + Citation Lock."),
        ("Supervisor Tất định", "100% Python: CanExport = ∀PassFail == ĐẠT."),
    ], size=9.2, color=C_INK, lead_color=C_INK, bullet_color=C_INDIGO, space_after=5)

    # Column 2: 3-Step Citation Lock (subtle #F4F5FA editorial code block + 2pt indigo accent)
    add_text(s7, 4.72, 3.96, 3.88, 0.28, "2. Citation Lock 3 Bước (Không tin LLM)", size=10.8, bold=True, color=C_INDIGO)
    add_rect(s7, 4.72, 4.32, 3.88, 1.76, fill_color=C_CODE_LIGHT)
    add_rect(s7, 4.72, 4.32, 0.045, 1.76, fill_color=C_INDIGO)
    add_text(s7, 4.86, 4.40, 3.68, 1.62,
             "Step 1 [Gen T≤0.1]: SmartBot+ -> JSON\n"
             "  {claim, chunk_ids[], nums[], quote}\n"
             "Step 2 [Deterministic Verifier]:\n"
             "  chunk_ids ⊆ retrieved_vault\n"
             "  overlap(quote, chunk) >= 0.85\n"
             "  all(n in chunk for n in nums)\n"
             "  file_status != EXTERNAL_PENDING\n"
             "Step 3: Fail -> LOCKED_MISSING",
             size=7.7, color=C_INK, font_name=FONT_MONO, space_after=1.5)
    add_text(s7, 4.72, 6.20, 3.88, 0.66, "Khống chế Unsupported Claim < 1,0%; chặn tuyệt đối ảnh chụp ngoài tự biến thành trích dẫn datasheet.", size=9.0, color=C_SUB)

    # Column 3: 4 Deterministic Rules (clean non-wrapping 7 lines — ZERO overlap with bottom note!)
    add_text(s7, 8.90, 3.96, 3.88, 0.28, "3. 4 Quy tắc Tất định & Đồ thị Diff", size=10.8, bold=True, color=C_INDIGO)
    add_rect(s7, 8.90, 4.32, 3.88, 1.76, fill_color=C_CODE_LIGHT)
    add_rect(s7, 8.90, 4.32, 0.045, 1.76, fill_color=C_EMERALD)
    add_text(s7, 9.04, 4.40, 3.68, 1.62,
             "R1 [NL-03]: dt∈[T_close-36m, T_close]\n"
             "            ∧ val ≥ V_min (24,25T)\n"
             "R2 [Bond]:  exp ≥ T_close+D ∧ val ≥ B_min\n"
             "            (hoặc cam kết Webform <50Tr)\n"
             "R3 [Price]: |P_webform - P_pdf| == 0\n"
             "R4 [Staff]: ¬overlap(A,B) · 1 GO/KTS\n"
             "Diff [v1.1]: AlignTree -> kiểm 2/7 nhánh",
             size=7.4, color=C_INK, font_name=FONT_MONO, space_after=2)
    add_text(s7, 8.90, 6.20, 3.88, 0.66, "Chạy 100% Python (0đ token · 100% chính xác biên ngày/giá); tiết kiệm ~71% công sức rà lại khi có Phụ lục.", size=9.0, color=C_SUB)

    # ========================================================================
    # SLIDE 8: 5 VNPT AI SERVICES & PRODUCTION FAILURE MODES (HAIRLINE TABLE)
    # ========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, 8, "VNPT AI ORCHESTRATION & RESILIENCE", "Khai thác Đúng Bản chất 5 Tài nguyên VNPT AI & Cơ chế Thoát lỗi An toàn", "Phân tầng chặt P0 (bắt buộc live) và P1 (tăng cường có fallback) — hiểu rõ giới hạn từng mô hình để bù bằng kỹ thuật", dark=False, logo_path=logo_light)

    tbl8 = s8.shapes.add_table(6, 4, Inches(0.55), Inches(1.40), Inches(7.72), Inches(4.86)).table
    for idx, w in enumerate((1.55, 0.72, 2.65, 2.80)):
        tbl8.columns[idx].width = Inches(w)
    for c_i, h in enumerate(("Tài nguyên VNPT AI", "Tầng", "Vai trò Chính thức trong AegisBid OS", "Giới hạn Nhận diện & Cách Bù Kỹ thuật")):
        style_table_cell(tbl8.cell(0, c_i), h, size=8.8, bold=True, color=C_WHITE, fill=C_INDIGO if c_i == 1 else C_INK, align=PP_ALIGN.CENTER if c_i == 1 else PP_ALIGN.LEFT, bottom_hex="15161D")

    vnpt_rows = [
        ("VNPT SmartReader", "P0", "OCR scan/ảnh · Bóc tách mẫu · Tóm tắt phụ lục E-HSMT, HĐ tương tự, BCTC.", "Bảng ghép cột scan mờ dễ lệch ô → kết hợp pdfplumber (text) + Table Parser + ảnh crop xác nhận."),
        ("VNPT SmartBot+", "P0", "Hỏi đáp LLM trên tài liệu nạp (RAG): vận hành Legal KB (TT 79/2025) & Sovereign Vault.", "LLM dễ suy diễn khi thiếu nguồn → ép JSON + Citation Lock 3 bước, thiếu nguồn khóa cứng."),
        ("VNPT SmartVoice", "P1", "STT · TTS · Tóm tắt hội thoại họp War-Room (3 Action) & Audio Brief 90s cho Giám đốc.", "Thuật ngữ CNTT (HSM, FIPS, HL7) dễ sai chữ → từ điển hậu xử lý + checklist sửa nhanh."),
        ("VNPT eKYC", "P1", "OCR giấy tờ · Liveness · Compare face cho chuyên gia thuê ngoài & đối tác liên danh.", "PII nhạy cảm → chỉ dùng đúng nhóm rủi ro (không ép HR nội bộ), ẩn CCCD theo RBAC NĐ 356/2025."),
        ("VNPT SmartUX", "P1", "SDK cá nhân hóa UI/UX theo hành vi (không có REST API) cho 3 vai trò Exec / SA / Pháp chế.", "Cần phân quyền backend → ghép RBAC + Focus UX 9 độ rộng; nhúng live SDK ở Vòng 2/Prod."),
    ]
    for r_i, (name, tier, role, fix) in enumerate(vnpt_rows, start=1):
        bg = C_WHITE if r_i % 2 else C_PAPER
        t_bg = C_INDIGO_BG if tier == "P0" else C_PAPER
        t_fg = C_INDIGO if tier == "P0" else C_INK
        style_table_cell(tbl8.cell(r_i, 0), name, size=8.8, bold=True, color=C_INK, fill=bg)
        style_table_cell(tbl8.cell(r_i, 1), tier, size=8.8, bold=True, color=t_fg, fill=t_bg, align=PP_ALIGN.CENTER)
        style_table_cell(tbl8.cell(r_i, 2), role, size=8.5, color=C_INK, fill=bg)
        style_table_cell(tbl8.cell(r_i, 3), fix, size=8.5, color=C_SUB, fill=bg)

    add_text(s8, 0.55, 6.40, 7.72, 0.50, "Mở rộng Phase 2 (sau MVP): Tích hợp VNPT vnSocial (Trending & Sentiment API) để quét rủi ro dư luận, tranh chấp pháp lý của Chủ đầu tư và đối tác liên danh.", size=8.9, bold=True, color=C_INDIGO)

    # Right: 4 Boxless Editorial Failure Modes
    add_text(s8, 8.58, 1.40, 4.20, 0.30, "4 Kịch bản Thoát lỗi An toàn (Failure Modes)", size=12.0, bold=True, color=C_INK)
    fmodes = [
        ("1. Bản scan mờ / lệch bảng (OCR < 85%)",
         "Gắn cờ LOW_CONFIDENCE, mở song song ảnh crop vùng trang gốc cho SA xác nhận 1-click trước khi đưa vào Rule Engine."),
        ("2. Tải nhầm tệp ảnh ngoài (mục KT-14)",
         "Giữ nguyên trạng thái 'Chờ OCR & kỹ sư đối chiếu'; khóa cứng Cổng Xuất và không bao giờ tự gắn trích dẫn mẫu."),
        ("3. SmartBot+ timeout (>25s) / sai JSON",
         "Retry backoff (2 lượt) → bộ sửa Pydantic JSON → fallback khung nhập tay có giữ nguyên đoạn trích nguồn, không mất dữ liệu."),
        ("4. Gián đoạn API nhóm P1 khi vận hành",
         "Circuit-breaker tự ngắt Voice/eKYC/SmartUX kèm cảnh báo minh bạch, giữ 100% luồng lõi P0 thông suốt không gián đoạn."),
    ]
    for i, (ft, fd) in enumerate(fmodes):
        y = 1.88 + i * 1.24
        add_text(s8, 8.58, y, 4.20, 0.26, ft, size=9.8, bold=True, color=C_INDIGO)
        add_text(s8, 8.58, y + 0.28, 4.20, 0.80, fd, size=8.9, color=C_INK)

    # ========================================================================
    # SLIDE 9: DUAL-SOVEREIGN INFRASTRUCTURE (VNPT CLOUD <-> AWS PRIVATE VPC)
    # ========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, 9, "DUAL-SOVEREIGN INFRASTRUCTURE", "Kiến trúc 5 Tầng Private VPC & Bản thiết kế Hạ tầng VNPT Cloud ↔ AWS (G-AsiaPacific)", "Đóng gói Container chuẩn hóa (Zero Public LLM Egress · Async OCR Queue) — sẵn sàng đồng bán trên cả 2 hệ sinh thái hạ tầng", dark=False, logo_path=logo_light)

    s9.shapes.add_picture(str(arch_png), Inches(0.55), Inches(1.40), width=Inches(7.00))
    add_text(s9, 0.55, 5.56, 7.00, 0.28, "Điểm nhấn kỹ thuật cốt lõi:", size=10.4, bold=True, color=C_INDIGO)
    add_bullets(s9, 0.55, 5.88, 7.00, 1.00, [
        ("", "Tách luồng FastAPI đồng bộ khỏi Async OCR/Audit Worker Queue để tải lô 186 trang không bao giờ timeout HTTP."),
        ("", "Cô lập dữ liệu đa tầng bằng Row-Level Security (tenant_id & tender_id) + nhật ký kiểm toán SHA-256 bất biến."),
    ], size=9.2, color=C_INK, bullet_color=C_INDIGO, space_after=4)

    add_text(s9, 7.82, 1.40, 4.96, 0.30, "Ánh xạ Hạ tầng Chủ quyền Kép (Không khóa công nghệ)", size=11.0, bold=True, color=C_INK)
    tbl9 = s9.shapes.add_table(7, 3, Inches(7.82), Inches(1.80), Inches(4.96), Inches(4.24)).table
    for idx, w in enumerate((1.16, 1.82, 1.98)):
        tbl9.columns[idx].width = Inches(w)
    for c_i, h in enumerate(("Tầng", "VNPT Cloud (Public/Telco)", "AWS VPC · G-AsiaPacific")):
        style_table_cell(tbl9.cell(0, c_i), h, size=8.4, bold=True, color=C_WHITE, fill=C_INDIGO if c_i == 2 else C_INK, bottom_hex="15161D")

    infra_rows = [
        ("Compute", "VKE Kubernetes · Auto-scale", "Amazon EKS / ECS Fargate (Private Subnet)"),
        ("DB & Vector", "Managed PG + pgvector (RLS)", "Amazon RDS PostgreSQL (pgvector · Multi-AZ)"),
        ("Vault Files", "Object Storage (AES-256)", "Amazon S3 (SSE-KMS + Object Lock)"),
        ("Async Queue", "Redis Streams / Celery Pool", "Amazon SQS + Dead-Letter Queue (DLQ)"),
        ("KMS & Net", "BYOK HSM · ISO 27001 · ATTT L3", "AWS KMS (BYOK) + AWS PrivateLink"),
        ("Audit & Ops", "SIEM tập trung · SHA-256 Log", "CloudWatch + CloudTrail · Cảnh báo P95"),
    ]
    for r_i, (tier, vnpt_i, aws_i) in enumerate(infra_rows, start=1):
        bg = C_WHITE if r_i % 2 else C_PAPER
        style_table_cell(tbl9.cell(r_i, 0), tier, size=8.4, bold=True, color=C_INK, fill=bg)
        style_table_cell(tbl9.cell(r_i, 1), vnpt_i, size=8.2, color=C_SUB, fill=bg)
        style_table_cell(tbl9.cell(r_i, 2), aws_i, size=8.2, bold=True, color=C_INK, fill=C_INDIGO_BG if r_i % 2 else bg)

    add_text(s9, 7.82, 6.20, 4.96, 0.66, "Đòn bẩy Co-Sell: AegisBid OS trở thành ứng dụng Sovereign AI kéo tăng tiêu thụ trực tiếp cả VNPT Cloud lẫn hạ tầng AWS của khách hàng G-AsiaPacific.", size=9.0, bold=True, color=C_INDIGO)

    # ========================================================================
    # SLIDE 10: COMPETITIVE ADVANTAGE (KHOA'S EDITORIAL INDIGO COLUMN TABLE!)
    # ========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, 10, "COMPETITIVE ADVANTAGE", "Khác biệt 72,2% – 88,9% Trên Riêng 9 Năng lực Lõi Thuần Đấu thầu", "Đối chiếu tài liệu công khai 12/2026 (chưa kiểm thử trả phí độc lập) — hiển thị rõ điểm thực từng nhóm để cộng nhẩm khớp 100%", dark=False, logo_path=logo_light)

    tbl10 = s10.shapes.add_table(9, 6, Inches(0.55), Inches(1.40), Inches(12.23), Inches(4.42)).table
    for idx, w in enumerate((5.03, 1.44, 1.44, 1.44, 1.44, 1.44)):
        tbl10.columns[idx].width = Inches(w)

    for c_i, h in enumerate(("Nhóm Năng lực Cốt lõi (12 tính năng chi tiết tại Sheet 3 Excel)", "AegisBid OS", "DauThau.info", "AutogenAI", "Sweetspot", "ChatGPT")):
        style_table_cell(tbl10.cell(0, c_i), h, size=9.2, bold=True, color=C_WHITE, fill=C_INDIGO if c_i == 1 else C_INK, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT, bottom_hex="15161D")

    comp_rows = [
        ("A. OCR scan E-HSMT + Batch Triage & Điều phối 2 gói GO (2 mục)", "2,0 / 2", "0,5 / 2", "1,0 / 2", "1,5 / 2", "0,5 / 2"),
        ("B. Rà soát Đ44 Luật 22/2023 & TT 79/2025 + Phụ lục Diff (2 mục)", "2,0 / 2", "0,5 / 2", "0,0 / 2", "0,0 / 2", "0,5 / 2"),
        ("C. Soạn thảo Citation-Lock + Giả lập 3 Agent & Cổng Xuất (2 mục)", "2,0 / 2", "0,0 / 2", "1,5 / 2", "0,5 / 2", "0,0 / 2"),
        ("D. Deterministic Rule (Webform↔PDF, NL-03) + Trùng lịch KTS (2 mục)", "2,0 / 2", "0,0 / 2", "0,0 / 2", "0,5 / 2", "0,0 / 2"),
        ("E. Triển khai Có Chủ quyền tại VN (VNPT Cloud / AWS VPC) (1 mục)", "1,0 / 1", "1,0 / 1", "0,0 / 1", "0,0 / 1", "0,0 / 1"),
        ("F. [Mở rộng P1] eKYC Chuyên gia + SmartVoice + SmartUX (3 mục)", "3,0 / 3", "0,5 / 3", "0,5 / 3", "0,5 / 3", "0,5 / 3"),
        ("TỔNG CỘNG 12 TÍNH NĂNG (A–F)  ·  CHÊNH LỆCH AEGISBID OS", "12,0 / 12", "2,5 (+79,2%)", "3,0 (+75,0%)", "3,0 (+75,0%)", "1,5 (+87,5%)"),
        ("TỔNG RIÊNG 9 NĂNG LỰC LÕI THUẦN ĐẤU THẦU (CHỈ NHÓM A–E)", "9,0 / 9", "2,0 (+77,8%)", "2,5 (+72,2%)", "2,5 (+72,2%)", "1,0 (+88,9%)"),
    ]
    for r_i, rdata in enumerate(comp_rows, start=1):
        is_sum = r_i >= 7
        for c_i, val in enumerate(rdata):
            if r_i == 8 and c_i == 1:
                fill, clr = C_INDIGO, C_WHITE
            elif r_i == 8:
                fill, clr = C_INDIGO_BG, C_INK
            elif r_i == 7:
                fill, clr = C_PAPER, (C_INDIGO if c_i == 1 else C_INK)
            elif c_i == 1:
                fill, clr = C_INDIGO_BG, C_INDIGO
            else:
                fill = C_WHITE if r_i % 2 else C_PAPER
                clr = C_SUB if val.startswith("0,0") else C_INK
            style_table_cell(tbl10.cell(r_i, c_i), val, size=9.0, bold=(is_sum or c_i == 1), color=clr, fill=fill, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT, top_hex="15161D" if r_i == 7 else None)

    # Bottom 4 Boxless Editorial Moat items
    moats = [
        ("1. Chuẩn Luật VN 2026", "Đ44 Luật 22/2023, NĐ 214 & TT 79/2025/TT-BTC."),
        ("2. Lõi Python Tất định", "Kiểm 100% số/ngày/trùng lịch (0đ token)."),
        ("3. Phụ lục Diff v1.1", "Rà đúng 2/7 điều khoản đổi (-71% công)."),
        ("4. Chủ quyền Kép", "VNPT Cloud ATTT L3 ↔ AWS Private VPC."),
    ]
    for i, (mt, md) in enumerate(moats):
        x = 0.55 + i * 3.12
        add_text(s10, x, 6.06, 2.95, 0.26, mt, size=10.2, bold=True, color=C_INDIGO)
        add_text(s10, x, 6.36, 2.95, 0.50, md, size=8.9, color=C_SUB)

    # ========================================================================
    # SLIDE 11: MARKET OPPORTUNITY (BOXLESS TAM-SAM-SOM + RE-THEMED ARR CHART)
    # ========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, 11, "MARKET OPPORTUNITY", "Quy mô Thị trường TAM – SAM – SOM & Lộ trình Tăng trưởng 56,51 Tỷ ARR", "Tính toán Bottom-up bằng công thức động (Sheet 1 Excel · tỷ giá 25.400 VNĐ/USD) kèm giải trình rõ phễu lọc SAM 18%", dark=False, logo_path=logo_light)

    tiers = [
        ("TAM · Toàn bộ Nhà thầu e-GP Việt Nam", "5.288,6 Tỷ VNĐ / năm  (~$208,2M)",
         "220.360 nhà thầu đăng ký e-GP (2025) × 24 Tr/năm (giá đại trà bảo thủ; benchmark DauThau.info: 14–21 Tr/module/năm).", C_INK),
        ("SAM · DN CNTT / SI Đấu thầu Tích cực", "1.027,4 Tỷ VNĐ / năm  (~$40,4M)",
         "Giải trình phễu 18%: 75.500 DN công nghệ số (Bộ TT&TT 2025) → lọc 40% B2B/B2G nội địa (~30.200) → 45% đấu thầu ≥2 gói/tháng = 13.590 DN × 75,6 Tr/năm.", C_INK),
        ("SOM Năm 3 (2029) · Mục tiêu 4,78% SAM", "56,51 Tỷ VNĐ ARR  (~$2,22M)",
         "650 DN trả phí trên 3 gói thuê bao minh bạch (Starter 3Tr · Pro 6Tr · Enterprise VPC 15Tr/tháng; Blended ARPA 86,9 Tr/năm ở Y3).", C_INDIGO),
    ]
    for i, (t, v, d, v_clr) in enumerate(tiers):
        y = 1.48 + i * 1.82
        add_text(s11, 0.55, y, 5.95, 0.26, t, size=10.2, bold=True, color=C_SUB)
        add_text(s11, 0.55, y + 0.30, 5.95, 0.46, v, size=22, bold=True, color=v_clr)
        add_text(s11, 0.55, y + 0.82, 5.95, 0.72, d, size=9.1, color=C_SUB)

    s11.shapes.add_picture(str(arr_chart), Inches(6.90), Inches(1.42), width=Inches(5.88))
    add_text(s11, 6.95, 5.04, 5.80, 0.28, "Động lực Chinh phục 650 Khách hàng trong 36 Tháng", size=11.0, bold=True, color=C_INK)
    add_bullets(s11, 6.95, 5.38, 5.80, 1.40, [
        ("Y1 (80 DN · 6,05 Tỷ)", "20 Pilot → Co-sell cùng VNPT Cloud & G-AsiaPacific."),
        ("Y2 (260 DN · 21,23 Tỷ)", "Mở rộng Thiết bị y tế & Xây lắp qua đại lý VNPT-CA."),
        ("Y3 (650 DN · 56,51 Tỷ)", "Enterprise VPC + Live e-GP Sync & vnSocial Intel."),
    ], size=9.6, color=C_INK, lead_color=C_INK, bullet_color=C_INDIGO, space_after=6)

    # ========================================================================
    # SLIDE 12: ECONOMICS & CO-SELL GTM (BOXLESS EDITORIAL CHARTS + METRICS)
    # ========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, 12, "ECONOMICS & GO-TO-MARKET", "Hiệu quả Công suất 0% Tính trùng, Biên gộp 68%–81% & Chiến lược Co-Sell", "Dự phóng từ giả định mô phỏng (Sheet 2 Excel · Pro 72 Tr/năm) — chưa xác nhận bằng thử nghiệm khách hàng hay hóa đơn thực", dark=False, logo_path=logo_light)

    s12.shapes.add_picture(str(cap_chart), Inches(0.55), Inches(1.38), width=Inches(6.05))
    s12.shapes.add_picture(str(gm_chart), Inches(7.00), Inches(1.38), width=Inches(5.75))

    # Boxless middle KPI strip
    add_text(s12, 0.55, 4.10, 3.00, 0.24, "Lợi ích Ròng / Phí thuê bao", size=9.2, bold=True, color=C_SUB)
    add_text(s12, 0.55, 4.38, 3.00, 0.36, "10,6x – 18,8x  (0,6–1,0 th)", size=13.6, bold=True, color=C_INDIGO)

    add_text(s12, 3.72, 4.10, 2.95, 0.24, "Kiểm tra chặt (giờ dư = 0đ)", size=9.2, bold=True, color=C_SUB)
    add_text(s12, 3.72, 4.38, 2.95, 0.36, "6,7x – 15,6x  thuần lợi nhuận", size=13.2, bold=True, color=C_INK)

    add_text(s12, 7.00, 4.10, 5.75, 0.24, "Kinh tế SaaS Dự phóng (Blended ARPA 75,6 Tr/năm Y1 · 36 tháng)", size=9.2, bold=True, color=C_SUB)
    add_text(s12, 7.00, 4.38, 5.75, 0.36, "LTV:CAC 6,8x–9,4x  ·  CAC Payback 4–5 tháng  ·  Gói 3 / 6 / 15 Tr/th", size=11.0, bold=True, color=C_INDIGO)

    add_rect(s12, 0.55, 4.88, 12.23, 0.012, C_HAIR)

    # Bottom: 3-Stage Boxless Co-Sell GTM Flow
    add_text(s12, 0.55, 5.04, 12.23, 0.30, "Chiến lược Go-to-Market 3 Giai đoạn — Đồng bán (Win-Win Value Share) cùng VNPT & G-AsiaPacific", size=11.6, bold=True, color=C_INK)
    gtm = [
        ("GIAI ĐOẠN 1 · Q1–Q2/2027", "Co-Sell VNPT Cloud & G-AsiaPacific",
         "Kéo tăng tiêu thụ VNPT Cloud & AWS Private VPC cho tệp khách hàng SI/BFSI sẵn có; chia sẻ 15–20% doanh thu giới thiệu → 80 DN Y1."),
        ("GIAI ĐOẠN 2 · Q3/2027–2028", "PLG Wedge + Đại lý VNPT-CA",
         "Tặng công cụ miễn phí 'Quét nhanh 1 bộ E-HSMT soi dấu hiệu hạn chế' + bán chéo qua hệ thống gia hạn chữ ký số VNPT-CA → 260 DN."),
        ("GIAI ĐOẠN 3 · 2029", "Enterprise Platform Ecosystem",
         "Mở rộng Live e-GP Sync, vnSocial Competitor Risk Intel và Mạng lưới Ghép Liên danh SME xác thực eKYC → 650 DN (56,51 Tỷ ARR)."),
    ]
    for i, (st, h, b) in enumerate(gtm):
        x = 0.55 + i * 4.18
        add_text(s12, x, 5.44, 3.88, 0.22, st, size=8.4, bold=True, color=C_INDIGO)
        add_text(s12, x, 5.68, 3.88, 0.26, h, size=10.5, bold=True, color=C_INK)
        add_text(s12, x, 5.98, 3.88, 0.86, b, size=8.9, color=C_SUB)
        if i < 2:
            add_text(s12, x + 3.92, 5.92, 0.24, 0.32, "›", size=18, bold=True, color=C_INDIGO, align=PP_ALIGN.CENTER)

    # ========================================================================
    # SLIDE 13: MVP EXECUTION & 10-TENDER VALIDATION (DARK OBSIDIAN CLIMAX!)
    # ========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header(s13, 13, "MVP EXECUTION & EMPIRICAL VALIDATION", "Kế hoạch Sprint 4 Ngày (29/12–02/01) Phân công Rõ Đội Hustler & Phép thử 10 Hồ sơ", "Giao diện Focus UX đã xong 100% ở Vòng 1 — 4 ngày Vòng 2 tập trung hoàn toàn vào nối API live P0/P1 & đo kiểm đối chứng", dark=True, logo_path=logo_dark)

    days = [
        ("NGÀY 1 · 29/12", "P0", "Đăng (Backend) · Vũ (Data)",
         "FastAPI + Async Queue + pgvector; nối live SmartReader; nạp Legal KB (TT 79/2025) & Vault.\nExit: Bóc E-HSMT thật < 60s."),
        ("NGÀY 2 · 30/12", "P0+P1", "Đăng (RAG) · Khoa (UI/Voice)",
         "[P0] Nối SmartBot+ (Đ44, Citation Lock 3 bước, Diff v1.1, xuất .docx).\n[P1] SmartVoice War-Room + fallback.\nExit: Khóa 100% mục thiếu nguồn."),
        ("NGÀY 3 · 31/12", "P0+P1", "Vũ (Rule) · Khoa (SDK/UI)",
         "[P0] Rule Engine + 3-Agent Hard Gate tách theo mã gói.\n[P1] VNPT eKYC (RBAC NĐ 356) + SmartUX SDK.\nExit: Pass 50/50 Pytest & 32/32 cổng."),
        ("NGÀY 4 · 01–02/01", "P0", "Cả đội Hustler (Đăng·Khoa·Vũ)",
         "Deploy Docker (VNPT Cloud / AWS VPC); chạy thử nghiệm đổi chéo 10 hồ sơ; quay Demo live.\nExit: URL chạy thật + báo cáo 10/10 ca."),
    ]
    for i, (d, tier, owner, desc) in enumerate(days):
        x = 0.55 + i * 3.12
        add_text(s13, x, 1.46, 2.25, 0.28, d, size=11.0, bold=True, color=C_PERI)
        add_text(s13, x + 2.25, 1.48, 0.65, 0.24, tier, size=8.6, bold=True, color=C_WHITE, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)
        add_text(s13, x, 1.80, 2.90, 0.24, owner, size=9.2, bold=True, color=C_WHITE)
        add_text(s13, x, 2.10, 2.90, 1.32, desc, size=8.9, color=C_SUB_DARK)

    add_rect(s13, 0.55, 3.56, 12.23, 0.012, C_LINE_DARK)

    # Bottom-Left: 10-Tender Protocol + 4 Bold Periwinkle Metrics
    add_text(s13, 0.55, 3.74, 5.95, 0.30, "Phép thử Đối chứng Đổi chéo Mù 10 Hồ sơ Ẩn danh (Vòng 2)", size=12.0, bold=True, color=C_WHITE)
    add_bullets(s13, 0.55, 4.14, 5.95, 1.65, [
        ("Thiết kế không thiên lệch", "10 bộ E-HSMT CNTT thật ẩn danh (≥ 5 bộ scan 150+ trang, gồm ca sát biên 07/08/09-01-2024); chia đổi chéo 5+5 giữa đọc tay và dùng AegisBid OS."),
        ("Công bố minh bạch 10/10 ca", "Đo thời gian trung vị, lỗi bắt buộc bỏ sót, cảnh báo nhầm (FPR) & độ chính xác mở đúng trang nguồn — không suy diễn sớm tỷ lệ thắng thầu."),
    ], size=9.4, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=6)

    eval_kpis = [
        ("CER ≤ 3%", "Table F1 ≥ 90%"),
        ("< 1,0%", "Unsupported Claim"),
        ("100%", "50/50 Rule Pytest"),
        ("≥ 50%", "Giảm tg · 0 lỗi sót"),
    ]
    for i, (ev, el) in enumerate(eval_kpis):
        ex = 0.55 + i * 1.52
        add_text(s13, ex, 5.94, 1.44, 0.38, ev, size=15.5, bold=True, color=C_PERI)
        add_text(s13, ex, 6.38, 1.44, 0.30, el, size=8.4, color=C_MUTED_DARK)

    # Bottom-Right: Not Doing Guardrails
    add_text(s13, 6.86, 3.74, 5.92, 0.30, "Danh sách 'Not Doing' Có chủ đích (Bảo vệ Sprint 4 Ngày)", size=12.0, bold=True, color=C_WHITE)
    add_bullets(s13, 6.86, 4.14, 5.92, 2.70, [
        ("KHÔNG xây live crawler e-GP ở MVP", "Tránh rủi ro đổi DOM/rate-limit; dùng bộ E-HSMT thật tải hợp pháp + upload trực tiếp (live sync đưa sang Phase 2)."),
        ("KHÔNG xây ML dự báo giá bỏ thầu", "Tránh sai số do thiếu tập BOQ lịch sử; tập trung kiểm logic tuyệt đối & lệch Webform↔PDF."),
        ("KHÔNG tự động ký số / nộp e-GP", "Giữ trách nhiệm pháp lý Human-in-the-loop của Đại diện pháp luật & bộ phận Pháp chế."),
        ("KHÔNG xây sàn ghép liên danh ở MVP", "Tránh bài toán cold-start đa bên; đưa sang Roadmap Phase 3 (2029)."),
    ], size=9.4, color=C_SUB_DARK, lead_color=C_WHITE, bullet_color=C_PERI, space_after=7)

    # ========================================================================
    # SLIDE 14: GOVERNANCE, RISK CHART & FULL-BLEED OBSIDIAN CLOSING BAND!
    # ========================================================================
    s14 = prs.slides.add_slide(blank)
    # Set light background + custom footer inside full-bleed dark closing band!
    set_bg(s14, C_WHITE)
    add_text(s14, 0.55, 0.24, 11.5, 0.24, "GOVERNANCE, COMPLIANCE & VISION", size=8.6, bold=True, color=C_INDIGO)
    add_text(s14, 0.55, 0.49, 12.2, 0.46, "Quản trị Rủi ro Giảm 83,3% (17,1 → 2,9) & Nền tảng Tuân thủ Pháp lý 2026", size=21, bold=True, color=C_INK)
    add_text(s14, 0.55, 0.96, 12.2, 0.28, "Kết hợp kiểm soát kỹ thuật (Citation Lock, RBAC, 0-AGPL) với trách nhiệm phê duyệt con người (Human-in-the-loop)", size=10.3, color=C_SUB)

    # Top-Left: Risk Reduction Dumbbell Chart (boxless!)
    s14.shapes.add_picture(str(risk_chart), Inches(0.50), Inches(1.38), width=Inches(6.48))

    # Top-Right: 3 Boxless Trust Pillars
    pillars = [
        ("1. Khung Pháp lý Đấu thầu & PII 2026",
         "Luật 22/2023 (Đ44), NĐ 214/2025 & TT 79/2025/TT-BTC (04/08/2025); Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP (01/01/2026)."),
        ("2. Chủ quyền Dữ liệu & RBAC Ẩn danh",
         "0 byte ra LLM công cộng nước ngoài · BYOK; chặn Pháp chế xem CCCD & tự ẩn khi đổi vai trò (Pháp chế rà soát trước triển khai thực)."),
        ("3. An toàn AI & 0-AGPL Open-Source",
         "Citation Lock 3 bước + Cổng Xuất cứng; 100% OSS thương mại sạch: FastAPI (MIT), PG/pgvector, pdfplumber (MIT), pypdf (BSD-3), Playwright (Apache 2.0)."),
    ]
    for i, (pt, pd) in enumerate(pillars):
        y = 1.44 + i * 1.14
        add_text(s14, 7.36, y, 5.42, 0.26, pt, size=10.6, bold=True, color=C_INDIGO)
        add_text(s14, 7.36, y + 0.30, 5.42, 0.72, pd, size=9.1, color=C_INK)

    # Full-Bleed Obsidian Dark Closing Band (Edge-to-Edge!)
    add_rect(s14, 0.0, 4.96, 13.333, 2.54, fill_color=C_BG_DARK)
    s14.shapes.add_picture(str(logo_dark), Inches(11.35), Inches(5.32), height=Inches(1.18))
    add_text(s14, 0.55, 5.18, 10.4, 0.48, "AegisBid OS — Sovereign Intelligence, NOW!", size=25, bold=True, color=C_WHITE)
    add_text(s14, 0.55, 5.72, 10.4, 0.62, "Biến quy trình đấu thầu thủ công đầy rủi ro thành lợi thế cạnh tranh có chủ quyền cho 220.360 doanh nghiệp Việt Nam — sẵn sàng đồng hành cùng VNPT AI, VNPT Cloud và G-AsiaPacific từ Vòng 2 MVP.", size=11.4, color=C_SUB_DARK)
    add_text(s14, 0.55, 6.46, 10.6, 0.30, "Đội thi Hustler: Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ   |   Proposal VN & EN (14 trang) · Excel Model (6 sheet) · Focus UX Prototype", size=9.4, bold=True, color=C_PERI)

    # Dark footer integrated cleanly into closing band
    s14.shapes.add_picture(str(logo_dark), Inches(0.55), Inches(7.12), height=Inches(0.18))
    add_text(s14, 0.80, 7.11, 9.5, 0.24, "AegisBid OS v4.0  ·  VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!  ·  Team Hustler", size=8.2, color=C_MUTED_DARK)
    add_text(s14, 11.4, 7.11, 1.38, 0.24, f"14 / {TOTAL_SLIDES:02d}", size=8.6, bold=True, color=C_PERI, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)

    prs.save(OUT_PPTX)
    print(f"Successfully generated unified v4.1 Deck: {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes, {len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
