# AegisBid OS — VNPT AI Hackathon 2026 (Track 1 · Topic 06)

> **Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI cho Doanh nghiệp Việt Nam**  
> *Sovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS for Vietnamese Enterprises*

- **Đội thi:** **Hustler** — Thái Trọng Đăng *(Leader)* · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ
- **Cuộc thi:** VNPT AI Hackathon 2026 – *Sovereign Intelligence, NOW!*
- **Hạng mục:** Track 1 – *The Dreamer* · **Chủ đề:** **06** — AI Đột phá Quy trình Đấu thầu Doanh nghiệp *(Giải thưởng riêng G-AsiaPacific)*

---

## 1. Bộ Hồ sơ Nộp Cổng Vòng 1 (`submission_round1/` — Tổng ~6,0 MB / 50 MB)

| STT | File | Nội dung chính |
| :---: | :--- | :--- |
| **1** | `submission_round1/01_AegisBid_OS_Proposal_VN.pdf` | Bản Proposal Tiếng Việt (12 trang A4), map 1–1 đủ **6 nhóm / 17 tiêu chí con**, chuẩn pháp lý *Luật 22/2023 (K3–4 Đ44), NĐ 24/2024 & Phụ lục 10 Thông tư 22/2024/TT-BKHĐT*, nhúng 4 ảnh Prototype thật & sơ đồ kiến trúc 5 tầng. |
| **2** | `submission_round1/02_AegisBid_OS_Proposal_EN.pdf` | Bản English Proposal đầy đủ, đồng bộ 100% cấu trúc & số liệu với bản VN (đáp ứng quy định song ngữ bắt buộc). |
| **3** | `submission_round1/03_AegisBid_OS_Executive_Deck.pptx` | Executive Pitch Deck **12 slide (16:9)**, nhúng đầy đủ màn hình *Batch Opportunity Triage*, *Trap Radar (TT 22/2024)*, *3-Agent Audit (68%→97%)*, *Citation-Lock & eKYC Vault* và biểu đồ ARR. |
| **4** | `submission_round1/04_AegisBid_OS_Market_ROI_Eval_Model.xlsx` | Excel **5 sheet công thức động**: `1_TAM_SAM_SOM` (TAM 5.288,6 tỷ · SAM 1.027,4 tỷ · SOM Y3 56,51 tỷ), `2_Customer_ROI_Unit_Econ` (ROI thực tế 15,5x–26,0x · Payback 0,5–0,8 tháng · COGS 189,4k/gói · GM 68,4%), `3_Competitive_Matrix_30pct` (kèm kiểm chứng chống cherry-picking trên riêng **9 tính năng lõi**: khác biệt **72,2%–88,9%**), `4_AI_Eval_Metrics_KPI` và `5_Risk_Compliance_Register`. |
| **5** | `submission_round1/05_Video_Demo_Script_Storyboard.md` | Kịch bản quay Video demo 2p30s (Voiceover VN + Phụ đề EN) cho Mục 3 trên cổng nộp bài *(không tải file .md này lên Mục 2)*. |

---

## 2. Chạy Interactive Prototype (6 Màn hình Tương tác Thật)

```powershell
cd prototype
python -m http.server 8080
# Mở http://localhost:8080/index.html
```

Luồng demo chuẩn:
1. **`Sàng lọc Cơ hội (Batch)`** — Chấm khớp ngữ nghĩa 5 gói E-HSMT (842 trang) & Gap Analysis trong <2 phút.
2. **`Tổng quan & Go/No-Go`** — Điểm Go/No-Go 86/100, chế độ mô phỏng `SmartUX`, chuyển `VNPT Cloud ATTT Cấp 3 ↔ AWS Private VPC` & phát `SmartVoice Audio Brief 90s`.
3. **`Shredder & Trap Radar`** — Bóc phụ lục scan, gắn cờ bẫy trái **Phụ lục 10 Thông tư 22/2024/TT-BKHĐT** & bấm 1 nút sinh Công văn đề nghị làm rõ.
4. **`Drafting & Voice War-Room`** — Thẻ nguồn `Citation Lock` khóa cứng `[MISSING EVIDENCE]` & đồng bộ 3 Action Items từ `SmartVoice`.
5. **`Giả lập Tổ Chấm thầu`** — 3 Agent bắt lỗi thiếu 12 ngày bảo lãnh, lệch Webform↔PDF 15 triệu, đồng nhất bảo lãnh liên danh, trùng lịch nhân sự & thiếu datasheet → nâng **Bid Survival Score live `68% → 97%`**.
6. **`Sovereign Vault & eKYC`** — `VNPT eKYC` xác thực chuyên gia thuê ngoài/liên danh (chống giả mạo) & ẩn danh CCCD theo **Nghị định 13/2023/NĐ-CP**.

---

## 3. Tái xuất Tự động Toàn bộ Hồ sơ

```powershell
python scripts/capture_prototype.py   # Chụp 7 ảnh màn hình sạch (1440x900)
python scripts/build_excel_model.py   # Tái tạo 04_AegisBid_OS_Market_ROI_Eval_Model.xlsx
python scripts/render_pdfs.py         # Tái tạo 01_Proposal_VN.pdf & 02_Proposal_EN.pdf
python scripts/build_pitch_deck.py    # Tái tạo 03_AegisBid_OS_Executive_Deck.pptx
```
