"""Builds a 12-slide widescreen Executive Pitch Deck (.pptx) for AegisBid OS (Round 1 Submission)."""
from pathlib import Path
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
SHOT_DIR = ROOT / "assets" / "screenshots"
CHART_DIR = ROOT / "assets" / "charts"
OUT_DIR = ROOT / "submission_round1"
CHART_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = OUT_DIR / "03_AegisBid_OS_Executive_Deck.pptx"

# Sovereign Enterprise Color Palette
C_NAVY = RGBColor(10, 37, 64)
C_DARK = RGBColor(7, 25, 47)
C_BLUE = RGBColor(0, 82, 204)
C_SKY = RGBColor(56, 189, 248)
C_TEAL = RGBColor(13, 122, 111)
C_TEAL_BG = RGBColor(230, 246, 244)
C_BLUE_BG = RGBColor(232, 241, 255)
C_SLATE_BG = RGBColor(244, 246, 249)
C_WHITE = RGBColor(255, 255, 255)
C_TEXT = RGBColor(15, 23, 42)
C_MUTED = RGBColor(71, 85, 105)
C_BORDER = RGBColor(203, 213, 225)
C_GREEN = RGBColor(4, 120, 87)
C_GREEN_BG = RGBColor(236, 253, 245)
C_RED = RGBColor(185, 28, 28)
C_RED_BG = RGBColor(254, 242, 242)
C_AMBER = RGBColor(180, 83, 9)
C_AMBER_BG = RGBColor(255, 251, 235)

FONT = "Segoe UI"


def generate_arr_chart() -> Path:
    path = CHART_DIR / "arr_growth.png"
    fig, ax = plt.subplots(figsize=(5.4, 3.1), dpi=220)
    years = ["Year 1\n(2027 · 80 DN)", "Year 2\n(2028 · 260 DN)", "Year 3\n(2029 · 650 DN)"]
    vals = [6.05, 21.23, 56.51]
    colors = ["#3b82f6", "#0052cc", "#0d7a6f"]
    bars = ax.bar(years, vals, color=colors, width=0.52, edgecolor="none")
    ax.set_title("3-Year ARR Trajectory (Tỷ VNĐ)", fontsize=11, fontweight="bold", color="#0a2540", pad=10)
    ax.set_ylim(0, 68)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#cbd5e1")
    ax.spines["bottom"].set_color("#cbd5e1")
    ax.tick_params(colors="#334155", labelsize=9)
    ax.yaxis.grid(True, linestyle="--", alpha=0.4, color="#cbd5e1")
    ax.set_axisbelow(True)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 2.0, f"{v:.2f} Tỷ", ha="center", va="bottom", fontsize=10, fontweight="bold", color="#0a2540")
    plt.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)
    return path


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    sh = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_color
    if border_color:
        sh.line.color.rgb = border_color
        sh.line.width = Pt(border_pt)
    else:
        sh.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = 0.04
    return sh


def add_text(slide, x, y, w, h, text, size=12, bold=False, color=C_TEXT, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb


def add_bullets(slide, x, y, w, h, items, size=11, color=C_TEXT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.02)
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(6)
        r1 = p.add_run()
        r1.text = f"▸ {lead}: " if lead else "▸ "
        r1.font.name = FONT
        r1.font.size = Pt(size)
        r1.font.bold = True
        r1.font.color.rgb = C_NAVY
        r2 = p.add_run()
        r2.text = body
        r2.font.name = FONT
        r2.font.size = Pt(size)
        r2.font.color.rgb = color
    return tb


def add_header(slide, slide_num, eyebrow, title, subtitle=""):
    set_bg(slide, C_WHITE)
    add_rect(slide, 0, 0, 13.333, 0.08, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
    add_text(slide, 0.55, 0.22, 9.5, 0.26, eyebrow.upper(), size=9, bold=True, color=C_BLUE)
    add_text(slide, 0.55, 0.46, 11.8, 0.45, title, size=22, bold=True, color=C_NAVY)
    if subtitle:
        add_text(slide, 0.55, 0.90, 11.8, 0.32, subtitle, size=11, color=C_MUTED)
    # Footer
    add_rect(slide, 0.55, 7.05, 12.23, 0.015, C_BORDER, shape=MSO_SHAPE.RECTANGLE)
    add_text(slide, 0.55, 7.12, 8.5, 0.28, "AegisBid OS  |  VNPT AI Hackathon 2026 – Sovereign Intelligence, NOW! (Track 1 · Topic 06)", size=8.5, color=C_MUTED)
    add_text(slide, 11.4, 7.12, 1.38, 0.28, f"{slide_num:02d} / 12", size=8.5, bold=True, color=C_NAVY, align=PP_ALIGN.RIGHT)


def style_table_cell(cell, text, size=9.5, bold=False, color=C_TEXT, fill=None, align=PP_ALIGN.LEFT):
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.08)
    cell.margin_right = Inches(0.08)
    cell.margin_top = Inches(0.04)
    cell.margin_bottom = Inches(0.04)
    if fill:
        cell.fill.solid()
        cell.fill.fore_color.rgb = fill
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


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==================== SLIDE 1: COVER ====================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_NAVY)
    add_rect(s1, 0, 0, 0.22, 7.5, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
    add_rect(s1, 0.85, 0.72, 6.2, 0.36, C_TEAL, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s1, 0.95, 0.76, 6.0, 0.28, "VNPT AI HACKATHON 2026 · TRACK 1 – THE DREAMER · TOPIC 06", size=9.5, bold=True, color=C_WHITE)

    add_text(s1, 0.85, 1.38, 11.5, 0.95, "AegisBid OS", size=48, bold=True, color=C_WHITE)
    add_text(s1, 0.85, 2.32, 11.4, 0.80, "Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI\nSovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS", size=17, bold=False, color=C_SKY)

    add_rect(s1, 0.85, 3.32, 0.07, 0.88, C_SKY, shape=MSO_SHAPE.RECTANGLE)
    add_text(s1, 1.08, 3.30, 11.2, 0.95, "Giải pháp AI cho Chủ đề 06 (Giải thưởng riêng G-AsiaPacific): Tăng 1,5x–2,0x số gói thầu chất lượng & tối đa hóa tỷ lệ thắng thầu mà không tăng nhân sự — giữ 100% bí mật đơn giá và hồ sơ năng lực trên hạ tầng VNPT Cloud & AWS Private VPC.", size=12.5, color=RGBColor(226, 232, 240))

    kpis = [
        ("1,5x – 2,0x", "Mục tiêu 48 → 72–96 hồ sơ/năm\ntrên cùng quỹ giờ 2.496h"),
        ("72% – 89%", "Khác biệt ngay trên 9 tính năng\nlõi thuần đấu thầu (>30%)"),
        ("5 VNPT AI", "P0: SmartReader, SmartBot+\nP1: Voice, eKYC, SmartUX"),
        ("10,6x – 18,8x", "Lợi ích ròng/phí dự phóng\n(0% tính trùng · 0,6–1,0 th)"),
    ]
    for i, (val, lbl) in enumerate(kpis):
        x = 0.85 + i * 2.98
        add_rect(s1, x, 4.62, 2.78, 1.32, RGBColor(19, 54, 92), border_color=RGBColor(56, 112, 168))
        add_text(s1, x + 0.16, 4.78, 2.46, 0.45, val, size=22, bold=True, color=C_SKY)
        add_text(s1, x + 0.16, 5.26, 2.46, 0.58, lbl, size=10, color=RGBColor(203, 213, 225))

    add_text(s1, 0.85, 6.45, 11.6, 0.55, "Đội thi Hustler: Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ\nBộ hồ sơ Song ngữ: Proposal VN · Proposal EN · Executive Deck · Excel Model (.xlsx)  |  12/2026", size=10, color=RGBColor(148, 163, 184))

    # ==================== SLIDE 2: PROBLEM ====================
    s2 = prs.slides.add_slide(blank)
    add_header(s2, 2, "01 · Problem & Urgency (Tiêu chí 1.1 – 1.3)", "Thị trường 1,435 triệu tỷ VNĐ đang nghẽn vì quy trình thủ công & lỗi loại trực tiếp", "Số liệu chính thức Hệ thống mạng đấu thầu quốc gia (e-GP 2025) & Bộ TT&TT")

    stats = [
        ("99,99%", "Đấu thầu qua mạng (2025)\n106.113 gói e-GP (~1,2 triệu tỷ)"),
        ("220.360", "Nhà thầu tranh đấu\nCạnh tranh tăng 2,29 → 2,78/gói"),
        ("3 – 10 ngày", "Thời gian lập 1 E-HSDT (~52h)\nĐội 3–4 người chỉ kham 3–5 gói/tháng"),
        ("20% – 50%+", "Tỷ lệ loại ở vòng kỹ thuật\nở các gói thiết bị / CNTT phức tạp"),
    ]
    for i, (v, l) in enumerate(stats):
        x = 0.55 + i * 3.1
        add_rect(s2, x, 1.38, 2.92, 1.35, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s2, x, 1.38, 2.92, 0.08, C_BLUE, shape=MSO_SHAPE.RECTANGLE)
        add_text(s2, x + 0.14, 1.54, 2.64, 0.48, v, size=24, bold=True, color=C_NAVY)
        add_text(s2, x + 0.14, 2.04, 2.64, 0.60, l, size=9.8, color=C_MUTED)

    add_rect(s2, 0.55, 2.98, 6.0, 3.85, C_RED_BG, border_color=RGBColor(254, 202, 202))
    add_text(s2, 0.75, 3.12, 5.6, 0.35, "4 Nút thắt dưới Luật 22/2023 · NĐ 214/2025 · TT 79/2025/TT-BTC", size=12.5, bold=True, color=C_RED)
    add_bullets(s2, 0.75, 3.55, 5.6, 3.15, [
        ("Chết từ vòng gửi xe", "Lệch Webform↔PDF, bảo lãnh thiếu ngày, hợp đồng ngoài khung 36 tháng, nhân sự chủ chốt trùng lịch đa gói."),
        ("Dấu hiệu hạn chế & Phụ lục sửa đổi", "Phụ lục scan dễ ẩn điều khoản hạn chế; khi có Phụ lục sửa đổi E-HSMT phải rà lại hàng trăm trang."),
        ("Tranh chấp chuyên gia giữa 2 gói GO", "Thị trường 75.500+ DN công nghệ số (nhóm SI/Cloud thường khan hiếm SA): gặp 2 cơ hội tốt cùng lúc dễ trùng lịch KTS trưởng."),
        ("Rủi ro AI công cộng nước ngoài", "Bịa thông số rủi ro xử lý gian lận thầu; gửi CCCD ra nước ngoài tạo rủi ro lớn dưới Luật 91/2025 & NĐ 356/2025 (thay NĐ 13 từ 01/01/2026)."),
    ], size=10.4)

    add_rect(s2, 6.78, 2.98, 6.0, 3.85, C_TEAL_BG, border_color=RGBColor(153, 246, 228))
    add_text(s2, 6.98, 3.12, 5.6, 0.35, "Tại sao là 'Sovereign Intelligence, NOW!'?", size=13, bold=True, color=C_TEAL)
    add_bullets(s2, 6.98, 3.55, 5.6, 3.15, [
        ("Bí mật kinh doanh tuyệt đối", "Đơn giá bỏ thầu, BCTC và hợp đồng khách hàng không thể đẩy lên LLM public ở nước ngoài."),
        ("Khoảng trống thị trường rõ rệt", "DauThau.info chỉ săn tin đầu phễu; AutogenAI/Sweetspot đắt & không cập nhật TT 79/2025/TT-BTC."),
        ("Beachhead ICP hoàn hảo", "Khởi đầu từ DN CNTT / SI / Cloud (nỗi đau trực tiếp của VNPT & G-AsiaPacific) trước khi mở rộng ra 220.360 nhà thầu."),
        ("Mục tiêu công suất đo được", "Tăng 1,5x–2,0x (48 → 72–96 hồ sơ/năm) trên cùng quỹ giờ 2.496h/năm, giảm 50%–60% giờ công/hồ sơ."),
    ], size=10.4)

    # ==================== SLIDE 3: SOLUTION 4 MODULES ====================
    s3 = prs.slides.add_slide(blank)
    add_header(s3, 3, "02 · Solution Overview (Tiêu chí 2.1 & 5.1)", "AegisBid OS: 4 Module Có Chủ quyền Khép kín Toàn bộ Quy trình Đấu thầu", "Chuyển hóa từ quy trình rời rạc 5–7 ngày sang Hệ điều hành Kiểm toán & Soạn thảo Phản biện")

    mods = [
        ("MODULE 01", "Sovereign Capability Vault", "VNPT SmartReader + eKYC (Chuyên gia)", C_TEAL,
         ["Số hóa HĐ tương tự, BCTC, Datasheet Cloud & lịch nhân sự.",
          "VNPT eKYC xác thực chuyên gia thuê ngoài & đối tác liên danh.",
          "Ẩn danh PII theo RBAC (001090***825) bám Luật 91/2025 & NĐ 356/2025.",
          "100% nội địa trên VNPT Cloud / AWS Private VPC."]),
        ("MODULE 02", "Batch Triage & Addendum Diff", "SmartReader + SmartBot+ TT 79/2025", C_BLUE,
         ["Batch Triage tính động + Điều phối 2 gói GO tranh 1 KTS.",
          "Theo dõi tác động Phụ lục sửa đổi v1.0→v1.1 (rà đúng 2/7 dòng).",
          "Rà soát dấu hiệu hạn chế theo Điều 44 Luật 22/2023 & TT 79/2025.",
          "Dự thảo Công văn đề nghị làm rõ mời Pháp chế đối chiếu."]),
        ("MODULE 03", "Citation-Lock & War-Room", "VNPT SmartBot+ + VNPT SmartVoice", C_NAVY,
         ["Soạn Bảng Đáp ứng Kỹ thuật & nháp E-HSDT tự động.",
          "Bắt buộc gắn thẻ nguồn [Source#Page] chống bịa 100%.",
          "Thiếu chứng từ -> khóa cứng [MISSING EVIDENCE].",
          "SmartVoice STT tóm tắt họp Go/No-Go & trích Action."]),
        ("MODULE 04", "Adversarial 3-Agent Audit", "Hybrid Rule Engine + LLM + SmartUX", C_RED,
         ["Giả lập Tổ Chuyên gia chấm thầu 3 góc nhìn phản biện.",
          "Rule Engine kiểm độc lập Webform↔PDF, mốc 36 tháng, bảo lãnh (<50Tr mẫu).",
          "Bắt trùng lịch nhân sự & tách Cổng Đủ Điều Kiện Xuất khỏi điểm rà soát.",
          "SmartUX thích ứng hành vi + RBAC cho Exec / SA / Pháp chế."]),
    ]
    for i, (tag, name, apis, clr, pts) in enumerate(mods):
        x = 0.55 + i * 3.12
        add_rect(s3, x, 1.48, 2.94, 5.25, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s3, x, 1.48, 2.94, 0.10, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s3, x + 0.14, 1.66, 2.66, 0.25, tag, size=9, bold=True, color=clr)
        add_text(s3, x + 0.14, 1.92, 2.66, 0.42, name, size=14, bold=True, color=C_NAVY)
        add_rect(s3, x + 0.14, 2.40, 2.66, 0.34, C_WHITE, border_color=C_BORDER)
        add_text(s3, x + 0.18, 2.44, 2.58, 0.26, apis, size=8.5, bold=True, color=C_BLUE, align=PP_ALIGN.CENTER)
        add_bullets(s3, x + 0.12, 2.92, 2.70, 3.65, [("", p) for p in pts], size=10.2)

    # ==================== SLIDE 4: DEMO 1 (BATCH TRIAGE & ADDENDUM DIFF) ====================
    s4 = prs.slides.add_slide(blank)
    add_header(s4, 4, "03 · Prototype Walkthrough (1/3) · Dữ liệu mô phỏng", "Batch Triage + Điều phối 2 Gói GO & Theo dõi Phụ lục Sửa đổi (TT 79/2025)", "Ảnh chụp thực tế Prototype v3.1 (17/17 test v3 · 32/32 cổng xuất): tách dữ liệu theo từng gói & tính theo đầu vào")

    s4.shapes.add_picture(str(SHOT_DIR / "00_batch_opportunity_triage.png"), Inches(0.55), Inches(1.38), width=Inches(6.0))
    s4.shapes.add_picture(str(SHOT_DIR / "02_shredder_trap_radar.png"), Inches(6.78), Inches(1.38), width=Inches(6.0))
    add_rect(s4, 0.55, 5.28, 6.0, 1.55, C_BLUE_BG, border_color=RGBColor(147, 197, 253))
    add_text(s4, 0.72, 5.38, 5.66, 1.35, "1. Batch Triage & Điều phối 2 gói GO dùng 2 KTS tách biệt:\n• Tự xếp hạng, tính tổng GO động (70,5 Tỷ), tách 1 RISK vs 1 NO-GO.\n• Gói Đồng Nai giữ KTS Phạm Q. B.; gói Cần Thơ nhận Trần Q. T. (eKYC).\n• Đồng bộ Gap gói 74% SOC (31,5 Tỷ — thiếu HĐ ≥ 15 Tỷ / liên danh).", size=10, color=C_NAVY)
    add_rect(s4, 6.78, 5.28, 6.0, 1.55, C_RED_BG, border_color=RGBColor(254, 202, 202))
    add_text(s4, 6.95, 5.38, 5.66, 1.35, "2. Shredder, Rà soát TT 79/2025 & Phụ lục Sửa đổi (v1.0 → v1.1):\n• Khoanh đúng 2/7 dòng đổi (KT-11 chuyển chờ kiểm lại SLA 99,98% & NL-03).\n• Dẫn chuẩn Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC (hiệu lực 04/08/2025).\n• Dự thảo Công văn trung lập theo đúng mã gói, mời Pháp chế đối chiếu.", size=10, color=C_RED)

    # ==================== SLIDE 5: DEMO 2 (ADVERSARIAL SIMULATOR) ====================
    s5 = prs.slides.add_slide(blank)
    add_header(s5, 5, "04 · Prototype Walkthrough (2/3) — Hard Pass/Fail Gate", "Giả lập Tổ Chấm thầu 3 Agent: Tách Độc Lập Từng Lỗi & Cổng Đủ Điều Kiện Xuất", "Còn dù chỉ 1 lỗi chặn -> khóa xuất & báo 'Chưa thể nộp'; chỉ mở Xuất (.json) khi 0 lỗi chặn")

    s5.shapes.add_picture(str(SHOT_DIR / "04_audit_simulator_redflags.png"), Inches(0.55), Inches(1.38), width=Inches(6.0))
    s5.shapes.add_picture(str(SHOT_DIR / "04b_audit_simulator_resolved.png"), Inches(6.78), Inches(1.38), width=Inches(6.0))
    add_rect(s5, 0.55, 5.28, 6.0, 1.55, C_RED_BG, border_color=RGBColor(254, 202, 202))
    add_text(s5, 0.72, 5.38, 5.66, 1.35, "CÒN LỖI CHẶN — CỔNG XUẤT KHÓA (32/32 trạng thái, điểm rà soát 68%):\n• Tách dữ liệu độc lập Đồng Nai (48,5T) & Cần Thơ (22T); NL-03 kiểm cả ngày & giá trị.\n• Agent 1 tách 2 lỗi độc lập: 1A Bảo lãnh 138<150d · 1B Webform 48,12↔PDF 48,135T.\n• Agent 3: Tệp tải ngoài chờ đối chiếu OCR, không tự bịa trích dẫn datasheet.", size=10, color=C_RED)
    add_rect(s5, 6.78, 5.28, 6.0, 1.55, C_GREEN_BG, border_color=RGBColor(167, 243, 208))
    add_text(s5, 6.95, 5.38, 5.66, 1.35, "0 LỖI CHẶN — ĐỦ ĐIỀU KIỆN XUẤT BẢN NHÁP (97% rà soát):\n• Đóng đủ cả 4 mục Pass/Fail (gồm NL-03 2/2 HĐ ≥ 24,25 Tỷ trong 36 tháng).\n• Đồng bộ 100% trạng thái sang Ma trận (Shredder), Tổng quan & Batch.\n• Tải xuống tệp Báo cáo Kiểm toán (.json) tách biệt theo từng mã gói.", size=10, color=C_GREEN)

    # ==================== SLIDE 6: DEMO 3 (DRAFTING & VAULT) ====================
    s6 = prs.slides.add_slide(blank)
    add_header(s6, 6, "05 · Prototype Walkthrough (3/3) · Dữ liệu mô phỏng", "Soạn thảo Citation-Lock, War-Room & Sovereign Vault (NĐ 356/2025)", "Tách bạch chọn tệp ngoài khỏi xác minh nguồn và kiểm soát ẩn danh PII theo RBAC")

    s6.shapes.add_picture(str(SHOT_DIR / "03_drafting_warroom.png"), Inches(0.55), Inches(1.38), width=Inches(6.0))
    s6.shapes.add_picture(str(SHOT_DIR / "05_sovereign_vault_ekyc.png"), Inches(6.78), Inches(1.38), width=Inches(6.0))
    add_rect(s6, 0.55, 5.28, 6.0, 1.55, C_SLATE_BG, border_color=C_BORDER)
    add_text(s6, 0.72, 5.38, 5.66, 1.35, "3. Citation-Locked Drafting & SmartVoice War-Room:\n• Mọi thông số gắn thẻ [Vault:File#Page]; KT-11 báo chờ kiểm lại theo v1.1.\n• Chọn tệp ngoài (VD ảnh PNG) chuyển 'Chờ đối chiếu', không tự bịa nguồn.\n• SmartVoice STT tóm tắt họp & đẩy 3 Action Items vào Matrix.", size=10, color=C_NAVY)
    add_rect(s6, 6.78, 5.28, 6.0, 1.55, C_TEAL_BG, border_color=RGBColor(153, 246, 228))
    add_text(s6, 6.95, 5.38, 5.66, 1.35, "4. Sovereign Vault: Kiểm toán Ngày & Giá trị NL-03 + RBAC NĐ 356/2025:\n• Rule Engine kiểm cả mốc 36 tháng (08/01/2024) & ngưỡng ≥ 24,25 Tỷ.\n• VNPT eKYC xác thực chuyên gia liên danh; chặn Pháp chế xem CCCD & tự ẩn khi đổi vai trò.", size=10, color=C_TEAL)

    # ==================== SLIDE 7: ARCHITECTURE & VNPT AI ====================
    s7 = prs.slides.add_slide(blank)
    add_header(s7, 7, "06 · AI Methodology & Architecture (Tiêu chí 4.1 – 4.3 & 5.2)", "Kiến trúc Hybrid Neuro-Symbolic trên 5 dịch vụ VNPT AI & Hạ tầng Chủ quyền Kép", "Không lạm dụng LLM cho toán/ngày tháng — tách riêng Deterministic Rule Engine đạt 100% chính xác")

    layers = [
        (1.38, 0.78, C_BLUE_BG, C_BLUE, "TẦNG 1 · GIAO DIỆN THÍCH ỨNG HÀNH VI + RBAC (VNPT SmartUX SDK · Next.js/React)",
         "Executive (Go/No-Go · Audio Brief 90s)   |   Bid Manager / SA (Batch Triage · Citation Drafting)   |   Pháp chế (Trap Radar · Webform Audit)"),
        (2.26, 0.56, C_NAVY, C_NAVY, "TẦNG 2 · CỔNG BẢO MẬT & QUYỀN RIÊNG TƯ (RBAC · PII Masking Luật 91/2025 & NĐ 356/2025 · SHA-256 Audit)", ""),
        (2.94, 1.32, C_SLATE_BG, C_NAVY, "TẦNG 3 · LÕI ĐIỀU PHỐI LAI (HYBRID NEURO-SYMBOLIC ENGINE — FastAPI · P0)",
         "• Deterministic Rule Engine (Python — Kiểm chứng 100%): Webform↔PDF độc lập, mốc 36 tháng sát biên, bảo lãnh (<50Tr mẫu) & liên danh, Phụ lục diff.\n• Adversarial 3-Agent Panel: Tách cứng Cổng Đủ Điều Kiện Xuất (Luật 22/2023 & TT 79/2025/TT-BTC · Năng lực/eKYC Liên danh · Citation Lock).\n• Citation-Lock Guardrail: Bắt buộc chọn tệp/nguồn [Source#Page], khóa cứng [MISSING EVIDENCE] (Mục tiêu Unsupported Claim < 1%)."),
        (4.38, 1.12, C_BLUE_BG, C_BLUE, "TẦNG 4 · 5 DỊCH VỤ CỐT LÕI VNPT AI (P0: SmartReader, SmartBot+ | P1: SmartVoice, eKYC, SmartUX)",
         "SmartReader (OCR Scan/Bảng)  ·  SmartBot+ (Versioned Legal TT 79/2025 & Vault RAG)  ·  SmartVoice (STT/TTS)  ·  VNPT eKYC (Chuyên gia/Liên danh)  ·  SmartUX"),
        (5.62, 1.18, C_TEAL_BG, C_TEAL, "TẦNG 5 · HẠ TẦNG CÓ CHỦ QUYỀN KÉP (DUAL-SOVEREIGN DEPLOYMENT · PostgreSQL/pgvector · BYOK)",
         "VNPT Cloud Private Region (ISO 27001/27017 · ATTT Cấp độ 3 · Chính phủ/Viễn thông)   ⟷   AWS Private VPC – G-AsiaPacific (AWS Well-Architected · DN CNTT/SI/BFSI)"),
    ]
    for y, h, bg, bdr, title, desc in layers:
        add_rect(s7, 0.55, y, 12.23, h, bg, border_color=bdr, border_pt=1.2)
        t_clr = C_WHITE if bg == C_NAVY else bdr
        add_text(s7, 0.75, y + 0.08, 11.8, 0.30, title, size=10.5, bold=True, color=t_clr)
        if desc:
            add_text(s7, 0.75, y + 0.36, 11.8, h - 0.40, desc, size=9.8, color=C_TEXT)

    # ==================== SLIDE 8: COMPETITIVE MATRIX ≥ 30% ====================
    s8 = prs.slides.add_slide(blank)
    add_header(s8, 8, "07 · Innovation & Differentiation (Tiêu chí 3.1 – 3.2)", "Khác biệt 72,2% – 88,9% Ngay Trên 9 Tính Năng Lõi Thuần Đấu Thầu (>30%)", "Kiểm chứng độ nhạy chống cherry-picking (loại trừ eKYC, SmartVoice, SmartUX) tại Sheet 3 Excel")

    tbl_shape = s8.shapes.add_table(9, 6, Inches(0.55), Inches(1.38), Inches(12.23), Inches(4.55))
    tbl = tbl_shape.table
    col_ws = [4.93, 1.46, 1.46, 1.46, 1.46, 1.46]
    for idx, w in enumerate(col_ws):
        tbl.columns[idx].width = Inches(w)

    headers = ["Nhóm Tính năng Cốt lõi (Sheet 3 Excel)", "AegisBid OS", "DauThau.info", "AutogenAI", "Sweetspot", "ChatGPT"]
    for c_i, h in enumerate(headers):
        style_table_cell(tbl.cell(0, c_i), h, size=9.5, bold=True, color=C_WHITE, fill=C_NAVY, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT)

    comp_rows = [
        ("1. OCR E-HSMT PDF scan + Batch Triage & Điều phối 2 gói GO", "Đầy đủ (1.0)", "Sơ bộ (0.25)", "Một phần (0.5)", "Khá (0.75)", "Sơ bộ (0.25)"),
        ("2. Rà soát Đ44 Luật 22/2023 & TT 79/2025 + Phụ lục sửa đổi Diff", "Đầy đủ (1.0)", "Sơ bộ (0.25)", "Không (0.0)", "Không (0.0)", "Sơ bộ (0.25)"),
        ("3. Citation-Locked Drafting (0% bịa nguồn) & Sovereign Vault", "Đầy đủ (1.0)", "Không (0.0)", "Chỉ text (0.5)", "Một phần (0.5)", "Không (0.0)"),
        ("4. Giả lập 3 Agent + Cổng xuất tách rời + Rule Webform↔PDF", "Đầy đủ (1.0)", "Không (0.0)", "Sơ bộ (0.25)", "Sơ bộ (0.25)", "Không (0.0)"),
        ("5. Xung đột Lịch Nhân sự đa gói ('đeo nhiều tròng') + VN Cloud", "Đầy đủ (1.0)", "VN Cloud (0.5)", "Không (0.0)", "Không (0.0)", "Không (0.0)"),
        ("6. [Hệ sinh thái P1] eKYC Chuyên gia + SmartVoice + SmartUX", "Đầy đủ (1.0)", "Sơ bộ (0.17)", "Sơ bộ (0.17)", "Sơ bộ (0.17)", "Sơ bộ (0.17)"),
        ("TỔNG 12 TÍNH NĂNG (ĐẦY ĐỦ) — KHÁC BIỆT AEGISBID OS", "12,0 (100%)", "2,5 (+79,2%)", "3,0 (+75,0%)", "3,0 (+75,0%)", "1,5 (+87,5%)"),
        ("CHỈ XÉT 9 TÍNH NĂNG LÕI THUẦN ĐẤU THẦU (CHỐNG CHERRY-PICK)", "9,0 (CHUẨN)", "2,0 (+77,8%)", "2,5 (+72,2%)", "2,5 (+72,2%)", "1,0 (+88,9%)"),
    ]
    for r_i, rdata in enumerate(comp_rows, start=1):
        is_sum = r_i >= 7
        for c_i, val in enumerate(rdata):
            fill = C_GREEN_BG if (r_i == 8 or (c_i == 1 and r_i < 7)) else (C_SLATE_BG if r_i == 7 else (C_WHITE if r_i % 2 else C_SLATE_BG))
            clr = C_GREEN if (r_i == 8 or c_i == 1) else (C_RED if "Không (0.0)" in val else C_TEXT)
            style_table_cell(tbl.cell(r_i, c_i), val, size=9.2, bold=(is_sum or c_i == 1), color=clr, fill=fill, align=PP_ALIGN.CENTER if c_i else PP_ALIGN.LEFT)

    add_rect(s8, 0.55, 6.10, 12.23, 0.78, C_TEAL_BG, border_color=RGBColor(153, 246, 228))
    add_text(s8, 0.75, 6.18, 11.8, 0.62, "Điểm khác biệt cấu trúc: DauThau.info thắng ở săn tin đầu phễu, AutogenAI thắng ở RFP tiếng Anh — AegisBid OS sở hữu khoảng trống xanh tại Việt Nam: Kiểm toán phản biện chuẩn Luật 22/2023 + Xung đột nhân sự eKYC + Soạn thảo Citation-Lock Có Chủ quyền.", size=10.5, bold=True, color=C_NAVY)

    # ==================== SLIDE 9: TAM SAM SOM ====================
    s9 = prs.slides.add_slide(blank)
    add_header(s9, 9, "08 · Market Potential (Tiêu chí 2.2)", "Quy mô Thị trường TAM – SAM – SOM & Lộ trình Tăng trưởng ARR 3 Năm", "Tính toán Bottom-up bằng công thức động từ số liệu e-GP 2025 & Bộ TT&TT (Sheet 1 Excel)")

    tiers = [
        ("TAM · Toàn bộ Nhà thầu e-GP Việt Nam", "5.288,6 Tỷ VNĐ / năm (~$208,2M)", "220.360 nhà thầu đăng ký e-GP (2025) × 24 Tr VNĐ/năm (giá bảo thủ đại trà SME)", C_NAVY),
        ("SAM · DN Công nghệ số & SI đấu thầu tích cực", "1.027,4 Tỷ VNĐ / năm (~$40,4M)", "13.590 DN (18% của 75.500 DN công nghệ số 2025) × Blended ARPA 75,6 Tr/năm", C_BLUE),
        ("SOM Năm 3 (2029) · Mục tiêu 4,78% SAM", "56,51 Tỷ VNĐ ARR (~$2,22M)", "650 DN trả phí (Starter 3Tr / Pro 6Tr / Enterprise VPC 15Tr/tháng)", C_TEAL),
    ]
    for i, (t, v, d, clr) in enumerate(tiers):
        y = 1.45 + i * 1.78
        add_rect(s9, 0.55, y, 6.25, 1.56, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s9, 0.55, y, 0.14, 1.56, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s9, 0.85, y + 0.14, 5.75, 0.30, t, size=11, bold=True, color=clr)
        add_text(s9, 0.85, y + 0.48, 5.75, 0.42, v, size=20, bold=True, color=C_NAVY)
        add_text(s9, 0.85, y + 0.96, 5.75, 0.50, d, size=9.8, color=C_MUTED)

    chart_path = generate_arr_chart()
    add_rect(s9, 7.05, 1.45, 5.73, 5.12, C_WHITE, border_color=C_BORDER)
    s9.shapes.add_picture(str(chart_path), Inches(7.18), Inches(1.58), width=Inches(5.48))
    add_text(s9, 7.25, 4.92, 5.35, 1.55, "Động lực đạt 650 khách hàng trong 36 tháng:\n• Y1 (80 DN): Co-sell cùng VNPT Cloud & G-AsiaPacific.\n• Y2 (260 DN): Mở rộng Thiết bị y tế & Xây lắp qua kênh VNPT-CA.\n• Y3 (650 DN): Enterprise VPC + Mạng lưới tư vấn đấu thầu.", size=10.2, color=C_TEXT)

    # ==================== SLIDE 10: CAPACITY, IMPACT (0% DOUBLE-COUNT) & GTM ====================
    s10 = prs.slides.add_slide(blank)
    add_header(s10, 10, "09 · Capacity, Modeled Impact & GTM (Tiêu chí 2.3 & 3.3)", "Công suất 48 → 72–96 hồ sơ/năm (0% Tính trùng) · Lợi ích ròng/phí 10,6x–18,8x", "Dự phóng theo giả định mô phỏng (Sheet 2 Excel) — chưa xác nhận bằng thử nghiệm khách hàng hay hóa đơn thực")

    add_rect(s10, 0.55, 1.45, 6.0, 3.25, C_GREEN_BG, border_color=RGBColor(167, 243, 208))
    add_text(s10, 0.75, 1.58, 5.6, 0.34, "Công suất Giờ công & Lợi ích Dự phóng (Pro: 72 Tr/năm)", size=13, bold=True, color=C_GREEN)
    add_bullets(s10, 0.75, 2.02, 5.6, 2.55, [
        ("Nền công suất 2.496h/năm (48 × 52h)", "Thận trọng: 72 gói × 26h = 1.872h (dư thực 624h) · Mục tiêu: 96 gói × 20,8h = 1.996,8h (dư thực 499,2h)."),
        ("0% tính trùng giờ công", "Chỉ định giá phần giờ DƯ THỰC (280,8 / 224,6 Tr) + 15% lợi nhuận gói thắng mới (553 / 1.198 Tr)."),
        ("Tỷ lệ Lợi ích Ròng / Phí thuê bao", "10,6x (thận trọng) – 18,8x (mục tiêu) · Hoàn vốn dự phóng theo lợi ích quy đổi: 0,6 – 1,0 tháng."),
        ("Kiểm tra chặt (định giá giờ dư = 0đ)", "Chỉ riêng lợi nhuận mới vẫn đạt 6,7x – 15,6x phí thuê bao."),
    ], size=10.1)

    add_rect(s10, 6.78, 1.45, 6.0, 3.25, C_BLUE_BG, border_color=RGBColor(147, 197, 253))
    add_text(s10, 6.98, 1.58, 5.6, 0.34, "Unit Economics Ước tính & Độ nhạy Sản lượng", size=13, bold=True, color=C_BLUE)
    add_bullets(s10, 6.98, 2.02, 5.6, 2.55, [
        ("COGS ước tính: ~189.400 VNĐ / gói 186 trang", "SmartReader (70k) + SmartBot+ (54k) + SmartVoice (20,4k) + eKYC (20k) + Cloud (25k)."),
        ("Độ nhạy Biên gộp (gói Pro 6 Tr/tháng)", "6 gói/tháng: 81,06% · 8 gói/tháng: 74,75% · 10 gói/tháng (tải cao): 68,43%."),
        ("Tối ưu Token nhờ Rule Engine", "Toàn bộ kiểm tra 36 tháng, bảo lãnh, Webform↔PDF chạy Python (0đ token)."),
        ("Mức giá dự kiến", "Starter 3Tr · Pro 6Tr · Enterprise VPC 15Tr VNĐ/tháng."),
    ], size=10.1)

    add_rect(s10, 0.55, 4.92, 12.23, 1.92, C_SLATE_BG, border_color=C_BORDER)
    add_text(s10, 0.75, 5.04, 11.8, 0.32, "Chiến lược Go-to-Market 3 Giai đoạn (Tận dụng đòn bẩy Hệ sinh thái VNPT & G-AsiaPacific)", size=12, bold=True, color=C_NAVY)
    gtm = [
        ("Q1–Q2/2027 · Co-sell Beachhead", "Pilot & đồng bán cùng VNPT Cloud & G-AsiaPacific tới khách hàng CNTT/SI/AWS -> 80 DN trả phí Y1."),
        ("Q3/2027–2028 · PLG + VNPT-CA", "Mồi thu hút 'Quét bẫy E-HSMT miễn phí' + phân phối qua kênh đại lý chữ ký số VNPT-CA -> 260 DN."),
        ("2029 · Platform & Ecosystem", "Mở rộng Live e-GP Sync, vnSocial Competitor Intel & Mạng lưới Ghép Liên danh SME -> 650 DN."),
    ]
    for i, (h, b) in enumerate(gtm):
        x = 0.75 + i * 3.98
        add_rect(s10, x, 5.42, 3.82, 1.26, C_WHITE, border_color=C_BORDER)
        add_text(s10, x + 0.12, 5.50, 3.58, 0.28, h, size=10, bold=True, color=C_BLUE)
        add_text(s10, x + 0.12, 5.80, 3.58, 0.80, b, size=9.3, color=C_TEXT)

    # ==================== SLIDE 11: MVP 4-DAY PLAN & EVAL ====================
    s11 = prs.slides.add_slide(blank)
    add_header(s11, 11, "10 · Round 2 MVP Execution & AI KPIs (Tiêu chí 4.3 & 5.3)", "Kế hoạch MVP 4 Ngày Phân tầng P0 / P1 (29/12 – 02/01) & Kỷ luật 'Not Doing'", "P0 bắt buộc live 100% (SmartReader + SmartBot+ + Rule Engine + 3-Agent + Batch Triage) · P1 tăng cường có fallback (Voice, eKYC, SmartUX)")

    days = [
        ("Ngày 1 (29/12) · P0", "SmartReader OCR + Batch Triage + Versioned Legal KB (Luật 22/2023 & TT 79/2025) trên pgvector."),
        ("Ngày 2 (30/12) · P0", "SmartBot+ (Rà soát Đ44, Citation-Lock, Phụ lục Diff) + Rule Engine Webform↔PDF & mốc 36 tháng."),
        ("Ngày 3 (31/12) · P0/P1", "Hoàn thiện 3-Agent + Cổng xuất tách rời (P0) + nối SmartVoice, eKYC & SmartUX (P1 fallback)."),
        ("Ngày 4 (01–02/01)", "Deploy Cloud (Docker), chạy thử nghiệm đổi chéo 10 hồ sơ ẩn danh, quay Demo & nộp hồ sơ song ngữ."),
    ]
    for i, (d, desc) in enumerate(days):
        x = 0.55 + i * 3.1
        add_rect(s11, x, 1.42, 2.94, 1.62, C_BLUE_BG, border_color=RGBColor(147, 197, 253))
        add_text(s11, x + 0.14, 1.54, 2.66, 0.30, d, size=11, bold=True, color=C_BLUE)
        add_text(s11, x + 0.14, 1.88, 2.66, 1.05, desc, size=9.8, color=C_NAVY)

    add_rect(s11, 0.55, 3.25, 6.0, 3.60, C_SLATE_BG, border_color=C_BORDER)
    add_text(s11, 0.75, 3.38, 5.6, 0.32, "Kế hoạch Kiểm chứng Thực nghiệm Vòng 2 (Sheet 4 Excel)", size=12, bold=True, color=C_NAVY)
    add_bullets(s11, 0.75, 3.78, 5.6, 2.95, [
        ("Phép thử đổi chéo 10 hồ sơ ẩn danh", "Gồm ca đủ, thiếu & sát mốc 36 tháng (07/08/09-01-2024); chia 5+5 đổi chéo đọc tay vs công cụ."),
        ("4 chỉ số công bố đủ 10/10 ca", "Thời gian trung vị, lỗi bắt buộc bỏ sót, cảnh báo nhầm & tỷ lệ mở đúng trang trích dẫn."),
        ("Mục tiêu SmartReader & Citation Lock", "CER ≤ 3% · Table F1 ≥ 90% · Unsupported Claim < 1,0% · Abstention ≥ 95%."),
        ("Deterministic Rule Engine", "100% Precision/Recall trên 50 unit test biên (Pytest)."),
        ("Trung thực khoa học", "Không suy diễn sớm tỷ lệ thắng thầu từ phép thử 10 hồ sơ."),
    ], size=9.9)

    add_rect(s11, 6.78, 3.25, 6.0, 3.60, C_AMBER_BG, border_color=RGBColor(253, 230, 138))
    add_text(s11, 6.98, 3.38, 5.6, 0.32, "Danh sách 'Not Doing' Có chủ đích (Bảo vệ Sprint 4 ngày)", size=12, bold=True, color=C_AMBER)
    add_bullets(s11, 6.98, 3.78, 5.6, 2.95, [
        ("KHÔNG làm live crawler e-GP ở MVP", "Tránh rủi ro đổi DOM/rate-limit; dùng 3–5 gói E-HSMT thật đã tải hợp pháp + upload PDF trực tiếp."),
        ("KHÔNG làm ML dự báo giá bỏ thầu", "Tránh sai số thiếu tập BOQ lịch sử; tập trung bắt lỗi logic & vượt dự toán."),
        ("KHÔNG tự động ký số/nộp e-GP", "Giữ nguyên tắc pháp lý Human-in-the-loop (Đại diện pháp luật phê duyệt)."),
        ("KHÔNG làm sàn ghép liên danh ở MVP", "Tránh bài toán cold-start nhiều bên; đưa vào Roadmap Phase 3."),
    ], size=10.1)

    # ==================== SLIDE 12: RISK, COMPLIANCE & CLOSING ====================
    s12 = prs.slides.add_slide(blank)
    add_header(s12, 12, "11 · Data Governance, Risk & Vision (Tiêu chí 6.1 – 6.2)", "Pháp lý Cập nhật 2026 · RBAC NĐ 356/2025 · Sẵn sàng Kiến tạo AI Có Chủ quyền", "Giảm điểm rủi ro hệ thống 83,3% (từ 17,1/25 xuống 2,9/25) — chi tiết tại Sheet 5 Excel")

    pillars = [
        ("Pháp lý Chuẩn 2025–2026", C_BLUE,
         ["Đấu thầu: Luật 22/2023, NĐ 214/2025 & TT 79/2025/TT-BTC.",
          "Dữ liệu cá nhân: Luật 91/2025 & NĐ 356/2025 (từ 01/01/2026).",
          "Dữ liệu Prototype 100% mô phỏng ẩn danh."]),
        ("Bảo mật & RBAC PII", C_TEAL,
         ["Chặn vai trò Pháp chế xem CCCD & tự ẩn khi đổi vai trò.",
          "0 byte ra LLM công cộng nước ngoài · BYOK.",
          "Đề nghị Pháp chế rà soát đầy đủ trước vận hành thực."]),
        ("An toàn AI & Bản quyền", C_GREEN,
         ["Citation Lock & Cổng xuất tách rời (0 lỗi chặn).",
          "Human-in-the-loop duyệt công văn & ký số.",
          "100% Open-Source MIT / Apache 2.0 minh bạch."]),
    ]
    for i, (t, clr, items) in enumerate(pillars):
        x = 0.55 + i * 4.14
        add_rect(s12, x, 1.48, 3.94, 2.75, C_SLATE_BG, border_color=C_BORDER)
        add_rect(s12, x, 1.48, 3.94, 0.09, clr, shape=MSO_SHAPE.RECTANGLE)
        add_text(s12, x + 0.16, 1.66, 3.62, 0.34, t, size=13, bold=True, color=clr)
        add_bullets(s12, x + 0.14, 2.10, 3.66, 2.0, [("", it) for it in items], size=10.5)

    add_rect(s12, 0.55, 4.52, 12.23, 2.28, C_NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(s12, 0.85, 4.74, 11.6, 0.48, "AegisBid OS — Sovereign Intelligence, NOW!", size=24, bold=True, color=C_SKY)
    add_text(s12, 0.85, 5.26, 11.6, 0.72, "Biến quy trình đấu thầu thủ công đầy rủi ro thành lợi thế cạnh tranh có chủ quyền cho hơn 220.360 doanh nghiệp Việt Nam — khởi đầu cùng VNPT AI, VNPT Cloud và G-AsiaPacific.", size=13, color=C_WHITE)
    add_text(s12, 0.85, 6.12, 11.6, 0.42, "Đội thi Hustler (Thái Trọng Đăng · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ)  |  Proposal VN · Proposal EN · Executive Deck · Excel Model", size=10.5, bold=True, color=RGBColor(153, 246, 228))

    prs.save(OUT_PPTX)
    print(f"Successfully generated: {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
