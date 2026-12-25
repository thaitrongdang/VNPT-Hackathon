"""Generates the double-counting-free, CFO-grade quantitative Excel workbook for AegisBid OS v3.0 (Team Hustler)."""
from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "submission_round1"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "04_AegisBid_OS_Market_ROI_Eval_Model.xlsx"

# Design Tokens (Sovereign Enterprise Palette)
NAVY = "0A2540"
BLUE = "0052CC"
LIGHT_BLUE = "E8F1FF"
TEAL_BG = "E6F6F4"
TEAL_TXT = "0D7A6F"
SLATE_BG = "F4F6F9"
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

FONT_TITLE = Font(name="Calibri", size=15, bold=True, color=WHITE)
FONT_SUBTITLE = Font(name="Calibri", size=10, italic=True, color="E2E8F0")
FONT_SEC = Font(name="Calibri", size=11, bold=True, color=NAVY)
FONT_HDR = Font(name="Calibri", size=10, bold=True, color=WHITE)
FONT_BODY = Font(name="Calibri", size=10, color="0F172A")
FONT_BOLD = Font(name="Calibri", size=10, bold=True, color="0F172A")
FONT_INPUT = Font(name="Calibri", size=10, bold=True, color=BLUE)
FONT_NOTE = Font(name="Calibri", size=9, italic=True, color="475569")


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
    ws.row_dimensions[row].height = 24


def style_table_header(ws, row, headers):
    fill = PatternFill("solid", fgColor=BLUE)
    ws.row_dimensions[row].height = 26
    for idx, text in enumerate(headers, 1):
        c = ws.cell(row, idx, text)
        c.font = FONT_HDR
        c.fill = fill
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDER_CELL


def apply_row_style(ws, row, max_col, fill_hex=None, bold=False, total=False):
    for c in range(1, max_col + 1):
        cell = ws.cell(row, c)
        if not cell.font or cell.font == Font():
            cell.font = FONT_BOLD if bold else FONT_BODY
        elif bold:
            cell.font = Font(name="Calibri", size=10, bold=True, color=cell.font.color)
        if fill_hex:
            cell.fill = PatternFill("solid", fgColor=fill_hex)
        cell.border = BORDER_TOTAL if total else BORDER_CELL
        if not cell.alignment or cell.alignment.vertical is None:
            cell.alignment = Alignment(vertical="center", wrap_text=True)


def set_col_widths(ws, widths):
    for idx, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w


def build_sheet1_tam(wb):
    ws = wb.active
    ws.title = "1_TAM_SAM_SOM"
    ws.views.sheetView[0].showGridLines = True
    style_banner(
        ws, 7,
        "AEGISBID OS v3.1 — MÔ HÌNH QUY MÔ THỊ TRƯỜNG (TAM – SAM – SOM) & DỰ PHÓNG ARR 3 NĂM",
        "Đội thi Hustler (Thái Trọng Đăng, Vi Tuấn Khoa, Lê Huỳnh Tấn Vũ) | VNPT AI Hackathon 2026 | Chủ đề 06 | Công thức động 100%"
    )

    style_section(ws, 4, 7, "A. SỐ LIỆU VĨ MÔ THỊ TRƯỜNG ĐẤU THẦU QUA MẠNG VIỆT NAM (NGUỒN CÔNG KHAI 2024–2025)")
    style_table_header(ws, 5, ["Chỉ tiêu Vĩ mô", "Giá trị", "Đơn vị", "Nguồn trích dẫn chính thức", "Ý nghĩa với AegisBid OS", "", ""])
    ws.merge_cells("E5:G5")
    macro = [
        ("Tỷ lệ đấu thầu qua mạng (2025)", 0.9999, "0.00%", "Báo Đấu thầu / Dân Trí / Thanh Niên (2025)", "100% quy trình số hóa trên e-GP -> dữ liệu đầu vào hoàn toàn số."),
        ("Số gói thầu triển khai qua mạng (2025)", 106113, "#,##0", "Hệ thống mạng đấu thầu quốc gia / Thanh Niên (2025)", "Lưu lượng E-HSMT lớn cần sàng lọc hàng loạt (Batch Triage) & kiểm toán."),
        ("Tổng gói thầu đăng tải theo Luật Đấu thầu (2025)", 124304, "#,##0", "DauThau.asia tổng hợp e-GP (2025)", "Tổng giá trị đạt 1.435.031 tỷ VNĐ (~1,435 triệu tỷ VNĐ)."),
        ("Tổng số Nhà thầu đăng ký trên e-GP (2025)", 220360, "#,##0", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Tập khách hàng mục tiêu TAM trực tiếp tại Việt Nam."),
        ("Tổng số Chủ đầu tư trên e-GP (2025)", 96290, "#,##0", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Độ đa dạng cao về mẫu E-HSMT & phụ lục sửa đổi."),
        ("Mức độ cạnh tranh TB (nhà thầu / gói thầu)", 2.78, "0.00", "Báo Công Lý (2025, tăng từ 2,29 năm 2024)", "Cạnh tranh tăng +21,4% -> đòi hỏi năng suất & kỷ luật kiểm toán cao hơn."),
        ("Doanh nghiệp công nghệ số Việt Nam (giữa 2025)", 75500, "#,##0", "Bộ TT&TT / Báo Đấu thầu (tăng từ 73.788 cuối 2024)", "Tập doanh nghiệp gốc của phân khúc khởi đầu (Beachhead ICT/SI/Cloud)."),
    ]
    for i, (name, val, fmt, src, note) in enumerate(macro, start=6):
        ws.merge_cells(start_row=i, start_column=5, end_row=i, end_column=7)
        ws.cell(i, 1, name).font = FONT_BODY
        c_val = ws.cell(i, 2, val)
        c_val.number_format = fmt
        c_val.font = FONT_INPUT
        c_val.alignment = Alignment(horizontal="right", vertical="center")
        ws.cell(i, 3, "%" if "%" in fmt else "Đơn vị").alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(i, 4, src).font = FONT_NOTE
        ws.cell(i, 5, note).font = FONT_BODY
        apply_row_style(ws, i, 7, fill_hex=SLATE_BG if i % 2 == 0 else WHITE)
        ws.row_dimensions[i].height = 22

    style_section(ws, 14, 7, "B. CẤU TRÚC GÓI CƯỚC SAAS & TRIỂN KHAI CÓ CHỦ QUYỀN (B2B PRICING MODEL — DỰ KIẾN)")
    style_table_header(ws, 15, ["Gói dịch vụ", "Đối tượng ICP", "Giá / Tháng (Tr VNĐ)", "Giá / Năm (Tr VNĐ)", "Hạ tầng triển khai", "Tỷ trọng dự kiến (Y1)", "Ghi chú giá trị"])
    tiers = [
        ("Starter Sovereign", "SME đấu thầu 2–5 gói/tháng", 3.0, "=C16*12", "VNPT Cloud Multi-tenant cô lập", 0.35, "Batch Triage + Shredder + Citation Drafting"),
        ("Pro Bid Team", "DN CNTT/SI 6–10 gói/tháng", 6.0, "=C17*12", "VNPT Cloud / AWS VPC riêng", 0.50, "Đủ 4 module + 3-Agent Audit + Addendum Diff + P1"),
        ("Enterprise VPC", "Tập đoàn / SI lớn (>10 gói/tháng)", 15.0, "=C18*12", "Dedicated VNPT Cloud ATTT L3 / AWS Private VPC", 0.15, "Custom RAG + SSO + SLA 99,95% + BYOK HSM"),
    ]
    for idx, row_data in enumerate(tiers, start=16):
        for c_i, v in enumerate(row_data, 1):
            ws.cell(idx, c_i, v)
        ws.cell(idx, 3).font = FONT_INPUT
        ws.cell(idx, 3).number_format = "#,##0.0"
        ws.cell(idx, 4).number_format = "#,##0.0"
        ws.cell(idx, 4).font = FONT_BOLD
        ws.cell(idx, 6).font = FONT_INPUT
        ws.cell(idx, 6).number_format = "0.0%"
        apply_row_style(ws, idx, 7, fill_hex=WHITE)
        ws.row_dimensions[idx].height = 24

    ws.cell(19, 1, "ARPA Bình quân gia quyền (Blended ARPA)")
    ws.cell(19, 2, "Cơ cấu dự kiến Giai đoạn Beachhead")
    ws.cell(19, 3, "=SUMPRODUCT(C16:C18,F16:F18)").number_format = "#,##0.00"
    ws.cell(19, 4, "=SUMPRODUCT(D16:D18,F16:F18)").number_format = "#,##0.00"
    ws.cell(19, 5, "Tương đương ~6,3 Tr/tháng (~75,6 Tr/năm)")
    ws.cell(19, 6, "=SUM(F16:F18)").number_format = "0.0%"
    ws.cell(19, 7, "Benchmark công khai: DauThau.info ~14–21 Tr/module/năm (chỉ săn tin)")
    apply_row_style(ws, 19, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[19].height = 24

    style_section(ws, 21, 7, "C. TÍNH TOÁN TAM – SAM – SOM (BOTTOM-UP CÔNG THỨC ĐỘNG)")
    style_table_header(ws, 22, ["Phân tầng thị trường", "Số doanh nghiệp mục tiêu", "Tỷ lệ lọc / Thị phần", "ARPA / Năm (Tr VNĐ)", "Quy mô (Tỷ VNĐ / Năm)", "Quy mô (Triệu USD)*", "Giả định & Căn cứ xác thực"])
    ws.cell(23, 1, "TAM — Toàn bộ nhà thầu e-GP Việt Nam")
    ws.cell(23, 2, "=B9").number_format = "#,##0"
    ws.cell(23, 3, 1.0).number_format = "0.0%"
    ws.cell(23, 4, 24.0).number_format = "#,##0.0"
    ws.cell(23, 4).font = FONT_INPUT
    ws.cell(23, 5, "=(B23*D23)/1000").number_format = "#,##0.0"
    ws.cell(23, 6, "=E23/25.4").number_format = "$#,##0.0"
    ws.cell(23, 7, "220.360 nhà thầu e-GP × 24 Tr/năm (giá bảo thủ cho đại trà SME)")
    apply_row_style(ws, 23, 7, fill_hex=WHITE)

    ws.cell(24, 1, "SAM — DN Công nghệ số & SI đấu thầu tích cực")
    ws.cell(24, 2, "=ROUND(B12*C24,0)").number_format = "#,##0"
    ws.cell(24, 3, 0.18).number_format = "0.0%"
    ws.cell(24, 3).font = FONT_INPUT
    ws.cell(24, 4, "=D19").number_format = "#,##0.0"
    ws.cell(24, 5, "=(B24*D24)/1000").number_format = "#,##0.0"
    ws.cell(24, 6, "=E24/25.4").number_format = "$#,##0.0"
    ws.cell(24, 7, "18% trong 75.500 DN công nghệ số (Bộ TT&TT 2025) có đấu thầu B2B/B2G thường xuyên")
    apply_row_style(ws, 24, 7, fill_hex=SLATE_BG)

    ws.cell(25, 1, "SOM Năm 3 (2029) — Mục tiêu chiếm lĩnh 3 năm")
    ws.cell(25, 2, "=C32").number_format = "#,##0"
    ws.cell(25, 3, "=B25/B24").number_format = "0.00%"
    ws.cell(25, 4, "=D32").number_format = "#,##0.0"
    ws.cell(25, 5, "=E32").number_format = "#,##0.0"
    ws.cell(25, 6, "=E25/25.4").number_format = "$#,##0.0"
    ws.cell(25, 7, "Đạt ~4,78% SAM nhờ kênh đồng bán (co-sell) cùng VNPT & G-AsiaPacific")
    apply_row_style(ws, 25, 7, fill_hex=GREEN_BG, bold=True, total=True)
    for r in (23, 24, 25):
        ws.row_dimensions[r].height = 26

    style_section(ws, 28, 7, "D. LỘ TRÌNH TĂNG TRƯỞNG KHÁCH HÀNG & DOANH THU ĐỊNH KỲ DỰ PHÓNG (ARR 2027–2029)")
    style_table_header(ws, 29, ["Giai đoạn", "Phân khúc triển khai", "Số DN Trả phí", "ARPA / Năm (Tr VNĐ)", "ARR (Tỷ VNĐ)", "% Thị phần SAM", "Động lực tăng trưởng chính"])
    years = [
        ("Năm 1 (2027)", "Beachhead: DN CNTT/SI/Cloud", 80, "=D19", "=(C30*D30)/1000", "=C30/$B$24", "Pilot qua hệ sinh thái VNPT Cloud & G-AsiaPacific (AWS Partner)"),
        ("Năm 2 (2028)", "Mở rộng: Thiết bị y tế + Xây lắp", 260, "=D19*1.08", "=(C31*D31)/1000", "=C31/$B$24", "Ra mắt Live e-GP Sync & kênh đối tác chữ ký số VNPT-CA"),
        ("Năm 3 (2029)", "Quy mô toàn quốc (Đa ngành e-GP)", 650, "=D19*1.15", "=(C32*D32)/1000", "=C32/$B$24", "Enterprise VPC + Mạng lưới tư vấn đấu thầu & vnSocial Intel"),
    ]
    for idx, yd in enumerate(years, start=30):
        for c_i, v in enumerate(yd, 1):
            ws.cell(idx, c_i, v)
        ws.cell(idx, 3).font = FONT_INPUT
        ws.cell(idx, 3).number_format = "#,##0"
        ws.cell(idx, 4).number_format = "#,##0.0"
        ws.cell(idx, 5).number_format = "#,##0.00"
        ws.cell(idx, 5).font = FONT_BOLD
        ws.cell(idx, 6).number_format = "0.00%"
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 1 else WHITE)
        ws.row_dimensions[idx].height = 24

    ws.cell(33, 1, "*Lưu ý minh bạch: Tỷ giá tham chiếu 25.400 VNĐ/USD. Các con số tăng trưởng là dự phóng mô hình theo giả định, chưa xác nhận bằng hóa đơn thực tế.").font = FONT_NOTE

    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Dự phóng Doanh thu Định kỳ ARR (Tỷ VNĐ) 2027–2029"
    chart.y_axis.title = "Tỷ VNĐ"
    chart.x_axis.title = "Giai đoạn"
    data = Reference(ws, min_col=5, min_row=29, max_row=32)
    cats = Reference(ws, min_col=1, min_row=30, max_row=32)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.legend = None
    chart.width = 16
    chart.height = 9
    ws.add_chart(chart, "A35")

    set_col_widths(ws, [34, 24, 18, 22, 24, 18, 46])
    ws.freeze_panes = "A4"


def build_sheet2_roi(wb):
    ws = wb.create_sheet("2_Customer_ROI_Unit_Econ")
    style_banner(
        ws, 6,
        "MÔ HÌNH CÔNG SUẤT GIỜ CÔNG, LỢI ÍCH DỰ PHÓNG (0% TÍNH TRÙNG) & UNIT ECONOMICS VNPT AI",
        "Tách bạch công suất giờ dư thực tế & lợi nhuận tăng thêm (quy công 15%) · Giả định mô phỏng chưa xác nhận bằng thử nghiệm khách hàng"
    )

    style_section(ws, 4, 6, "A. MÔ HÌNH CÔNG SUẤT & TỶ LỆ LỢI ÍCH DỰ PHÓNG / PHÍ THUÊ BAO (01 DN CNTT/SI · ĐỘI THẦU 3+1 · 0% DOUBLE-COUNTING)")
    style_table_header(ws, 5, ["Chỉ tiêu Công suất / Tài chính (Giả định mô phỏng)", "Hiện tại (Baseline)", "Kịch bản Mục tiêu", "Kịch bản Thận trọng", "Đơn vị", "Cơ sở tính toán chống tính trùng (Audit-Proof)"])

    rows_a = [
        ("Số hồ sơ dự thầu nộp / tháng (trong trần triển khai SME)", 4, 8, 6, "#,##0", "Tăng 1,5x (thận trọng) – 2,0x (mục tiêu) trên cùng nhân sự"),
        ("Số hồ sơ dự thầu nộp / năm", "=B6*12", "=C6*12", "=D6*12", "#,##0", "48 -> 72 gói (thận trọng) / 96 gói (mục tiêu) mỗi năm"),
        ("Giờ công làm 1 bộ E-HSDT (SA + Bid Mgr + Pháp chế)", 52.0, 20.8, 26.0, "#,##0.0", "Giảm 50% (26h) đến 60% (20,8h) giờ công / hồ sơ"),
        ("TỔNG QUỸ GIỜ LÀM THẦU / NĂM (Công suất sử dụng)", "=B7*B8", "=C7*C8", "=D7*D8", "#,##0.0", "2.496h nền -> chỉ dùng 1.872h (thận trọng) hoặc 1.996,8h (mục tiêu)"),
        ("QUỸ GIỜ CÔNG SUẤT CÒN DƯ THỰC TẾ / NĂM (0% tính trùng)", 0, "=$B$9-C9", "=$B$9-D9", "#,##0.0", "Đã trừ hết giờ tái đầu tư làm thêm 24–48 gói mới -> dư thực 499,2h / 624h"),
        ("Đơn giá giờ công bình quân đội thầu + SA", 0.45, 0.45, 0.45, "#,##0.00", "Triệu VNĐ/giờ (~35–50 Tr/tháng/nhân sự kỹ thuật-thầu)"),
        ("Giá trị quy đổi Công suất giờ dư thực tế (Tr VNĐ/năm)*", 0, "=C10*C11", "=D10*D11", "#,##0.0", "*Chỉ tính phần giờ DƯ THỰC (không tính trùng giờ đã dùng làm thêm gói)"),
        ("Tỷ lệ thắng thầu tổng thể giả định (Win Rate)", 0.18, 0.22, 0.20, "0.0%", "Giả định tăng +2% (thận trọng) đến +4% (mục tiêu)"),
        ("Số gói thầu trúng / năm (giả định)", "=B7*B13", "=C7*C13", "=D7*D13", "#,##0.0", "Nằm trong giới hạn năng lực triển khai & hạn mức bảo lãnh của DN vừa"),
        ("Giá trị trung bình 1 gói CNTT SME (Tr VNĐ)", 8000, 8000, 8000, "#,##0", "8 Tỷ VNĐ/gói (giả định thận trọng cho phân khúc SME/SI)"),
        ("Biên lợi nhuận ròng dự án CNTT (%)", 0.08, 0.08, 0.08, "0.0%", "8% biên ròng sau thuế & chi phí tài chính"),
        ("Lợi nhuận ròng tăng thêm quy công 15% cho phần mềm (Tr VNĐ)", 0, "=(C14-$B$14)*C15*C16*0.15", "=(D14-$B$14)*D15*D16*0.15", "#,##0.0", "Hệ số quy công phần mềm thận trọng: chỉ tính 15% lợi nhuận tăng thêm"),
        ("Chi phí thuê bao AegisBid OS Pro / năm (Tr VNĐ)", 0, "='1_TAM_SAM_SOM'!D17", "='1_TAM_SAM_SOM'!D17", "#,##0.0", "Liên kết động tới gói Pro Sheet 1 (6 Tr/tháng × 12 tháng)"),
        ("TỔNG LỢI ÍCH RÒNG DỰ PHÓNG / NĂM (Sau trừ phí, Tr VNĐ)", 0, "=C12+C17-C18", "=D12+D17-D18", "#,##0.0", "Gồm công suất giải phóng thực tế (0% trùng) + lợi nhuận quy công - phí"),
        ("TỶ LỆ LỢI ÍCH RÒNG / PHÍ THUÊ BAO (Net Benefit-to-Fee)", 0, "=C19/C18", "=D19/D18", "0.0\"x\"", "10,6x (Thận trọng) – 18,8x (Mục tiêu) — Công thức Net đúng chuẩn CFO"),
        ("Tỷ lệ Lợi ích Ròng CHỈ TỪ LỢI NHUẬN MỚI (Bỏ hẳn quy đổi giờ)", 0, "=(C17-C18)/C18", "=(D17-D18)/D18", "0.0\"x\"", "6,7x (Thận trọng) – 15,6x (Mục tiêu) ngay cả khi định giá giờ dư = 0đ!"),
        ("Thời gian hoàn vốn dự phóng theo lợi ích quy đổi (Tháng)", 0, "=C18/((C12+C17)/12)", "=D18/((D12+D17)/12)", "0.0\" tháng\"", "Dự phóng theo tổng lợi ích quy đổi (0,6 – 1,0 tháng; chưa đo thực tế)"),
    ]
    for i, (label, b, c, d, fmt, note) in enumerate(rows_a, start=6):
        ws.cell(i, 1, label)
        for col_idx, val in ((2, b), (3, c), (4, d)):
            cell = ws.cell(i, col_idx, val)
            cell.number_format = fmt
            if not isinstance(val, str):
                cell.font = FONT_INPUT
        ws.cell(i, 5, "Số / Giờ / Tr VNĐ").alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(i, 6, note).font = FONT_NOTE
        is_hl = i in (9, 10, 19, 20, 21, 22)
        fill = GREEN_BG if i in (19, 20, 21, 22) else (TEAL_BG if i in (9, 10) else (SLATE_BG if i % 2 == 0 else WHITE))
        apply_row_style(ws, i, 6, fill_hex=fill, bold=is_hl, total=(i == 22))
        ws.row_dimensions[i].height = 23

    # Part B: Unit Economics with Dynamic Monthly Volume Cell!
    style_section(ws, 24, 6, "B. ƯỚC TÍNH CHI PHÍ TÀI NGUYÊN VNPT AI API & BIÊN LỢI NHUẬN GỘP SAAS (CÓ Ô CHỌN SẢN LƯỢNG ĐỘNG)")
    ws.cell(25, 1, "SẢN LƯỢNG GIẢ ĐỊNH ĐỂ KIỂM THỬ BIÊN GỘP (Gói / Tháng — Mức dùng cao = 10)")
    c_vol = ws.cell(25, 2, 10)
    c_vol.font = FONT_INPUT
    c_vol.number_format = "#,##0"
    ws.merge_cells("C25:F25")
    ws.cell(25, 3, "Thay đổi ô B25 (6, 8 hoặc 10 gói/tháng) để kiểm thử độ nhạy biên gộp; bảng độ nhạy 3 mức ở dòng 35–37.").font = FONT_NOTE
    apply_row_style(ws, 25, 6, fill_hex=AMBER_BG, bold=True)
    ws.row_dimensions[25].height = 23

    style_table_header(ws, 26, ["Thành phần Tài nguyên / Hạ tầng", "Định mức / 01 Gói E-HSMT (186 trang)", "Đơn giá ước tính (VNĐ)", "Chi phí / Gói (VNĐ)", "Chi phí / Tháng (theo ô B25)", "Ghi chú tối ưu chi phí (chưa xác nhận bằng hóa đơn)"])

    cogs = [
        ("VNPT SmartReader (OCR + Bóc tách bảng · P0)", 200, 350, "=B27*C27", "=D27*$B$25", "Chỉ OCR các trang scan/bảng phức tạp; text-PDF dùng parser nội bộ"),
        ("VNPT SmartBot Nâng cao (RAG + Drafting + 3-Agent · P0)", 120, 450, "=B28*C28", "=D28*$B$25", "Đơn vị: nghìn token (120K/gói); rule ngày/Webform↔PDF chạy Python 0đ"),
        ("VNPT SmartVoice (War-Room STT 15' + Brief TTS 2' · P1)", 17, 1200, "=B29*C29", "=D29*$B$25", "Đơn vị: phút audio xử lý (mô-đun P1 tùy chọn)"),
        ("VNPT eKYC (Xác thực chuyên gia thuê ngoài / liên danh · P1)", 8, 2500, "=B30*C30", "=D30*$B$25", "Chỉ gọi cho chuyên gia thuê ngoài/đối tác liên danh (không chạy cho HR cơ hữu)"),
        ("VNPT Cloud / AWS VPC (Compute + Vector DB + Storage)", 1, 25000, "=B31*C31", "=D31*$B$25", "Phân bổ chi phí hạ tầng private container & encrypted storage"),
    ]
    for i, row_d in enumerate(cogs, start=27):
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
        ws.row_dimensions[i].height = 22

    ws.cell(32, 1, "TỔNG CHI PHÍ BIẾN ĐỔI ƯỚC TÍNH (COGS)")
    ws.cell(32, 4, "=SUM(D27:D31)").number_format = "#,##0"
    ws.cell(32, 5, "=SUM(E27:E31)").number_format = "#,##0"
    ws.cell(32, 6, "~189.400 VNĐ/gói thầu ước tính (dựa trên giả định đơn giá API)")
    apply_row_style(ws, 32, 6, fill_hex=SLATE_BG, bold=True)

    ws.cell(33, 1, "Doanh thu thuê bao gói Pro / Khách hàng / Tháng (Liên kết Sheet 1)")
    ws.cell(33, 5, "='1_TAM_SAM_SOM'!C17*1000000").number_format = "#,##0"
    ws.cell(33, 5).font = FONT_BOLD
    ws.cell(33, 6, "Liên kết động tới ô C17 Sheet 1 (6.000.000 VNĐ/tháng)")
    apply_row_style(ws, 33, 6, fill_hex=WHITE)

    ws.cell(34, 1, "BIÊN LỢI NHUẬN GỘP SAAS TẠI MỨC Ô B25 (%)")
    ws.cell(34, 5, "=(E33-E32)/E33").number_format = "0.00%"
    ws.cell(34, 6, "Tại 10 gói/tháng (mức dùng cao) = 68,43%")
    apply_row_style(ws, 34, 6, fill_hex=TEAL_BG, bold=True, total=True)

    # Sensitivity table for 6, 8, 10 bids/mo
    for idx, (vol, lbl) in enumerate([(6, "Mức Thận trọng (6 gói/tháng)"), (8, "Mức Mục tiêu (8 gói/tháng)"), (10, "Mức Dùng cao (10 gói/tháng)")], start=35):
        ws.cell(idx, 1, f"Độ nhạy Biên gộp — {lbl}")
        ws.cell(idx, 2, vol).number_format = "#,##0"
        ws.cell(idx, 4, f"=$D$32*B{idx}").number_format = "#,##0"
        ws.cell(idx, 5, f"=($E$33-D{idx})/$E$33").number_format = "0.00%"
        ws.cell(idx, 6, "Biên lợi nhuận gộp ước tính (81,06% · 74,75% · 68,43%)")
        apply_row_style(ws, idx, 6, fill_hex=SLATE_BG if idx % 2 else WHITE)
        ws.row_dimensions[idx].height = 21

    for r in (32, 33, 34):
        ws.row_dimensions[r].height = 23

    set_col_widths(ws, [46, 18, 18, 20, 22, 48])
    ws.freeze_panes = "A4"


def build_sheet3_competitive(wb):
    ws = wb.create_sheet("3_Competitive_Matrix_30pct")
    style_banner(
        ws, 7,
        "MA TRẬN SO SÁNH CẠNH TRANH & KIỂM CHỨNG ĐỘ NHẠY ≥ 30% (12 TÍNH NĂNG & RIÊNG 9 LÕI THUẦN ĐẤU THẦU)",
        "Nguồn đối chiếu: tài liệu công khai tháng 12/2026 (DauThau.info, AutogenAI, Sweetspot) · Chưa kiểm thử trả phí độc lập · Ghi rõ trạng thái Prototype vs MVP V2"
    )

    style_table_header(ws, 4, [
        "STT", "12 Tính năng Cốt lõi Quy trình Đấu thầu Có Chủ quyền (kèm trạng thái hiện tại)",
        "AegisBid OS (Mục tiêu)", "DauThau.info (VN)", "AutogenAI (Global)", "Sweetspot (US GovCon)", "ChatGPT / Copilot thuần"
    ])

    features = [
        (1, "Bóc tách E-HSMT tiếng Việt PDF scan & bảng phức tạp (SmartReader · V2 live)", 1.0, 0.0, 0.5, 0.5, 0.5),
        (2, "Rà soát dấu hiệu hạn chế cạnh tranh theo Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC", 1.0, 0.5, 0.0, 0.0, 0.0),
        (3, "Tự động dự thảo Công văn Làm rõ E-HSMT + Theo dõi tác động Phụ lục sửa đổi v1.0→v1.1", 1.0, 0.0, 0.0, 0.0, 0.5),
        (4, "Batch Opportunity Triage ngữ nghĩa + Điều phối xung đột chuyên gia giữa nhiều gói GO", 1.0, 0.5, 0.5, 1.0, 0.0),
        (5, "Soạn thảo E-HSDT & Bảng Đáp ứng có Khóa Trích dẫn (Citation Lock 0% bịa)", 1.0, 0.0, 1.0, 0.5, 0.0),
        (6, "Giả lập Tổ Chuyên gia Chấm thầu 3 Agent phản biện + Cổng tách rời điều kiện xuất", 1.0, 0.0, 0.5, 0.0, 0.0),
        (7, "Deterministic Rule Engine: Webform↔PDF độc lập, hạn bảo lãnh, mốc 36 tháng & liên danh", 1.0, 0.0, 0.0, 0.5, 0.0),
        (8, "Phát hiện Xung đột Lịch Huy động Nhân sự đa gói ('đeo nhiều tròng' — Cross-Bid Graph)", 1.0, 0.0, 0.0, 0.0, 0.0),
        (9, "Triển khai AI Có Chủ quyền tại Việt Nam (VNPT Cloud ATTT L3 / AWS Private VPC)", 1.0, 1.0, 0.0, 0.0, 0.0),
        (10, "[Hệ sinh thái P1] VNPT eKYC xác thực chuyên gia thuê ngoài/liên danh & ẩn danh PII (Luật 91/2025 · NĐ 356/2025)", 1.0, 0.0, 0.0, 0.0, 0.0),
        (11, "[Hệ sinh thái P1] Voice Bid War-Room & Audio Brief 90s (VNPT SmartVoice STT/TTS)", 1.0, 0.0, 0.0, 0.0, 0.5),
        (12, "[Hệ sinh thái P1] Giao diện thích ứng 3 vai trò theo hành vi + RBAC (VNPT SmartUX)", 1.0, 0.5, 0.5, 0.5, 0.0),
    ]

    for idx, row_d in enumerate(features, start=5):
        for c_i, val in enumerate(row_d, 1):
            cell = ws.cell(idx, c_i, val)
            if c_i >= 3:
                cell.number_format = "0.0"
                cell.alignment = Alignment(horizontal="center", vertical="center")
                if val == 1.0:
                    cell.fill = PatternFill("solid", fgColor=GREEN_BG)
                    cell.font = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
                elif val == 0.5:
                    cell.fill = PatternFill("solid", fgColor=AMBER_BG)
                    cell.font = Font(name="Calibri", size=10, bold=True, color=AMBER_TXT)
                else:
                    cell.fill = PatternFill("solid", fgColor=RED_BG)
                    cell.font = Font(name="Calibri", size=10, color=RED_TXT)
            else:
                cell.alignment = Alignment(horizontal="center" if c_i == 1 else "left", vertical="center", wrap_text=True)
                cell.font = FONT_BODY
            cell.border = BORDER_CELL
        ws.row_dimensions[idx].height = 28

    r_tot = 17
    ws.cell(r_tot, 2, "TỔNG ĐIỂM ĐÁP ỨNG (TRÊN 12 TÍNH NĂNG ĐẦY ĐỦ)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_tot, c_i, f"=SUM({col}5:{col}16)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_tot, 7, fill_hex=SLATE_BG, bold=True)

    r_cov = 18
    ws.cell(r_cov, 2, "TỶ LỆ ĐỘ PHỦ TÍNH NĂNG (%)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_cov, c_i, f"={col}17/12")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_cov, 7, fill_hex=WHITE, bold=True)

    r_diff = 19
    ws.cell(r_diff, 2, "MỨC ĐỘ KHÁC BIỆT AEGISBID OS SO VỚI ĐỐI THỦ (%)")
    ws.cell(r_diff, 3, "Chuẩn đối chiếu").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_diff, c_i, f"=($C$17-{col}17)/$C$17")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_diff, 7, fill_hex=TEAL_BG, bold=True, total=True)

    r_pass = 20
    ws.cell(r_pass, 2, "KẾT LUẬN ĐẠT NGƯỠNG ≥ 30% KHÁC BIỆT (TIÊU CHÍ 3.2)")
    ws.cell(r_pass, 3, "—").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_pass, c_i, f'=IF({col}19>=0.3,"ĐẠT (>30%)","KHÔNG ĐẠT")')
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.font = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
        c.fill = PatternFill("solid", fgColor=GREEN_BG)
        c.border = BORDER_CELL
    ws.cell(r_pass, 2).font = FONT_BOLD
    ws.cell(r_pass, 2).fill = PatternFill("solid", fgColor=GREEN_BG)
    ws.cell(r_pass, 2).border = BORDER_CELL
    ws.cell(r_pass, 3).border = BORDER_CELL

    style_section(ws, 22, 7, "KIỂM CHỨNG ĐỘ NHẠY CHỐNG CHERRY-PICKING: CHỈ SO SÁNH 9 TÍNH NĂNG LÕI THUẦN ĐẤU THẦU (DÒNG 1–9, LOẠI TRỪ P1)")
    ws.cell(23, 2, "Tổng điểm trên riêng 9 tính năng lõi thuần Đấu thầu (Dòng 1–9)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(23, c_i, f"=SUM({col}5:{col}13)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 23, 7, fill_hex=SLATE_BG, bold=True)

    ws.cell(24, 2, "Khác biệt thuần trên 9 tính năng lõi (vẫn vượt >2,4 lần ngưỡng 30%)")
    ws.cell(24, 3, "Chuẩn (9,0/9)").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 8):
        col = get_column_letter(c_i)
        c = ws.cell(24, c_i, f"=($C$23-{col}23)/$C$23")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, 24, 7, fill_hex=GREEN_BG, bold=True, total=True)

    for r in (17, 18, 19, 20, 23, 24):
        ws.row_dimensions[r].height = 25

    set_col_widths(ws, [7, 58, 17, 17, 17, 18, 18])
    ws.freeze_panes = "A5"


def build_sheet4_eval(wb):
    ws = wb.create_sheet("4_AI_Eval_Metrics_KPI")
    style_banner(
        ws, 7,
        "KHUNG ĐÁNH GIÁ CHẤT LƯỢNG AI & KẾ HOẠCH THỬ NGHIỆM ĐỐI CHỨNG 10 HỒ SƠ ẨN DANH",
        "Đáp ứng Tiêu chí 4.3 (Vòng 1): Mục tiêu kiểm chứng thực nghiệm ở Vòng 2 (chưa đo trên dữ liệu thật ở Prototype Vòng 1)"
    )
    style_table_header(ws, 4, ["Phân hệ AI", "Chỉ số đo lường (Metric)", "Baseline (Đọc tay / LLM thường)", "Mục tiêu MVP V2", "Mục tiêu Production", "Thiết kế Tập Kiểm thử", "Phương pháp Đánh giá Đối chứng"])

    metrics = [
        ("SmartReader OCR & Shredder (P0)", "CER & Table Cell F1 trên phụ lục scan + độ chính xác trích trang gốc", "CER 6–9% / Table F1 ~72%", "CER ≤ 3% / Table F1 ≥ 90%", "CER ≤ 1,5% / F1 ≥ 96%", "10 hồ sơ E-HSMT thật ẩn danh (đủ, thiếu & sát mốc ngày)", "So khớp đáp án gán nhãn trước của chuyên gia nghiệp vụ + tỷ lệ mở đúng trang trích dẫn"),
        ("Rà soát Hạn chế Cạnh tranh (P0)", "Recall phát hiện dấu hiệu hạn chế & Tỷ lệ cảnh báo nhầm (FPR)", "Recall ~45% (đọc vội thủ công)", "Recall ≥ 85% / FPR ≤ 20%", "Recall ≥ 94% / FPR ≤ 10%", "30 tình huống đối chiếu Luật 22/2023 (Đ44) & TT 79/2025/TT-BTC", "Đánh giá chéo bởi chuyên gia pháp chế; công bố rõ từng ca đúng/sai"),
        ("Citation-Locked Drafting (P0)", "Unsupported Claim Rate (Tỷ lệ phát ngôn không nguồn) & Abstention", "12%–22% (LLM không khóa nguồn)", "< 1,0% / Abstain ≥ 95%", "0,0% (chặn cứng hệ thống)", "100 câu kỹ thuật CNTT/Cloud (70 có nguồn, 30 cố tình thiếu nguồn)", "Automated Citation Verifier + kiểm tra chặn cứng khi thiếu datasheet"),
        ("Deterministic Rule Engine (P0)", "Chính xác bắt lỗi 36 tháng sát biên (07/08/09-01-2024), Webform↔PDF & liên danh", "Sai sót 15%–25% khi dùng LLM thuần", "100% Precision & 100% Recall", "100% Precision & 100% Recall", "50 unit & boundary test cases (Pytest, gồm ca sát mốc 1 ngày & lệch giá)", "Automated Unit & Property-Based Testing (tách biệt hoàn toàn khỏi LLM)"),
        ("Thử nghiệm Đổi chéo 10 Hồ sơ (V2)", "Thời gian trung vị tới quyết định Go/No-Go & Số lỗi bắt buộc bỏ sót", "Đọc tay đối chứng trên cùng 10 hồ sơ", "Giảm ≥ 50% thời gian · 0 lỗi bỏ sót", "Giảm ≥ 60% thời gian · 0 lỗi sót", "Đổi chéo 2 nhóm 5+5 hồ sơ (đọc tay vs có công cụ) tránh nhớ đáp án", "Công bố đủ 10/10 ca; KHÔNG suy diễn trực tiếp thành tỷ lệ thắng thầu từ phép thử nhỏ"),
        ("SmartVoice & eKYC (P1)", "WER tiếng Việt, Action Recall & eKYC Accuracy (có fallback an toàn)", "Ghi chép miệng mất ~40% action", "WER ≤ 10% · eKYC ≥ 98%", "WER ≤ 6% · eKYC ≥ 99,5%", "10 file họp mô phỏng thuật ngữ CNTT + hồ sơ chuyên gia giả lập", "JiWER benchmark + đối chiếu danh sách action chuẩn"),
    ]
    for idx, row_d in enumerate(metrics, start=5):
        for c_i, val in enumerate(row_d, 1):
            ws.cell(idx, c_i, val)
        ws.cell(idx, 1).font = FONT_BOLD
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 1 else WHITE)
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=GREEN_BG)
        ws.cell(idx, 4).font = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 44

    set_col_widths(ws, [26, 26, 22, 22, 22, 30, 34])
    ws.freeze_panes = "A5"


def build_sheet5_risk(wb):
    ws = wb.create_sheet("5_Risk_Compliance_Register")
    style_banner(
        ws, 8,
        "MA TRẬN QUẢN TRỊ RỦI RO & TUÂN THỦ PHÁP LÝ (RISK & COMPLIANCE REGISTER)",
        "Đáp ứng Tiêu chí 6.2 (Vòng 1) & 3.4 (Vòng 2): Luật 22/2023/QH15, NĐ 214/2025, TT 79/2025/TT-BTC, Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP (hiệu lực 01/01/2026)"
    )
    style_table_header(ws, 4, ["Mã", "Nhóm Rủi ro", "Mô tả Rủi ro Trọng yếu", "Xác suất (1–5)", "Tác động (1–5)", "Điểm Rủi ro Gốc", "Biện pháp Kiểm soát & Phòng ngừa", "Điểm Rủi ro Còn lại"])

    risks = [
        ("R-01", "AI Hallucination & Pháp lý", "LLM tự bịa thông số kỹ thuật hoặc chấm 'Sẵn sàng nộp' khi còn lỗi chặn bắt buộc", 4, 5, "Cơ chế Citation Lock bắt buộc [Source#Page]; tách cứng Cổng Đủ Điều Kiện Xuất (0 lỗi chặn) khỏi điểm rà soát minh họa; Deterministic Engine kiểm 100% số/ngày", 3),
        ("R-02", "Văn bản Pháp lý Lỗi thời", "Hệ thống trích dẫn thông tư đã hết hiệu lực (VD TT 22/2024 đã bị TT 79/2025/TT-BTC thay từ 04/08/2025)", 4, 5, "Quản trị Legal KB theo phiên bản hiệu lực (Rule Versioning theo ngày phát hành E-HSMT); trích yêu cầu trực tiếp từ chính E-HSMT; bắt buộc Pháp chế rà soát", 3),
        ("R-03", "Bảo mật & Chủ quyền Dữ liệu", "Rò rỉ bí mật đơn giá bỏ thầu, BCTC, hợp đồng khách hàng ra nhà cung cấp AI nước ngoài", 4, 5, "Triển khai 100% trên VNPT Cloud (ISO 27001, ATTT Cấp 3) hoặc AWS Private VPC (G-AsiaPacific); zero data retention bên thứ ba; mã hóa AES-256 & BYOK", 3),
        ("R-04", "Dữ liệu cá nhân (Luật 91/2025 · NĐ 356/2025)", "Lộ lọt CCCD nhân sự qua giao diện hoặc trích dẫn sai NĐ 13/2023 (đã hết hiệu lực từ 01/01/2026)", 4, 4, "Kiểm tra RBAC chặt (chặn vai trò Pháp chế xem CCCD) và TỰ ĐỘNG che lại khi đổi vai trò; dữ liệu demo giả lập; đề nghị Pháp chế rà soát đầy đủ NĐ 356/2025 trước vận hành thực", 2),
        ("R-05", "Chất lượng OCR & Phụ lục sửa đổi", "Đọc sai bảng scan mờ hoặc bỏ sót yêu cầu đổi mới khi Chủ đầu tư ra Phụ lục sửa đổi E-HSMT", 4, 4, "Hiển thị ảnh crop trang gốc 1-click verify + phân hệ Theo dõi Tác động Phụ lục Sửa đổi (v1.0→v1.1) chỉ khoanh đúng dòng thay đổi & bảo toàn mục đã duyệt", 4),
        ("R-06", "Ngôn ngữ Công văn Làm rõ", "Dùng từ cáo buộc 'cài cắm' thiếu căn cứ pháp lý đầy đủ làm xấu quan hệ với Bên mời thầu", 3, 4, "Chuẩn hóa ngôn ngữ trung lập ('có dấu hiệu hạn chế cạnh tranh — mời Pháp chế đối chiếu điều khoản & duyệt dự thảo'); Human-in-the-loop bắt buộc", 2),
        ("R-07", "Rủi ro Tiến độ Sprint 4 ngày V2", "Nối đồng thời 5 dịch vụ VNPT AI trong 4 ngày Tết Dương lịch có thể gặp giới hạn quota/sandbox", 4, 4, "Phân tầng P0 (Bắt buộc live 100%: SmartReader, SmartBot+, Rule Engine, 3-Agent, Batch Triage) vs P1 (SmartVoice, eKYC, SmartUX có fallback an toàn); kỷ luật Not Doing", 3),
    ]
    for idx, (code, grp, desc, prob, imp, mit, res) in enumerate(risks, start=5):
        ws.cell(idx, 1, code).alignment = Alignment(horizontal="center", vertical="center")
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
        apply_row_style(ws, idx, 8, fill_hex=SLATE_BG if idx % 2 == 1 else WHITE)
        c_score.fill = PatternFill("solid", fgColor=RED_BG if prob * imp >= 16 else AMBER_BG)
        c_score.font = Font(name="Calibri", size=10, bold=True, color=RED_TXT if prob * imp >= 16 else AMBER_TXT)
        c_res.fill = PatternFill("solid", fgColor=GREEN_BG)
        c_res.font = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
        ws.row_dimensions[idx].height = 46

    r_avg = 12
    ws.cell(r_avg, 2, "ĐIỂM RỦI RO TRUNG BÌNH TOÀN HỆ THỐNG")
    ws.cell(r_avg, 6, "=AVERAGE(F5:F11)").number_format = "0.0"
    ws.cell(r_avg, 7, "Điểm rủi ro trung bình giảm từ 17,1 xuống 2,9 (-83,3%):")
    ws.cell(r_avg, 8, "=AVERAGE(H5:H11)").number_format = "0.0"
    apply_row_style(ws, r_avg, 8, fill_hex=TEAL_BG, bold=True, total=True)
    ws.cell(r_avg, 6).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(r_avg, 8).alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[r_avg].height = 25

    set_col_widths(ws, [8, 22, 34, 13, 13, 15, 48, 16])
    ws.freeze_panes = "A5"


def main():
    wb = openpyxl.Workbook()
    build_sheet1_tam(wb)
    build_sheet2_roi(wb)
    build_sheet3_competitive(wb)
    build_sheet4_eval(wb)
    build_sheet5_risk(wb)
    wb.save(OUT_FILE)
    print(f"Successfully generated: {OUT_FILE} ({OUT_FILE.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
