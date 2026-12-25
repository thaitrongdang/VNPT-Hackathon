# AegisBid OS — VNPT AI Hackathon 2026 (Track 1 · Topic 06)

> **Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện Đa tác nhân AI cho Doanh nghiệp Việt Nam**  
> *Sovereign Bidding Intelligence & Multi-Agent Adversarial Tender Audit OS for Vietnamese Enterprises*

- **Cuộc thi:** VNPT AI Hackathon 2026 – *Sovereign Intelligence, NOW!*
- **Hạng mục:** Track 1 – *The Dreamer*
- **Chủ đề dự thi:** **06** — AI Đột phá Quy trình Đấu thầu Doanh nghiệp *(Giải thưởng riêng từ G-AsiaPacific)*

---

## 1. Cấu trúc Thư mục (Dành cho thành viên nhóm đọc nhanh)

```text
VNPT-Hackathon/
├── submission_round1/                      # ⭐ BỘ HỒ SƠ CHÍNH NỘP CỔNG VÒNG 1 (Tổng 5,91 MB / 50 MB)
│   ├── 01_AegisBid_OS_Proposal_VN.pdf      # Proposal Tiếng Việt (12 trang A4, map 1–1 đủ 17 tiêu chí con)
│   ├── 02_AegisBid_OS_Proposal_EN.pdf      # Proposal Tiếng Anh đầy đủ (song ngữ bắt buộc)
│   ├── 03_AegisBid_OS_Executive_Deck.pptx  # Executive Pitch Deck 12 slide (16:9, sửa trực tiếp PowerPoint)
│   ├── 04_AegisBid_OS_Market_ROI_Eval_Model.xlsx  # Excel 5 sheet công thức động (TAM-SAM-SOM, ROI, ≥30%, KPI, Risk)
│   └── 05_Video_Demo_Script_Storyboard.md  # Kịch bản quay Video demo 2p30s (Voiceover VN + Phụ đề EN)
├── prototype/                              # 💻 INTERACTIVE CLICKABLE PROTOTYPE (UI cho Video V1 & khung MVP V2)
│   ├── index.html
│   ├── styles/                             # Design system tokens, responsive layout & components
│   └── js/                                 # 5 màn hình tương tác (Overview, Shredder, Drafting, 3-Agent Audit, Vault)
├── docs/                                   # 📚 TÀI LIỆU NGHIÊN CỨU & CHỐT Ý TƯỞNG
│   ├── vnpt-ai-hackathon-2026-dossier.md   # Toàn bộ thể lệ, timeline, 10 API VNPT AI, 14 giám khảo & rubric
│   └── ideas/aegisbid-os.md                # Concept One-Pager, Assumption Audit, MVP 4 ngày & Not Doing
├── assets/                                 # Ảnh chụp màn hình Prototype (1440×900), biểu đồ & HTML build
└── scripts/                                # Script tự động tái tạo toàn bộ Excel, PDF VN/EN, PPTX & Screenshots
```

---

## 2. Chạy Interactive Prototype tại máy (để xem luồng & quay Video Vòng 1)

```powershell
cd prototype
python -m http.server 8080
```
Mở trình duyệt tại **`http://localhost:8080/index.html`** và thử các tương tác chính:
1. Đổi **Vai trò (`SmartUX`)** & **Hạ tầng (`VNPT Cloud ATTT Cấp 3` ↔ `AWS Private VPC – G-AsiaPacific`)** ở thanh trên cùng.
2. Vào **`Shredder & Trap Radar`** → bấm **`⚡ Sinh Công văn Làm rõ E-HSMT (2 Bẫy)`** xem dự thảo công văn trích dẫn Luật Đấu thầu 22/2023/QH15 & NĐ 24/2024/NĐ-CP.
3. Vào **`Drafting & Voice War-Room`** → xem thẻ nguồn **`Citation Lock`** & bấm đẩy 3 Action Items từ `SmartVoice`.
4. Vào **`Giả lập Tổ Chấm thầu`** → bấm **`Áp dụng khắc phục`** để xem **Bid Survival Score** tăng trực tiếp từ **`68% → 97%`**.
5. Vào **`Sovereign Vault & eKYC`** → kiểm tra xác thực `VNPT eKYC` và ẩn danh CCCD theo Nghị định 13/2023/NĐ-CP.

---

## 3. Tái xuất lại toàn bộ tài liệu (nếu cần đổi tên đội hoặc chỉnh nội dung)

Cài thư viện Python (chỉ cần chạy 1 lần):
```powershell
python -m pip install openpyxl python-pptx playwright matplotlib pillow
```

Chạy lại các script tương ứng:
```powershell
python scripts/capture_prototype.py   # Chụp lại 6 ảnh màn hình Prototype (1440x900)
python scripts/build_excel_model.py   # Tạo lại 04_AegisBid_OS_Market_ROI_Eval_Model.xlsx
python scripts/render_pdfs.py         # Tạo lại 01_Proposal_VN.pdf & 02_Proposal_EN.pdf
python scripts/build_pitch_deck.py    # Tạo lại 03_AegisBid_OS_Executive_Deck.pptx
```

---

## 4. Checklist Nộp bài Vòng 1 trên `https://hackathon.vnptai.io/`
- **Mục 1 (`Chủ đề dự thi*`):** Điền **`06`**.
- **Mục 2 (`Tài liệu dự thi`):** Tải lên **4 file** trong `submission_round1/` (`01_..._VN.pdf`, `02_..._EN.pdf`, `03_..._Deck.pptx`, `04_..._Model.xlsx`).
- **Mục 3 (`Video thuyết minh`):** Quay video 2p30s theo `submission_round1/05_Video_Demo_Script_Storyboard.md`, tải YouTube (*Unlisted*) hoặc Google Drive (*Anyone with the link – Viewer*) và dán link.
