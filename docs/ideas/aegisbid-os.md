# AegisBid OS v3.0 — Hệ điều hành Đấu thầu Có Chủ quyền & Kiểm toán Phản biện AI

> **Tagline (VN):** *Sàng lọc đúng gói thầu · Theo dõi Phụ lục sửa đổi & cảnh báo hạn chế cạnh tranh (TT 79/2025/TT-BTC) · Giả lập Tổ Chấm thầu trước khi nộp — 100% Có Chủ quyền Dữ liệu.*  
> **Tagline (EN):** *Sovereign Bidding Intelligence & Adversarial Tender Audit OS for Vietnamese Enterprises.*  
> **Đội thi:** **Hustler** — Thái Trọng Đăng *(Leader)* · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ  
> **Cuộc thi:** VNPT AI Hackathon 2026 – *Sovereign Intelligence, NOW!*  
> **Hạng mục:** Track 1 (*The Dreamer*) · **Chủ đề:** 06 (AI Đấu thầu Doanh nghiệp — Giải thưởng riêng G-AsiaPacific)

---

## 1. Problem Statement (How Might We)

> **Làm thế nào để giúp một đội ngũ đấu thầu tinh gọn (2–5 nhân sự) tại doanh nghiệp CNTT/SI/Cloud Việt Nam — và mở rộng ra hơn 220.360 nhà thầu toàn quốc — nâng năng lực từ 48 lên 72–96 hồ sơ dự thầu chất lượng mỗi năm (tăng 1,5x–2,0x) và giảm 50–60% giờ công mỗi bộ hồ sơ, đồng thời chặn sớm các lỗi loại trực tiếp ở vòng năng lực/kỹ thuật mà không cần tăng nhân sự và vẫn giữ 100% bí mật dữ liệu giá thầu trong hạ tầng AI có chủ quyền?**

### Cơ sở thực chứng (Dữ liệu công bố 2024–2025)
- **Thị trường điện tử hóa gần tuyệt đối & cạnh tranh tăng mạnh:** Năm 2025, **99,99%** gói thầu đủ điều kiện đã đấu thầu qua mạng trên `muasamcong.mpi.gov.vn` (**106.113 gói qua mạng** trị giá ~**1,2 triệu tỷ VNĐ**; tổng công bố theo Luật Đấu thầu đạt **124.304 gói**, tổng giá trị **1.435.031 tỷ VNĐ**), với **96.290 chủ đầu tư** và **>220.360 nhà thầu**. Độ cạnh tranh tăng từ **2,29 (2024) → 2,78 nhà thầu/gói (2025)**; tỷ lệ tiết kiệm ngân sách tăng từ **5,51% → 7,29%**.
- **Beachhead ICP lớn & đau nhất:** Việt Nam có **73.788 doanh nghiệp công nghệ số** cuối 2024 và vượt **75.500 doanh nghiệp** giữa 2025 (Bộ TT&TT). Với gói thầu CNTT/SI/Cloud, kỹ sư Solutions Architect (SA) và Bid Manager cực kỳ khan hiếm nhưng mất trung bình **52 giờ công (3–10 ngày)** cho 1 bộ E-HSDT; thời hạn đề nghị làm rõ E-HSMT theo **Luật Đấu thầu 22/2023/QH15, Nghị định 214/2025/NĐ-CP & Thông tư 79/2025/TT-BTC** (hiệu lực 04/08/2025, thay thế TT 22/2024/TT-BKHĐT) tối thiểu chỉ **3 ngày làm việc**.
- **Nỗi đau loại trực tiếp ("Chết từ vòng gửi xe"):** Các lỗi phổ biến gây loại oan ở vòng năng lực & kỹ thuật gồm: (1) không phát hiện kịp điều khoản có dấu hiệu hạn chế cạnh tranh trong phụ lục PDF scan hoặc bỏ sót thay đổi từ **Phụ lục sửa đổi E-HSMT**; (2) lệch dữ liệu giữa Webform e-GP và file PDF đính kèm; (3) hợp đồng tương tự quá khung 36 tháng tính đến ngày đóng thầu hoặc thiếu biên bản nghiệm thu; (4) **hai gói GO cùng tranh 1 chuyên gia chủ chốt** trong cùng giai đoạn triển khai; (5) lỗi thời hạn/giá trị bảo đảm dự thầu.

---

## 2. Recommended Direction — Kiến trúc 4 Module Lõi (v3.0) & 5 Tài nguyên VNPT AI

1. **Sovereign Capability Vault (`SmartReader` + `VNPT eKYC` cho chuyên gia/liên danh):** Số hóa kho năng lực nội bộ (Pháp lý, BCTC, Hợp đồng tương tự & biên bản nghiệm thu, Nhân sự chủ chốt & lịch huy động, Datasheet CNTT/Cloud); `VNPT eKYC` xác thực chuyên gia thuê ngoài & nhân sự đối tác liên danh, ẩn danh PII theo **Nghị định 13/2023/NĐ-CP** (RBAC nghiêm ngặt, tự che lại khi đổi vai trò).
2. **Batch Opportunity Triage, Cross-Tender Shared Architect, E-HSMT Shredder & Addendum Diff (`SmartReader` + `SmartBot nâng cao` RAG Luật 22/2023, NĐ 214/2025 & TT 79/2025/TT-BTC):**
   - Nạp hàng loạt 5–10 E-HSMT/RFP xếp hạng Go/No-Go động + Gap Analysis thống nhất; phát hiện **xung đột nhân sự liên gói giữa 2 gói GO** và điều phối chuyên gia dự phòng để giữ trọn năng lực theo đuổi song song.
   - Xé PDF/scan thành Compliance Matrix; tính toán ngày tháng tất định (ví dụ mốc 36 tháng `NL-03` kèm biên độ ngày); **Theo dõi tác động Phụ lục sửa đổi E-HSMT (`v1.0 → v1.1`)** chỉ định đúng mục phải kiểm tra lại và bảo toàn kết quả đã duyệt.
   - Cảnh báo trung lập tiêu chí *có dấu hiệu hạn chế cạnh tranh* theo Khoản 3–4 Điều 44 Luật 22/2023 & Thông tư 79/2025/TT-BTC → 1-click sinh dự thảo **Công văn đề nghị làm rõ** trình Pháp chế đối chiếu & duyệt.
3. **Citation-Locked Auto-Drafting & Voice War-Room (`SmartBot nâng cao` + `SmartVoice`):** Tự động soạn Bảng Đáp ứng Kỹ thuật gắn thẻ nguồn `[Source: File#Page]` chống bịa thông số (thiếu chứng từ lập tức khóa cờ `[MISSING EVIDENCE]` yêu cầu nạp tệp chứng từ thật); `SmartVoice` tóm tắt họp Go/No-Go và đồng bộ thẳng Action Items vào Compliance Matrix + Audio Brief 90s cho lãnh đạo.
4. **Adversarial 3-Agent Tender Simulator & Hard Export Gate (`Hybrid Deterministic Rule Engine + LLM` + `SmartUX` SDK):** Giả lập Tổ Chuyên gia chấm thầu 3 góc nhìn trên cùng **Single Source of Truth** — tách độc lập từng điều kiện chặn Pass/Fail (`RED-01` thời hạn bảo lãnh, `RED-01B` lệch Webform↔PDF đối chiếu cùng phạm vi thuế/đơn vị, `RED-02` trùng lịch nhân sự, `RED-03` thiếu datasheet kỹ thuật, `NL-03` mốc 36 tháng). **Cổng Xuất Hồ sơ khóa cứng** nếu còn bất kỳ điều kiện bắt buộc nào chưa có bằng chứng xác minh, tách bạch hoàn toàn với *Điểm rà soát minh họa*.

### Phân tầng Ưu tiên Sprint 4 ngày Vòng 2 (29/12/2026 – 02/01/2027)
- **P0 (Bắt buộc live 100%):** `VNPT SmartReader` + `VNPT SmartBot nâng cao` + `Batch Opportunity Triage & Cross-Tender Conflict` + `Addendum Diff` + `Deterministic Rule Engine (mốc 36 tháng, Webform↔PDF, bảo lãnh, trùng lịch)` + `Adversarial 3-Agent Simulator & Hard Export Gate`.
- **P1 (Tích hợp tăng cường có fallback an toàn):** `VNPT SmartVoice`, `VNPT eKYC` (chuyên gia thuê ngoài/liên danh), `VNPT SmartUX SDK`.

---

## 3. Key Assumptions & 10-Tender Blind Cross-Over Validation Protocol
- [ ] **OCR bảng biểu PDF scan tiếng Việt (`SmartReader`):** Kết hợp table layout parser + UI highlight vùng ảnh gốc cho con người kiểm chứng nhanh 1-click; trường hợp mờ/thiếu trang lập tức chuyển hàng đợi kiểm tra thủ công.
- [ ] **Zero-Hallucination thông số kỹ thuật/chứng từ:** Bắt buộc Citation Lock `[Source#Page]`, mục tiêu Hallucination Rate < 1%.
- [ ] **Thử nghiệm đối chứng mù 10 hồ sơ ẩn danh (Vòng 2):** Chuẩn bị 10 bộ E-HSMT CNTT ẩn thông tin nhạy cảm (gồm ca đủ, thiếu và sát mốc 36 tháng) có đáp án chuẩn lập trước bởi chuyên gia nghiệp vụ; đổi chéo hai nhóm giữa đọc thủ công và dùng AegisBid OS để đo **thời gian trung vị tới quyết định**, **tỷ lệ bỏ sót điều kiện bắt buộc**, **tỷ lệ cảnh báo nhầm** và **tỷ lệ trích dẫn mở đúng trang** (công bố kết quả từng ca, không suy diễn thành tỷ lệ thắng thầu).

---

## 4. Mô hình Tài chính Minh bạch (Không tính trùng giờ công)
- Quỹ giờ gốc: `48 hồ sơ × 52 giờ = 2.496 giờ/năm`.
- **Kịch bản Thận trọng (72 hồ sơ/năm · 26 giờ/gói · giảm 50%):** Tổng `1.872 giờ`, dư ròng `624 giờ/năm` (`280,8 triệu VNĐ`) + lợi nhuận đóng góp AI (`15%` phân bổ = `553,0 triệu`) − phí thuê bao (`72 triệu`) = **761,8 triệu lợi ích ròng**, **tỷ lệ lợi ích ròng/phí = 10,6x** (chỉ tính lợi nhuận thêm = **6,7x**), hoàn vốn **1,0 tháng**.
- **Kịch bản Mục tiêu (96 hồ sơ/năm · 20,8 giờ/gói · giảm 60%):** Tổng `1.996,8 giờ`, dư ròng `499,2 giờ/năm` (`224,6 triệu VNĐ`) + lợi nhuận đóng góp AI (`15%` = `1.198,1 triệu`) − phí (`72 triệu`) = **1.350,7 triệu lợi ích ròng**, **tỷ lệ lợi ích ròng/phí = 18,8x** (chỉ tính lợi nhuận thêm = **15,6x**), hoàn vốn **0,6 tháng**.
- **Độ nhạy biên gộp SaaS** *(gói 6 triệu/tháng, COGS dự phóng 189.400 VNĐ/gói)*: **81,06%** (6 gói/tháng) · **74,75%** (8 gói/tháng) · **68,43%** (10 gói/tháng).

---

## 5. Not Doing (and Why)
- **Không làm live crawler `muasamcong.mpi.gov.vn` ở MVP:** Tránh rủi ro đổi DOM/rate-limit trong 4 ngày; dùng bộ E-HSMT thật tải hợp pháp + upload trực tiếp (đưa live sync sang Phase 2).
- **Không làm ML dự báo giá bỏ thầu (Game-Theoretic Pricing) ở MVP:** Đòi hỏi tập dữ liệu lịch sử BOQ lớn để tránh sai số; chỉ kiểm lỗi logic/chênh lệch Webform↔PDF và vượt dự toán.
- **Không tự động ký số/nộp thầu lên e-GP:** Giữ Human-in-the-loop đảm bảo trách nhiệm pháp lý của đại diện pháp luật.
- **Không làm sàn ghép liên danh đa doanh nghiệp ở MVP:** Tránh bài toán cold-start nhiều bên (đưa sang Roadmap Phase 3).
