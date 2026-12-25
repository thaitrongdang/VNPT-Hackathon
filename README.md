# AegisBid OS v3.0 — VNPT AI Hackathon 2026 (Track 1 · Topic 06)

> **Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI cho Doanh nghiệp Việt Nam**  
> *Sovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS for Vietnamese Enterprises*

- **Đội thi:** **Hustler** — Thái Trọng Đăng *(Leader)* · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ
- **Cuộc thi:** VNPT AI Hackathon 2026 – *Sovereign Intelligence, NOW!*
- **Hạng mục:** Track 1 – *The Dreamer* · **Chủ đề:** **06** — AI Đột phá Quy trình Đấu thầu Doanh nghiệp *(Giải thưởng riêng G-AsiaPacific)*
- **Khung pháp lý tham chiếu:** Luật Đấu thầu **22/2023/QH15** *(Khoản 3–4 Điều 44)* · Nghị định **214/2025/NĐ-CP** *(sửa đổi, thay thế NĐ 24/2024)* · **Thông tư 79/2025/TT-BTC** *(hiệu lực 04/08/2025, thay thế TT 22/2024/TT-BKHĐT)* · Nghị định **13/2023/NĐ-CP** *(bảo vệ dữ liệu cá nhân)*.

---

## 1. Bộ Hồ sơ Nộp Cổng Vòng 1 (`submission_round1/` — Tổng ~6 MB / 50 MB)

> **Lưu ý nộp cổng:** Mục 2 (`Tài liệu dự thi`) chỉ tải lên **4 tệp số 1–4** (`.pdf`, `.pptx`, `.xlsx`). Tệp số 5 (`.md`) là kịch bản quay video để dán link YouTube/Google Drive vào Mục 3 (`Video thuyết minh`).

| STT | File | Nội dung chính (v3.0 Final) |
| :---: | :--- | :--- |
| **1** | [`submission_round1/01_AegisBid_OS_Proposal_VN.pdf`](submission_round1/01_AegisBid_OS_Proposal_VN.pdf) | Bản Proposal Tiếng Việt (11 trang A4), map 1–1 đủ **6 nhóm / 17 tiêu chí con**, cập nhật khung pháp lý **TT 79/2025/TT-BTC & NĐ 214/2025/NĐ-CP**, bổ sung tính năng **Điều phối chuyên gia liên gói (2 gói GO)**, **Theo dõi tác động Phụ lục sửa đổi E-HSMT (v1.0→v1.1)**, giao thức **kiểm thử đổi chéo 10 hồ sơ ẩn danh**, nhúng ảnh Prototype v3.0 & sơ đồ kiến trúc 5 tầng. |
| **2** | [`submission_round1/02_AegisBid_OS_Proposal_EN.pdf`](submission_round1/02_AegisBid_OS_Proposal_EN.pdf) | Bản English Proposal đầy đủ (11 trang A4), đồng bộ 100% cấu trúc, pháp lý & số liệu với bản VN (đáp ứng yêu cầu song ngữ bắt buộc). |
| **3** | [`submission_round1/03_AegisBid_OS_Executive_Deck.pptx`](submission_round1/03_AegisBid_OS_Executive_Deck.pptx) | Executive Pitch Deck **12 slide (16:9)**, thống nhất 100% số liệu (`48 → 72–96 hồ sơ/năm`, giảm `50–60% giờ công/gói`, tỷ lệ lợi ích ròng/phí dự kiến `10,6x–18,8x`, hoàn vốn `0,6–1,0 tháng`, tách rõ `Prototype · Dữ liệu mô phỏng`). |
| **4** | [`submission_round1/04_AegisBid_OS_Market_ROI_Eval_Model.xlsx`](submission_round1/04_AegisBid_OS_Market_ROI_Eval_Model.xlsx) | Excel **5 sheet công thức động, loại bỏ hoàn toàn tính trùng giờ công**: `1_TAM_SAM_SOM` (TAM 5.288,6 tỷ · SAM 1.027,4 tỷ · SOM Y3 56,51 tỷ), `2_Customer_ROI_Unit_Econ` (đối chiếu trần `2.496h/năm`, Net Benefit-to-Fee `10,6x–18,8x`, stress-test chỉ tính lợi nhuận thêm `6,7x–15,6x`, độ nhạy biên gộp động ở 6/8/10 gói: `81,06% / 74,75% / 68,43%`), `3_Competitive_Matrix_30pct` (kèm kiểm chứng 9 tính năng lõi `72,2%–88,9%` và ghi chú nguồn/thời điểm), `4_AI_Eval_Metrics_KPI` (giao thức 10 hồ sơ đối chứng) và `5_Risk_Compliance_Register`. |
| **5** | [`submission_round1/05_Video_Demo_Script_Storyboard.md`](submission_round1/05_Video_Demo_Script_Storyboard.md) | Kịch bản quay Video demo chuẩn **5 nhịp / 150 giây** (Voiceover VN + Phụ đề EN) & phụ lục Q&A cho Mục 3 trên cổng nộp bài. |

---

## 2. Chạy Interactive Prototype v3.0 (Single Source of Truth · 6 Màn hình)

```powershell
cd prototype
python -m http.server 8080
# Mở http://localhost:8080/index.html
```

### Các nâng cấp kỹ thuật đã kiểm thử tự động trên v3.0
- **Single Source of Truth & Hard Export Gate:** Toàn bộ 6 màn hình đọc chung một tập trạng thái yêu cầu & điều kiện chặn Pass/Fail; **Cổng Xuất Hồ sơ** chỉ mở khi 0 điều kiện chặn còn mở, tách biệt hoàn toàn với *Điểm rà soát minh họa*.
- **Tính toán động Batch Triage & 2 gói GO cùng tranh 1 chuyên gia:** Tổng giá trị GO, đếm nhóm GO/Conditional/No-Go, sắp xếp và chọn gói chi tiết đều tính động từ mảng dữ liệu; hỗ trợ mở chi tiết cả 2 gói GO (`48,5 tỷ` và `22 tỷ`) và điều phối chuyên gia dự phòng trực tiếp ngay trên bảng Batch.
- **Mốc 36 tháng `NL-03` & Phụ lục sửa đổi E-HSMT (`v1.0 → v1.1`):** Tự động đối chiếu ngày nghiệm thu với mốc lùi 36 tháng từ ngày đóng thầu `08/01/2027` (`08/01/2024`), loại hợp đồng ngoài kỳ `22/09/2023` (`1/2`) và nâng `2/2` khi nạp hợp đồng `15/05/2024` (kèm bộ ca test sát biên `07/01`, `08/01`, `09/01/2024`). Panel Diff Phụ lục chỉ ra đúng `2/7` mục bị ảnh hưởng, bảo toàn `5/7` mục đã duyệt.
- **Tách lỗi độc lập & Hành động thật (không giả lập chết):** Tách riêng `RED-01` (bảo lãnh `138 < 150` ngày) và `RED-01B` (lệch Webform `48,120 tỷ` ↔ PDF `48,135 tỷ` = `15 triệu`), nạp file thật `<input type="file">` cho `KT-14`, đồng hồ `SmartVoice` chạy live, xuất tệp `.json` kiểm toán thật, RBAC chặn xem CCCD nếu không phải Admin và tự che mờ lại khi đổi vai trò, hỗ trợ bàn phím `Enter/Space` và `0px` tràn ngang trên mobile `375px`.
- **Kết quả kiểm thử tự động (Playwright Headless Chrome):** `18/18 PASS` trên bộ test v2 (`test_v2.py`) và `27/28 PASS` trên bộ test mở rộng (`test_aegisbid.py`, 0 lỗi console/runtime, 0px overflow ở 4 độ rộng; mục duy nhất lệch mong đợi cũ là số bộ lọc `missing = 6` thay vì `5` do `NL-03` nay bắt đầu ở trạng thái `1/2` chưa đạt đúng theo quy tắc 36 tháng).

---

## 3. Tái xuất Tự động Toàn bộ Hồ sơ

```powershell
python scripts/capture_prototype.py   # Chụp 7 ảnh màn hình sạch v3.0 (1440x900)
python scripts/build_excel_model.py   # Tái tạo 04_AegisBid_OS_Market_ROI_Eval_Model.xlsx
python scripts/render_pdfs.py         # Tái tạo 01_Proposal_VN.pdf & 02_Proposal_EN.pdf
python scripts/build_pitch_deck.py    # Tái tạo 03_AegisBid_OS_Executive_Deck.pptx
```
