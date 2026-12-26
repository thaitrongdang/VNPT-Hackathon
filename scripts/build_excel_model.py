"""Generates the CFO-grade, 100% dynamic 6-sheet Excel workbook for AegisBid OS v4.0 (Team Hustler).

Sheets:
  0_Executive_Dashboard     - Live cross-sheet KPI cockpit, color legend & workbook index
  1_TAM_SAM_SOM             - Official e-GP 2025 stats, dynamic FX, 2-stage 18% SAM funnel, TAM/SAM/SOM & 3Y ARR chart
  2_Customer_ROI_Unit_Econ  - 5-stage Time-Motion (52h->20.8h), 2,496h 0% double-count ROI, COGS, GM sensitivity, SaaS LTV:CAC & 2-way stress test
  3_Competitive_Matrix      - 12-feature + 9-core sensitivity benchmark with Proto/V2 status & native comparison chart
  4_AI_Eval_Metrics_KPI     - Round 2 AI KPIs, Round 1 automated QA summary & ready-to-use 10-tender blind cross-over lab tracker
  5_Risk_Compliance_Register- 7-risk register with dynamic % reduction (-83.3%), native chart & 0-AGPL OSS license audit
"""
from pathlib import Path
import openpyxl
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.series import SeriesLabel
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "submission_round1"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "04_AegisBid_OS_Market_ROI_Eval_Model.xlsx"

# Sovereign Enterprise Design Tokens
NAVY = "0A2540"
BLUE = "0052CC"
LIGHT_BLUE = "E8F1FF"
TEAL_BG = "E6F6F4"
TEAL_TXT = "0D7A6F"
SLATE_BG = "F8FAFC"
SLATE_2 = "EEF2F6"
WHITE = "FFFFFF"
RED_BG = "FEF2F2"
RED_TXT = "B91C1C"
GREEN_BG = "ECFDF5"
GREEN_TXT = "047857"
AMBER_BG = "FFFBEB"
AMBER_TXT = "B45309"
BORDER_CLR = "CBD5E1"

thin = Side(border_style="thin", color=BORDER_CLR)
med_navy = Side(border_style="medium", color=NAVY)
BORDER_CELL = Border(left=thin, right=thin, top=thin, bottom=thin)
BORDER_TOTAL = Border(top=thin, bottom=med_navy, left=thin, right=thin)

FONT_TITLE = Font(name="Calibri", size=14, bold=True, color=WHITE)
FONT_SUBTITLE = Font(name="Calibri", size=9.5, italic=True, color="E2E8F0")
FONT_SEC = Font(name="Calibri", size=10.5, bold=True, color=NAVY)
FONT_HDR = Font(name="Calibri", size=9.8, bold=True, color=WHITE)
FONT_BODY = Font(name="Calibri", size=9.8, color="0F172A")
FONT_BOLD = Font(name="Calibri", size=9.8, bold=True, color="0F172A")
FONT_INPUT = Font(name="Calibri", size=9.8, bold=True, color=BLUE)
FONT_LINK = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
FONT_NOTE = Font(name="Calibri", size=9.0, italic=True, color="475569")


def setup_print(ws, max_col, max_row):
    ws.views.sheetView[0].showGridLines = True
    ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.print_area = f"A1:{get_column_letter(max_col)}{max_row}"


def style_banner(ws, max_col, title, subtitle):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max_col)
    c1 = ws.cell(1, 1, title)
    c2 = ws.cell(2, 1, subtitle)
    fill = PatternFill("solid", fgColor=NAVY)
    for r in (1, 2):
        for c in range(1, max_col + 1):
            ws.cell(r, c).fill = fill
    c1.font = FONT_TITLE
    c2.font = FONT_SUBTITLE
    c1.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    c2.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 30
    ws.row_dimensions[2].height = 20


def style_section(ws, row, max_col, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=max_col)
    c = ws.cell(row, 1, text)
    c.font = FONT_SEC
    c.fill = PatternFill("solid", fgColor=LIGHT_BLUE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for col in range(1, max_col + 1):
        ws.cell(row, col).border = Border(top=thin, bottom=thin, left=thin if col == 1 else None, right=thin if col == max_col else None)
    ws.row_dimensions[row].height = 24


def style_table_header(ws, row, headers, fill_hex=BLUE):
    fill = PatternFill("solid", fgColor=fill_hex)
    ws.row_dimensions[row].height = 28
    for idx, text in enumerate(headers, 1):
        c = ws.cell(row, idx, text)
        c.font = FONT_HDR
        c.fill = fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER_CELL


def apply_row_style(ws, row, max_col, fill_hex=None, bold=False, total=False):
    for c in range(1, max_col + 1):
        cell = ws.cell(row, c)
        cur = cell.font
        if not cur or cur == Font():
            cell.font = FONT_BOLD if bold else FONT_BODY
        elif bold and not cur.bold:
            cell.font = Font(name=cur.name or "Calibri", size=cur.size or 9.8, bold=True, italic=cur.italic, color=cur.color)
        if fill_hex:
            cell.fill = PatternFill("solid", fgColor=fill_hex)
        cell.border = BORDER_TOTAL if total else BORDER_CELL
        al = cell.alignment
        if not al or al.vertical is None:
            cell.alignment = Alignment(horizontal=al.horizontal if al else None, vertical="center", wrap_text=True)
        else:
            cell.alignment = Alignment(horizontal=al.horizontal, vertical="center", wrap_text=True, indent=al.indent)


def set_col_widths(ws, widths):
    for idx, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w


# ============================================================================
# SHEET 0: EXECUTIVE DASHBOARD (LIVE CROSS-SHEET COCKPIT)
# ============================================================================
def build_sheet0_dashboard(wb):
    ws = wb.active
    ws.title = "0_Executive_Dashboard"
    ws.sheet_properties.tabColor = NAVY
    style_banner(
        ws, 6,
        "AEGISBID OS v4.0 — BẢNG ĐIỀU KHIỂN TỔNG HỢP CHỈ SỐ TÀI CHÍNH, CÔNG SUẤT & RỦI RO",
        "Đội thi Hustler (Thái Trọng Đăng · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ)  |  VNPT AI Hackathon 2026 · Chủ đề 06  |  100% Liên kết Động"
    )

    # CFO Color Convention Legend
    ws.cell(4, 1, "QUY ƯỚC MÀU:").font = FONT_BOLD
    ws.cell(4, 1).fill = PatternFill("solid", fgColor=SLATE_2)
    ws.cell(4, 1).alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.cell(4, 1).border = BORDER_CELL

    c_in = ws.cell(4, 2, "Xanh dương = Giả định Đầu vào (Chỉnh được)")
    c_in.font = FONT_INPUT
    c_in.fill = PatternFill("solid", fgColor=LIGHT_BLUE)
    c_in.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c_in.border = BORDER_CELL
    ws.merge_cells("B4:C4")
    ws.cell(4, 3).border = BORDER_CELL

    c_fm = ws.cell(4, 4, "Chữ Đen = Công thức nội bộ")
    c_fm.font = FONT_BOLD
    c_fm.fill = PatternFill("solid", fgColor=WHITE)
    c_fm.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c_fm.border = BORDER_CELL

    c_lk = ws.cell(4, 5, "Xanh lá = Liên kết chéo từ Sheet khác")
    c_lk.font = FONT_LINK
    c_lk.fill = PatternFill("solid", fgColor=GREEN_BG)
    c_lk.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c_lk.border = BORDER_CELL
    ws.merge_cells("E4:F4")
    ws.cell(4, 6).border = BORDER_CELL
    ws.row_dimensions[4].height = 30

    style_section(ws, 6, 6, "A. 12 CHỈ SỐ CHỦ CHỐT TOÀN HỆ THỐNG (TỰ ĐỘNG CẬP NHẬT KHI THAY ĐỔI GIẢ ĐỊNH Ở SHEETS 1–5)")
    style_table_header(ws, 7, ["Nhóm Chỉ số", "Chỉ tiêu Định lượng Trọng tâm", "Giá trị Mô hình", "Đơn vị", "Nguồn Sheet Liên kết", "Giải thích & Phạm vi Ghi nhận"])

    kpis = [
        ("Quy mô Thị trường", "TAM — Toàn bộ nhà thầu e-GP Việt Nam (220.360 DN)", "='1_TAM_SAM_SOM'!E29", "#,##0.0", "Tỷ VNĐ / năm", "1_TAM_SAM_SOM (E29)", "220.360 nhà thầu e-GP × 24 Tr/năm (~208,2 triệu USD)"),
        ("Quy mô Thị trường", "SAM — DN CNTT/SI đấu thầu tích cực (Phễu 18% = 13.590 DN)", "='1_TAM_SAM_SOM'!E30", "#,##0.0", "Tỷ VNĐ / năm", "1_TAM_SAM_SOM (E30)", "75.500 DN công nghệ số × 40% B2B/B2G × 45% đấu thầu thường xuyên"),
        ("Quy mô Thị trường", "SOM Năm 3 (2029 · 650 DN · 4,78% SAM)", "='1_TAM_SAM_SOM'!E31", "#,##0.00", "Tỷ VNĐ ARR", "1_TAM_SAM_SOM (E31)", "Lộ trình 80 DN (Y1) → 260 DN (Y2) → 650 DN (Y3 · ~2,22M USD)"),
        ("Năng suất Công suất", "Mức rút ngắn giờ công lập 01 bộ E-HSDT 186 trang (Mục tiêu)", "='2_Customer_ROI_Unit_Econ'!E11", "0.0%", "% Giảm giờ công", "2_Customer_ROI (E11)", "52,0h → 20,8h (-60%, giữ 55% thời gian kỹ sư SA); Thận trọng: 26,0h (-50%)"),
        ("Hiệu quả Khách hàng", "Tỷ lệ Lợi ích Ròng / Phí thuê bao — Kịch bản Thận trọng", "='2_Customer_ROI_Unit_Econ'!D30", '0.0"x"', "Lần phí (x)", "2_Customer_ROI (D30)", "72 gói/năm (1,5x), 0% tính trùng giờ tái đầu tư; hoàn vốn ~1,0 tháng"),
        ("Hiệu quả Khách hàng", "Tỷ lệ Lợi ích Ròng / Phí thuê bao — Kịch bản Mục tiêu", "='2_Customer_ROI_Unit_Econ'!C30", '0.0"x"', "Lần phí (x)", "2_Customer_ROI (C30)", "96 gói/năm (2,0x), 0% tính trùng giờ tái đầu tư; hoàn vốn ~0,6 tháng"),
        ("Stress Test CFO", "Tỷ lệ Lợi ích Ròng CHỈ TỪ LỢI NHUẬN MỚI (Giờ dư = 0đ · Thận trọng)", "='2_Customer_ROI_Unit_Econ'!D31", '0.0"x"', "Lần phí (x)", "2_Customer_ROI (D31)", "Mục tiêu đạt 15,6x — vững chắc ngay cả khi không định giá giờ công dư"),
        ("Unit Economics AI", "Chi phí biến đổi (COGS) VNPT AI + Cloud / 01 bộ 186 trang", "='2_Customer_ROI_Unit_Econ'!D42", "#,##0", "VNĐ / gói thầu", "2_Customer_ROI (D42)", "Giả định đơn giá API (SmartReader + SmartBot+ + Voice + eKYC + Cloud)"),
        ("Unit Economics AI", "Biên Lợi nhuận Gộp Gói Pro (Mức Mục tiêu 8 gói/tháng)", "='2_Customer_ROI_Unit_Econ'!E48", "0.00%", "% Biên gộp", "2_Customer_ROI (E48)", "Độ nhạy 6 / 8 / 10 gói/tháng: 81,06% / 74,75% / 68,43%"),
        ("Kinh tế SaaS", "Tỷ lệ LTV : CAC Dự phóng (Kênh Co-Sell · CAC Thận trọng 25 Tr)", "='2_Customer_ROI_Unit_Econ'!C58", '0.0"x"', "Lần (LTV:CAC)", "2_Customer_ROI (C58)", "Biên độ 6,8x–9,4x (CAC 18–25 Tr · Retention 36 tháng · Payback 4–5 th)"),
        ("Lợi thế Cạnh tranh", "Chênh lệch tối thiểu trên riêng 9 Năng lực Lõi thuần đấu thầu", "=MIN('3_Competitive_Matrix'!E24:H24)", "0.0%", "% Khác biệt lõi", "3_Competitive (E24:H24)", "Biên độ 72,2%–88,9% (75,0%–87,5% khi tính đủ 12 năng lực)"),
        ("Quản trị Rủi ro", "Mức giảm Điểm Rủi ro Trung bình trên 7 Rủi ro Trọng yếu", "='5_Risk_Compliance_Register'!I13", "0.0%", "% Giảm rủi ro", "5_Risk_Register (I13)", "Giảm từ 17,1/25 xuống 2,9/25; kèm danh mục 0-AGPL Open-Source"),
    ]
    for idx, (grp, lbl, formula, fmt, unit, src, note) in enumerate(kpis, start=8):
        ws.cell(idx, 1, grp).font = FONT_BOLD
        ws.cell(idx, 2, lbl).font = FONT_BODY
        c_v = ws.cell(idx, 3, formula)
        c_v.number_format = fmt
        c_v.font = FONT_LINK
        c_v.alignment = Alignment(horizontal="right", vertical="center")
        ws.cell(idx, 4, unit).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 5, src).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 5).font = FONT_NOTE
        ws.cell(idx, 6, note).font = FONT_NOTE
        apply_row_style(ws, idx, 6, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        ws.row_dimensions[idx].height = 24

    style_section(ws, 21, 6, "B. MỤC LỤC ĐIỀU HƯỚNG WORKBOOK (6 SHEET ĐỒNG BỘ 100% VỚI PROPOSAL v4.0 & PITCH DECK v4.0)")
    style_table_header(ws, 22, ["Tên Tab (Sheet)", "Mục đích Phân tích & Công thức Chính", "Liên kết Động Chính", "", "Biểu đồ Native", "Phạm vi Kiểm chứng"])
    ws.merge_cells("C22:D22")
    nav = [
        ("1_TAM_SAM_SOM", "Số liệu e-GP 2025, cơ cấu giá 3 gói, phễu SAM 2 tầng 18%, TAM–SAM–SOM & ARR 3 năm", "Xuất gói Pro (C18, D18) & ARPA (D20) sang Sheet 2", "Biểu đồ cột ARR 2027–2029", "Nguồn công khai 2024–2025 + Dự phóng mô hình"),
        ("2_Customer_ROI_Unit_Econ", "Time-Motion 52h→20,8h, Quỹ 2.496h (0% tính trùng), COGS, Biên gộp 6/8/10, LTV:CAC & Stress test", "Liên kết trực tiếp Sheet 1 (C18, D18, D20)", "Biểu đồ ngang Quỹ 2.496h", "Giả định mô phỏng Vòng 1 (chưa đo thực tế)"),
        ("3_Competitive_Matrix", "So sánh 12 tính năng & kiểm chứng độ nhạy riêng 9 năng lực lõi với 4 nhóm đối thủ", "Tổng điểm & % khác biệt tự tính bằng SUM/ratio", "Biểu đồ cột Độ phủ Năng lực", "Tài liệu công khai 12/2026 (chưa audit trả phí)"),
        ("4_AI_Eval_Metrics_KPI", "KPI mục tiêu 6 phân hệ AI V2, kết quả QA Prototype V1 & khung ghi nhận 10 hồ sơ đổi chéo", "Cài sẵn công thức MEDIAN / AVERAGE cho 10 ca V2", "Khung ghi nhận thực nghiệm", "Prototype V1 đạt 19/19 E2E; AI KPI đo ở V2"),
        ("5_Risk_Compliance_Register", "Quản trị 7 rủi ro trọng yếu (TT 79/2025, NĐ 356/2025), tính % giảm động & kiểm toán 0-AGPL OSS", "Tự tính Điểm Gốc (XS×TĐ) & % Giảm từng rủi ro", "Biểu đồ Rủi ro Gốc vs Sau", "Pháp chế đối chiếu NĐ 356/2025 trước chạy thực"),
    ]
    for idx, (tab, desc, link, ch, scope) in enumerate(nav, start=23):
        ws.merge_cells(start_row=idx, start_column=3, end_row=idx, end_column=4)
        ws.cell(idx, 1, tab).font = Font(name="Consolas", size=9.0, bold=True, color=NAVY)
        ws.cell(idx, 2, desc).font = FONT_BODY
        ws.cell(idx, 3, link).font = FONT_NOTE
        ws.cell(idx, 5, ch).alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        ws.cell(idx, 6, scope).font = FONT_NOTE
        apply_row_style(ws, idx, 6, fill_hex=WHITE if idx % 2 else SLATE_BG)
        ws.row_dimensions[idx].height = 34

    ws.merge_cells("A29:F29")
    c_note = ws.cell(29, 1, "Lưu ý minh bạch phạm vi Vòng 1: Các chỉ tiêu kinh doanh, lợi ích khách hàng và đơn giá API là dự phóng mô hình dựa trên giả định ngành để thẩm định tính khả thi kinh tế; các chỉ số chất lượng AI sẽ được đo kiểm định lượng trên bộ 10 hồ sơ E-HSMT thật ẩn danh ở Vòng 2.")
    c_note.font = FONT_NOTE
    c_note.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    ws.row_dimensions[29].height = 32

    set_col_widths(ws, [26, 44, 18, 18, 22, 46])
    ws.freeze_panes = "A4"
    setup_print(ws, 6, 29)


# ============================================================================
# SHEET 1: TAM - SAM - SOM & 3-YEAR ARR
# ============================================================================
def build_sheet1_tam(wb):
    ws = wb.create_sheet("1_TAM_SAM_SOM")
    ws.sheet_properties.tabColor = BLUE
    style_banner(
        ws, 7,
        "AEGISBID OS v4.0 — MÔ HÌNH QUY MÔ THỊ TRƯỜNG (TAM – SAM – SOM) & DỰ PHÓNG ARR 3 NĂM",
        "Đội thi Hustler (Thái Trọng Đăng · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ)  |  VNPT AI Hackathon 2026 · Chủ đề 06  |  100% Công thức Động"
    )

    style_section(ws, 4, 7, "A. SỐ LIỆU VĨ MÔ THỊ TRƯỜNG ĐẤU THẦU QUA MẠNG VIỆT NAM (2024–2025) & THAM SỐ TỶ GIÁ")
    style_table_header(ws, 5, ["Chỉ tiêu Vĩ mô", "Giá trị", "Đơn vị", "Nguồn trích dẫn chính thức", "Ý nghĩa với AegisBid OS", "", ""])
    ws.merge_cells("E5:G5")

    macro = [
        ("Tỷ lệ đấu thầu qua mạng (2025)", 0.9999, "0.00%", "%", "Báo Đấu thầu / Dân Trí / Thanh Niên (2025)", "Gần như 100% quy trình số hóa trên e-GP -> dữ liệu đầu vào hoàn toàn số."),
        ("Số gói thầu triển khai qua mạng (2025)", 106113, "#,##0", "Gói thầu", "Hệ thống mạng đấu thầu quốc gia / Thanh Niên (2025)", "Lưu lượng E-HSMT lớn cần sàng lọc lô (Batch Triage) & kiểm toán tự động."),
        ("Tổng gói thầu đăng tải theo Luật Đấu thầu (2025)", 124304, "#,##0", "Gói thầu", "DauThau.asia tổng hợp e-GP (2025)", "Tổng giá trị đạt 1.435.031 tỷ VNĐ (~1,435 triệu tỷ VNĐ)."),
        ("Tổng số Nhà thầu đăng ký trên e-GP (2025)", 220360, "#,##0", "Nhà thầu", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Tập khách hàng mục tiêu TAM trực tiếp tại Việt Nam."),
        ("Tổng số Chủ đầu tư trên e-GP (2025)", 96290, "#,##0", "Chủ đầu tư", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Độ đa dạng cao về mẫu E-HSMT, bảng thông số & phụ lục sửa đổi."),
        ("Mức độ cạnh tranh TB (2025, tăng từ 2,29 năm 2024)", 2.78, "0.00", "Nhà thầu / gói", "Báo Công Lý (2025)", "Cạnh tranh tăng +21,4% -> đòi hỏi năng suất & kỷ luật kiểm toán chặt hơn."),
        ("Doanh nghiệp công nghệ số Việt Nam (giữa 2025)", 75500, "#,##0", "Doanh nghiệp", "Bộ TT&TT / Báo Đấu thầu (cuối 2024: 73.788 DN)", "Tập doanh nghiệp gốc cho phân khúc khởi đầu Beachhead ICT/SI/Cloud."),
        ("Tỷ giá quy đổi tham chiếu (Input động)", 25400, "#,##0", "VNĐ / USD", "Tham chiếu tỷ giá thương mại 2025–2026", "Dùng quy đổi động toàn bộ quy mô thị trường sang Triệu USD (ô B13)."),
    ]
    for i, (name, val, fmt, unit, src, note) in enumerate(macro, start=6):
        ws.merge_cells(start_row=i, start_column=5, end_row=i, end_column=7)
        ws.cell(i, 1, name).font = FONT_BODY
        c_val = ws.cell(i, 2, val)
        c_val.number_format = fmt
        c_val.font = FONT_INPUT
        c_val.alignment = Alignment(horizontal="right", vertical="center")
        ws.cell(i, 3, unit).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(i, 4, src).font = FONT_NOTE
        ws.cell(i, 5, note).font = FONT_BODY
        apply_row_style(ws, i, 7, fill_hex=AMBER_BG if i == 13 else (SLATE_BG if i % 2 == 0 else WHITE), bold=(i == 13))
        ws.row_dimensions[i].height = 24

    style_section(ws, 15, 7, "B. CẤU TRÚC GÓI CƯỚC SAAS & TRIỂN KHAI CÓ CHỦ QUYỀN (B2B PRICING MODEL — DỰ KIẾN)")
    style_table_header(ws, 16, ["Gói dịch vụ", "Đối tượng ICP", "Giá / Tháng (Tr VNĐ)", "Giá / Năm (Tr VNĐ)", "Hạ tầng triển khai", "Tỷ trọng dự kiến (Y1)", "Ghi chú giá trị"])
    tiers = [
        ("Starter Sovereign", "SME đấu thầu 2–5 gói/tháng", 3.0, "=C17*12", "VNPT Cloud Multi-tenant cô lập", 0.35, "Batch Triage + Shredder + Citation Drafting"),
        ("Pro Bid Team", "DN CNTT/SI 6–10 gói/tháng", 6.0, "=C18*12", "VNPT Cloud / AWS VPC riêng", 0.50, "Đủ 4 module + 3-Agent Audit + Addendum Diff + P1"),
        ("Enterprise VPC", "Tập đoàn / SI lớn (>10 gói/tháng)", 15.0, "=C19*12", "Dedicated VNPT Cloud ATTT L3 / AWS Private VPC", 0.15, "Custom RAG + SSO + SLA 99,95% + BYOK HSM"),
    ]
    for idx, row_data in enumerate(tiers, start=17):
        for c_i, v in enumerate(row_data, 1):
            ws.cell(idx, c_i, v)
        ws.cell(idx, 3).font = FONT_INPUT
        ws.cell(idx, 3).number_format = "#,##0.0"
        ws.cell(idx, 4).number_format = "#,##0.0"
        ws.cell(idx, 4).font = FONT_BOLD
        ws.cell(idx, 6).font = FONT_INPUT
        ws.cell(idx, 6).number_format = "0.0%"
        apply_row_style(ws, idx, 7, fill_hex=WHITE)
        ws.row_dimensions[idx].height = 26

    ws.cell(20, 1, "ARPA Bình quân gia quyền (Blended ARPA)")
    ws.cell(20, 2, "Cơ cấu dự kiến Giai đoạn Beachhead")
    ws.cell(20, 3, "=SUMPRODUCT(C17:C19,F17:F19)").number_format = "#,##0.00"
    ws.cell(20, 4, "=SUMPRODUCT(D17:D19,F17:F19)").number_format = "#,##0.00"
    ws.cell(20, 5, "Tương đương 6,30 Tr/tháng (75,60 Tr/năm)")
    ws.cell(20, 6, "=SUM(F17:F19)").number_format = "0.0%"
    ws.cell(20, 7, "Benchmark công khai: DauThau.info ~14–21 Tr/module/năm (chỉ săn tin)")
    apply_row_style(ws, 20, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[20].height = 26

    # C. 2-Stage SAM Funnel + TAM/SAM/SOM
    style_section(ws, 22, 7, "C. GIẢI TRÌNH PHỄU LỌC SAM 2 TẦNG (18,0%) & TÍNH TOÁN TAM – SAM – SOM (BOTTOM-UP ĐỘNG)")
    style_table_header(ws, 23, ["Bước lọc Phễu SAM (từ 75.500 DN công nghệ số · ô B12)", "Tỷ lệ Giữ lại", "Số DN Sau lọc", "Cơ sở Phân khúc Thị trường (Loại trừ bảo thủ)", "", "", ""], fill_hex=NAVY)
    ws.merge_cells("D23:G23")

    funnel = [
        ("Tầng 1: Lọc nhóm DN CNTT / SI / Phần cứng phục vụ B2B & B2G nội địa", 0.40, "=ROUND(B12*B24,0)", "Loại ~60% nhóm siêu nhỏ, gia công thuần xuất khẩu (offshore) và ứng dụng tiêu dùng B2C không dự thầu e-GP."),
        ("Tầng 2: Lọc nhóm có hoạt động dự thầu e-GP thường xuyên (≥ 2 gói/tháng)", 0.45, "=ROUND(C24*B25,0)", "Giữ 45% nhóm doanh nghiệp CNTT/SI có đội thầu/presales tham gia đấu thầu định kỳ trên muasamcong.mpi.gov.vn."),
    ]
    for idx, (lbl, pct, fml, desc) in enumerate(funnel, start=24):
        ws.merge_cells(start_row=idx, start_column=4, end_row=idx, end_column=7)
        ws.cell(idx, 1, lbl)
        c_p = ws.cell(idx, 2, pct)
        c_p.font = FONT_INPUT
        c_p.number_format = "0.0%"
        c_p.alignment = Alignment(horizontal="right", vertical="center")
        c_n = ws.cell(idx, 3, fml)
        c_n.number_format = "#,##0"
        c_n.alignment = Alignment(horizontal="right", vertical="center")
        ws.cell(idx, 4, desc).font = FONT_NOTE
        apply_row_style(ws, idx, 7, fill_hex=WHITE if idx == 24 else SLATE_BG)
        ws.row_dimensions[idx].height = 26

    ws.merge_cells("D26:G26")
    ws.cell(26, 1, "TỔNG HỢP PHỄU LỌC SAM (Tầng 1 × Tầng 2)")
    ws.cell(26, 2, "=B24*B25").number_format = "0.0%"
    ws.cell(26, 2).alignment = Alignment(horizontal="right", vertical="center")
    ws.cell(26, 3, "=C25").number_format = "#,##0"
    ws.cell(26, 3).alignment = Alignment(horizontal="right", vertical="center")
    ws.cell(26, 4, "40,0% × 45,0% = 18,0% → 13.590 DN CNTT/SI mục tiêu (tự động cập nhật dòng SAM bên dưới khi thay đổi ô B24/B25).").font = FONT_NOTE
    apply_row_style(ws, 26, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[26].height = 24

    style_table_header(ws, 28, ["Phân tầng Thị trường", "Số DN Mục tiêu", "Tỷ lệ lọc / Thị phần", "ARPA / Năm (Tr VNĐ)", "Quy mô (Tỷ VNĐ / Năm)", "Quy mô (Triệu USD)*", "Giả định & Căn cứ Xác thực"])
    ws.cell(29, 1, "TAM — Toàn bộ nhà thầu e-GP Việt Nam")
    ws.cell(29, 2, "=B9").number_format = "#,##0"
    ws.cell(29, 3, 1.0).number_format = "0.0%"
    ws.cell(29, 4, 24.0).number_format = "#,##0.0"
    ws.cell(29, 4).font = FONT_INPUT
    ws.cell(29, 5, "=(B29*D29)/1000").number_format = "#,##0.0"
    ws.cell(29, 6, "=E29/($B$13/1000)").number_format = "$#,##0.0"
    ws.cell(29, 7, "220.360 nhà thầu e-GP × 24 Tr/năm (giá bảo thủ đại trà SME)")
    apply_row_style(ws, 29, 7, fill_hex=WHITE)

    ws.cell(30, 1, "SAM — DN Công nghệ số & SI đấu thầu tích cực")
    ws.cell(30, 2, "=C26").number_format = "#,##0"
    ws.cell(30, 3, "=B26").number_format = "0.0%"
    ws.cell(30, 4, "=D20").number_format = "#,##0.0"
    ws.cell(30, 5, "=(B30*D30)/1000").number_format = "#,##0.0"
    ws.cell(30, 6, "=E30/($B$13/1000)").number_format = "$#,##0.0"
    ws.cell(30, 7, "Liên kết động từ Phễu SAM 2 tầng (18,0% × 75.500 = 13.590 DN) × Blended ARPA 75,6 Tr")
    apply_row_style(ws, 30, 7, fill_hex=SLATE_BG)

    ws.cell(31, 1, "SOM Năm 3 (2029) — Mục tiêu chiếm lĩnh 3 năm")
    ws.cell(31, 2, "=C37").number_format = "#,##0"
    ws.cell(31, 3, "=B31/B30").number_format = "0.00%"
    ws.cell(31, 4, "=D37").number_format = "#,##0.0"
    ws.cell(31, 5, "=E37").number_format = "#,##0.00"
    ws.cell(31, 6, "=E31/($B$13/1000)").number_format = "$#,##0.00"
    ws.cell(31, 7, "Đạt 4,78% SAM nhờ kênh đồng bán (Co-Sell) cùng VNPT Cloud & G-AsiaPacific")
    apply_row_style(ws, 31, 7, fill_hex=GREEN_BG, bold=True, total=True)
    for r in (29, 30, 31):
        ws.row_dimensions[r].height = 34

    style_section(ws, 33, 7, "D. LỘ TRÌNH TĂNG TRƯỞNG KHÁCH HÀNG & DOANH THU ĐỊNH KỲ DỰ PHÓNG (ARR 2027–2029)")
    style_table_header(ws, 34, ["Giai đoạn", "Phân khúc triển khai", "Số DN Trả phí", "ARPA / Năm (Tr VNĐ)", "ARR (Tỷ VNĐ)", "% Thị phần SAM", "Động lực tăng trưởng chính"])
    years = [
        ("Năm 1 (2027)", "Beachhead: DN CNTT/SI/Cloud", 80, "=$D$20", "=(C35*D35)/1000", "=C35/$B$30", "20 Pilot → Co-Sell qua hệ sinh thái VNPT Cloud & G-AsiaPacific (AWS Premier Tier)"),
        ("Năm 2 (2028)", "Mở rộng: Thiết bị y tế + Xây lắp", 260, "=$D$20*1.08", "=(C36*D36)/1000", "=C36/$B$30", "PLG 'Quét nhanh E-HSMT miễn phí' & kênh đối tác chữ ký số VNPT-CA"),
        ("Năm 3 (2029)", "Quy mô toàn quốc (Đa ngành e-GP)", 650, "=$D$20*1.15", "=(C37*D37)/1000", "=C37/$B$30", "Enterprise VPC + Live e-GP Sync, vnSocial Intel & Mạng lưới liên danh eKYC"),
    ]
    for idx, yd in enumerate(years, start=35):
        for c_i, v in enumerate(yd, 1):
            ws.cell(idx, c_i, v)
        ws.cell(idx, 3).font = FONT_INPUT
        ws.cell(idx, 3).number_format = "#,##0"
        ws.cell(idx, 4).number_format = "#,##0.0"
        ws.cell(idx, 5).number_format = "#,##0.00"
        ws.cell(idx, 5).font = FONT_BOLD
        ws.cell(idx, 6).number_format = "0.00%"
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        ws.row_dimensions[idx].height = 32

    ws.merge_cells("A38:G38")
    ws.cell(38, 1, "*Lưu ý minh bạch: Tỷ giá tham chiếu lấy động từ ô B13 (25.400 VNĐ/USD). Các con số tăng trưởng khách hàng & ARR là dự phóng mô hình theo giả định, chưa xác nhận bằng hóa đơn thực tế.").font = FONT_NOTE
    ws.row_dimensions[38].height = 22

    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Dự phóng Doanh thu Định kỳ ARR (Tỷ VNĐ) 2027–2029"
    chart.y_axis.title = "Tỷ VNĐ"
    chart.x_axis.title = "Giai đoạn"
    data = Reference(ws, min_col=5, min_row=34, max_row=37)
    cats = Reference(ws, min_col=1, min_row=35, max_row=37)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.legend = None
    chart.width = 18
    chart.height = 9.5
    ws.add_chart(chart, "A40")

    set_col_widths(ws, [38, 22, 18, 24, 24, 18, 46])
    ws.freeze_panes = "A4"
    setup_print(ws, 7, 57)


# ============================================================================
# SHEET 2: TIME-MOTION, 0% DOUBLE-COUNT ROI, COGS, GM & SAAS LTV:CAC
# ============================================================================
def build_sheet2_roi(wb):
    ws = wb.create_sheet("2_Customer_ROI_Unit_Econ")
    ws.sheet_properties.tabColor = GREEN_TXT
    style_banner(
        ws, 6,
        "MÔ HÌNH TIME-MOTION (52h→20,8h), CÔNG SUẤT 0% TÍNH TRÙNG, BIÊN GỘP VNPT AI & KINH TẾ SAAS",
        "Liên kết động 100% từ phân rã giờ công & Sheet 1  ·  Giả định mô phỏng Vòng 1 (chưa xác nhận bằng thử nghiệm khách hàng hay hóa đơn thực)"
    )

    # PART A: 5-Stage Time-Motion Breakdown
    style_section(ws, 4, 6, "A. PHÂN RÃ GIỜ CÔNG THỰC TẾ (TIME-MOTION BREAKDOWN — 01 BỘ E-HSDT 186 TRANG)")
    style_table_header(ws, 5, ["Khâu lập hồ sơ E-HSDT (Đội thầu 3+1)", "Thủ công (Giờ)", "Mục tiêu AI (Giờ)", "Thận trọng (Giờ)", "Mức giảm Mục tiêu", "Cơ chế rút ngắn & Điểm giữ Human-in-the-loop"])
    tm_rows = [
        ("1. Sàng lọc cơ hội & Chốt Go/No-Go", 6.0, 1.0, 1.5, "Batch Triage 5 gói + kiểm trùng KTS liên gói + Audio Brief 90s; Giám đốc duyệt."),
        ("2. Đọc E-HSMT, OCR bảng & Phụ lục sửa đổi", 12.0, 3.8, 5.5, "SmartReader OCR + Table Parser + Addendum Diff (chỉ rà 2/7 dòng đổi); Bid Mgr duyệt."),
        ("3. Rà dấu hiệu hạn chế & Công văn làm rõ", 6.0, 2.0, 2.5, "Legal RAG (Đ44 Luật 22/2023 & TT 79/2025) dựng dự thảo trung lập; Pháp chế ký gửi."),
        ("4. Tìm chứng từ Vault & Soạn kỹ thuật", 20.0, 11.0, 12.5, "SmartBot+ soạn có thẻ Citation Lock; giữ 55% thời gian kỹ sư SA cho thiết kế & duyệt."),
        ("5. Kiểm toán trước nộp (Đạt/Không đạt)", 8.0, 3.0, 4.0, "Deterministic Engine bắt lệch Webform↔PDF, bảo lãnh, 36th, trùng lịch; Pháp chế chốt."),
    ]
    for idx, (stage, man, tgt, con, note) in enumerate(tm_rows, start=6):
        ws.cell(idx, 1, stage)
        for c_i, val in ((2, man), (3, tgt), (4, con)):
            cell = ws.cell(idx, c_i, val)
            cell.font = FONT_INPUT
            cell.number_format = "#,##0.0"
        c_pct = ws.cell(idx, 5, f"=(C{idx}-B{idx})/B{idx}")
        c_pct.number_format = "0.0%"
        c_pct.alignment = Alignment(horizontal="center", vertical="center")
        c_pct.font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
        ws.cell(idx, 6, note).font = FONT_NOTE
        apply_row_style(ws, idx, 6, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        ws.row_dimensions[idx].height = 28

    ws.cell(11, 1, "TỔNG GIỜ CÔNG / 01 BỘ E-HSDT (Tự động nối xuống dòng 17)")
    ws.cell(11, 2, "=SUM(B6:B10)").number_format = "#,##0.0"
    ws.cell(11, 3, "=SUM(C6:C10)").number_format = "#,##0.0"
    ws.cell(11, 4, "=SUM(D6:D10)").number_format = "#,##0.0"
    ws.cell(11, 5, "=(C11-B11)/B11").number_format = "0.0%"
    ws.cell(11, 5).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(11, 6, "Mục tiêu giảm -60,0% (20,8h); Kịch bản Thận trọng đặt mức bảo thủ -50,0% (26,0h).")
    apply_row_style(ws, 11, 6, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[11].height = 30

    # PART B: Capacity Proof & Customer ROI (0% Double-Counting)
    style_section(ws, 13, 6, "B. MÔ HÌNH CÔNG SUẤT QUỸ GIỜ 2.496H & LỢI ÍCH KHÁCH HÀNG (01 DN CNTT/SI · 0% DOUBLE-COUNTING)")
    style_table_header(ws, 14, ["Chỉ tiêu Công suất / Tài chính (Giả định mô phỏng)", "Hiện tại (Baseline)", "Kịch bản Mục tiêu", "Kịch bản Thận trọng", "Đơn vị", "Cơ sở tính toán chống tính trùng"])

    rows_b = [
        ("Số hồ sơ dự thầu nộp / tháng (trong trần triển khai SME)", 4, 8, 6, "#,##0", "Gói / tháng", "Tăng 1,5x (thận trọng) – 2,0x (mục tiêu) trên cùng quỹ nhân sự"),
        ("Số hồ sơ dự thầu nộp / năm", "=B15*12", "=C15*12", "=D15*12", "#,##0", "Gói / năm", "48 → 72 gói (thận trọng) / 96 gói (mục tiêu) mỗi năm"),
        ("Giờ công làm 1 bộ E-HSDT (Liên kết Phần A dòng 11)", "=B11", "=C11", "=D11", "#,##0.0", "Giờ / hồ sơ", "Liên kết trực tiếp từ Bảng Time-Motion (52,0h → 20,8h / 26,0h)"),
        ("TỔNG QUỸ GIỜ LÀM THẦU / NĂM (Công suất thực dùng)", "=B16*B17", "=C16*C17", "=D16*D17", "#,##0.0", "Giờ / năm", "2.496h nền → chỉ dùng 1.872h (thận trọng) hoặc 1.996,8h (mục tiêu)"),
        ("QUỸ GIỜ CÔNG SUẤT CÒN DƯ THỰC TẾ / NĂM (0% tính trùng)", 0, "=$B$18-C18", "=$B$18-D18", "#,##0.0", "Giờ / năm", "Đã trừ hết giờ tái đầu tư làm thêm 24–48 gói mới → dư thực 499,2h / 624h"),
        ("Đơn giá giờ công bình quân đội thầu + SA", 0.45, 0.45, 0.45, "#,##0.00", "Tr VNĐ / giờ", "Tương đương ~35–50 Tr/tháng/nhân sự kỹ thuật–thầu"),
        ("Giá trị quy đổi Công suất giờ dư thực tế (0% trùng)*", 0, "=C19*C20", "=D19*D20", "#,##0.0", "Tr VNĐ / năm", "*Chỉ định giá phần giờ DƯ THỰC (không mặc định cắt giảm nhân sự)"),
        ("Tỷ lệ thắng thầu tổng thể giả định (Win Rate)", 0.18, 0.22, 0.20, "0.0%", "%", "Giả định tăng +2% (thận trọng) đến +4% (mục tiêu)"),
        ("Số gói thầu trúng / năm (giả định)", "=B16*B22", "=C16*C22", "=D16*D22", "#,##0.0", "Gói / năm", "Nằm trong giới hạn năng lực triển khai & hạn mức bảo lãnh của DN vừa"),
        ("Giá trị trung bình 1 gói CNTT SME", 8000, 8000, 8000, "#,##0", "Tr VNĐ / gói", "8 Tỷ VNĐ/gói (giả định thận trọng cho phân khúc SME/SI)"),
        ("Biên lợi nhuận ròng dự án CNTT", 0.08, 0.08, 0.08, "0.0%", "%", "8% biên lợi nhuận ròng sau thuế & chi phí tài chính"),
        ("Hệ số quy công lợi nhuận cho phần mềm (Input động)", 0.15, 0.15, 0.15, "0.0%", "%", "Thận trọng: chỉ ghi nhận 15% lợi nhuận tăng thêm cho công cụ AI"),
        ("Lợi nhuận ròng tăng thêm quy công cho phần mềm", 0, "=(C23-$B$23)*C24*C25*C26", "=(D23-$B$23)*D24*D25*D26", "#,##0.0", "Tr VNĐ / năm", "Công thức động theo ô quy công dòng 26 (553,0 Tr / 1.198,1 Tr)"),
        ("Chi phí thuê bao AegisBid OS Pro / năm (Link Sheet 1)", 0, "='1_TAM_SAM_SOM'!D18", "='1_TAM_SAM_SOM'!D18", "#,##0.0", "Tr VNĐ / năm", "Liên kết động tới gói Pro Sheet 1 (6 Tr/tháng × 12 tháng)"),
        ("TỔNG LỢI ÍCH RÒNG DỰ PHÓNG / NĂM (Sau trừ phí)", 0, "=C21+C27-C28", "=D21+D27-D28", "#,##0.0", "Tr VNĐ / năm", "Công suất giờ dư thực (0% trùng) + lợi nhuận quy công - phí thuê bao"),
        ("TỶ LỆ LỢI ÍCH RÒNG / PHÍ THUÊ BAO (Net Benefit-to-Fee)", 0, "=C29/C28", "=D29/D28", '0.0"x"', "Lần phí (x)", "10,6x (Thận trọng) – 18,8x (Mục tiêu) — Công thức Net chuẩn CFO"),
        ("Kiểm tra chặt: CHỈ TỪ LỢI NHUẬN MỚI (Giờ dư = 0đ)", 0, "=(C27-C28)/C28", "=(D27-D28)/D28", '0.0"x"', "Lần phí (x)", "6,7x (Thận trọng) – 15,6x (Mục tiêu) ngay cả khi định giá giờ dư = 0đ"),
        ("Thời gian hoàn vốn dự phóng (theo lợi ích quy đổi)", 0, "=C28/((C21+C27)/12)", "=D28/((D21+D27)/12)", '0.0" tháng"', "Tháng", "Dự phóng theo tổng lợi ích quy đổi (0,6 – 1,0 tháng; chưa đo thực tế)"),
    ]
    for i, (label, b, c, d, fmt, unit, note) in enumerate(rows_b, start=15):
        ws.cell(i, 1, label)
        for col_idx, val in ((2, b), (3, c), (4, d)):
            cell = ws.cell(i, col_idx, val)
            cell.number_format = fmt
            if isinstance(val, str) and "'1_TAM_SAM_SOM'" in val:
                cell.font = FONT_LINK
            elif not isinstance(val, str) and not (i in (19, 21, 27, 28, 29, 30, 31, 32) and col_idx == 2):
                cell.font = FONT_INPUT
        ws.cell(i, 5, unit).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(i, 6, note).font = FONT_NOTE
        is_hl = i in (18, 19, 29, 30, 31, 32)
        fill = GREEN_BG if i in (29, 30, 31, 32) else (TEAL_BG if i in (18, 19) else (SLATE_BG if i % 2 == 0 else WHITE))
        apply_row_style(ws, i, 6, fill_hex=fill, bold=is_hl, total=(i == 32))
        ws.row_dimensions[i].height = 24

    # PART C: COGS & Properly-Aligned Gross Margin Sensitivity Sub-table
    style_section(ws, 34, 6, "C. ƯỚC TÍNH CHI PHÍ TÀI NGUYÊN VNPT AI API (COGS) & ĐỘ NHẠY BIÊN LỢI NHUẬN GỘP")
    ws.cell(35, 1, "SẢN LƯỢNG GIẢ ĐỊNH ĐỂ KIỂM THỬ BIÊN GỘP (Gói / Tháng — Mức dùng cao = 10)")
    c_vol = ws.cell(35, 2, 10)
    c_vol.font = FONT_INPUT
    c_vol.number_format = "#,##0"
    ws.merge_cells("C35:F35")
    ws.cell(35, 3, "Thay đổi ô B35 (6, 8 hoặc 10 gói/tháng) để kiểm thử động; bảng độ nhạy 3 mức chuẩn cột ở dòng 46–49.").font = FONT_NOTE
    apply_row_style(ws, 35, 6, fill_hex=AMBER_BG, bold=True)
    ws.row_dimensions[35].height = 24

    style_table_header(ws, 36, ["Thành phần Tài nguyên / Hạ tầng", "Định mức / Gói (186tr)", "Đơn giá ước tính (VNĐ)", "Chi phí / Gói (VNĐ)", "Chi phí / Tháng (theo B35)", "Ghi chú tối ưu chi phí (chưa xác nhận hóa đơn)"])
    cogs = [
        ("VNPT SmartReader (OCR + Bóc tách bảng · P0)", 200, 350, "=B37*C37", "=D37*$B$35", "Chỉ OCR trang scan/bảng phức tạp; text-PDF dùng pdfplumber nội bộ"),
        ("VNPT SmartBot Nâng cao (RAG + Drafting + 3-Agent · P0)", 120, 450, "=B38*C38", "=D38*$B$35", "Đơn vị: nghìn token (120K/gói); quy tắc số/ngày/Webform↔PDF chạy Python 0đ"),
        ("VNPT SmartVoice (War-Room STT 15' + Brief TTS 2' · P1)", 17, 1200, "=B39*C39", "=D39*$B$35", "Đơn vị: phút audio xử lý (nhóm P1 tăng cường)"),
        ("VNPT eKYC (Xác thực chuyên gia thuê ngoài / liên danh · P1)", 8, 2500, "=B40*C40", "=D40*$B$35", "Chỉ dùng cho chuyên gia thuê ngoài/liên danh (không chạy lặp HR cơ hữu)"),
        ("VNPT Cloud / AWS VPC (Compute + Vector DB + Storage)", 1, 25000, "=B41*C41", "=D41*$B$35", "Phân bổ hạ tầng Private VPC container & encrypted object storage"),
    ]
    for i, row_d in enumerate(cogs, start=37):
        for col_i, val in enumerate(row_d, 1):
            ws.cell(i, col_i, val)
        ws.cell(i, 2).font = FONT_INPUT
        ws.cell(i, 3).font = FONT_INPUT
        ws.cell(i, 2).number_format = "#,##0"
        ws.cell(i, 3).number_format = "#,##0"
        ws.cell(i, 4).number_format = "#,##0"
        ws.cell(i, 5).number_format = "#,##0"
        ws.cell(i, 6).font = FONT_NOTE
        apply_row_style(ws, i, 6, fill_hex=WHITE)
        ws.row_dimensions[i].height = 23

    ws.cell(42, 1, "TỔNG CHI PHÍ BIẾN ĐỔI ƯỚC TÍNH (COGS)")
    ws.cell(42, 4, "=SUM(D37:D41)").number_format = "#,##0"
    ws.cell(42, 5, "=SUM(E37:E41)").number_format = "#,##0"
    ws.cell(42, 6, "~189.400 VNĐ/gói thầu ước tính (dựa trên giả định đơn giá API)")
    apply_row_style(ws, 42, 6, fill_hex=SLATE_2, bold=True)

    ws.cell(43, 1, "Doanh thu thuê bao Gói Pro / Khách hàng / Tháng (Link Sheet 1)")
    c_rev = ws.cell(43, 5, "='1_TAM_SAM_SOM'!C18*1000000")
    c_rev.number_format = "#,##0"
    c_rev.font = FONT_LINK
    ws.cell(43, 6, "Liên kết động tới ô C18 Sheet 1 (6.000.000 VNĐ/tháng)")
    apply_row_style(ws, 43, 6, fill_hex=WHITE)

    ws.cell(44, 1, "BIÊN LỢI NHUẬN GỘP SAAS TẠI MỨC Ô B35 (%)")
    ws.cell(44, 5, "=(E43-E42)/E43").number_format = "0.00%"
    ws.cell(44, 6, "Tại 10 gói/tháng (mức tải cao) đạt 68,43%")
    apply_row_style(ws, 44, 6, fill_hex=TEAL_BG, bold=True, total=True)
    for r in (42, 43, 44):
        ws.row_dimensions[r].height = 24

    # Clean dedicated sub-table for 6/8/10 bids Gross Margin sensitivity
    style_table_header(ws, 46, ["Bảng Độ nhạy Biên Gộp Gói Pro (6 Tr/tháng)", "Sản lượng (Gói/th)", "Doanh thu / Tháng (VNĐ)", "COGS / Tháng (VNĐ)", "Biên Lợi nhuận Gộp (%)", "Đánh giá Mức an toàn SaaS"], fill_hex=NAVY)
    gm_sens = [
        ("Mức Thận trọng (6 gói/tháng)", 6, "Biên gộp rất cao (>80%), dư địa lớn cho R&D & hỗ trợ"),
        ("Mức Mục tiêu (8 gói/tháng — Trung vị)", 8, "Đạt ~74,8% — dùng làm đầu vào tính LTV:CAC ở Phần D"),
        ("Mức Dùng cao (10 gói/tháng — Trần tải Pro)", 10, "Vẫn giữ biên gộp ~68,4% nhờ Rule Engine chạy Python 0đ token"),
    ]
    for idx, (lbl, vol, note) in enumerate(gm_sens, start=47):
        ws.cell(idx, 1, lbl)
        c_v = ws.cell(idx, 2, vol)
        c_v.font = FONT_INPUT
        c_v.number_format = "#,##0"
        c_v.alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 3, "=$E$43").number_format = "#,##0"
        ws.cell(idx, 4, f"=$D$42*B{idx}").number_format = "#,##0"
        c_gm = ws.cell(idx, 5, f"=(C{idx}-D{idx})/C{idx}")
        c_gm.number_format = "0.00%"
        c_gm.font = FONT_BOLD
        ws.cell(idx, 6, note).font = FONT_NOTE
        apply_row_style(ws, idx, 6, fill_hex=GREEN_BG if idx == 48 else (SLATE_BG if idx % 2 else WHITE), bold=(idx == 48), total=(idx == 49))
        ws.row_dimensions[idx].height = 23

    # PART D: AegisBid SaaS Unit Economics (LTV:CAC) & 2-Way Stress Test
    style_section(ws, 51, 6, "D. KINH TẾ ĐƠN VỊ SAAS PHÍA AEGISBID (LTV:CAC · PAYBACK) & STRESS TEST 2 CHIỀU")
    style_table_header(ws, 52, ["Chỉ tiêu Kinh tế SaaS AegisBid (Dự phóng Giai đoạn 1)", "CAC Thuận lợi", "CAC Thận trọng", "Đơn vị", "Cơ sở tính toán (Kiểm chứng qua 20 pilot năm 1)", ""])
    ws.merge_cells("E52:F52")

    saas_rows = [
        ("Blended ARPA / Năm (Liên kết ô D20 Sheet 1)", "='1_TAM_SAM_SOM'!D20", "='1_TAM_SAM_SOM'!D20", "#,##0.0", "Tr VNĐ / năm", "6,30 Tr VNĐ/tháng bình quân 3 gói Starter / Pro / Enterprise"),
        ("Biên lợi nhuận gộp trung vị (Liên kết dòng 48)", "=E48", "=E48", "0.00%", "%", "Sử dụng mức mục tiêu 8 gói/tháng (74,75%)"),
        ("Vòng đời khách hàng kỳ vọng (Retention)", 36, 36, "#,##0", "Tháng", "Đặc thù B2B doanh nghiệp đấu thầu lưu kho năng lực dài hạn (3 năm)"),
        ("Giá trị trọn đời gộp (Gross LTV)", "=(B53/12)*B54*B55", "=(C53/12)*C54*C55", "#,##0.0", "Tr VNĐ / DN", "ARPA/tháng × Biên gộp × 36 tháng (~169,5 Tr VNĐ/DN)"),
        ("Chi phí thu hút khách hàng kênh Co-Sell (CAC)", 18.0, 25.0, "#,##0.0", "Tr VNĐ / DN", "Kênh đồng bán ấm cùng VNPT Cloud & G-AsiaPacific (18–25 Tr/DN)"),
        ("TỶ LỆ LTV : CAC DỰ PHÓNG", "=B56/B57", "=C56/C57", '0.0"x"', "Lần (x)", "Đạt 6,8x – 9,4x (vượt xa ngưỡng chuẩn SaaS B2B lành mạnh ≥ 3,0x)"),
        ("THỜI GIAN HOÀN VỐN CAC (CAC Payback)", "=B57/((B53/12)*B54)", "=C57/((C53/12)*C54)", '0.0" tháng"', "Tháng", "Hoàn vốn CAC sau ~3,8 – 5,3 tháng (~4–5 tháng)"),
    ]
    for idx, (lbl, v1, v2, fmt, unit, note) in enumerate(saas_rows, start=53):
        ws.merge_cells(start_row=idx, start_column=5, end_row=idx, end_column=6)
        ws.cell(idx, 1, lbl)
        for col_i, val in ((2, v1), (3, v2)):
            cell = ws.cell(idx, col_i, val)
            cell.number_format = fmt
            if isinstance(val, str) and "'1_TAM_SAM_SOM'" in val:
                cell.font = FONT_LINK
            elif not isinstance(val, str):
                cell.font = FONT_INPUT
        ws.cell(idx, 4, unit).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 5, note).font = FONT_NOTE
        is_hl = idx in (58, 59)
        apply_row_style(ws, idx, 6, fill_hex=GREEN_BG if is_hl else (SLATE_BG if idx % 2 == 0 else WHITE), bold=is_hl, total=(idx == 59))
        ws.row_dimensions[idx].height = 23

    # 2-Way Stress Test Matrix: Net Benefit-to-Fee by (Bids/mo × Win-Rate Uplift)
    style_table_header(ws, 61, ["Stress Test 2 Chiều: Tỷ lệ Lợi ích Ròng/Phí (Gói Pro 72 Tr)", "Win Rate +0% (Giữ 18%)", "Win Rate +1% (19%)", "Win Rate +2% (20%)", "Win Rate +4% (22%)", "Nhận xét kiểm tra độ bền mô hình"], fill_hex=NAVY)
    wr_ups = [0.00, 0.01, 0.02, 0.04]
    # Use helper inputs row? Even better: direct self-contained formulas referencing Baseline B18, B20, B23, B24, B25, B26, C28!
    stress_rows = [
        (6, 26.0, "6 gói/tháng (Thận trọng · 26,0h/gói)", "Ngay cả khi Win Rate giữ 18% (+0%), nhờ công suất + thêm 24 gói vẫn đạt 8,7x!"),
        (7, 23.4, "7 gói/tháng (Trung bình · 23,4h/gói)", "Cân bằng giữa công suất giải phóng và tăng trưởng số gói dự thầu."),
        (8, 20.8, "8 gói/tháng (Mục tiêu · 20,8h/gói)", "Kịch bản chuẩn: 18,8x ở +4% Win Rate; vẫn đạt 13,6x ngay cả khi Win Rate +0%."),
    ]
    for r_off, (b_mo, h_bid, lbl, note) in enumerate(stress_rows, start=62):
        ws.cell(r_off, 1, lbl).font = FONT_BOLD
        for c_off, dw in enumerate(wr_ups, start=2):
            # Spare hours = 2496 - (b_mo*12*h_bid); Spare val = spare_h * 0.45
            # Incremental wins = (b_mo*12*(0.18+dw) - B23); Profit credit = inc_wins * 8000 * 0.08 * 0.15
            fml = f"=((($B$18-({b_mo}*12*{h_bid}))*$B$20)+((({b_mo}*12*($B$22+{dw}))-$B$23)*$B$24*$B$25*$B$26)-$C$28)/$C$28"
            c = ws.cell(r_off, c_off, fml)
            c.number_format = '0.0"x"'
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.font = FONT_BOLD
        ws.cell(r_off, 6, note).font = FONT_NOTE
        apply_row_style(ws, r_off, 6, fill_hex=SLATE_BG if r_off % 2 else WHITE, total=(r_off == 64))
        ws.row_dimensions[r_off].height = 30

    # Native Excel Stacked Bar Chart of 2,496h Capacity (rows 18-19 across B, C, D)
    cap_chart = BarChart()
    cap_chart.type = "bar"
    cap_chart.grouping = "stacked"
    cap_chart.overlap = 100
    cap_chart.style = 10
    cap_chart.title = "So sánh Quỹ Giờ Công Hàng năm (Nền 2.496h · 0% Tính trùng)"
    cap_chart.y_axis.title = "Giờ công / năm"
    data_cap = Reference(ws, min_col=2, max_col=4, min_row=18, max_row=19)
    cats_cap = Reference(ws, min_col=2, max_col=4, min_row=14, max_row=14)
    cap_chart.add_data(data_cap, from_rows=True, titles_from_data=False)
    cap_chart.set_categories(cats_cap)
    cap_chart.series[0].tx = SeriesLabel(v="Giờ công thực dùng lập hồ sơ")
    cap_chart.series[1].tx = SeriesLabel(v="Giờ công suất DƯ THỰC (0% tính trùng)")
    cap_chart.width = 18.5
    cap_chart.height = 8.5
    ws.add_chart(cap_chart, "A66")

    set_col_widths(ws, [46, 17, 17, 18, 17, 48])
    ws.freeze_panes = "A4"
    setup_print(ws, 6, 82)


# ============================================================================
# SHEET 3: COMPETITIVE MATRIX (ZERO RUBRIC TAGS + PROTO/V2 STATUS + CHART)
# ============================================================================
def build_sheet3_competitive(wb):
    ws = wb.create_sheet("3_Competitive_Matrix")
    ws.sheet_properties.tabColor = TEAL_TXT
    style_banner(
        ws, 8,
        "MA TRẬN SO SÁNH NĂNG LỰC CẠNH TRANH & PHÂN TÍCH ĐỘ NHẠY 9 NĂNG LỰC LÕI",
        "Tài liệu công khai 12/2026 (DauThau.info, AutogenAI, Sweetspot) · Chưa kiểm thử trả phí độc lập · Quy ước: 1,0 = Đầy đủ · 0,5 = Sơ bộ · 0,0 = Không"
    )

    style_table_header(ws, 4, [
        "STT", "12 Năng lực Cốt lõi Quy trình Đấu thầu Có Chủ quyền tại Việt Nam", "Trạng thái",
        "AegisBid OS", "DauThau.info (VN)", "AutogenAI (Global)", "Sweetspot (US)", "ChatGPT thuần"
    ])

    features = [
        (1, "Bóc tách E-HSMT tiếng Việt PDF scan & bảng phức tạp (VNPT SmartReader)", "MVP V2", 1.0, 0.0, 0.5, 0.5, 0.5),
        (2, "Rà soát dấu hiệu hạn chế cạnh tranh theo Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC", "Proto+V2", 1.0, 0.5, 0.0, 0.0, 0.0),
        (3, "Dự thảo Công văn Làm rõ trung lập + Theo dõi tác động Phụ lục sửa đổi v1.0→v1.1", "Proto+V2", 1.0, 0.0, 0.0, 0.0, 0.5),
        (4, "Batch Opportunity Triage + Điều phối 2 gói GO dùng 2 KTS độc lập", "Proto+V2", 1.0, 0.5, 0.5, 1.0, 0.0),
        (5, "Soạn thảo E-HSDT & Bảng Đáp ứng có Khóa Nguồn Citation Lock (tách tệp ngoài)", "Proto+V2", 1.0, 0.0, 1.0, 0.5, 0.0),
        (6, "Giả lập Tổ Chấm thầu 3 Agent phản biện + Cổng Xuất JSON tách rời điểm rà soát", "Proto+V2", 1.0, 0.0, 0.5, 0.0, 0.0),
        (7, "Deterministic Rule Engine: Webform↔PDF độc lập, bảo lãnh (<50Tr), mốc 36 tháng & NL-03", "Proto+V2", 1.0, 0.0, 0.0, 0.5, 0.0),
        (8, "Phát hiện Xung đột Lịch Huy động Nhân sự đa gói (Cross-Bid Personnel Graph)", "Proto+V2", 1.0, 0.0, 0.0, 0.0, 0.0),
        (9, "Triển khai Có Chủ quyền tại Việt Nam (VNPT Cloud ATTT L3 / AWS Private VPC)", "MVP V2", 1.0, 1.0, 0.0, 0.0, 0.0),
        (10, "[Mở rộng P1] VNPT eKYC xác thực chuyên gia thuê ngoài/liên danh & RBAC NĐ 356/2025", "Proto+V2", 1.0, 0.0, 0.0, 0.0, 0.0),
        (11, "[Mở rộng P1] Voice Bid War-Room & Audio Brief 90s (VNPT SmartVoice STT/TTS)", "Proto+V2", 1.0, 0.0, 0.0, 0.0, 0.5),
        (12, "[Mở rộng P1] Giao diện Focus UX thích ứng 3 vai trò + RBAC (VNPT SmartUX SDK)", "Proto+V2", 1.0, 0.5, 0.5, 0.5, 0.0),
    ]

    for idx, row_d in enumerate(features, start=5):
        for c_i, val in enumerate(row_d, 1):
            cell = ws.cell(idx, c_i, val)
            if c_i >= 4:
                cell.number_format = "0.0"
                cell.alignment = Alignment(horizontal="center", vertical="center")
                if val == 1.0:
                    cell.fill = PatternFill("solid", fgColor=GREEN_BG)
                    cell.font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
                elif val == 0.5:
                    cell.fill = PatternFill("solid", fgColor=AMBER_BG)
                    cell.font = Font(name="Calibri", size=9.8, bold=True, color=AMBER_TXT)
                else:
                    cell.fill = PatternFill("solid", fgColor=RED_BG)
                    cell.font = Font(name="Calibri", size=9.8, color=RED_TXT)
            elif c_i == 3:
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.font = Font(name="Consolas", size=8.8, bold=True, color=BLUE if val == "MVP V2" else TEAL_TXT)
                cell.fill = PatternFill("solid", fgColor=LIGHT_BLUE if val == "MVP V2" else TEAL_BG)
            else:
                cell.alignment = Alignment(horizontal="center" if c_i == 1 else "left", vertical="center", wrap_text=True)
                cell.font = FONT_BODY
            cell.border = BORDER_CELL
        ws.row_dimensions[idx].height = 27

    ws.cell(17, 2, "TỔNG ĐIỂM ĐÁP ỨNG (TRÊN 12 TÍNH NĂNG ĐẦY ĐỦ)")
    ws.cell(17, 3, "12 mục").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 9):
        col = get_column_letter(c_i)
        c = ws.cell(17, c_i, f"=SUM({col}5:{col}16)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 17, 8, fill_hex=SLATE_2, bold=True)

    ws.cell(18, 2, "TỶ LỆ ĐỘ PHỦ NĂNG LỰC (%)")
    ws.cell(18, 3, "100%").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 9):
        col = get_column_letter(c_i)
        c = ws.cell(18, c_i, f"={col}17/12")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 18, 8, fill_hex=WHITE, bold=True)

    ws.cell(19, 2, "CHÊNH LỆCH KHÁC BIỆT AEGISBID OS SO VỚI ĐỐI THỦ (ĐỦ 12 MỤC)")
    ws.cell(19, 3, "—").alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(19, 4, "Chuẩn (12,0)").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(5, 9):
        col = get_column_letter(c_i)
        c = ws.cell(19, c_i, f"=($D$17-{col}17)/$D$17")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 19, 8, fill_hex=TEAL_BG, bold=True, total=True)

    style_section(ws, 21, 8, "PHÂN TÍCH ĐỘ NHẠY: CHỈ SO SÁNH RIÊNG 9 NĂNG LỰC LÕI THUẦN ĐẤU THẦU (DÒNG 1–9, LOẠI TRỪ MỞ RỘNG P1)")
    ws.cell(22, 2, "Tổng điểm trên riêng 9 năng lực lõi thuần đấu thầu (Dòng 1–9)")
    ws.cell(22, 3, "9 mục lõi").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 9):
        col = get_column_letter(c_i)
        c = ws.cell(22, c_i, f"=SUM({col}5:{col}13)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 22, 8, fill_hex=SLATE_2, bold=True)

    ws.cell(23, 2, "Tỷ lệ độ phủ trên riêng 9 năng lực lõi (%)")
    ws.cell(23, 3, "100%").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 9):
        col = get_column_letter(c_i)
        c = ws.cell(23, c_i, f"={col}22/9")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 23, 8, fill_hex=WHITE, bold=True)

    ws.cell(24, 2, "CHÊNH LỆCH KHÁC BIỆT THUẦN TRÊN RIÊNG 9 NĂNG LỰC LÕI (%)")
    ws.cell(24, 3, "—").alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(24, 4, "Chuẩn (9,0)").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(5, 9):
        col = get_column_letter(c_i)
        c = ws.cell(24, c_i, f"=($D$22-{col}22)/$D$22")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 24, 8, fill_hex=GREEN_BG, bold=True, total=True)

    for r in (17, 18, 19, 22, 23, 24):
        ws.row_dimensions[r].height = 30 if r in (19, 24) else 25

    ws.merge_cells("A25:H25")
    ws.cell(25, 1, "*Ghi chú: Cột Trạng thái tách rõ năng lực đã mô phỏng tương tác trên Prototype V1 + nối API ở V2 (Proto+V2) so với năng lực cần kết nối API live / hạ tầng thật ở V2 (MVP V2).").font = FONT_NOTE
    ws.row_dimensions[25].height = 22

    # Native Comparison Chart (Rows 17 & 22 across D:H)
    c_chart = BarChart()
    c_chart.type = "col"
    c_chart.grouping = "clustered"
    c_chart.style = 10
    c_chart.title = "So sánh Điểm Năng lực Đáp ứng (12 Tính năng Đầy đủ vs. 9 Lõi Thuần)"
    c_chart.y_axis.title = "Điểm đáp ứng"
    cats = Reference(ws, min_col=4, max_col=8, min_row=4, max_row=4)
    d12 = Reference(ws, min_col=4, max_col=8, min_row=17, max_row=17)
    d9 = Reference(ws, min_col=4, max_col=8, min_row=22, max_row=22)
    c_chart.add_data(d12, from_rows=True, titles_from_data=False)
    c_chart.add_data(d9, from_rows=True, titles_from_data=False)
    c_chart.set_categories(cats)
    c_chart.series[0].tx = SeriesLabel(v="Đủ 12 năng lực (thang 12)")
    c_chart.series[1].tx = SeriesLabel(v="Riêng 9 năng lực lõi (thang 9)")
    c_chart.width = 20
    c_chart.height = 9.5
    ws.add_chart(c_chart, "B27")

    set_col_widths(ws, [6, 54, 12, 14, 15, 15, 14, 15])
    ws.freeze_panes = "A5"
    setup_print(ws, 8, 45)


# ============================================================================
# SHEET 4: AI EVAL KPIs, PROTOTYPE V1 QA & 10-TENDER BLIND CROSS-OVER LAB
# ============================================================================
def build_sheet4_eval(wb):
    ws = wb.create_sheet("4_AI_Eval_Metrics_KPI")
    ws.sheet_properties.tabColor = "4338CA"
    style_banner(
        ws, 7,
        "KHUNG ĐÁNH GIÁ CHẤT LƯỢNG AI, KIỂM THỬ PROTOTYPE V1 & GIAO THỨC 10 HỒ SƠ ĐỔI CHÉO V2",
        "Tách bạch kết quả kiểm thử tự động đã đạt ở Prototype V1 với mục tiêu đo kiểm thực nghiệm AI ở Vòng 2 MVP"
    )

    style_section(ws, 4, 7, "A. MỤC TIÊU ĐO KIỂM CHẤT LƯỢNG 6 PHÂN HỆ AI (MVP VÒNG 2 — CHƯA ĐO TRÊN API THỰC Ở V1)")
    style_table_header(ws, 5, ["Phân hệ AI", "Chỉ số đo lường (Metric)", "Baseline (Đọc tay / LLM thường)", "Mục tiêu MVP V2", "Mục tiêu Production", "Thiết kế Tập Kiểm thử", "Phương pháp Đánh giá Đối chứng"])

    metrics = [
        ("SmartReader OCR & Shredder (P0)", "CER & Table Cell F1 trên phụ lục scan + độ chính xác trích trang gốc", "CER 6–9% / Table F1 ~72%", "CER ≤ 3% / Table F1 ≥ 90%", "CER ≤ 1,5% / F1 ≥ 96%", "≥ 5/10 bộ E-HSMT có phụ lục scan dày (150+ trang) trong bộ 10 hồ sơ", "So khớp đáp án gán nhãn trước của chuyên gia nghiệp vụ + tỷ lệ mở đúng trang"),
        ("Rà soát Hạn chế Cạnh tranh (P0)", "Recall phát hiện dấu hiệu hạn chế & Tỷ lệ cảnh báo nhầm (FPR)", "Recall ~45% (đọc vội thủ công)", "Recall ≥ 85% / FPR ≤ 20%", "Recall ≥ 94% / FPR ≤ 10%", "30 tình huống đối chiếu Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC", "Thẩm định chéo bởi chuyên gia pháp chế; công bố rõ từng ca đúng/sai"),
        ("Citation-Locked Drafting (P0)", "Unsupported Claim Rate & Tỷ lệ từ chối an toàn (Abstention)", "12%–22% (LLM không khóa nguồn)", "< 1,0% / Abstain ≥ 95%", "0,0% (chặn cứng hệ thống)", "100 câu kỹ thuật CNTT/Cloud (70 có nguồn, 30 thiếu nguồn + tệp ngoài)", "Citation Verifier 3 bước tự động + kiểm tra chặn cứng ảnh chụp ngoài"),
        ("Deterministic Rule Engine (P0)", "Chính xác bắt lỗi biên 36 tháng (07/08/09-01-2024), giá trị NL-03 & Webform↔PDF", "Sai sót 15%–25% khi dùng LLM thuần", "100% Precision & 100% Recall", "100% Precision & 100% Recall", "50 unit & property-based test cases bằng Pytest (sát biên 1 ngày / 10 Tr)", "Automated Unit & Property Testing tách biệt 100% khỏi LLM"),
        ("Thử nghiệm Đổi chéo 10 Hồ sơ (V2)", "Thời gian trung vị tới quyết định & Số điều kiện bắt buộc bỏ sót", "Đọc tay đối chứng trên cùng 10 hồ sơ", "Giảm ≥ 50% thời gian · 0 lỗi sót", "Giảm ≥ 60% thời gian · 0 lỗi sót", "Đổi chéo 2 nhóm 5+5 (đọc tay vs có công cụ) tránh hiệu ứng nhớ đáp án", "Công bố đủ 10/10 ca; KHÔNG suy diễn sớm thành tỷ lệ thắng thầu"),
        ("SmartVoice, eKYC & Hiệu năng (P1)", "WER tiếng Việt, Action Recall, eKYC Accuracy & độ trễ P95 (186 trang)", "Ghi chép miệng mất ~40% action", "WER ≤ 10% · P95 ≤ 90s", "WER ≤ 6% · P95 ≤ 45s", "10 file họp mô phỏng thuật ngữ CNTT + hồ sơ eKYC + Locust 10 concurrent", "JiWER benchmark + đối chiếu danh sách action + load test Async Queue"),
    ]
    for idx, row_d in enumerate(metrics, start=6):
        for c_i, val in enumerate(row_d, 1):
            ws.cell(idx, c_i, val)
        ws.cell(idx, 1).font = FONT_BOLD
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=GREEN_BG)
        ws.cell(idx, 4).font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 42

    # PART B: Automated QA Proof on Round 1 Prototype
    style_section(ws, 13, 7, "B. KẾT QUẢ KIỂM THỬ TỰ ĐỘNG ĐÃ ĐẠT TRÊN PROTOTYPE VÒNG 1 (LƯU TRONG REPO GIT: tests/)")
    style_table_header(ws, 14, ["Bộ Kiểm thử Tự động", "Tệp mã nguồn trong Repo", "Số ca Kiểm thử", "Kết quả", "Phạm vi Xác minh", "Bằng chứng", "Ghi chú phạm vi"], fill_hex=NAVY)
    qa_rows = [
        ("E2E Nghiệp vụ & Cách ly Gói thầu", "tests/test_prototype_e2e.py", "19 / 19", "PASS 100%", "Cách ly state Đồng Nai (48,5T) ∥ Cần Thơ (22T), bảo lãnh, lệch giá 15Tr, NL-03 36th+giá, PNG ngoài, Phụ lục v1.1, RBAC", "Playwright Headless", "Chạy trên dữ liệu mô phỏng"),
        ("Tổ hợp Ma trận & Cổng Xuất Cứng", "tests/test_prototype_e2e.py", "32 / 32", "PASS 100%", "Mọi tổ hợp 5 điều kiện bắt buộc đều khóa cứng Xuất JSON khi ≥1 mục chưa đạt", "Exhaustive Boolean Matrix", "Chặn 2 lớp (UI + hàm xuất file)"),
        ("Responsive Focus UX Đa độ rộng", "tests/test_workspace_ui.py", "9 độ rộng", "PASS 100%", "Kiểm tra 320px → 1440px: 0px tràn ngang, 0 lỗi chồng chữ đồng hồ 86/100, 0 lỗi JS console", "Automated Layout Check", "Hoàn thiện sẵn frontend cho V2"),
    ]
    for idx, row_d in enumerate(qa_rows, start=15):
        for c_i, val in enumerate(row_d, 1):
            cell = ws.cell(idx, c_i, val)
            if c_i in (3, 4):
                cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 1).font = FONT_BOLD
        ws.cell(idx, 2).font = Font(name="Consolas", size=8.8, color=BLUE)
        apply_row_style(ws, idx, 7, fill_hex=WHITE if idx % 2 else SLATE_BG)
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=GREEN_BG)
        ws.cell(idx, 4).font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 54

    # PART C: 10-Tender Blind Cross-Over Lab Scoreboard (Ready for Round 2 Input!)
    style_section(ws, 19, 7, "C. BẢNG GHI NHẬN THỰC NGHIỆM ĐỔI CHÉO MÙ 10 HỒ SƠ E-HSMT ẨN DANH (SẴN CÔNG THỨC CHO VÒNG 2)")
    style_table_header(ws, 20, ["Mã Ca Thử", "Nhóm Đổi chéo & Loại Hồ sơ", "Thời gian Đọc tay (phút)", "Thời gian AegisBid (phút)", "% Giảm Thời gian", "Lỗi Bắt buộc Bỏ sót (Tool)", "Tỷ lệ Trích dẫn Đúng trang (%)"])

    lab_cases = [
        ("CASE-01", "Nhóm A (Tay trước) · E-HSMT CNTT chuẩn · Scan 160 trang"),
        ("CASE-02", "Nhóm A (Tay trước) · E-HSMT Cloud/ATT L3 · Có Phụ lục sửa đổi"),
        ("CASE-03", "Nhóm A (Tay trước) · E-HSMT Thiết bị mạng · Sát mốc 36 tháng (08/01)"),
        ("CASE-04", "Nhóm A (Tay trước) · E-HSMT Phần mềm Y tế · Scan 180 trang"),
        ("CASE-05", "Nhóm A (Tay trước) · E-HSMT Hạ tầng DC · Có dấu hiệu hạn chế hãng"),
        ("CASE-06", "Nhóm B (Tool trước) · E-HSMT Tích hợp SI · Thiếu HĐ NL-03"),
        ("CASE-07", "Nhóm B (Tool trước) · E-HSMT An toàn thông tin · Scan 155 trang"),
        ("CASE-08", "Nhóm B (Tool trước) · E-HSMT Chuyển đổi số · Sát biên 1 ngày (07/01)"),
        ("CASE-09", "Nhóm B (Tool trước) · E-HSMT Hạ tầng Cloud · Liên danh 2 bên"),
        ("CASE-10", "Nhóm B (Tool trước) · E-HSMT SOC/SIEM · Scan 210 trang"),
    ]
    for idx, (cid, desc) in enumerate(lab_cases, start=21):
        ws.cell(idx, 1, cid).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 1).font = Font(name="Consolas", size=9.2, bold=True, color=NAVY)
        ws.cell(idx, 2, desc)
        ws.cell(idx, 3, None).font = FONT_INPUT
        ws.cell(idx, 4, None).font = FONT_INPUT
        ws.cell(idx, 5, f'=IF(AND(ISNUMBER(C{idx}),ISNUMBER(D{idx}),C{idx}>0),(D{idx}-C{idx})/C{idx},"Chờ đo V2")')
        ws.cell(idx, 5).number_format = "0.0%"
        ws.cell(idx, 5).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 6, None).font = FONT_INPUT
        ws.cell(idx, 7, None).font = FONT_INPUT
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        ws.row_dimensions[idx].height = 30

    ws.cell(31, 1, "TỔNG HỢP")
    ws.cell(31, 2, "TRUNG VỊ (MEDIAN) / TỔNG LỖI TRÊN ĐỦ 10/10 HỒ SƠ (Tự tính khi nhập số liệu Vòng 2)")
    ws.cell(31, 3, '=IF(COUNT(C21:C30)>0,MEDIAN(C21:C30),"Chờ đo V2")').number_format = "#,##0.0"
    ws.cell(31, 4, '=IF(COUNT(D21:D30)>0,MEDIAN(D21:D30),"Chờ đo V2")').number_format = "#,##0.0"
    ws.cell(31, 5, '=IF(AND(ISNUMBER(C31),ISNUMBER(D31),C31>0),(D31-C31)/C31,"Mục tiêu ≤ -50%")').number_format = "0.0%"
    ws.cell(31, 6, '=IF(COUNT(F21:F30)>0,SUM(F21:F30),"Mục tiêu = 0")').number_format = "#,##0"
    ws.cell(31, 7, '=IF(COUNT(G21:G30)>0,AVERAGE(G21:G30),"Mục tiêu ≥ 95%")').number_format = "0.0%"
    for col in range(3, 8):
        ws.cell(31, col).alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 31, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[31].height = 38

    set_col_widths(ws, [26, 38, 22, 22, 26, 28, 34])
    ws.freeze_panes = "A4"
    setup_print(ws, 7, 31)


# ============================================================================
# SHEET 5: RISK REGISTER (DYNAMIC % REDUCTION + CHART) & 0-AGPL OSS AUDIT
# ============================================================================
def build_sheet5_risk(wb):
    ws = wb.create_sheet("5_Risk_Compliance_Register")
    ws.sheet_properties.tabColor = AMBER_TXT
    style_banner(
        ws, 9,
        "MA TRẬN QUẢN TRỊ RỦI RO (GIẢM 83,3%), TUÂN THỦ PHÁP LÝ 2026 & MÃ NGUỒN MỞ 0-AGPL",
        "Khung tham chiếu 2026: Luật 22/2023/QH15, NĐ 214/2025, TT 79/2025/TT-BTC (04/08/2025) & Luật 91/2025/QH15, NĐ 356/2025/NĐ-CP (01/01/2026)"
    )

    style_section(ws, 4, 9, "A. ĐĂNG KÝ & KIỂM SOÁT 7 RỦI RO TRỌNG YẾU (TỰ ĐỘNG TÍNH ĐIỂM GỐC & % MỨC GIẢM)")
    style_table_header(ws, 5, ["Mã", "Nhóm Rủi ro", "Mô tả Rủi ro Trọng yếu", "Xác suất (1–5)", "Tác động (1–5)", "Điểm Gốc", "Biện pháp Kiểm soát Kỹ thuật & Pháp lý Cụ thể", "Điểm Sau", "% Giảm"])

    risks = [
        ("R-01", "AI Hallucination & Cổng Xuất", "LLM tự suy diễn thông số kỹ thuật hoặc chấm 'Sẵn sàng nộp' khi còn lỗi chặn bắt buộc", 4, 5, "Citation Lock 3 bước [Source#Page]; tách cứng Cổng Đủ Điều Kiện Xuất (0 lỗi chặn) khỏi điểm rà soát; tệp ngoài chưa OCR không mở cổng; Python kiểm 100% số/ngày.", 3),
        ("R-02", "Văn bản Pháp lý Lỗi thời", "Trích dẫn thông tư hết hiệu lực (VD TT 22/2024 đã bị TT 79/2025/TT-BTC thay từ 04/08/2025)", 4, 5, "Rule Versioning cho Legal KB theo ngày phát hành E-HSMT; trích yêu cầu trực tiếp từ chính hồ sơ mời thầu; bắt buộc Pháp chế rà soát trước khi gửi.", 3),
        ("R-03", "Bảo mật & Chủ quyền Dữ liệu", "Rò rỉ bí mật đơn giá bỏ thầu, BCTC, hợp đồng khách hàng ra dịch vụ AI công cộng nước ngoài", 4, 5, "Triển khai 100% nội địa trên VNPT Cloud (ISO 27001, ATTT Cấp 3) hoặc AWS Private VPC (G-AsiaPacific · PrivateLink); 0 byte ra LLM công cộng; AES-256 & BYOK.", 3),
        ("R-04", "Dữ liệu cá nhân (NĐ 356/2025)", "Lộ CCCD nhân sự qua giao diện hoặc trích dẫn sai NĐ 13/2023 (đã bị thay thế từ 01/01/2026)", 4, 4, "Chặn vai trò Pháp chế xem CCCD qua RBAC & TỰ ĐỘNG che lại khi đổi vai trò; dữ liệu demo giả lập; đề nghị Pháp chế rà soát đầy đủ Luật 91/2025 & NĐ 356/2025 trước triển khai thực.", 2),
        ("R-05", "OCR mờ & Phụ lục Sửa đổi", "Đọc sai bảng scan mờ hoặc bỏ sót yêu cầu đổi mới khi Chủ đầu tư ra Phụ lục sửa đổi sát hạn", 4, 4, "Cảnh báo OCR < 85% kèm ảnh crop trang gốc 1-click verify + Addendum Diff (v1.0→v1.1) chỉ chuyển dòng bị tác động sang chờ kiểm lại, giữ nguyên dòng không đổi.", 4),
        ("R-06", "Ngôn ngữ Công văn Làm rõ", "Dùng từ cáo buộc thiếu căn cứ pháp lý làm ảnh hưởng quan hệ hợp tác với Bên mời thầu", 3, 4, "Chuẩn hóa giọng văn trung lập ('có dấu hiệu hạn chế cạnh tranh — mời Pháp chế đối chiếu điều khoản & duyệt dự thảo'); tách theo mã gói & bắt buộc Human-in-the-loop.", 2),
        ("R-07", "Tiến độ Sprint 4 ngày & OSS", "Nối đồng thời 5 dịch vụ VNPT AI trong 4 ngày gặp giới hạn quota hoặc dính thư viện AGPL", 4, 4, "Phân tầng P0/P1 có circuit-breaker fallback, phân công rõ Đăng–Khoa–Vũ, kỷ luật Not Doing; 100% thư viện mã nguồn mở sạch bản quyền thương mại (0 AGPL).", 3),
    ]
    for idx, (code, grp, desc, prob, imp, mit, res) in enumerate(risks, start=6):
        ws.cell(idx, 1, code).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 1).font = Font(name="Consolas", size=9.5, bold=True, color=NAVY)
        ws.cell(idx, 2, grp).font = FONT_BOLD
        ws.cell(idx, 3, desc)
        ws.cell(idx, 4, prob).font = FONT_INPUT
        ws.cell(idx, 5, imp).font = FONT_INPUT
        ws.cell(idx, 4).alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 5).alignment = Alignment(horizontal="center", vertical="center")
        c_score = ws.cell(idx, 6, f"=D{idx}*E{idx}")
        c_score.alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 7, mit)
        c_res = ws.cell(idx, 8, res)
        c_res.font = FONT_INPUT
        c_res.alignment = Alignment(horizontal="center", vertical="center")
        c_red = ws.cell(idx, 9, f"=(H{idx}-F{idx})/F{idx}")
        c_red.number_format = "0.0%"
        c_red.alignment = Alignment(horizontal="center", vertical="center")
        apply_row_style(ws, idx, 9, fill_hex=SLATE_BG if idx % 2 == 0 else WHITE)
        c_score.fill = PatternFill("solid", fgColor=RED_BG if prob * imp >= 16 else AMBER_BG)
        c_score.font = Font(name="Calibri", size=9.8, bold=True, color=RED_TXT if prob * imp >= 16 else AMBER_TXT)
        c_res.fill = PatternFill("solid", fgColor=GREEN_BG)
        c_res.font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
        c_red.font = Font(name="Calibri", size=9.8, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 46

    r_avg = 13
    ws.cell(r_avg, 2, "TRUNG BÌNH TOÀN HỆ THỐNG (7 RỦI RO)")
    ws.cell(r_avg, 6, "=AVERAGE(F6:F12)").number_format = "0.0"
    ws.cell(r_avg, 7, "Điểm rủi ro trung bình giảm mạnh nhờ kết hợp kiểm soát kỹ thuật + Human-in-the-loop")
    ws.cell(r_avg, 8, "=AVERAGE(H6:H12)").number_format = "0.0"
    ws.cell(r_avg, 9, "=(H13-F13)/F13").number_format = "0.0%"
    apply_row_style(ws, r_avg, 9, fill_hex=TEAL_BG, bold=True, total=True)
    for col in (6, 8, 9):
        ws.cell(r_avg, col).alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[r_avg].height = 26

    # PART B: Commercial-Safe 0-AGPL OSS License Inventory (Cleanly merged to match wide columns!)
    style_section(ws, 15, 9, "B. DANH MỤC MÃ NGUỒN MỞ AN TOÀN THƯƠNG MẠI (0 THƯ VIỆN AGPL — KIỂM SOÁT QUA pip-licenses)")
    style_table_header(ws, 16, ["Thành phần / Thư viện", "", "Vai trò trong Hệ thống", "Giấy phép (License)", "", "An toàn Thương mại", "Ghi chú Kiểm soát Pháp lý", "", ""], fill_hex=NAVY)
    ws.merge_cells("A16:B16")
    ws.merge_cells("D16:E16")
    ws.merge_cells("G16:I16")
    oss = [
        ("FastAPI / Uvicorn / Pydantic", "API Gateway đồng bộ & kiểm định JSON Schema 3-Agent", "MIT", "An toàn (0 Copyleft)", "Không yêu cầu mở mã nguồn thương mại khi triển khai SaaS/Private VPC."),
        ("PostgreSQL + pgvector", "CSDL quan hệ + Vector Store cô lập theo tenant_id (RLS)", "PostgreSQL License", "An toàn (Permissive)", "Hỗ trợ sẵn trên cả VNPT Cloud Managed DB và Amazon RDS."),
        ("pdfplumber + pypdf", "Trích text-PDF gốc & tách trang trước khi gọi SmartReader", "MIT / BSD-3", "An toàn (0 AGPL)", "Thay thế hoàn toàn các thư viện AGPLv3 để sạch bản quyền doanh nghiệp."),
        ("Playwright / OpenPyXL / python-pptx", "Kiểm thử tự động E2E & xuất báo cáo/tài liệu kiểm toán", "Apache 2.0 / MIT", "An toàn (Permissive)", "Sử dụng minh bạch trong pipeline CI/CD và xuất tệp báo cáo."),
        ("Inter / Be Vietnam Pro Font", "Bộ chữ tiếng Việt chuẩn WCAG 2.1 AA đóng gói cục bộ", "SIL OFL 1.1", "An toàn (Free Embed)", "Cho phép nhúng thương mại tự do, không phụ thuộc CDN ngoài khi chạy nội địa."),
    ]
    for idx, (lib, role, lic, ok, note) in enumerate(oss, start=17):
        ws.merge_cells(start_row=idx, start_column=1, end_row=idx, end_column=2)
        ws.merge_cells(start_row=idx, start_column=4, end_row=idx, end_column=5)
        ws.merge_cells(start_row=idx, start_column=7, end_row=idx, end_column=9)
        ws.cell(idx, 1, lib).font = FONT_BOLD
        ws.cell(idx, 3, role)
        ws.cell(idx, 4, lic).alignment = Alignment(horizontal="center", vertical="center")
        c_ok = ws.cell(idx, 6, ok)
        c_ok.alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(idx, 7, note).font = FONT_NOTE
        apply_row_style(ws, idx, 9, fill_hex=WHITE if idx % 2 else SLATE_BG)
        c_ok.fill = PatternFill("solid", fgColor=GREEN_BG)
        c_ok.font = Font(name="Calibri", size=9.0, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 30

    # Native Risk Reduction Bar Chart
    r_chart = BarChart()
    r_chart.type = "col"
    r_chart.grouping = "clustered"
    r_chart.style = 10
    r_chart.title = "So sánh Điểm 7 Rủi ro Trọng yếu: Trước vs. Sau Kiểm soát (TB 17,1 → 2,9 / -83,3%)"
    r_chart.y_axis.title = "Điểm rủi ro (thang 25)"
    cats = Reference(ws, min_col=1, min_row=6, max_row=12)
    d_pre = Reference(ws, min_col=6, min_row=5, max_row=12)
    d_post = Reference(ws, min_col=8, min_row=5, max_row=12)
    r_chart.add_data(d_pre, titles_from_data=True)
    r_chart.add_data(d_post, titles_from_data=True)
    r_chart.set_categories(cats)
    r_chart.width = 21
    r_chart.height = 9.5
    ws.add_chart(r_chart, "A23")

    set_col_widths(ws, [8, 24, 34, 12, 12, 12, 46, 12, 12])
    ws.freeze_panes = "A6"
    setup_print(ws, 9, 41)


def main():
    wb = openpyxl.Workbook()
    build_sheet0_dashboard(wb)
    build_sheet1_tam(wb)
    build_sheet2_roi(wb)
    build_sheet3_competitive(wb)
    build_sheet4_eval(wb)
    build_sheet5_risk(wb)
    wb.save(OUT_FILE)
    print(f"Successfully generated v4.0 Excel: {OUT_FILE} ({OUT_FILE.stat().st_size:,} bytes, {len(wb.sheetnames)} sheets)")


if __name__ == "__main__":
    main()
