"""Generates the formula-driven quantitative Excel workbook for AegisBid OS (Round 1 Submission)."""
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
        "AEGISBID OS — MÔ HÌNH QUY MÔ THỊ TRƯỜNG (TAM – SAM – SOM) & LỘ TRÌNH DOANH THU 3 NĂM",
        "Đội thi Hustler (Thái Trọng Đăng, Vi Tuấn Khoa, Lê Huỳnh Tấn Vũ) | VNPT AI Hackathon 2026 | Chủ đề 06 | Công thức động 100%"
    )

    # Context macro data
    style_section(ws, 4, 7, "A. SỐ LIỆU VĨ MÔ THỊ TRƯỜNG ĐẤU THẦU QUA MẠNG VIỆT NAM (CĂN CỨ THỰC CHỨNG 2024–2025)")
    style_table_header(ws, 5, ["Chỉ tiêu Vĩ mô", "Giá trị", "Đơn vị", "Nguồn trích dẫn chính thức", "Ý nghĩa với AegisBid OS", "", ""])
    ws.merge_cells("E5:G5")
    macro = [
        ("Tỷ lệ đấu thầu qua mạng (2025)", 0.9999, "0.00%", "Báo Đấu thầu / Dân Trí / Thanh Niên (2025)", "100% quy trình số hóa trên e-GP -> dữ liệu đầu vào hoàn toàn số."),
        ("Số gói thầu triển khai qua mạng (2025)", 106113, "#,##0", "Hệ thống mạng đấu thầu quốc gia / Thanh Niên (2025)", "Lưu lượng E-HSMT khổng lồ cần bóc tách & kiểm toán hàng ngày."),
        ("Tổng gói thầu đăng tải theo Luật Đấu thầu (2025)", 124304, "#,##0", "DauThau.asia tổng hợp e-GP (2025)", "Tổng giá trị đạt 1.435.031 tỷ VNĐ (~1,435 triệu tỷ VNĐ)."),
        ("Tổng số Nhà thầu đăng ký trên e-GP (2025)", 220360, "#,##0", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Tập khách hàng mục tiêu TAM trực tiếp tại Việt Nam."),
        ("Tổng số Chủ đầu tư trên e-GP (2025)", 96290, "#,##0", "Dân Trí / Hệ thống mạng đấu thầu quốc gia (2025)", "Độ đa dạng cao về yêu cầu kỹ thuật & rủi ro cài cắm E-HSMT."),
        ("Mức độ cạnh tranh TB (nhà thầu / gói thầu)", 2.78, "0.00", "Báo Công Lý (2025, tăng từ 2,29 năm 2024)", "Cạnh tranh tăng +21,4% -> đòi hỏi năng suất & tỷ lệ thắng cao hơn."),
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

    # Pricing tiers
    style_section(ws, 14, 7, "B. CẤU TRÚC GÓI CƯỚC SAAS & TRIỂN KHAI CÓ CHỦ QUYỀN (B2B PRICING MODEL)")
    style_table_header(ws, 15, ["Gói dịch vụ", "Đối tượng ICP", "Giá / Tháng (Tr VNĐ)", "Giá / Năm (Tr VNĐ)", "Hạ tầng triển khai", "Tỷ trọng dự kiến (Y1)", "Ghi chú giá trị"])
    tiers = [
        ("Starter Sovereign", "SME đấu thầu 2–5 gói/tháng", 3.0, "=C16*12", "VNPT Cloud Multi-tenant cô lập", 0.35, "Shredder + Trap Radar + Citation Drafting"),
        ("Pro Bid Team", "DN CNTT/SI 6–15 gói/tháng", 6.0, "=C17*12", "VNPT Cloud / AWS VPC riêng", 0.50, "Đủ 4 module + 3-Agent Audit + SmartVoice + eKYC"),
        ("Enterprise VPC", "Tập đoàn / SI lớn (>15 gói/tháng)", 15.0, "=C18*12", "Dedicated VNPT Cloud ATTT L3 / AWS Private VPC", 0.15, "Custom RAG + SSO + SLA 99,95% + BYOK HSM"),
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
    ws.cell(19, 7, "Benchmark: DauThau.info ~14–21 Tr/module/năm (chỉ săn tin)")
    apply_row_style(ws, 19, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[19].height = 24

    # TAM SAM SOM calculation
    style_section(ws, 21, 7, "C. TÍNH TOÁN TAM – SAM – SOM (BOTTOM-UP CÔNG THỨC ĐỘNG)")
    style_table_header(ws, 22, ["Phân tầng thị trường", "Số doanh nghiệp mục tiêu", "Tỷ lệ lọc / Thị phần", "ARPA / Năm (Tr VNĐ)", "Quy mô (Tỷ VNĐ / Năm)", "Quy mô (Triệu USD)*", "Giả định & Căn cứ xác thực"])
    # Exchange rate assumption cell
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
    ws.cell(24, 7, "18% trong 75.500 DN công nghệ số (Bộ TT&TT 2025) có hoạt động đấu thầu B2B/B2G thường xuyên")
    apply_row_style(ws, 24, 7, fill_hex=SLATE_BG)

    ws.cell(25, 1, "SOM Năm 3 (2029) — Mục tiêu chiếm lĩnh 3 năm")
    ws.cell(25, 2, "=C32").number_format = "#,##0"
    ws.cell(25, 3, "=B25/B24").number_format = "0.00%"
    ws.cell(25, 4, "=D32").number_format = "#,##0.0"
    ws.cell(25, 5, "=E32").number_format = "#,##0.0"
    ws.cell(25, 6, "=E25/25.4").number_format = "$#,##0.0"
    ws.cell(25, 7, "Đạt ~4,8% SAM nhờ kênh đồng bán (co-sell) cùng VNPT & G-AsiaPacific")
    apply_row_style(ws, 25, 7, fill_hex=GREEN_BG, bold=True, total=True)
    for r in (23, 24, 25):
        ws.row_dimensions[r].height = 26

    # 3-Year ARR Trajectory
    style_section(ws, 28, 7, "D. LỘ TRÌNH TĂNG TRƯỞNG KHÁCH HÀNG & DOANH THU ĐỊNH KỲ (ARR 2027–2029)")
    style_table_header(ws, 29, ["Giai đoạn", "Phân khúc triển khai", "Số DN Trả phí", "ARPA / Năm (Tr VNĐ)", "ARR (Tỷ VNĐ)", "% Thị phần SAM", "Động lực tăng trưởng chính"])
    years = [
        ("Năm 1 (2027)", "Beachhead: DN CNTT/SI/Cloud", 80, "=D19", "=(C30*D30)/1000", "=C30/$B$24", "Pilot qua hệ sinh thái VNPT & G-AsiaPacific (AWS Partner)"),
        ("Năm 2 (2028)", "Mở rộng: Thiết bị y tế + Xây lắp", 260, "=D19*1.08", "=(C31*D31)/1000", "=C31/$B$24", "Ra mắt Live e-GP Sync & vnSocial Competitor Intel"),
        ("Năm 3 (2029)", "Quy mô toàn quốc (Đa ngành e-GP)", 650, "=D19*1.15", "=(C32*D32)/1000", "=C32/$B$24", "Enterprise VPC + Mạng lưới đối tác tư vấn đấu thầu"),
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

    ws.cell(33, 1, "*Ghi chú quy đổi: Tỷ giá tham chiếu 25.400 VNĐ/USD. Các ô chữ xanh dương là biến đầu vào có thể thay đổi để kiểm thử độ nhạy.").font = FONT_NOTE

    # Native Bar Chart for ARR Growth
    chart = BarChart()
    chart.type = "col"
    chart.style = 10
    chart.title = "Dự báo Doanh thu Định kỳ ARR (Tỷ VNĐ) 2027–2029"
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

    set_col_widths(ws, [34, 24, 18, 22, 24, 18, 44])
    ws.freeze_panes = "A4"


def build_sheet2_roi(wb):
    ws = wb.create_sheet("2_Customer_ROI_Unit_Econ")
    style_banner(
        ws, 6,
        "PHÂN TÍCH ROI KHÁCH HÀNG & HIỆU QUẢ KINH TẾ ĐƠN VỊ (UNIT ECONOMICS + CHI PHÍ VNPT AI API)",
        "Chứng minh tiêu chí 2.3 (Tác động dự kiến), 3.3 (Mô hình tạo giá trị) & chuẩn bị Vòng 2 tiêu chí 3.3/4.2"
    )

    # Part A: Customer ROI
    style_section(ws, 4, 6, "A. MÔ HÌNH ROI CHO 01 DOANH NGHIỆP CNTT/SI ĐIỂN HÌNH (ĐỘI THẦU 3 NHÂN SỰ + 1 SA, KHÔNG TĂNG HEADCOUNT)")
    style_table_header(ws, 5, ["Chỉ số Vận hành / Tài chính", "Trước AegisBid OS", "Với AegisBid OS (Mục tiêu)", "Kịch bản Thận trọng", "Đơn vị", "Cơ sở giả định"])

    roi_rows = [
        ("Số gói thầu tham gia / tháng (xét trần triển khai SME)", 4, 8, 6, "#,##0", "Đề bài 06: Tăng thực tế 1,5x–2,0x (giữ trong trần triển khai & hạn mức bảo lãnh)"),
        ("Số gói thầu tham gia / năm", "=B6*12", "=C6*12", "=D6*12", "#,##0", "Tính tự động theo 12 tháng (48 -> 72 gói thận trọng / 96 gói mục tiêu)"),
        ("Giờ công làm 1 bộ E-HSDT (SA + Bid Mgr + Pháp chế)", 52, 20.8, 26.0, "#,##0.0", "Giảm 50%–60% thời gian (từ ~6,5 ngày xuống ~2,6 ngày)"),
        ("Đơn giá giờ công bình quân đội thầu + SA", 0.45, 0.45, 0.45, "#,##0.00", "Triệu VNĐ/giờ (~35–50 Tr/tháng/nhân sự kỹ thuật-thầu)"),
        ("Chi phí nhân công nội bộ / 1 bộ E-HSDT (Tr VNĐ)", "=B8*B9", "=C8*C9", "=D8*D9", "#,##0.0", "Chi phí tự thân doanh nghiệp lập 1 bộ hồ sơ"),
        ("Tỷ lệ vượt vòng đánh giá Kỹ thuật & Năng lực", 0.62, 0.86, 0.78, "0.0%", "Giảm >50% lỗi loại trực tiếp nhờ Adversarial Audit, Webform↔PDF & Trap Radar"),
        ("Tỷ lệ thắng thầu tổng thể (Win Rate)", 0.18, 0.22, 0.20, "0.0%", "Tăng thực tế +2% (thận trọng) đến +4% (mục tiêu)"),
        ("Số gói thầu trúng / năm", "=B7*B12", "=C7*C12", "=D7*D12", "#,##0.0", "Số hợp đồng mới trong giới hạn năng lực triển khai của DN CNTT vừa"),
        ("Giá trị trung bình 1 gói thầu CNTT SME trúng (Tr VNĐ)", 8000, 8000, 8000, "#,##0", "8 Tỷ VNĐ/gói (giả định thận trọng cho gói CNTT/SI tầm trung)"),
        ("Biên lợi nhuận ròng dự án CNTT (%)", 0.08, 0.08, 0.08, "0.0%", "Giả định thận trọng 8% lợi nhuận ròng sau thuế & chi phí tài chính"),
        ("Chi phí thuê bao AegisBid OS Pro / năm (Tr VNĐ)", 0, 72.0, 72.0, "#,##0.0", "6 Triệu VNĐ/tháng × 12 tháng"),
        ("Tiết kiệm chi phí nhân công / gói (quy đổi năm, Tr VNĐ)", 0, "=(B10-C10)*B7", "=(B10-D10)*B7", "#,##0.0", "Tiết kiệm trực tiếp trên chính 48 gói thầu nền ban đầu"),
        ("Lợi nhuận ròng tăng thêm từ gói thắng mới (Tr VNĐ/năm)", 0, "=(C13-B13)*C14*C15*0.15", "=(D13-B13)*D14*D15*0.15", "#,##0.0", "Hệ số quy công AI rất chặt: chỉ tính 15% đóng góp thuộc về phần mềm"),
        ("TỔNG GIÁ TRỊ KINH TẾ RÒNG TẠO RA / NĂM (Tr VNĐ)", 0, "=C17+C18-C16", "=D17+D18-D16", "#,##0.0", "Giá trị ròng sau khi trừ 100% phí bản quyền AegisBid OS"),
        ("ROI Năm đầu (Số lần hoàn vốn)", 0, "=(C17+C18)/C16", "=(D17+D18)/D16", "0.0\"x\"", "Thận trọng 15,5x · Mục tiêu thực tế 26,0x (đáng tin cậy trước CFO/CBO)"),
        ("Thời gian hoàn vốn (Payback Period — Tháng)", 0, "=C16/((C17+C18)/12)", "=D16/((D17+D18)/12)", "0.0\" tháng\"", "Hoàn vốn trong vòng 0,5 – 0,8 tháng vận hành"),
    ]
    for i, (label, b, c, d, fmt, note) in enumerate(roi_rows, start=6):
        ws.cell(i, 1, label)
        for col_idx, val in ((2, b), (3, c), (4, d)):
            cell = ws.cell(i, col_idx, val)
            cell.number_format = fmt
            if not isinstance(val, str):
                cell.font = FONT_INPUT
        ws.cell(i, 5, "Tỷ lệ / Tiền / Số").alignment = Alignment(horizontal="center", vertical="center")
        ws.cell(i, 6, note).font = FONT_NOTE
        is_tot = i in (19, 20, 21)
        apply_row_style(ws, i, 6, fill_hex=GREEN_BG if is_tot else (SLATE_BG if i % 2 == 0 else WHITE), bold=is_tot, total=(i == 21))
        ws.row_dimensions[i].height = 23

    # Part B: Unit Economics & VNPT AI API COGS
    style_section(ws, 23, 6, "B. ƯỚC TÍNH CHI PHÍ TÀI NGUYÊN VNPT AI API & BIÊN LỢI NHUẬN GỘP SAAS (UNIT ECONOMICS)")
    style_table_header(ws, 24, ["Thành phần Tài nguyên / Hạ tầng", "Định mức / 01 Gói E-HSMT (186 trang)", "Đơn giá ước tính (VNĐ)", "Chi phí / Gói (VNĐ)", "Chi phí / Tháng (10 gói, VNĐ)", "Ghi chú tối ưu chi phí"])

    cogs = [
        ("VNPT SmartReader (OCR + Bóc tách bảng)", 200, 350, "=B25*C25", "=D25*10", "Chỉ OCR các trang scan/bảng phức tạp; text-PDF dùng parser nội bộ"),
        ("VNPT SmartBot Nâng cao (RAG + Drafting + 3-Agent)", 120, 450, "=B26*C26", "=D26*10", "Đơn vị: nghìn token (120K tokens/gói); rule toán/ngày chạy Python 0đ"),
        ("VNPT SmartVoice (War-Room STT 15' + Brief TTS 2')", 17, 1200, "=B27*C27", "=D27*10", "Đơn vị: phút audio xử lý cho mỗi gói thầu"),
        ("VNPT eKYC (Xác thực chuyên gia thuê ngoài / liên danh)", 8, 2500, "=B28*C28", "=D28*10", "Gọi khi xác thực chuyên gia thuê ngoài/đối tác liên danh chống giả chứng chỉ"),
        ("VNPT Cloud / AWS VPC (Compute + Vector DB + Storage)", 1, 25000, "=B29*C29", "=D29*10", "Phân bổ chi phí hạ tầng private container & encrypted storage"),
    ]
    for i, row_d in enumerate(cogs, start=25):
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

    ws.cell(30, 1, "TỔNG CHI PHÍ BIẾN ĐỔI (COGS)")
    ws.cell(30, 4, "=SUM(D25:D29)").number_format = "#,##0"
    ws.cell(30, 5, "=SUM(E25:E29)").number_format = "#,##0"
    ws.cell(30, 6, "~189.400 VNĐ/gói thầu — thấp hơn >120 lần chi phí nhân công thủ công")
    apply_row_style(ws, 30, 6, fill_hex=SLATE_BG, bold=True)

    ws.cell(31, 1, "Doanh thu thuê bao gói Pro / Khách hàng / Tháng")
    ws.cell(31, 5, 6000000).number_format = "#,##0"
    ws.cell(31, 5).font = FONT_INPUT
    ws.cell(31, 6, "6.000.000 VNĐ/tháng (tương ứng Sheet 1_TAM_SAM_SOM)")
    apply_row_style(ws, 31, 6, fill_hex=WHITE)

    ws.cell(32, 1, "BIÊN LỢI NHUẬN GỘP SAAS (GROSS MARGIN %)")
    ws.cell(32, 5, "=(E31-E30)/E31").number_format = "0.0%"
    ws.cell(32, 6, "Biên gộp ~68,4% ở mức dùng cao (10 gói/tháng); >78% ở mức TB 6 gói/tháng")
    apply_row_style(ws, 32, 6, fill_hex=TEAL_BG, bold=True, total=True)
    for r in (30, 31, 32):
        ws.row_dimensions[r].height = 24

    set_col_widths(ws, [44, 18, 20, 20, 22, 46])
    ws.freeze_panes = "A4"


def build_sheet3_competitive(wb):
    ws = wb.create_sheet("3_Competitive_Matrix_30pct")
    style_banner(
        ws, 7,
        "MA TRẬN SO SÁNH CẠNH TRANH & CHỨNG MINH KHÁC BIỆT ≥ 30% TÍNH NĂNG CỐT LÕI",
        "Đáp ứng trực tiếp Tiêu chí 3.1 & 3.2 (Vòng 1): Quy ước điểm: 1.0 = Hỗ trợ chuyên sâu | 0.5 = Một phần/Thủ công | 0.0 = Không hỗ trợ"
    )

    style_table_header(ws, 4, [
        "STT", "12 Tính năng Cốt lõi Quy trình Đấu thầu Có Chủ quyền",
        "AegisBid OS (Đội thi)", "DauThau.info (VN)", "AutogenAI (Global)", "Sweetspot (US GovCon)", "ChatGPT / Copilot thuần"
    ])

    features = [
        (1, "Bóc tách E-HSMT tiếng Việt dạng PDF scan & bảng thông số phức tạp (SmartReader OCR)", 1.0, 0.0, 0.5, 0.5, 0.5),
        (2, "Radar Soi bẫy hạn chế cạnh tranh theo Luật 22/2023 (K3-4 Đ44) & Phụ lục 10 TT 22/2024", 1.0, 0.5, 0.0, 0.0, 0.0),
        (3, "Tự động sinh Công văn Đề nghị Làm rõ E-HSMT đúng thể thức pháp lý Việt Nam", 1.0, 0.0, 0.0, 0.0, 0.5),
        (4, "Batch Opportunity Triage & Go/No-Go ngữ nghĩa hàng loạt đối chiếu Kho năng lực", 1.0, 0.5, 0.5, 1.0, 0.0),
        (5, "Soạn thảo E-HSDT & Bảng Đáp ứng Kỹ thuật có Khóa Trích dẫn (Citation Lock 0% bịa)", 1.0, 0.0, 1.0, 0.5, 0.0),
        (6, "Giả lập Tổ Chuyên gia Chấm thầu 3 Agent phản biện (Pháp lý / Năng lực / Kỹ thuật)", 1.0, 0.0, 0.5, 0.0, 0.0),
        (7, "Deterministic Rule Engine: Webform↔PDF, ngày bảo lãnh, ngưỡng 20Tr & bảo lãnh liên danh", 1.0, 0.0, 0.0, 0.5, 0.0),
        (8, "Phát hiện Xung đột Lịch Huy động Nhân sự đa gói ('đeo nhiều tròng' — Cross-Bid Graph)", 1.0, 0.0, 0.0, 0.0, 0.0),
        (9, "Triển khai AI Có Chủ quyền tại Việt Nam (VNPT Cloud ATTT L3 / AWS Private VPC)", 1.0, 1.0, 0.0, 0.0, 0.0),
        (10, "[Hệ sinh thái] Xác thực chuyên gia thuê ngoài/liên danh VNPT eKYC & ẩn danh NĐ 13/2023", 1.0, 0.0, 0.0, 0.0, 0.0),
        (11, "[Hệ sinh thái] Voice Bid War-Room & Audio Brief 90s (VNPT SmartVoice STT/TTS)", 1.0, 0.0, 0.0, 0.0, 0.5),
        (12, "[Hệ sinh thái] Giao diện thích ứng 3 vai trò theo hành vi + RBAC (VNPT SmartUX SDK)", 1.0, 0.5, 0.5, 0.5, 0.0),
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

    # Summary Formulas
    r_tot = 17
    ws.cell(r_tot, 2, "TỔNG ĐIỂM ĐÁP ỨNG (TRÊN 12 TÍNH NĂNG CỐT LÕI)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_tot, c_i, f"=SUM({col}5:{col}16)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_tot, 7, fill_hex=SLATE_BG, bold=True)
    ws.row_dimensions[r_tot].height = 24

    r_cov = 18
    ws.cell(r_cov, 2, "TỶ LỆ ĐỘ PHỦ TÍNH NĂNG CỐT LÕI (%)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_cov, c_i, f"={col}17/12")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_cov, 7, fill_hex=WHITE, bold=True)
    ws.row_dimensions[r_cov].height = 24

    r_diff = 19
    ws.cell(r_diff, 2, "MỨC ĐỘ KHÁC BIỆT CỦA AEGISBID OS SO VỚI ĐỐI THỦ (%)")
    ws.cell(r_diff, 3, "Chuẩn đối chiếu").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_diff, c_i, f"=($C$17-{col}17)/$C$17")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_diff, 7, fill_hex=TEAL_BG, bold=True, total=True)
    ws.row_dimensions[r_diff].height = 26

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
    ws.row_dimensions[r_pass].height = 26

    # Anti-Cherry-Picking Sensitivity Check (Core 9 Pure Bidding Capabilities Only: Rows 5-13)
    r_sens_hdr = 22
    style_section(ws, r_sens_hdr, 7, "KIỂM CHỨNG ĐỘ NHẠY CHỐNG CHERRY-PICKING: CHỈ SO SÁNH 9 TÍNH NĂNG LÕI THUẦN ĐẤU THẦU (LOẠI TRỪ eKYC, SmartVoice, SmartUX)")
    r_c9 = 23
    ws.cell(r_c9, 2, "Tổng điểm trên 9 tính năng lõi thuần Đấu thầu (Dòng 1–9)")
    for c_i in range(3, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_c9, c_i, f"=SUM({col}5:{col}13)")
        c.number_format = "0.0"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_c9, 7, fill_hex=SLATE_BG, bold=True)
    ws.row_dimensions[r_c9].height = 24

    r_c9_diff = 24
    ws.cell(r_c9_diff, 2, "Khác biệt thuần trên 9 tính năng lõi (vẫn vượt xa ngưỡng ≥ 30%!)")
    ws.cell(r_c9_diff, 3, "Chuẩn (9,0/9)").alignment = Alignment(horizontal="center", vertical="center")
    for c_i in range(4, 8):
        col = get_column_letter(c_i)
        c = ws.cell(r_c9_diff, c_i, f"=($C$23-{col}23)/$C$23")
        c.number_format = "0.0%"
        c.alignment = Alignment(horizontal="center", vertical="center")
    apply_row_style(ws, r_c9_diff, 7, fill_hex=GREEN_BG, bold=True, total=True)
    ws.row_dimensions[r_c9_diff].height = 26

    set_col_widths(ws, [7, 56, 17, 17, 17, 18, 18])
    ws.freeze_panes = "A5"


def build_sheet4_eval(wb):
    ws = wb.create_sheet("4_AI_Eval_Metrics_KPI")
    style_banner(
        ws, 7,
        "KHUNG ĐÁNH GIÁ CHẤT LƯỢNG & HIỆU QUẢ HỆ THỐNG AI (EVALUATION BENCHMARK & KPI)",
        "Đáp ứng Tiêu chí 4.3 (Vòng 1): Bộ chỉ số định lượng, phương pháp kiểm thử và mục tiêu đầu ra phù hợp nghiệp vụ đấu thầu"
    )
    style_table_header(ws, 4, ["Phân hệ AI", "Chỉ số đo lường (Metric)", "Baseline (Thủ công / LLM thường)", "Mục tiêu MVP (Vòng 2)", "Mục tiêu Production", "Bộ dữ liệu kiểm thử", "Phương pháp đánh giá"])

    metrics = [
        ("SmartReader OCR & Table Shredder", "Character Error Rate (CER) & Table Cell F1 trên phụ lục scan", "CER 6–9% / Table F1 ~72%", "CER ≤ 3% / Table F1 ≥ 90%", "CER ≤ 1,5% / Table F1 ≥ 96%", "5 bộ E-HSMT CNTT thật (150+ trang scan bảng thông số)", "So khớp Ground-Truth gán nhãn thủ công + Human 1-click verify"),
        ("Trap Radar (Legal RAG TT 22/2024)", "Recall phát hiện điều khoản rủi ro & Precision trích dẫn Phụ lục 10 TT 22/2024", "Recall ~45% (đọc thủ công vội)", "Recall ≥ 85% / Precision ≥ 80%", "Recall ≥ 94% / Precision ≥ 90%", "30 tình huống E-HSMT có cài cắm nhãn hiệu/BHXH/chứng chỉ (Bộ đề chuẩn)", "Đánh giá đối chứng bởi chuyên gia pháp chế đấu thầu"),
        ("Citation-Locked Auto-Drafting", "Unsupported Claim Rate (Tỷ lệ bịa thông số không có nguồn)", "12%–22% (LLM không khóa nguồn)", "< 1,0% (100% claim có thẻ nguồn)", "0,0% (chặn cứng cấp hệ thống)", "100 câu hỏi kỹ thuật CNTT/Cloud (70 có nguồn, 30 thiếu nguồn cố ý)", "Automated Citation Verifier + Abstention Rate test trên 30 câu thiếu nguồn"),
        ("Deterministic Rule Engine Audit", "Chính xác bắt lỗi Webform↔PDF, ngày bảo lãnh, ngưỡng 20Tr, liên danh & trùng lịch", "Sai sót 15%–25% khi dùng LLM thuần", "100% Precision & 100% Recall", "100% Precision & 100% Recall", "50 test cases biên (lệch Webform↔PDF, thiếu 1 ngày bảo lãnh, trùng lịch)", "Automated Unit & Property-Based Testing (Pytest)"),
        ("SmartVoice Bid War-Room", "Word Error Rate (WER) tiếng Việt chuyên ngành & Action Item Recall", "Ghi chép miệng mất ~40% action", "WER ≤ 10% / Action Recall ≥ 85%", "WER ≤ 6% / Action Recall ≥ 93%", "10 đoạn ghi âm họp Go/No-Go mô phỏng thuật ngữ CNTT & đấu thầu", "JiWER benchmark + đối chiếu danh sách action chuẩn"),
        ("VNPT eKYC & Hiệu năng End-to-End", "Độ chính xác xác thực giấy tờ & Tổng thời gian phân tích 1 E-HSMT 150 trang", "Đọc & lập matrix: 16–24 giờ", "eKYC ≥ 98% · End-to-End ≤ 90 giây", "eKYC ≥ 99,5% · End-to-End ≤ 45 giây", "Load test xử lý đồng thời 10 hồ sơ PDF 150–200 trang", "Locust load benchmark + P95 latency monitoring"),
    ]
    for idx, row_d in enumerate(metrics, start=5):
        for c_i, val in enumerate(row_d, 1):
            ws.cell(idx, c_i, val)
        ws.cell(idx, 1).font = FONT_BOLD
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=GREEN_BG)
        ws.cell(idx, 4).font = Font(name="Calibri", size=10, bold=True, color=GREEN_TXT)
        apply_row_style(ws, idx, 7, fill_hex=SLATE_BG if idx % 2 == 1 else WHITE)
        ws.cell(idx, 4).fill = PatternFill("solid", fgColor=GREEN_BG)
        ws.row_dimensions[idx].height = 42

    set_col_widths(ws, [26, 26, 22, 22, 22, 30, 32])
    ws.freeze_panes = "A5"


def build_sheet5_risk(wb):
    ws = wb.create_sheet("5_Risk_Compliance_Register")
    style_banner(
        ws, 8,
        "MA TRẬN QUẢN TRỊ RỦI RO & TUÂN THỦ PHÁP LÝ (RISK & COMPLIANCE REGISTER)",
        "Đáp ứng Tiêu chí 6.2 (Vòng 1) & 3.4 (Vòng 2): Luật 22/2023/QH15, NĐ 24/2024, Thông tư 22/2024/TT-BKHĐT & NĐ 13/2023"
    )
    style_table_header(ws, 4, ["Mã", "Nhóm Rủi ro", "Mô tả Rủi ro Trọng yếu", "Xác suất (1–5)", "Tác động (1–5)", "Điểm Rủi ro Gốc", "Biện pháp Kiểm soát & Phòng ngừa", "Điểm Rủi ro Còn lại"])

    risks = [
        ("R-01", "AI Hallucination & Pháp lý", "LLM tự bịa thông số kỹ thuật/chứng chỉ -> nguy cơ bị quy kết gian lận theo Luật Đấu thầu 2023", 4, 5, "Cơ chế Citation Lock bắt buộc [Source#Page]; khóa cứng cờ [MISSING EVIDENCE] khi thiếu tài liệu; Deterministic Rule Engine kiểm tra toàn bộ số liệu/ngày tháng", 4),
        ("R-02", "Bảo mật & Chủ quyền Dữ liệu", "Rò rỉ bí mật đơn giá bỏ thầu, BCTC, hợp đồng khách hàng ra nhà cung cấp AI nước ngoài", 4, 5, "Triển khai 100% trên VNPT Cloud (ISO 27001, ATTT cấp độ 3) hoặc AWS Private VPC (G-AsiaPacific); zero data retention bên thứ ba; mã hóa AES-256 & BYOK", 3),
        ("R-03", "Quyền riêng tư (NĐ 13/2023)", "Lộ lọt dữ liệu cá nhân (CCCD, bằng cấp, BHXH) của nhân sự chủ chốt trong Vault", 4, 4, "Tự động che/ẩn danh PII (CCCD hiển thị dạng 079092***418) trước khi đưa vào LLM; phân quyền RBAC; lưu Audit Log mỗi lần xem bản gốc; demo dùng dữ liệu giả lập ẩn danh", 3),
        ("R-04", "Chất lượng OCR Bảng scan", "SmartReader đọc sai số lượng/đơn vị trên phụ lục scan mờ hoặc bảng ghép cột", 4, 4, "Kết hợp tiền xử lý ảnh + table-layout parser + hiển thị vùng crop trang gốc ngay cạnh ô trích xuất để kỹ sư xác nhận 1-click đối với tiêu chí Pass/Fail", 4),
        ("R-05", "Trách nhiệm Công văn Làm rõ", "Doanh nghiệp gửi thẳng công văn kiến nghị 'cài cắm' không qua rà soát gây ảnh hưởng quan hệ Chủ đầu tư", 3, 4, "Ngôn ngữ trung lập ('đề nghị làm rõ tiêu chí kỹ thuật tương đương'), trích dẫn đúng điều luật; bắt buộc phê duyệt Human-in-the-loop của Pháp chế trước khi xuất", 2),
        ("R-06", "Bản quyền Open-Source", "Sử dụng thư viện mã nguồn mở vi phạm giấy phép thương mại hoặc điều lệ cuộc thi", 2, 4, "Chỉ sử dụng thư viện giấy phép thân thiện thương mại (MIT, Apache 2.0, BSD-3); duy trì file LICENSE-THIRD-PARTY.md tự động kiểm tra bằng pip-licenses / license-checker", 2),
        ("R-07", "Quá tải Scope Sprint 4 ngày", "Tham lam tích hợp crawler live & pricing ML làm vỡ luồng End-to-End MVP Vòng 2", 4, 4, "Khóa chặt danh sách Not Doing; tập trung 4 module cốt lõi chạy thật trên 5 bộ E-HSMT công khai + fallback cache an toàn khi demo", 3),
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
    ws.cell(r_avg, 7, "Tỷ lệ giảm thiểu rủi ro tổng thể sau áp dụng kiểm soát:")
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
