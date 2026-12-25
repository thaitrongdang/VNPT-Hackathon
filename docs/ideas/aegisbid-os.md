# AegisBid OS — Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện AI

> **Tagline (VN):** *Săn đúng gói thầu · Bóc sạch bẫy hồ sơ · Giả lập Tổ Chấm thầu trước khi nộp — 100% Có Chủ quyền Dữ liệu.*  
> **Tagline (EN):** *Sovereign Bidding Intelligence & Adversarial Tender Audit OS for Vietnamese Enterprises.*  
> **Cuộc thi:** VNPT AI Hackathon 2026 – *Sovereign Intelligence, NOW!*  
> **Hạng mục:** Track 1 (*The Dreamer*) · **Chủ đề:** 06 (AI Đấu thầu Doanh nghiệp — Giải thưởng riêng G-AsiaPacific)

---

## 1. Problem Statement (How Might We)

> **Làm thế nào để giúp một đội ngũ đấu thầu tinh gọn (2–5 nhân sự) tại doanh nghiệp CNTT/SI/Cloud Việt Nam — và mở rộng ra hơn 220.360 nhà thầu toàn quốc — tăng gấp 3–5 lần số gói thầu chất lượng tham gia và giảm tối thiểu 50% nguy cơ bị loại oan ở vòng kỹ thuật, mà không cần tăng nhân sự và vẫn giữ 100% bí mật dữ liệu giá thầu/năng lực trong hạ tầng AI có chủ quyền?**

### Cơ sở thực chứng (Dữ liệu thật 2024–2025)
- **Thị trường điện tử hóa gần tuyệt đối & cạnh tranh tăng mạnh:** Năm 2025, **99,99%** gói thầu đủ điều kiện đã đấu thầu qua mạng trên `muasamcong.mpi.gov.vn` (**106.113 gói qua mạng** trị giá ~**1,2 triệu tỷ VNĐ**; tổng công bố theo Luật Đấu thầu đạt **124.304 gói**, tổng giá trị **1.435.031 tỷ VNĐ**), với **96.290 chủ đầu tư** và **>220.360 nhà thầu**. Độ cạnh tranh tăng từ **2,29 (2024) → 2,78 nhà thầu/gói (2025)**; tỷ lệ tiết kiệm ngân sách tăng từ **5,51% → 7,29%**.
- **Beachhead ICP lớn & đau nhất:** Việt Nam có **73.788 doanh nghiệp công nghệ số** cuối 2024 và vượt **75.000–76.000 doanh nghiệp** giữa 2025 (Bộ TT&TT). Với gói thầu CNTT/SI/Cloud, kỹ sư Solutions Architect (SA) và Bid Manager cực kỳ khan hiếm nhưng mất **3–10 ngày làm việc** cho 1 bộ E-HSDT; thời hạn làm rõ kỹ thuật theo **Luật Đấu thầu 22/2023/QH15 & Nghị định 24/2024/NĐ-CP** chỉ tối thiểu **3 ngày làm việc**.
- **Nỗi đau loại trực tiếp ("Chết từ vòng gửi xe"):** Tỷ lệ nhà thầu bị loại tại bước năng lực & kỹ thuật ở các gói thầu phức tạp thường dao động **20%–50%+** do: (1) không phát hiện kịp điều khoản bị cài cắm/hạn chế cạnh tranh trong phụ lục PDF scan; (2) lệch dữ liệu giữa Webform e-GP và file đính kèm; (3) hợp đồng tương tự quá khung 3–5 năm hoặc thiếu nghiệm thu; (4) **trùng lịch huy động nhân sự chủ chốt** giữa các gói thầu đang chạy; (5) lỗi hiệu lực/giá trị thư bảo lãnh.

---

## 2. Recommended Direction — Kiến trúc 4 Module Lõi & 5 Tài nguyên VNPT AI

1. **Sovereign Capability Vault (`SmartReader` + `VNPT eKYC`):** Số hóa & xác thực kho năng lực nội bộ (Pháp lý, BCTC, Hợp đồng tương tự & biên bản nghiệm thu, Nhân sự chủ chốt & lịch huy động, Datasheet giải pháp CNTT/Cloud). Triển khai 100% trong **VNPT Cloud** (ISO 27001, ATTT cấp độ 3) hoặc **AWS Private VPC** (G-AsiaPacific), ẩn danh PII theo **Nghị định 13/2023/NĐ-CP**.
2. **E-HSMT Deep Shredder & Trap Radar (`SmartReader` + `SmartBot nâng cao` RAG Luật 22/2023 & NĐ 24/2024):** Xé PDF/scan thành Compliance Matrix (Tiên quyết vs Chấm điểm), phát hiện điều khoản rủi ro hạn chế cạnh tranh → 1-click sinh **Công văn đề nghị làm rõ E-HSMT**, chấm **Go/No-Go Fit Score** trong 60 giây.
3. **Citation-Locked Auto-Drafting & Voice War-Room (`SmartBot nâng cao` + `SmartVoice`):** Tự động soạn Bảng Đáp ứng Kỹ thuật & nháp E-HSDT gắn thẻ nguồn `[Source: File#Page]` chống bịa thông số (thiếu chứng từ lập tức khóa cờ `[MISSING EVIDENCE]`); ghi âm/tóm tắt họp Go/No-Go qua `SmartVoice` đẩy thẳng action items vào Compliance Matrix.
4. **Adversarial 3-Agent Tender Simulator & Role-Adaptive UI (`Hybrid Deterministic Rule Engine + LLM` + `SmartUX` SDK):** Giả lập Tổ Chuyên gia chấm thầu 3 góc nhìn (Pháp lý & Bảo lãnh / Năng lực & Xung đột lịch nhân sự / Kỹ thuật & Citation Audit) → trả **Bid Survival Score** & danh sách lỗi loại trực tiếp trước khi nộp; giao diện tự thích ứng theo 3 vai trò (*Giám đốc kinh doanh / SA-Bid Manager / Pháp chế*).

---

## 3. Key Assumptions to Validate
- [ ] **OCR bảng biểu PDF scan tiếng Việt (`SmartReader`):** Kết hợp table layout parser + UI highlight vùng ảnh gốc cho con người kiểm chứng nhanh 1-click.
- [ ] **Zero-Hallucination thông số kỹ thuật/chứng từ:** Bắt buộc Citation Lock `[Source#Page]`, đánh giá Hallucination Rate < 1% trên bộ benchmark E-HSMT.
- [ ] **Chính xác tuyệt đối logic số học/ngày tháng/xung đột lịch:** Tách khỏi LLM, xử lý 100% bằng Python Deterministic Rule Engine.

---

## 4. MVP Scope (Sprint 4 ngày Vòng 2)
- Upload & Shredding 3–5 bộ E-HSMT CNTT thật (`muasamcong.mpi.gov.vn`) thành Compliance Matrix.
- Trap Radar (trích dẫn Luật 22/2023 & NĐ 24/2024) + xuất Công văn làm rõ `.docx` + Go/No-Go Score đối chiếu Vault mẫu.
- Citation-Locked Technical Response Table + Voice War-Room (`SmartVoice` STT + Summary).
- Adversarial 3-Agent Tender Simulator + xác thực giấy tờ nhân sự mẫu (`VNPT eKYC`) + Role-Adaptive UI (`SmartUX`).

---

## 5. Not Doing (and Why)
- **Không làm live crawler `muasamcong.mpi.gov.vn` ở MVP:** Tránh rủi ro đổi DOM/rate-limit trong 4 ngày; dùng bộ E-HSMT thật tải hợp pháp + upload trực tiếp (đưa live sync sang Phase 2).
- **Không làm ML dự báo giá bỏ thầu (Game-Theoretic Pricing) ở MVP:** Đòi hỏi tập dữ liệu lịch sử BOQ lớn để tránh sai số; chỉ kiểm lỗi logic/vượt dự toán.
- **Không tự động ký số/nộp thầu lên e-GP:** Giữ Human-in-the-loop đảm bảo trách nhiệm pháp lý của đại diện pháp luật.
- **Không làm sàn ghép liên danh đa doanh nghiệp ở MVP:** Tránh bài toán cold-start nhiều bên (đưa sang Roadmap Phase 3).
