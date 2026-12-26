"""Builds a 14-slide widescreen Executive Pitch Deck v4.0 (.pptx) for AegisBid OS.

Design system: Flat modern executive aesthetic (zero default drop shadows),
high-DPI Matplotlib analytical charts (280 DPI), Playwright 3x Retina renders
of the AI Pipeline & 5-Layer Dual-Sovereign Architecture SVGs, and browser-framed
Focus UX screenshots — 100% consistent with Proposal v4.0 and Excel Model.
"""
from pathlib import Path
import os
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
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from proposal_styles import ai_pipeline_svg, architecture_svg  # noqa: E402

ROOT = SCRIPT_DIR.parent
SHOT_DIR = ROOT / "assets" / "screenshots"
CHART_DIR = ROOT / "assets" / "charts"
OUT_DIR = ROOT / "submission_round1"
CHART_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = OUT_DIR / "03_AegisBid_OS_Executive_Deck.pptx"

# Sovereign Enterprise Color Palette
C_NAVY = RGBColor(10, 37, 64)       # #0A2540
C_DARK = RGBColor(7, 25, 47)        # #07192F
C_DARK2 = RGBColor(15, 42, 74)      # #0F2A4A
C_CODE_BG = RGBColor(15, 23, 42)    # #0F172A
C_BLUE = RGBColor(0, 82, 204)       # #0052CC
C_BLUE_LIGHT = RGBColor(59, 130, 246)
C_SKY = RGBColor(56, 189, 248)      # #38BDF8
C_TEAL = RGBColor(13, 122, 111)     # #0D7A6F
C_TEAL_BG = RGBColor(238, 250, 248) # #EEFAF8
C_TEAL_BDR = RGBColor(153, 246, 228)
C_BLUE_BG = RGBColor(239, 246, 255) # #EFF6FF
C_BLUE_BDR = RGBColor(191, 219, 254)
C_SLATE_BG = RGBColor(248, 250, 252)# #F8FAFC
C_SLATE_2 = RGBColor(241, 245, 249) # #F1F5F9
C_WHITE = RGBColor(255, 255, 255)
C_TEXT = RGBColor(15, 23, 42)
C_MUTED = RGBColor(71, 85, 105)
C_LIGHT_TXT = RGBColor(203, 213, 225)
C_BORDER = RGBColor(203, 213, 225)
C_GREEN = RGBColor(4, 120, 87)
C_GREEN_BG = RGBColor(236, 253, 245)
C_GREEN_BDR = RGBColor(167, 243, 208)
C_RED = RGBColor(185, 28, 28)
C_RED_BG = RGBColor(254, 242, 242)
C_RED_BDR = RGBColor(254, 202, 202)
C_AMBER = RGBColor(180, 83, 9)
C_AMBER_BG = RGBColor(255, 251, 235)
C_AMBER_BDR = RGBColor(253, 230, 138)

FONT = "Segoe UI"
FONT_MONO = "Consolas"
TOTAL_SLIDES = 14

plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]
plt.rcParams["axes.unicode_minus"] = False


# ============================================================================
# HIGH-DPI VISUAL CHART & SVG RETINA RENDERERS
# ============================================================================
def _find_browser() -> str | None:
    for path in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(path):
            return path
    return None


def render_svg_diagrams() -> tuple[Path, Path]:
    """Render our crisp Vietnamese AI Pipeline & 5-Layer Architecture SVGs at 3x Retina DPI."""
    pipe_png = CHART_DIR / "deck_ai_pipeline_vi.png"
    arch_png = CHART_DIR / "deck_architecture_vi.png"

    def wrap_html(svg_markup: str, width_px: int) -> str:
        return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#ffffff;width:{width_px}px;font-family:"Be Vietnam Pro","Segoe UI",Arial,sans-serif;padding:6px;}}
svg{{display:block;width:100%;height:auto;}}
</style></head><body><div id="wrap">{svg_markup}</div></body></html>"""

    exe = _find_browser()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=exe, headless=True)
        page = browser.new_page(viewport={"width": 1100, "height": 900}, device_scale_factor=3)

        page.set_content(wrap_html(ai_pipeline_svg("vi"), 980), wait_until="networkidle")
        page.wait_for_timeout(300)
        page.locator("#wrap").screenshot(path=str(pipe_png))

        page.set_content(wrap_html(architecture_svg("vi"), 860), wait_until="networkidle")
        page.wait_for_timeout(300)
        page.locator("#wrap").screenshot(path=str(arch_png))

        browser.close()

    return pipe_png, arch_png


def generate_time_motion_chart() -> Path:
    """Horizontal grouped bar chart: 52.0h -> 20.8h across 5 bidding stages."""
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
    fig, ax = plt.subplots(figsize=(6.2, 3.55), dpi=280)
    b1 = ax.barh(y + h / 2, manual, h, label="Thủ công hiện tại (52,0h)", color="#94a3b8", edgecolor="none")
    b2 = ax.barh(y - h / 2, ai_tgt, h, label="Mục tiêu với AegisBid OS (20,8h · -60%)", color="#0052cc", edgecolor="none")

    ax.set_yticks(y)
    ax.set_yticklabels(stages, fontsize=9.2, fontweight="bold", color="#0f172a")
    ax.set_xlim(0, 25.5)
    ax.set_xlabel("Giờ công / 01 bộ E-HSDT 186 trang", fontsize=8.5, color="#475569")
    ax.set_title("Time-Motion: 52,0h → 20,8h (-60% · Thận trọng: 26,0h / -50%)", fontsize=9.3, fontweight="bold", color="#0a2540", pad=9, loc="left")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.xaxis.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.5, colors="#475569")

    for i in range(len(stages)):
        m_vi = f"{manual[i]:.1f}".replace(".", ",")
        a_vi = f"{ai_tgt[i]:.1f}".replace(".", ",")
        ax.text(manual[i] + 0.35, y[i] + h / 2, f"{m_vi}h", va="center", fontsize=8.2, color="#475569", fontweight="bold")
        ax.text(ai_tgt[i] + 0.35, y[i] - h / 2, f"{a_vi}h  ({pcts[i]})", va="center", fontsize=8.3, color="#047857", fontweight="bold")

    ax.legend(loc="lower right", frameon=True, facecolor="#f8fafc", edgecolor="#e2e8f0", fontsize=8.0)
    fig.text(0.02, 0.01, "*Khâu 4 giữ 55% thời gian kỹ sư Solutions Architect cho thiết kế giải pháp & phê duyệt người.", fontsize=7.2, color="#64748b", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_arr_chart() -> Path:
    """Crisp 3-Year ARR Trajectory chart with firm counts & YoY growth callout."""
    path = CHART_DIR / "deck_arr_growth.png"
    fig, ax = plt.subplots(figsize=(6.0, 3.3), dpi=280)
    years = ["Năm 1 · 2027\n(80 DN)", "Năm 2 · 2028\n(260 DN)", "Năm 3 · 2029\n(650 DN)"]
    vals = [6.05, 21.23, 56.51]
    colors = ["#3b82f6", "#0052cc", "#0d7a6f"]
    bars = ax.bar(years, vals, color=colors, width=0.48, edgecolor="none")
    ax.set_title("Dự phóng Tăng trưởng Doanh thu Định kỳ (ARR · Tỷ VNĐ)", fontsize=10.8, fontweight="bold", color="#0a2540", pad=12)
    ax.set_ylim(0, 69)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.tick_params(colors="#334155", labelsize=9.2)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, color="#cbd5e1")
    ax.set_axisbelow(True)

    usds = ["~$238K", "~$836K", "~$2,22M"]
    for bar, v, u in zip(bars, vals, usds):
        v_vi = f"{v:.2f}".replace(".", ",")
        ax.text(bar.get_x() + bar.get_width() / 2, v + 1.8, f"{v_vi} Tỷ\n({u})", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color="#0a2540")

    ax.annotate(
        "", xy=(0.76, 30.5), xytext=(0.24, 19.5),
        arrowprops=dict(arrowstyle="->", color="#0052cc", lw=1.4, connectionstyle="arc3,rad=-0.22"),
    )
    ax.text(0.42, 31.8, "3,5x", fontsize=8.6, fontweight="bold", color="#0052cc", ha="center")
    ax.annotate(
        "", xy=(1.76, 58.0), xytext=(1.24, 37.0),
        arrowprops=dict(arrowstyle="->", color="#0d7a6f", lw=1.4, connectionstyle="arc3,rad=-0.20"),
    )
    ax.text(1.40, 53.5, "2,7x", fontsize=8.6, fontweight="bold", color="#0d7a6f", ha="center")
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_capacity_chart() -> Path:
    """Horizontal stacked bar chart visually proving 0% double-counting under the 2,496h cap."""
    path = CHART_DIR / "deck_capacity_2496.png"
    labels = ["Mục tiêu\n(96 gói · 20,8h)", "Thận trọng\n(72 gói · 26,0h)", "Hiện tại\n(48 gói · 52,0h)"]
    used = [1996.8, 1872.0, 2496.0]
    spare = [499.2, 624.0, 0.0]

    y = np.arange(len(labels))
    fig, ax = plt.subplots(figsize=(6.1, 2.55), dpi=280)
    bar_colors = ["#0052cc", "#0052cc", "#334155"]
    ax.barh(y, used, height=0.52, color=bar_colors, label="Giờ công thực dùng lập hồ sơ (gồm +24–48 gói mới)")
    ax.barh(y, spare, left=used, height=0.52, color="#0d9488", label="Giờ công suất DƯ THỰC (0% tính trùng — duy nhất quy đổi)")

    ax.axvline(2496, color="#dc2626", linestyle="--", linewidth=1.3)
    ax.text(2472, 2.48, "Trần 2.496h/năm", color="#b91c1c", fontsize=7.8, fontweight="bold", ha="right")

    ax.text(1248, 2, "2.496,0h (100% trần · 0h dư)", ha="center", va="center", color="white", fontsize=8.4, fontweight="bold")
    ax.text(936, 1, "1.872,0h làm 72 gói (75%)", ha="center", va="center", color="white", fontsize=8.4, fontweight="bold")
    ax.text(1872 + 312, 1, "+624h\n280,8 Tr", ha="center", va="center", color="white", fontsize=7.5, fontweight="bold")
    ax.text(998, 0, "1.996,8h làm 96 gói (80%)", ha="center", va="center", color="white", fontsize=8.4, fontweight="bold")
    ax.text(1996.8 + 249.6, 0, "+499,2h\n224,6 Tr", ha="center", va="center", color="white", fontsize=7.3, fontweight="bold")

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.8, fontweight="bold", color="#0f172a")
    ax.set_xlim(0, 2620)
    ax.set_ylim(-0.55, 2.82)
    ax.set_title("Quỹ Giờ Công 2.496h/năm (Không Tính trùng Giờ Tái đầu tư)", fontsize=9.5, fontweight="bold", color="#0a2540", pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.tick_params(axis="x", labelsize=8.0, colors="#475569")
    ax.legend(loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=1, frameon=False, fontsize=7.6)
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_gm_chart() -> Path:
    """Gross Margin sensitivity bar chart across 6/8/10 bids/month on Pro 6M VND plan."""
    path = CHART_DIR / "deck_gm_sensitivity.png"
    loads = ["6 gói/tháng\n(Tiêu chuẩn)", "8 gói/tháng\n(Mục tiêu)", "10 gói/tháng\n(Tải cao)"]
    gms = [81.06, 74.75, 68.43]
    cogs = [1.14, 1.52, 1.89]
    colors = ["#0d9488", "#0052cc", "#3b82f6"]

    fig, ax = plt.subplots(figsize=(5.5, 2.38), dpi=280)
    bars = ax.bar(loads, gms, color=colors, width=0.44)
    ax.set_ylim(0, 106)
    ax.set_xlim(-0.55, 2.82)
    ax.axhline(70, color="#64748b", linestyle=":", linewidth=1.15)
    ax.text(2.35, 72.5, "Chuẩn\nSaaS 70%", fontsize=7.2, fontweight="bold", color="#64748b", ha="left", va="bottom")
    ax.set_title("Độ nhạy Biên Gộp Gói Pro (6 Tr/tháng · COGS ~189,4k/gói)", fontsize=9.4, fontweight="bold", color="#0a2540", pad=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.yaxis.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax.set_axisbelow(True)
    ax.tick_params(labelsize=8.4, colors="#334155")

    for bar, g, c in zip(bars, gms, cogs):
        g_vi = f"{g:.2f}%".replace(".", ",")
        c_vi = f"{c:.2f}".replace(".", ",")
        ax.text(bar.get_x() + bar.get_width() / 2, g + 2.4, f"{g_vi}\n(COGS {c_vi} Tr)", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color="#0a2540")
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def generate_risk_chart() -> Path:
    """Clean horizontal paired dumbbell/bar chart of 7 risks: 17.1 -> 2.9 (-83.3%)."""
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

    fig, ax = plt.subplots(figsize=(6.4, 3.25), dpi=280)
    for i in range(len(risks)):
        ax.plot([post[i], pre[i]], [y[i], y[i]], color="#cbd5e1", linewidth=2.8, zorder=1)
    ax.scatter(pre, y, color="#dc2626", s=82, zorder=3, label="Rủi ro gốc (TB: 17,1 / 25)")
    ax.scatter(post, y, color="#047857", s=82, zorder=3, label="Sau kiểm soát (TB: 2,9 / 25 · -83,3%)")

    for i in range(len(risks)):
        ax.text(pre[i] + 0.55, y[i], f"{pre[i]}", va="center", ha="left", fontsize=8.3, fontweight="bold", color="#b91c1c")
        ax.text(post[i] - 0.55, y[i], f"{post[i]}", va="center", ha="right", fontsize=8.3, fontweight="bold", color="#047857")

    ax.set_yticks(y)
    ax.set_yticklabels(risks, fontsize=8.7, fontweight="bold", color="#0f172a")
    ax.set_xlim(0, 23.2)
    ax.set_ylim(-0.6, 6.6)
    ax.set_xlabel("Điểm mức độ nghiêm trọng (Xác suất × Tác động, thang 25)", fontsize=8.0, color="#475569")
    ax.set_title("Quản trị 7 Rủi ro Trọng yếu: Giảm 83,3% Mức độ Rủi ro Trung bình", fontsize=9.8, fontweight="bold", color="#0a2540", pad=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.xaxis.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax.set_axisbelow(True)
    ax.tick_params(axis="x", labelsize=8.1, colors="#475569")
    ax.legend(loc="upper center", bbox_to_anchor=(0.46, -0.22), ncol=2, frameon=True, facecolor="#f8fafc", edgecolor="#e2e8f0", fontsize=7.9)
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


# ============================================================================
# FLAT MODERN PPTX PRIMITIVES (ZERO DEFAULT DROP SHADOWS!)
# ============================================================================
def strip_shadow(shape):
    """Eliminate PowerPoint's default theme drop shadow for crisp flat UI aesthetics."""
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


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=0.85, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.05):
    sh = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    strip_shadow(sh)
    return sh


def add_text(slide, x, y, w, h, text, size=11, bold=False, color=C_TEXT, align=PP_ALIGN.LEFT, font_name=FONT, italic=False):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    for idx, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(2)
        r = p.add_run()
        r.text = line
        r.font.name = font_name
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=10, color=C_TEXT, lead_color=C_NAVY, space_after=5, bullet="▪"):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.04)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        r0 = p.add_run()
        r0.text = f"{bullet} "
        r0.font.name = FONT
        r0.font.size = Pt(size)
        r0.font.bold = True
        r0.font.color.rgb = C_BLUE if lead_color == C_NAVY else lead_color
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


def add_browser_frame(slide, x, y, w, img_path: Path, url_text: str):
    """Mounts a Focus UX screenshot inside a crisp dark browser bezel (16:10 aspect ratio)."""
    img_h = w * (900 / 1440)
    bar_h = 0.25
    add_rect(slide, x, y, w, bar_h + img_h + 0.04, C_CODE_BG, border_color=RGBColor(51, 65, 85), border_pt=1.0, radius=0.025)
    # 3 subtle window dots
    for idx, dc in enumerate((RGBColor(239, 68, 68), RGBColor(245, 158, 11), RGBColor(16, 185, 129))):
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.11 + idx * 0.13), Inches(y + 0.085), Inches(0.08), Inches(0.08))
        dot.fill.solid()
        dot.fill.fore_color.rgb = dc
        dot.line.fill.background()
        strip_shadow(dot)
    add_text(slide, x + 0.56, y + 0.045, w - 0.7, 0.18, url_text, size=7.4, color=RGBColor(148, 163, 184), font_name=FONT_MONO)
    slide.shapes.add_picture(str(img_path), Inches(x + 0.02), Inches(y + bar_h), width=Inches(w - 0.04))
    return bar_h + img_h + 0.04


def add_header(slide, slide_num, eyebrow, title, subtitle=""):
    set_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.07, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
    add_text(slide, 0.55, 0.20, 10.5, 0.24, eyebrow.upper(), size=8.5, bold=True, color=C_BLUE)
    add_text(slide, 0.55, 0.43, 12.2, 0.44, title, size=20.5, bold=True, color=C_NAVY)
    if subtitle:
        add_text(slide, 0.55, 0.87, 12.2, 0.28, subtitle, size=10.2, color=C_MUTED)
    # Crisp thin footer
    add_rect(slide, 0.55, 7.06, 12.23, 0.012, C_BORDER, shape=MSO_SHAPE.RECTANGLE)
    add_text(slide, 0.55, 7.12, 9.5, 0.26, "AegisBid OS v4.0  ·  VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW!  ·  Team Hustler", size=8.2, color=C_MUTED)
    add_text(slide, 11.4, 7.12, 1.38, 0.26, f"{slide_num:02d} / {TOTAL_SLIDES:02d}", size=8.4, bold=True, color=C_NAVY, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)


def style_table_cell(cell, text, size=9.0, bold=False, color=C_TEXT, fill=None, align=PP_ALIGN.LEFT, font_name=FONT):
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.07)
    cell.margin_right = Inches(0.07)
    cell.margin_top = Inches(0.035)
    cell.margin_bottom = Inches(0.035)
    if fill:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font_name
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color


def add_pill(slide, x, y, w, h, text, bg, fg, size=8.0, bold=True):
    add_rect(slide, x, y, w, h, bg, radius=0.22)
    add_text(slide, x + 0.04, y + 0.02, w - 0.08, h - 0.04, text, size=size, bold=bold, color=fg, align=PP_ALIGN.CENTER)


# ============================================================================
# BUILD 14-SLIDE EXECUTIVE PITCH DECK v4.0
# ============================================================================
def main():
    print("Rendering Retina 3x SVG diagrams & 280 DPI analytical charts...")
    pipe_png, arch_png = render_svg_diagrams()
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
    # SLIDE 1: EXECUTIVE DARK COVER
    # ========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_DARK)
    # Subtle geometric sovereign accent shapes on right
    c_bg1 = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(9.5), Inches(-1.8), Inches(5.8), Inches(5.8))
    c_bg1.fill.solid()
    c_bg1.fill.fore_color.rgb = RGBColor(12, 43, 78)
    c_bg1.line.fill.background()
    strip_shadow(c_bg1)
    c_bg2 = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.6), Inches(-0.7), Inches(3.6), Inches(3.6))
    c_bg2.fill.solid()
    c_bg2.fill.fore_color.rgb = C_DARK
    c_bg2.line.color.rgb = RGBColor(30, 78, 128)
    c_bg2.line.width = Pt(1.2)
    strip_shadow(c_bg2)

    add_rect(s1, 0, 0, 0.18, 7.5, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
    add_rect(s1, 0.85, 0.68, 6.25, 0.34, RGBColor(13, 86, 86), border_color=RGBColor(45, 212, 191), border_pt=0.9, radius=0.14)
    add_text(s1, 0.96, 0.72, 6.05, 0.26, "VNPT AI HACKATHON 2026  ·  TRACK 1 – THE DREAMER  ·  TOPIC 06", size=9.2, bold=True, color=RGBColor(153, 246, 228))

    add_text(s1, 0.85, 1.24, 9.5, 0.90, "AegisBid OS", size=48, bold=True, color=C_WHITE)
    add_text(s1, 0.85, 2.18, 10.8, 0.78, "Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI\nSovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS", size=16, color=C_SKY)

    add_rect(s1, 0.85, 3.12, 0.06, 0.80, C_SKY, shape=MSO_SHAPE.RECTANGLE)
    add_text(s1, 1.06, 3.10, 11.1, 0.86, "Giải pháp AI cho Chủ đề 06 (Giải thưởng riêng G-AsiaPacific): Tăng 1,5x–2,0x sản lượng gói thầu chất lượng & nâng cao tỷ lệ thắng thầu mà không tăng nhân sự — giữ 100% bí mật đơn giá và hồ sơ năng lực trên hạ tầng VNPT Cloud ATTT Cấp 3 & AWS Private VPC.", size=11.8, color=RGBColor(226, 232, 240))

    kpis = [
        ("1,5x – 2,0x", "Mục tiêu 48 → 72–96 hồ sơ/năm\ntrên cùng quỹ giờ 2.496h"),
        ("72% – 89%", "Khác biệt trên riêng 9 năng lực\nlõi thuần đấu thầu"),
        ("5 VNPT AI", "P0: SmartReader, SmartBot+\nP1: Voice, eKYC, SmartUX"),
        ("10,6x – 18,8x", "Lợi ích ròng/phí dự phóng\n(0% tính trùng · 0,6–1,0 th)"),
    ]
    for i, (val, lbl) in enumerate(kpis):
        x = 0.85 + i * 2.98
        add_rect(s1, x, 4.22, 2.78, 1.25, C_DARK2, border_color=RGBColor(42, 86, 134), border_pt=0.9, radius=0.07)
        add_text(s1, x + 0.16, 4.35, 2.46, 0.42, val, size=22, bold=True, color=C_SKY)
        add_text(s1, x + 0.16, 4.82, 2.46, 0.56, lbl, size=9.6, color=C_LIGHT_TXT)

    # Trust chips
    chips = [
        (0.85, 4.25, "Focus UX Prototype: 19/19 E2E · 32/32 Cổng Xuất · 9 Độ rộng"),
        (5.26, 3.65, "Đấu thầu 2026: Luật 22/2023 · NĐ 214 · TT 79/2025"),
        (9.07, 3.55, "PII: Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP"),
    ]
    for cx, cw, ct in chips:
        add_rect(s1, cx, 5.70, cw, 0.34, RGBColor(15, 23, 42), border_color=RGBColor(51, 65, 85), border_pt=0.8, radius=0.14)
        add_text(s1, cx + 0.08, 5.75, cw - 0.16, 0.24, ct, size=8.4, bold=True, color=RGBColor(226, 232, 240), align=PP_ALIGN.CENTER)

    add_rect(s1, 0.85, 6.26, 11.77, 0.012, RGBColor(42, 86, 134), shape=MSO_SHAPE.RECTANGLE)
    add_text(s1, 0.85, 6.42, 8.8, 0.52, "Đội thi Hustler: Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ\nHồ sơ Song ngữ: Proposal VN (14 trang) · Proposal EN (14 trang) · Executive Deck (14 slide) · Excel Model (6 sheet)", size=9.4, color=RGBColor(148, 163, 184))
    add_text(s1, 10.6, 6.46, 2.0, 0.38, "12 / 2026", size=11, bold=True, color=C_SKY, align=PP_ALIGN.RIGHT, font_name=FONT_MONO)

    # ========================================================================
    # SLIDE 2: MARKET REALITY & TIME-MOTION PROOF
    # ========================================================================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, 2, "MARKET REALITY & TIME-MOTION", "Thị trường 1,435 triệu tỷ VNĐ đang nghẽn vì 52h thủ công & lỗi loại trực tiếp", "Số liệu chính thức e-GP 2025 (Báo Đấu thầu / Dân Trí) & phân rã giờ công thực tế của 01 bộ E-HSDT CNTT 186 trang")

    stats = [
        ("99,99%", "Gói thầu qua mạng e-GP (2025)\n106.113 gói e-GP (~1,2 triệu tỷ)", C_BLUE),
        ("220.360", "Nhà thầu / 96.290 chủ đầu tư\nCạnh tranh tăng 2,29 → 2,78/gói", C_NAVY),
        ("75.500+ DN", "Doanh nghiệp công nghệ số VN\nNhóm SI/Cloud khan hiếm SA nhất", C_TEAL),
        ("20% – 50%+", "Tỷ lệ bị loại ở vòng kỹ thuật\ntrên gói CNTT & thiết bị phức tạp", C_RED),
    ]
    for i, (v, l, clr) in enumerate(stats):
        x = 0.55 + i * 3.10
        add_rect(s2, x, 1.32, 2.92, 1.24, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s2, x, 1.32, 2.92, 0.07, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s2, x + 0.14, 1.46, 2.64, 0.42, v, size=22, bold=True, color=C_NAVY)
        add_text(s2, x + 0.14, 1.92, 2.64, 0.56, l, size=9.2, color=C_MUTED)

    # Left: 4 Structural Bottlenecks
    add_rect(s2, 0.55, 2.74, 5.82, 4.14, C_SLATE_BG, border_color=C_BORDER)
    add_rect(s2, 0.55, 2.74, 0.08, 4.14, C_RED, shape=MSO_SHAPE.RECTANGLE)
    add_text(s2, 0.78, 2.86, 5.45, 0.34, "4 Nút thắt Cấu trúc dưới Pháp lý 2025–2026", size=12.5, bold=True, color=C_NAVY)
    add_text(s2, 0.78, 3.18, 5.45, 0.24, "Luật 22/2023 · NĐ 214/2025 · TT 79/2025/TT-BTC & Luật 91/2025 · NĐ 356/2025", size=8.6, bold=True, color=C_RED)
    add_bullets(s2, 0.76, 3.50, 5.46, 3.25, [
        ("Loại trực tiếp do lỗi định lượng", "Lệch giá Webform↔PDF, bảo lãnh thiếu ngày, hợp đồng ngoài mốc 36 tháng hoặc dưới ngưỡng giá trị, nhân sự trùng lịch đa gói."),
        ("Tranh chấp chuyên gia giữa 2 gói GO", "Cùng lúc mở 2 gói hấp dẫn nhưng phụ thuộc 1 Kiến trúc sư trưởng buộc đội thầu phải bỏ bớt cơ hội."),
        ("Phụ lục scan & sửa đổi sát hạn", "Tiêu chí hạn chế ẩn trong bảng scan mờ; khi có Phụ lục sửa đổi E-HSMT phải rà lại toàn bộ 200 trang dễ sót ngưỡng SLA."),
        ("Rủi ro chủ quyền với AI công cộng", "Suy diễn sai thông số rủi ro gian lận thầu; đẩy giá thầu & CCCD ra nước ngoài vi phạm khung Luật 91/2025 & NĐ 356/2025."),
    ], size=9.8, space_after=6)

    # Right: Time-Motion Chart
    add_rect(s2, 6.56, 2.74, 6.22, 4.14, C_WHITE, border_color=C_BORDER)
    s2.shapes.add_picture(str(tm_chart), Inches(6.64), Inches(2.84), width=Inches(6.06))
    add_text(s2, 6.72, 6.42, 5.90, 0.40, "Phân rã 52h làm đầu vào mô hình tài chính Vòng 1; đo kiểm thực nghiệm bằng phép thử đổi chéo 10 hồ sơ ẩn danh ở Vòng 2.", size=8.4, italic=True, color=C_MUTED)

    # ========================================================================
    # SLIDE 3: PRODUCT OVERVIEW (HERO FOCUS UX SCREEN + 4 MODULES)
    # ========================================================================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, 3, "SOLUTION OVERVIEW", "AegisBid OS: 1 Hệ điều hành Có Chủ quyền, 6 Màn hình Đồng bộ Theo Mã Gói", "Giao diện Focus UX (đã kiểm thử 19/19 E2E · 32/32 cổng xuất · 9 độ rộng 320–1440px) kết hợp 5 dịch vụ VNPT AI")

    # Left: Hero Screenshot in Dark Browser Frame
    add_browser_frame(s3, 0.55, 1.34, 6.85, SHOT_DIR / "01_overview_gonogo.png", "aegisbid.vnptcloud.vn/tenders/IB2500489210-00/overview  ·  Dữ liệu mô phỏng")
    add_rect(s3, 0.55, 6.02, 6.85, 0.86, C_BLUE_BG, border_color=C_BLUE_BDR)
    add_text(s3, 0.72, 6.10, 6.52, 0.72, "Màn hình Tổng quan (Hero Focus UX): Đồng hồ phù hợp 86/100, nút phát Tóm tắt Audio 90s cho Giám đốc và 4 Việc cần xử lý 1-click đồng bộ trạng thái (Single Source of Truth) xuyên suốt 6 màn hình.", size=9.4, color=C_NAVY)

    # Right: 4 Sovereign Modules Stacked Cleanly
    mods = [
        ("01 · SOVEREIGN CAPABILITY VAULT", "SmartReader · VNPT eKYC", C_TEAL,
         "Kho HĐ tương tự, Datasheet & lịch 4 nhân sự; eKYC chuyên gia liên danh; ẩn danh CCCD theo RBAC chuẩn NĐ 356/2025."),
        ("02 · BATCH TRIAGE & ADDENDUM DIFF", "SmartReader · SmartBot+", C_BLUE,
         "Xếp hạng lô 5 gói, phân 2 KTS độc lập cho 2 gói GO; khoanh đúng 2/7 điều khoản đổi khi có Phụ lục v1.1 & dựng công văn."),
        ("03 · CITATION-LOCK & WAR-ROOM", "SmartBot+ · SmartVoice", C_NAVY,
         "Soạn thuyết minh bắt buộc gắn thẻ [File#Page]; tách tệp ngoài chờ OCR chống bịa; họp War-Room đồng bộ 3 đầu việc."),
        ("04 · ADVERSARIAL 3-AGENT AUDIT", "Python · SmartUX SDK", C_RED,
         "Giả lập Tổ Chấm thầu 3 Agent; kiểm 100% mốc 36 tháng, giá trị NL-03, Webform↔PDF & khóa cứng Cổng Xuất JSON."),
    ]
    for i, (title, tag, clr, desc) in enumerate(mods):
        y = 1.34 + i * 1.40
        add_rect(s3, 7.62, y, 5.16, 1.28, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s3, 7.62, y, 0.09, 1.28, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s3, 7.80, y + 0.11, 2.96, 0.26, title, size=8.9, bold=True, color=clr)
        add_pill(s3, 10.80, y + 0.08, 1.88, 0.28, tag, C_WHITE, C_NAVY, size=7.2)
        add_text(s3, 7.80, y + 0.43, 4.86, 0.78, desc, size=9.3, color=C_TEXT)

    # ========================================================================
    # SLIDE 4: WALKTHROUGH 1/3 (BATCH TRIAGE & ADDENDUM DIFF)
    # ========================================================================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, 4, "LIVE PROTOTYPE · 1/3  (DỮ LIỆU MÔ PHỎNG)", "Sàng lọc Lô (2 Gói GO · 2 KTS Độc lập) & Theo dõi Phụ lục Sửa đổi v1.0 → v1.1", "Tách hoàn toàn trạng thái theo từng mã gói (state.byTender): Đồng Nai 48,5 Tỷ ∥ Cần Thơ 22,0 Tỷ không trộn dữ liệu")

    add_browser_frame(s4, 0.55, 1.34, 6.02, SHOT_DIR / "00_batch_opportunity_triage.png", "aegisbid.vnptcloud.vn/tenders  ·  Batch Opportunity Triage")
    add_browser_frame(s4, 6.76, 1.34, 6.02, SHOT_DIR / "02_shredder_trap_radar.png", "aegisbid.vnptcloud.vn/review  ·  Rà soát Điều khoản & Phụ lục v1.1")

    add_rect(s4, 0.55, 5.46, 6.02, 1.44, C_BLUE_BG, border_color=C_BLUE_BDR)
    add_text(s4, 0.72, 5.54, 5.70, 0.26, "1. Batch Triage & Giải xung đột 2 gói GO cùng quý", size=10.5, bold=True, color=C_BLUE)
    add_bullets(s4, 0.72, 5.82, 5.70, 1.02, [
        ("Tự xếp hạng & cộng tổng GO", "5 gói -> 2 GO (70,5 Tỷ), 1 có điều kiện, 2 loại."),
        ("Phân bổ 2 KTS tách biệt", "Phạm Q. B. giữ Đồng Nai; phân công Trần Q. T. (eKYC) cho Cần Thơ để không bỏ gói."),
    ], size=9.3, space_after=3)

    add_rect(s4, 6.76, 5.46, 6.02, 1.44, C_RED_BG, border_color=C_RED_BDR)
    add_text(s4, 6.93, 5.54, 5.70, 0.26, "2. Rà soát TT 79/2025 & Phụ lục Sửa đổi (v1.0 → v1.1)", size=10.5, bold=True, color=C_RED)
    add_bullets(s4, 6.93, 5.82, 5.70, 1.02, [
        ("Khoanh đúng 2/7 điều khoản đổi", "KT-11 nâng SLA 99,98% (hạn 04/01/2027) & NL-03; giữ nguyên 5 dòng không đổi (-71% công rà lại)."),
        ("Dự thảo Công văn trung lập", "Dẫn Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC, mời Pháp chế đối chiếu."),
    ], size=9.3, space_after=3)

    # ========================================================================
    # SLIDE 5: WALKTHROUGH 2/3 (DRAFTING, WAR-ROOM & VAULT)
    # ========================================================================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, 5, "LIVE PROTOTYPE · 2/3  (DỮ LIỆU MÔ PHỎNG)", "Soạn thảo Khóa nguồn (Citation Lock), War-Room & Kho Năng lực Chuẩn NĐ 356/2025", "Chống suy diễn trích dẫn khi tải tệp ngoài chưa OCR và ẩn danh PII tự động theo vai trò RBAC")

    add_browser_frame(s5, 0.55, 1.34, 6.02, SHOT_DIR / "03_drafting_warroom.png", "aegisbid.vnptcloud.vn/drafting  ·  Soạn Thuyết minh & Việc sau Cuộc họp")
    add_browser_frame(s5, 6.76, 1.34, 6.02, SHOT_DIR / "05_sovereign_vault_ekyc.png", "aegisbid.vnptcloud.vn/vault  ·  Kho Năng lực, eKYC & Kiểm soát RBAC")

    add_rect(s5, 0.55, 5.46, 6.02, 1.44, C_SLATE_BG, border_color=C_BORDER)
    add_text(s5, 0.72, 5.54, 5.70, 0.26, "3. Citation-Locked Drafting & SmartVoice War-Room", size=10.5, bold=True, color=C_NAVY)
    add_bullets(s5, 0.72, 5.82, 5.70, 1.02, [
        ("Bắt buộc gắn thẻ nguồn [File · Trang]", "KT-11 hiện nút xác nhận SLA 99,98%; tải ảnh PNG ngoài ở KT-14 giữ 'Chờ OCR', tuyệt đối không sinh trích dẫn mẫu."),
        ("Đồng bộ 3 đầu việc họp", "SmartVoice tóm tắt cuộc họp & gắn thẳng Action vào Ma trận yêu cầu."),
    ], size=9.3, space_after=3)

    add_rect(s5, 6.76, 5.46, 6.02, 1.44, C_TEAL_BG, border_color=C_TEAL_BDR)
    add_text(s5, 6.93, 5.54, 5.70, 0.26, "4. Kho Năng lực: Kiểm toán NL-03 & Bảo vệ PII (NĐ 356/2025)", size=10.5, bold=True, color=C_TEAL)
    add_bullets(s5, 6.93, 5.82, 5.70, 1.02, [
        ("Lịch 4 nhân sự rõ ràng", "Phạm Q. B. (Đồng Nai) ∥ Trần Q. T. eKYC (Cần Thơ); kiểm NL-03 đủ cả mốc 36 tháng (08/01/2024) & ≥ 24,25 Tỷ."),
        ("Kiểm soát RBAC theo Luật 91/2025", "Chặn vai trò Pháp chế xem CCCD & tự động che mờ lại (001090***825) khi đổi vai trò."),
    ], size=9.3, space_after=3)

    # ========================================================================
    # SLIDE 6: WALKTHROUGH 3/3 (ADVERSARIAL 3-AGENT & HARD EXPORT GATE)
    # ========================================================================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, 6, "LIVE PROTOTYPE · 3/3  —  HARD PASS/FAIL EXPORT GATE", "Kiểm toán Phản biện 3 Agent: Khóa cứng Cổng Xuất (0/5 → 5/5 Kiểm tra Đạt)", "Tách độc lập 5 điều kiện bắt buộc khỏi điểm rà soát; còn dù chỉ 1 lỗi chặn thì tuyệt đối không cho xuất hồ sơ")

    add_browser_frame(s6, 0.55, 1.34, 5.88, SHOT_DIR / "04_audit_simulator_redflags.png", "aegisbid.vnptcloud.vn/audit  ·  TRƯỚC XỬ LÝ: 0/5 ĐẠT (68% · KHÓA XUẤT)")
    add_browser_frame(s6, 6.90, 1.34, 5.88, SHOT_DIR / "04b_audit_simulator_resolved.png", "aegisbid.vnptcloud.vn/audit  ·  SAU XỬ LÝ: 5/5 ĐẠT (97% · MỞ XUẤT JSON)")

    # Center transition badge between the two screens
    add_pill(s6, 6.46, 3.16, 0.41, 0.36, "→", C_GREEN, C_WHITE, size=14)

    add_rect(s6, 0.55, 5.38, 5.88, 1.52, C_RED_BG, border_color=C_RED_BDR)
    add_text(s6, 0.72, 5.46, 5.56, 0.26, "TRƯỚC: 0/5 KIỂM TRA ĐẠT — CỔNG XUẤT KHÓA (68% · 32/32 TỔ HỢP)", size=9.8, bold=True, color=C_RED)
    add_bullets(s6, 0.72, 5.74, 5.56, 1.12, [
        ("Tách độc lập 1A & 1B", "Bảo lãnh thiếu 12 ngày (138 < 150 ngày) & lệch giá Webform↔PDF 15 triệu VNĐ."),
        ("Chặn NL-03, KTS & KT-14", "Thiếu HĐ ≥ 24,25 Tỷ trong 36 tháng, trùng KTS trưởng & tệp ngoài chưa OCR."),
    ], size=9.2, space_after=3, lead_color=C_RED)

    add_rect(s6, 6.90, 5.38, 5.88, 1.52, C_GREEN_BG, border_color=C_GREEN_BDR)
    add_text(s6, 7.07, 5.46, 5.56, 0.26, "SAU: 5/5 KIỂM TRA ĐẠT — MỞ KHÓA XUẤT BÁO CÁO JSON (97%)", size=9.8, bold=True, color=C_GREEN)
    add_bullets(s6, 7.07, 5.74, 5.56, 1.12, [
        ("Đóng đủ cả 5 điều kiện bắt buộc", "Bảo lãnh 155 ngày, khớp giá 48,12 Tỷ, đủ 2/2 HĐ NL-03, tách KTS & đủ nguồn KT-11/14."),
        ("Đồng bộ toàn hệ thống", "Tự cập nhật Tổng quan, Rà soát, Gói thầu & cho tải tệp Kiểm toán (.json) theo mã gói."),
    ], size=9.2, space_after=3, lead_color=C_GREEN)

    # ========================================================================
    # SLIDE 7: AI ENGINE ARCHITECTURE (HYBRID NEURO-SYMBOLIC PIPELINE)
    # ========================================================================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, 7, "AI ENGINEERING  ·  HYBRID NEURO-SYMBOLIC DESIGN", "Pipeline AI Lai 5 Chặng: Tách Rời Tư duy Ngôn ngữ (LLM) khỏi Kiểm chứng Số học (Python)", "Không nhồi 186 trang vào 1 prompt đơn lẻ — phân rã đúng cấu trúc Tổ Chuyên gia Chấm thầu với khóa nguồn 3 bước")

    # Top: Retina 3x AI Pipeline SVG render
    add_rect(s7, 0.55, 1.28, 12.23, 2.50, C_WHITE, border_color=C_BORDER)
    s7.shapes.add_picture(str(pipe_png), Inches(0.70), Inches(1.36), width=Inches(11.93))

    # Bottom: 3 Deep Engineering Cards
    # Card 1: 3-Agent Split
    add_rect(s7, 0.55, 3.92, 3.94, 2.98, C_SLATE_BG, border_color=C_BORDER)
    add_rect(s7, 0.55, 3.92, 3.94, 0.34, C_NAVY, shape=MSO_SHAPE.RECTANGLE)
    add_text(s7, 0.68, 3.96, 3.70, 0.26, "1. Hội đồng 3 Agent + Supervisor (0 LLM)", size=9.8, bold=True, color=C_WHITE)
    add_bullets(s7, 0.68, 4.34, 3.68, 2.48, [
        ("Agent 1 (Pháp lý & Giá)", "Legal KB (Đ44 & TT 79/2025) + tách lỗi 1A bảo lãnh & 1B lệch Webform↔PDF."),
        ("Agent 2 (NL-03 & Nhân sự)", "Kiểm 36 tháng + giá trị tối thiểu + đồ thị trùng lịch KTS đa gói."),
        ("Agent 3 (Kỹ thuật & Diff)", "Hybrid RAG (pgvector+BM25+RRF) + Phụ lục v1.1 + Citation Lock."),
        ("Supervisor Tất định", "100% Python: CanExport = ∀PassFail == ĐẠT."),
    ], size=8.9, space_after=4)

    # Card 2: 3-Step Citation Lock
    add_rect(s7, 4.70, 3.92, 3.94, 2.98, C_SLATE_BG, border_color=C_BORDER)
    add_rect(s7, 4.70, 3.92, 3.94, 0.34, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
    add_text(s7, 4.83, 3.96, 3.70, 0.26, "2. Citation Lock 3 Bước (Không tin LLM)", size=9.8, bold=True, color=C_WHITE)
    add_rect(s7, 4.84, 4.36, 3.66, 1.72, C_CODE_BG, radius=0.04)
    add_text(s7, 4.92, 4.42, 3.50, 1.60,
             "Step 1 [Gen T≤0.1]: SmartBot+ -> JSON\n"
             "  {claim, chunk_ids[], nums[], quote}\n"
             "Step 2 [Deterministic Verifier]:\n"
             "  chunk_ids ⊆ retrieved_vault\n"
             "  overlap(quote, chunk) >= 0.85\n"
             "  all(n in chunk for n in nums)\n"
             "  file_status != EXTERNAL_PENDING\n"
             "Step 3: Fail -> LOCKED_MISSING",
             size=7.6, color=RGBColor(226, 232, 240), font_name=FONT_MONO)
    add_text(s7, 4.84, 6.16, 3.66, 0.66, "Khống chế Unsupported Claim < 1,0%; chặn tuyệt đối ảnh chụp ngoài tự biến thành trích dẫn datasheet.", size=8.8, color=C_MUTED)

    # Card 3: 4 Deterministic Rules
    add_rect(s7, 8.84, 3.92, 3.94, 2.98, C_SLATE_BG, border_color=C_BORDER)
    add_rect(s7, 8.84, 3.92, 3.94, 0.34, C_TEAL, shape=MSO_SHAPE.RECTANGLE)
    add_text(s7, 8.97, 3.96, 3.70, 0.26, "3. 4 Quy tắc Tất định & Đồ thị Diff", size=9.8, bold=True, color=C_WHITE)
    add_rect(s7, 8.98, 4.36, 3.66, 1.72, C_CODE_BG, radius=0.04)
    add_text(s7, 9.06, 4.42, 3.50, 1.60,
             "R1 [NL-03]: dt∈[T_close-36m, T_close]\n"
             "            ∧ val ≥ V_min (24,25T)\n"
             "R2 [Bond]:  exp ≥ T_close+D ∧ val ≥ B_min\n"
             "            (hoặc cam kết Webform <50Tr)\n"
             "R3 [Price]: |P_webform - P_pdf| == 0\n"
             "R4 [Staff]: ¬overlap(A,B) · 1 GO/KTS\n"
             "Diff [v1.1]: AlignTree -> kiểm 2/7 nhánh",
             size=7.4, color=RGBColor(167, 243, 208), font_name=FONT_MONO)
    add_text(s7, 8.98, 6.16, 3.66, 0.66, "Chạy 100% Python (0đ token · 100% chính xác biên ngày/giá); tiết kiệm ~71% công sức rà lại khi có Phụ lục.", size=8.8, color=C_MUTED)

    # ========================================================================
    # SLIDE 8: 5 VNPT AI SERVICES & PRODUCTION FAILURE MODES
    # ========================================================================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, 8, "VNPT AI ORCHESTRATION & RESILIENCE", "Khai thác Đúng Bản chất 5 Tài nguyên VNPT AI & Cơ chế Thoát lỗi An toàn", "Phân tầng chặt P0 (bắt buộc live) và P1 (tăng cường có fallback) — hiểu rõ giới hạn từng mô hình để bù bằng kỹ thuật")

    # Left: 5 Official VNPT AI Services Table
    tbl8 = s8.shapes.add_table(6, 4, Inches(0.55), Inches(1.34), Inches(7.72), Inches(4.92)).table
    for idx, w in enumerate((1.55, 0.72, 2.65, 2.80)):
        tbl8.columns[idx].width = Inches(w)
    for c_i, h in enumerate(("Tài nguyên VNPT AI", "Tầng", "Vai trò Chính thức trong AegisBid OS", "Giới hạn Nhận diện & Cách Bù Kỹ thuật")):
        style_table_cell(tbl8.cell(0, c_i), h, size=8.8, bold=True, color=C_WHITE, fill=C_NAVY, align=PP_ALIGN.CENTER if c_i == 1 else PP_ALIGN.LEFT)

    vnpt_rows = [
        ("VNPT SmartReader", "P0", "OCR scan/ảnh · Bóc tách mẫu · Tóm tắt phụ lục E-HSMT, HĐ tương tự, BCTC.", "Bảng ghép cột scan mờ dễ lệch ô → kết hợp pdfplumber (text) + Table Parser + ảnh crop xác nhận."),
        ("VNPT SmartBot+", "P0", "Hỏi đáp LLM trên tài liệu nạp (RAG): vận hành Legal KB (TT 79/2025) & Sovereign Vault.", "LLM dễ suy diễn khi thiếu nguồn → ép JSON + Citation Lock 3 bước, thiếu nguồn khóa cứng."),
        ("VNPT SmartVoice", "P1", "STT · TTS · Tóm tắt hội thoại họp War-Room (3 Action) & Audio Brief 90s cho Giám đốc.", "Thuật ngữ CNTT (HSM, FIPS, HL7) dễ sai chữ → từ điển hậu xử lý + checklist sửa nhanh."),
        ("VNPT eKYC", "P1", "OCR giấy tờ · Liveness · Compare face cho chuyên gia thuê ngoài & đối tác liên danh.", "PII nhạy cảm → chỉ dùng đúng nhóm rủi ro (không ép HR nội bộ), ẩn CCCD theo RBAC NĐ 356/2025."),
        ("VNPT SmartUX", "P1", "SDK cá nhân hóa UI/UX theo hành vi (không có REST API) cho 3 vai trò Exec / SA / Pháp chế.", "Cần phân quyền backend → ghép RBAC + Focus UX 9 độ rộng; nhúng live SDK ở Vòng 2/Prod."),
    ]
    for r_i, (name, tier, role, fix) in enumerate(vnpt_rows, start=1):
        bg = C_WHITE if r_i % 2 else C_SLATE_BG
        t_bg = C_BLUE_BG if tier == "P0" else C_TEAL_BG
        t_fg = C_BLUE if tier == "P0" else C_TEAL
        style_table_cell(tbl8.cell(r_i, 0), name, size=8.8, bold=True, color=C_NAVY, fill=bg)
        style_table_cell(tbl8.cell(r_i, 1), tier, size=8.6, bold=True, color=t_fg, fill=t_bg, align=PP_ALIGN.CENTER)
        style_table_cell(tbl8.cell(r_i, 2), role, size=8.5, color=C_TEXT, fill=bg)
        style_table_cell(tbl8.cell(r_i, 3), fix, size=8.5, color=C_MUTED, fill=bg)

    add_rect(s8, 0.55, 6.38, 7.72, 0.52, C_BLUE_BG, border_color=C_BLUE_BDR)
    add_text(s8, 0.70, 6.46, 7.42, 0.36, "Mở rộng Phase 2 (sau MVP): Tích hợp VNPT vnSocial (Trending & Sentiment API) để quét rủi ro dư luận, tranh chấp pháp lý của Chủ đầu tư và đối tác liên danh.", size=8.7, bold=True, color=C_NAVY)

    # Right: 4 Failure Modes & Graceful Degradation
    add_text(s8, 8.50, 1.34, 4.28, 0.30, "4 Kịch bản Thoát lỗi An toàn (Failure Modes)", size=11.5, bold=True, color=C_NAVY)
    fmodes = [
        ("1. Bản scan mờ / lệch bảng (OCR < 85%)", C_AMBER, C_AMBER_BG, C_AMBER_BDR,
         "Gắn cờ LOW_CONFIDENCE, mở song song ảnh crop vùng trang gốc cho SA xác nhận 1-click trước khi đưa vào Rule Engine."),
        ("2. Tải nhầm tệp ảnh ngoài (mục KT-14)", C_RED, C_RED_BG, C_RED_BDR,
         "Giữ nguyên trạng thái 'Chờ OCR & kỹ sư đối chiếu'; khóa cứng Cổng Xuất và không bao giờ tự gắn trích dẫn mẫu."),
        ("3. SmartBot+ timeout (>25s) / sai JSON", C_BLUE, C_BLUE_BG, C_BLUE_BDR,
         "Retry backoff (2 lượt) → bộ sửa Pydantic JSON → fallback khung nhập tay có giữ nguyên đoạn trích nguồn, không mất dữ liệu."),
        ("4. Gián đoạn API nhóm P1 khi vận hành", C_TEAL, C_TEAL_BG, C_TEAL_BDR,
         "Circuit-breaker tự ngắt Voice/eKYC/SmartUX kèm cảnh báo minh bạch, giữ 100% luồng lõi P0 thông suốt không gián đoạn."),
    ]
    for i, (ft, fclr, fbg, fbdr, fd) in enumerate(fmodes):
        y = 1.72 + i * 1.31
        add_rect(s8, 8.50, y, 4.28, 1.20, fbg, border_color=fbdr)
        add_rect(s8, 8.50, y, 0.08, 1.20, fclr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s8, 8.68, y + 0.08, 4.02, 0.26, ft, size=9.2, bold=True, color=fclr)
        add_text(s8, 8.68, y + 0.36, 4.02, 0.78, fd, size=8.6, color=C_TEXT)

    # ========================================================================
    # SLIDE 9: DUAL-SOVEREIGN ARCHITECTURE (VNPT CLOUD <-> AWS PRIVATE VPC)
    # ========================================================================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, 9, "DUAL-SOVEREIGN INFRASTRUCTURE", "Kiến trúc 5 Tầng Private VPC & Bản thiết kế Hạ tầng VNPT Cloud ↔ AWS (G-AsiaPacific)", "Đóng gói Container chuẩn hóa (Zero Public LLM Egress · Async OCR Queue) — sẵn sàng đồng bán trên cả 2 hệ sinh thái hạ tầng")

    # Left: Retina 3x 5-Layer Architecture SVG render
    add_rect(s9, 0.55, 1.32, 7.10, 5.56, C_WHITE, border_color=C_BORDER)
    s9.shapes.add_picture(str(arch_png), Inches(0.64), Inches(1.42), width=Inches(6.92))
    add_text(s9, 0.70, 5.64, 6.80, 1.12, "Điểm nhấn kỹ thuật cốt lõi:\n• Tách luồng FastAPI đồng bộ khỏi Async OCR/Audit Worker Queue để tải lô 186 trang không bao giờ timeout HTTP.\n• Cô lập dữ liệu đa tầng bằng Row-Level Security (tenant_id & tender_id) + nhật ký kiểm toán SHA-256 bất biến.", size=8.9, color=C_MUTED)

    # Right: Dual-Sovereign Mapping Table (VNPT Cloud <-> AWS Private VPC)
    add_text(s9, 7.86, 1.32, 4.92, 0.30, "Ánh xạ Hạ tầng Chủ quyền Kép (Không khóa công nghệ)", size=10.8, bold=True, color=C_NAVY)
    tbl9 = s9.shapes.add_table(7, 3, Inches(7.86), Inches(1.66), Inches(4.92), Inches(4.32)).table
    for idx, w in enumerate((1.18, 1.78, 1.96)):
        tbl9.columns[idx].width = Inches(w)
    for c_i, h in enumerate(("Tầng", "VNPT Cloud (Public/Telco)", "AWS VPC · G-AsiaPacific")):
        style_table_cell(tbl9.cell(0, c_i), h, size=8.2, bold=True, color=C_WHITE, fill=C_NAVY if c_i != 2 else C_BLUE)

    infra_rows = [
        ("Compute", "VKE Kubernetes · Auto-scale", "Amazon EKS / ECS Fargate (Private Subnet)"),
        ("DB & Vector", "Managed PG + pgvector (RLS)", "Amazon RDS PostgreSQL (pgvector · Multi-AZ)"),
        ("Vault Files", "Object Storage (AES-256)", "Amazon S3 (SSE-KMS + Object Lock)"),
        ("Async Queue", "Redis Streams / Celery Pool", "Amazon SQS + Dead-Letter Queue (DLQ)"),
        ("KMS & Net", "BYOK HSM · ISO 27001 · ATTT L3", "AWS KMS (BYOK) + AWS PrivateLink"),
        ("Audit & Ops", "SIEM tập trung · SHA-256 Log", "CloudWatch + CloudTrail · Cảnh báo P95"),
    ]
    for r_i, (tier, vnpt_i, aws_i) in enumerate(infra_rows, start=1):
        bg = C_WHITE if r_i % 2 else C_SLATE_BG
        style_table_cell(tbl9.cell(r_i, 0), tier, size=8.2, bold=True, color=C_NAVY, fill=bg)
        style_table_cell(tbl9.cell(r_i, 1), vnpt_i, size=8.0, color=C_TEXT, fill=bg)
        style_table_cell(tbl9.cell(r_i, 2), aws_i, size=8.0, bold=True, color=C_BLUE, fill=C_BLUE_BG if r_i % 2 else bg)

    add_rect(s9, 7.86, 6.10, 4.92, 0.78, C_TEAL_BG, border_color=C_TEAL_BDR)
    add_text(s9, 8.00, 6.18, 4.64, 0.62, "Đòn bẩy Co-Sell: AegisBid OS trở thành ứng dụng Sovereign AI kéo tăng tiêu thụ trực tiếp cả VNPT Cloud lẫn hạ tầng AWS của khách hàng G-AsiaPacific.", size=8.7, bold=True, color=C_TEAL)

    # ========================================================================
    # SLIDE 10: COMPETITIVE ADVANTAGE (TRANSPARENT FRACTION SUMS!)
    # ========================================================================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, 10, "COMPETITIVE ADVANTAGE", "Khác biệt 72,2% – 88,9% Trên Riêng 9 Năng lực Lõi Thuần Đấu thầu", "Đối chiếu tài liệu công khai 12/2026 (chưa kiểm thử trả phí độc lập) — hiển thị rõ điểm thực từng nhóm để cộng nhẩm khớp 100%")

    tbl10 = s10.shapes.add_table(9, 6, Inches(0.55), Inches(1.34), Inches(12.23), Inches(4.42)).table
    for idx, w in enumerate((5.03, 1.44, 1.44, 1.44, 1.44, 1.44)):
        tbl10.columns[idx].width = Inches(w)

    for c_i, h in enumerate(("Nhóm Năng lực Cốt lõi (12 tính năng chi tiết tại Sheet 3 Excel)", "AegisBid OS", "DauThau.info", "AutogenAI", "Sweetspot", "ChatGPT")):
        style_table_cell(tbl10.cell(0, c_i), h, size=9.2, bold=True, color=C_WHITE, fill=C_NAVY, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT)

    # Exact additive points out of /2 or /3 so EVERY column sums cleanly by eye!
    # AegisBid: 2+2+2+2+1 = 9.0 (+3 = 12.0)
    # DauThau:  0.5+0.5+0+0+1.0 = 2.0 (+0.5 = 2.5)
    # Autogen:  1.0+0+1.5+0+0 = 2.5 (+0.5 = 3.0)
    # Sweetspot:1.5+0+0.5+0.5+0 = 2.5 (+0.5 = 3.0)
    # ChatGPT:  0.5+0.5+0+0+0 = 1.0 (+0.5 = 1.5)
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
            fill = C_GREEN_BG if (r_i == 8 or (c_i == 1 and r_i < 7)) else (C_SLATE_2 if r_i == 7 else (C_WHITE if r_i % 2 else C_SLATE_BG))
            clr = C_GREEN if (r_i == 8 or c_i == 1) else (C_RED if val.startswith("0,0") else C_TEXT)
            style_table_cell(tbl10.cell(r_i, c_i), val, size=9.0, bold=(is_sum or c_i == 1), color=clr, fill=fill, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT)

    # Bottom 4 Moat Pills
    moats = [
        ("1. Chuẩn Luật VN 2026", "Đ44 Luật 22/2023, NĐ 214 & TT 79/2025/TT-BTC.", C_BLUE),
        ("2. Lõi Python Tất định", "Kiểm 100% số/ngày/trùng lịch (0đ token).", C_TEAL),
        ("3. Phụ lục Diff v1.1", "Rà đúng 2/7 điều khoản đổi (-71% công).", C_NAVY),
        ("4. Chủ quyền Kép", "VNPT Cloud ATTT L3 ↔ AWS Private VPC.", C_GREEN),
    ]
    for i, (mt, md, mc) in enumerate(moats):
        x = 0.55 + i * 3.10
        add_rect(s10, x, 5.92, 2.93, 0.96, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s10, x, 5.92, 2.93, 0.06, mc, shape=MSO_SHAPE.RECTANGLE)
        add_text(s10, x + 0.12, 6.04, 2.70, 0.24, mt, size=9.6, bold=True, color=mc)
        add_text(s10, x + 0.12, 6.30, 2.70, 0.50, md, size=8.6, color=C_MUTED)

    # ========================================================================
    # SLIDE 11: MARKET OPPORTUNITY (TAM - SAM - SOM + 18% FUNNEL + ARR CHART)
    # ========================================================================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, 11, "MARKET OPPORTUNITY", "Quy mô Thị trường TAM – SAM – SOM & Lộ trình Tăng trưởng 56,51 Tỷ ARR", "Tính toán Bottom-up bằng công thức động (Sheet 1 Excel · tỷ giá 25.400 VNĐ/USD) kèm giải trình rõ phễu lọc SAM 18%")

    tiers = [
        ("TAM · Toàn bộ Nhà thầu e-GP Việt Nam", "5.288,6 Tỷ VNĐ / năm  (~$208,2M)",
         "220.360 nhà thầu đăng ký e-GP (2025) × 24 Tr/năm (giá đại trà bảo thủ; benchmark DauThau.info: 14–21 Tr/module/năm).", C_NAVY),
        ("SAM · DN CNTT / SI Đấu thầu Tích cực", "1.027,4 Tỷ VNĐ / năm  (~$40,4M)",
         "Giải trình phễu 18%: 75.500 DN công nghệ số (Bộ TT&TT 2025) → lọc 40% B2B/B2G nội địa (~30.200) → 45% đấu thầu ≥2 gói/tháng = 13.590 DN × 75,6 Tr/năm.", C_BLUE),
        ("SOM Năm 3 (2029) · Mục tiêu 4,78% SAM", "56,51 Tỷ VNĐ ARR  (~$2,22M)",
         "650 DN trả phí trên 3 gói thuê bao minh bạch (Starter 3Tr · Pro 6Tr · Enterprise VPC 15Tr/tháng; Blended ARPA 86,9 Tr/năm ở Y3).", C_TEAL),
    ]
    for i, (t, v, d, clr) in enumerate(tiers):
        y = 1.38 + i * 1.84
        add_rect(s11, 0.55, y, 6.18, 1.66, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s11, 0.55, y, 0.12, 1.66, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s11, 0.82, y + 0.12, 5.76, 0.26, t, size=10.5, bold=True, color=clr)
        add_text(s11, 0.82, y + 0.42, 5.76, 0.40, v, size=19.5, bold=True, color=C_NAVY)
        add_text(s11, 0.82, y + 0.88, 5.76, 0.68, d, size=8.8, color=C_MUTED)

    add_rect(s11, 6.95, 1.38, 5.83, 5.34, C_WHITE, border_color=C_BORDER)
    s11.shapes.add_picture(str(arr_chart), Inches(7.06), Inches(1.48), width=Inches(5.60))
    add_rect(s11, 7.14, 5.02, 5.45, 1.52, C_SLATE_BG, border_color=C_BORDER)
    add_text(s11, 7.28, 5.10, 5.18, 0.26, "Động lực Chinh phục 650 Khách hàng trong 36 Tháng", size=9.8, bold=True, color=C_NAVY)
    add_bullets(s11, 7.28, 5.38, 5.18, 1.12, [
        ("Y1 (80 DN · 6,05 Tỷ)", "20 Pilot → Co-sell cùng VNPT Cloud & G-AsiaPacific."),
        ("Y2 (260 DN · 21,23 Tỷ)", "Mở rộng Thiết bị y tế & Xây lắp qua đại lý VNPT-CA."),
        ("Y3 (650 DN · 56,51 Tỷ)", "Enterprise VPC + Live e-GP Sync & vnSocial Intel."),
    ], size=9.2, space_after=5)

    # ========================================================================
    # SLIDE 12: ECONOMICS (VISUAL CHARTS!) & CO-SELL GTM
    # ========================================================================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, 12, "ECONOMICS & GO-TO-MARKET", "Hiệu quả Công suất 0% Tính trùng, Biên gộp 68%–81% & Chiến lược Co-Sell", "Dự phóng từ giả định mô phỏng (Sheet 2 Excel · Pro 72 Tr/năm) — chưa xác nhận bằng thử nghiệm khách hàng hay hóa đơn thực")

    # Top-Left: Capacity Chart + 2 KPI strips
    add_rect(s12, 0.55, 1.32, 6.22, 3.60, C_WHITE, border_color=C_BORDER)
    s12.shapes.add_picture(str(cap_chart), Inches(0.65), Inches(1.38), width=Inches(6.02))
    add_rect(s12, 0.68, 4.02, 2.92, 0.78, C_GREEN_BG, border_color=C_GREEN_BDR)
    add_text(s12, 0.78, 4.08, 2.74, 0.26, "Lợi ích Ròng / Phí thuê bao", size=8.4, bold=True, color=C_GREEN)
    add_text(s12, 0.78, 4.34, 2.74, 0.40, "10,6x – 18,8x  (0,6–1,0 th)", size=12.8, bold=True, color=C_NAVY)
    add_rect(s12, 3.72, 4.02, 2.92, 0.78, C_SLATE_BG, border_color=C_BORDER)
    add_text(s12, 3.82, 4.08, 2.74, 0.26, "Kiểm tra chặt (giờ dư = 0đ)", size=8.4, bold=True, color=C_MUTED)
    add_text(s12, 3.82, 4.34, 2.74, 0.40, "6,7x – 15,6x  thuần lợi nhuận", size=12.2, bold=True, color=C_BLUE)

    # Top-Right: Gross Margin Sensitivity Chart + SaaS LTV:CAC strip
    add_rect(s12, 6.96, 1.32, 5.82, 3.60, C_WHITE, border_color=C_BORDER)
    s12.shapes.add_picture(str(gm_chart), Inches(7.10), Inches(1.38), width=Inches(5.54))
    add_rect(s12, 7.12, 4.02, 5.50, 0.78, C_BLUE_BG, border_color=C_BLUE_BDR)
    add_text(s12, 7.24, 4.08, 5.26, 0.26, "Kinh tế SaaS Dự phóng (Blended ARPA 75,6 Tr/năm Y1 · 36 tháng)", size=8.4, bold=True, color=C_BLUE)
    add_text(s12, 7.24, 4.35, 5.26, 0.38, "LTV:CAC 6,8x–9,4x   ·   CAC Payback 4–5 tháng   ·   Gói 3 / 6 / 15 Tr/th", size=10.2, bold=True, color=C_NAVY)

    # Bottom: 3-Stage Co-Sell GTM Flow
    add_rect(s12, 0.55, 5.06, 12.23, 1.86, C_SLATE_BG, border_color=C_BORDER)
    add_text(s12, 0.74, 5.15, 11.8, 0.28, "Chiến lược Go-to-Market 3 Giai đoạn — Đồng bán (Win-Win Value Share) cùng VNPT & G-AsiaPacific", size=10.8, bold=True, color=C_NAVY)
    gtm = [
        ("GIAI ĐOẠN 1 · Q1–Q2/2027", "Co-Sell VNPT Cloud & G-AsiaPacific", C_BLUE,
         "Kéo tăng tiêu thụ VNPT Cloud & AWS Private VPC cho tệp khách hàng SI/BFSI sẵn có; chia sẻ 15–20% doanh thu giới thiệu → 80 DN Y1."),
        ("GIAI ĐOẠN 2 · Q3/2027–2028", "PLG Wedge + Đại lý VNPT-CA", C_TEAL,
         "Tặng công cụ miễn phí 'Quét nhanh 1 bộ E-HSMT soi dấu hiệu hạn chế' + bán chéo qua hệ thống gia hạn chữ ký số VNPT-CA → 260 DN."),
        ("GIAI ĐOẠN 3 · 2029", "Enterprise Platform Ecosystem", C_NAVY,
         "Mở rộng Live e-GP Sync, vnSocial Competitor Risk Intel và Mạng lưới Ghép Liên danh SME xác thực eKYC → 650 DN (56,51 Tỷ ARR)."),
    ]
    for i, (st, h, clr, b) in enumerate(gtm):
        x = 0.74 + i * 4.02
        add_rect(s12, x, 5.49, 3.84, 1.30, C_WHITE, border_color=C_BORDER)
        add_rect(s12, x, 5.49, 3.84, 0.06, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s12, x + 0.12, 5.59, 3.60, 0.20, st, size=7.8, bold=True, color=clr)
        add_text(s12, x + 0.12, 5.79, 3.60, 0.24, h, size=9.6, bold=True, color=C_NAVY)
        add_text(s12, x + 0.12, 6.06, 3.60, 0.68, b, size=8.3, color=C_MUTED)
        if i < 2:
            add_text(s12, x + 3.84, 5.96, 0.18, 0.30, "›", size=16, bold=True, color=C_BLUE, align=PP_ALIGN.CENTER)

    # ========================================================================
    # SLIDE 13: 4-DAY MVP EXECUTION & 10-TENDER BLIND CROSS-OVER EVAL
    # ========================================================================
    s13 = prs.slides.add_slide(blank)
    add_header(s13, 13, "MVP EXECUTION & EMPIRICAL VALIDATION", "Kế hoạch Sprint 4 Ngày (29/12–02/01) Phân công Rõ Đội Hustler & Phép thử 10 Hồ sơ", "Giao diện Focus UX đã xong 100% ở Vòng 1 — 4 ngày Vòng 2 tập trung hoàn toàn vào nối API live P0/P1 & đo kiểm đối chứng")

    days = [
        ("NGÀY 1 · 29/12", "P0", "Đăng (Backend) · Vũ (Data)", C_BLUE,
         "FastAPI + Async Queue + pgvector; nối live SmartReader; nạp Legal KB (TT 79/2025) & Vault.\nExit: Bóc E-HSMT thật < 60s."),
        ("NGÀY 2 · 30/12", "P0+P1", "Đăng (RAG) · Khoa (UI/Voice)", C_BLUE,
         "[P0] Nối SmartBot+ (Đ44, Citation Lock 3 bước, Diff v1.1, xuất .docx).\n[P1] SmartVoice War-Room + fallback.\nExit: Khóa 100% mục thiếu nguồn."),
        ("NGÀY 3 · 31/12", "P0+P1", "Vũ (Rule) · Khoa (SDK/UI)", C_TEAL,
         "[P0] Rule Engine + 3-Agent Hard Gate tách theo mã gói.\n[P1] VNPT eKYC (RBAC NĐ 356) + SmartUX SDK.\nExit: Pass 50/50 Pytest & 32/32 cổng."),
        ("NGÀY 4 · 01–02/01", "P0", "Cả đội Hustler (Đăng·Khoa·Vũ)", C_NAVY,
         "Deploy Docker (VNPT Cloud / AWS VPC); chạy thử nghiệm đổi chéo 10 hồ sơ; quay Demo live.\nExit: URL chạy thật + báo cáo 10/10 ca."),
    ]
    for i, (d, tier, owner, clr, desc) in enumerate(days):
        x = 0.55 + i * 3.10
        add_rect(s13, x, 1.34, 2.93, 1.98, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s13, x, 1.34, 2.93, 0.34, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s13, x + 0.12, 1.38, 1.95, 0.24, d, size=9.2, bold=True, color=C_WHITE)
        add_pill(s13, x + 2.18, 1.39, 0.64, 0.24, tier, C_WHITE, clr, size=7.4)
        add_text(s13, x + 0.12, 1.74, 2.70, 0.24, owner, size=8.6, bold=True, color=clr)
        add_text(s13, x + 0.12, 2.00, 2.70, 1.24, desc, size=8.6, color=C_TEXT)

    # Bottom-Left: 10-Tender Blind Cross-Over Protocol
    add_rect(s13, 0.55, 3.50, 6.22, 3.38, C_SLATE_BG, border_color=C_BORDER)
    add_rect(s13, 0.55, 3.50, 0.08, 3.38, C_TEAL, shape=MSO_SHAPE.RECTANGLE)
    add_text(s13, 0.76, 3.62, 5.85, 0.30, "Phép thử Đối chứng Đổi chéo Mù 10 Hồ sơ Ẩn danh (Vòng 2)", size=11.5, bold=True, color=C_NAVY)
    add_bullets(s13, 0.76, 3.98, 5.85, 1.72, [
        ("Thiết kế không thiên lệch", "10 bộ E-HSMT CNTT thật ẩn danh (≥ 5 bộ scan 150+ trang, gồm ca sát biên 07/08/09-01-2024); chia đổi chéo 5+5 giữa đọc tay và dùng AegisBid OS."),
        ("Công bố minh bạch 10/10 ca", "Đo thời gian trung vị, lỗi bắt buộc bỏ sót, cảnh báo nhầm (FPR) & độ chính xác mở đúng trang nguồn — không suy diễn sớm tỷ lệ thắng thầu."),
    ], size=9.2, space_after=5)

    # 4 Mini Target KPI Boxes inside Bottom-Left
    eval_kpis = [
        ("CER ≤ 3%", "Table F1 ≥ 90%"),
        ("< 1,0%", "Unsupported Claim"),
        ("100%", "50/50 Rule Pytest"),
        ("≥ 50%", "Giảm tg · 0 lỗi sót"),
    ]
    for i, (ev, el) in enumerate(eval_kpis):
        ex = 0.76 + i * 1.48
        add_rect(s13, ex, 5.84, 1.38, 0.86, C_WHITE, border_color=C_TEAL_BDR)
        add_text(s13, ex + 0.06, 5.92, 1.26, 0.34, ev, size=13, bold=True, color=C_TEAL, align=PP_ALIGN.CENTER)
        add_text(s13, ex + 0.06, 6.28, 1.26, 0.36, el, size=7.6, color=C_MUTED, align=PP_ALIGN.CENTER)

    # Bottom-Right: Not Doing Guardrails
    add_rect(s13, 6.96, 3.50, 5.82, 3.38, C_AMBER_BG, border_color=C_AMBER_BDR)
    add_rect(s13, 6.96, 3.50, 0.08, 3.38, C_AMBER, shape=MSO_SHAPE.RECTANGLE)
    add_text(s13, 7.18, 3.62, 5.45, 0.30, "Danh sách 'Not Doing' Có chủ đích (Bảo vệ Sprint 4 Ngày)", size=11.5, bold=True, color=C_AMBER)
    add_bullets(s13, 7.18, 4.02, 5.45, 2.74, [
        ("KHÔNG xây live crawler e-GP ở MVP", "Tránh rủi ro đổi DOM/rate-limit; dùng bộ E-HSMT thật tải hợp pháp + upload trực tiếp (live sync đưa sang Phase 2)."),
        ("KHÔNG xây ML dự báo giá bỏ thầu", "Tránh sai số do thiếu tập BOQ lịch sử; tập trung kiểm logic tuyệt đối & lệch Webform↔PDF."),
        ("KHÔNG tự động ký số / nộp e-GP", "Giữ trách nhiệm pháp lý Human-in-the-loop của Đại diện pháp luật & bộ phận Pháp chế."),
        ("KHÔNG xây sàn ghép liên danh ở MVP", "Tránh bài toán cold-start đa bên; đưa sang Roadmap Phase 3 (2029)."),
    ], size=9.4, space_after=6, lead_color=C_AMBER)

    # ========================================================================
    # SLIDE 14: RISK REDUCTION CHART, 2026 GOVERNANCE & EXECUTIVE CLOSING
    # ========================================================================
    s14 = prs.slides.add_slide(blank)
    add_header(s14, 14, "GOVERNANCE, COMPLIANCE & VISION", "Quản trị Rủi ro Giảm 83,3% (17,1 → 2,9) & Nền tảng Tuân thủ Pháp lý 2026", "Kết hợp kiểm soát kỹ thuật (Citation Lock, RBAC, 0-AGPL) với trách nhiệm phê duyệt con người (Human-in-the-loop)")

    # Top-Left: Risk Reduction Dumbbell Chart
    add_rect(s14, 0.55, 1.32, 6.62, 3.50, C_WHITE, border_color=C_BORDER)
    s14.shapes.add_picture(str(risk_chart), Inches(0.64), Inches(1.40), width=Inches(6.44))

    # Top-Right: 3 Stacked Trust Pillar Cards
    pillars = [
        ("1. Khung Pháp lý Đấu thầu & PII 2026", C_BLUE,
         "Luật 22/2023 (Đ44), NĐ 214/2025 & TT 79/2025/TT-BTC (04/08/2025); Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP (01/01/2026)."),
        ("2. Chủ quyền Dữ liệu & RBAC Ẩn danh", C_TEAL,
         "0 byte ra LLM công cộng nước ngoài · BYOK; chặn Pháp chế xem CCCD & tự ẩn khi đổi vai trò (Pháp chế rà soát trước triển khai thực)."),
        ("3. An toàn AI & 0-AGPL Open-Source", C_GREEN,
         "Citation Lock 3 bước + Cổng Xuất cứng; 100% OSS thương mại sạch: FastAPI (MIT), PG/pgvector, pdfplumber (MIT), pypdf (BSD-3), Playwright (Apache 2.0)."),
    ]
    for i, (pt, pc, pd) in enumerate(pillars):
        y = 1.32 + i * 1.20
        add_rect(s14, 7.38, y, 5.40, 1.10, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s14, 7.38, y, 0.09, 1.10, pc, shape=MSO_SHAPE.RECTANGLE)
        add_text(s14, 7.58, y + 0.08, 5.10, 0.24, pt, size=9.8, bold=True, color=pc)
        add_text(s14, 7.58, y + 0.34, 5.10, 0.70, pd, size=8.6, color=C_TEXT)

    # Bottom: Executive Closing Dark Banner
    add_rect(s14, 0.55, 5.02, 12.23, 1.88, C_DARK, border_color=RGBColor(42, 86, 134), border_pt=1.0, radius=0.05)
    add_rect(s14, 0.55, 5.02, 0.14, 1.88, C_SKY, shape=MSO_SHAPE.RECTANGLE)
    add_text(s14, 0.90, 5.18, 11.6, 0.44, "AegisBid OS — Sovereign Intelligence, NOW!", size=23, bold=True, color=C_SKY)
    add_text(s14, 0.90, 5.66, 11.6, 0.62, "Biến quy trình đấu thầu thủ công đầy rủi ro thành lợi thế cạnh tranh có chủ quyền cho 220.360 doanh nghiệp Việt Nam — sẵn sàng đồng hành cùng VNPT AI, VNPT Cloud và G-AsiaPacific từ Vòng 2 MVP.", size=11.8, color=C_WHITE)
    add_text(s14, 0.90, 6.38, 11.6, 0.34, "Đội thi Hustler: Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ   |   Proposal VN & EN (14 trang) · Excel Model (6 sheet) · Focus UX Prototype", size=9.6, bold=True, color=RGBColor(153, 246, 228))

    prs.save(OUT_PPTX)
    print(f"Successfully generated v4.0 Deck: {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes, {len(prs.slides)} slides)")


if __name__ == "__main__":
    main()
