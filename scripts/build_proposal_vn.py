"""Builds the complete Vietnamese Round 1 Proposal HTML for AegisBid OS (mapped 1-1 to all 6 categories / 17 sub-criteria)."""
from pathlib import Path
from proposal_styles import PROPOSAL_CSS, architecture_svg, img_data_uri

TEAM_NAME = "Hustler"
TEAM_MEMBERS = "Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ"


def build_vn_html() -> str:
    shot_triage = img_data_uri("00_batch_opportunity_triage.png")
    shot_shredder = img_data_uri("02_shredder_trap_radar.png")
    shot_audit_before = img_data_uri("04_audit_simulator_redflags.png")
    shot_audit_after = img_data_uri("04b_audit_simulator_resolved.png")
    arch_svg = architecture_svg("vi")

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<title>AegisBid OS — Proposal Dự thi Vòng 1 (Tiếng Việt)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
<style>{PROPOSAL_CSS}</style>
</head>
<body>

<!-- ==================== COVER PAGE ==================== -->
<section class="cover">
  <div class="cover-top">
    <div class="cover-eyebrow">VNPT AI Hackathon 2026 · Sovereign Intelligence, NOW! · Track 1 – The Dreamer</div>
    <h1 class="cover-title">AegisBid OS</h1>
    <div class="cover-subtitle">Hệ điều hành Đấu thầu Có Chủ quyền &amp; Kiểm toán Phản biện Đa tác nhân AI cho Doanh nghiệp Việt Nam</div>
    <div class="cover-tagline">
      <strong>Chủ đề 06 (Giải thưởng riêng từ G-AsiaPacific):</strong> Xây dựng giải pháp AI giúp doanh nghiệp tiếp cận nhiều cơ hội đấu thầu hơn, nâng cao khả năng thắng thầu mà không cần gia tăng tương ứng nguồn lực — đồng thời bảo vệ 100% chủ quyền dữ liệu giá thầu và hồ sơ năng lực trên hạ tầng VNPT Cloud &amp; AWS Private VPC.
    </div>

    <div class="cover-kpis">
      <div class="cover-kpi">
        <div class="cover-kpi-val">1,5x – 2,0x</div>
        <div class="cover-kpi-lbl">Mục tiêu 48 → 72–96 hồ sơ/năm trên cùng quỹ giờ</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">72% – 89%</div>
        <div class="cover-kpi-lbl">Khác biệt ngay trên 9 tính năng lõi (&gt;30%)</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">5 VNPT AI</div>
        <div class="cover-kpi-lbl">P0: SmartReader, SmartBot+ · P1: Voice, eKYC, SmartUX</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">10,6x – 18,8x</div>
        <div class="cover-kpi-lbl">Lợi ích ròng/phí dự phóng (0% tính trùng · 0,6–1,0 th)</div>
      </div>
    </div>
  </div>

  <div class="cover-meta">
    <div>
      <strong>Hạng mục:</strong> Track 1 – The Dreamer (Vòng 1: Heat It Up)<br/>
      <strong>Mã chủ đề:</strong> 06 — AI Đột phá Quy trình Đấu thầu<br/>
      <strong>Phiên bản tài liệu:</strong> Bản Tiếng Việt (Kèm bản Tiếng Anh song song)
    </div>
    <div>
      <strong>Đội thi:</strong> {TEAM_NAME}<br/>
      <strong>Thành viên:</strong> {TEAM_MEMBERS}<br/>
      <strong>Phụ lục đi kèm:</strong> Proposal EN · Pitch Deck · Excel Model (.xlsx) · 12/2026
    </div>
  </div>
</section>

<!-- ==================== EXECUTIVE SUMMARY & RUBRIC MAP ==================== -->
<h1 class="sec-title">Tóm tắt Điều hành &amp; Bản đồ Ánh xạ Tiêu chí Chấm điểm <span class="pts-pill">100 / 100 điểm</span></h1>

<div class="callout teal">
  <strong>Tuyên ngôn giải pháp:</strong> <strong>AegisBid OS</strong> là nền tảng AI có chủ quyền kết hợp <strong>Kiến trúc Lai (Deterministic Rule Engine + Multi-Agent LLM)</strong> và <strong>5 tài nguyên VNPT AI</strong> để tự động hóa toàn trình: từ <strong>Sàng lọc Hàng loạt (Batch Opportunity Triage) &amp; Điều phối 2 gói GO cùng tranh 1 chuyên gia</strong>, bóc tách E-HSMT, <strong>Theo dõi tác động Phụ lục sửa đổi (v1.0 → v1.1)</strong>, rà soát dấu hiệu hạn chế cạnh tranh theo <em>Luật Đấu thầu 22/2023/QH15 (Điều 44), NĐ 214/2025/NĐ-CP &amp; Thông tư 79/2025/TT-BTC (hiệu lực 04/08/2025)</em>, soạn thảo khóa nguồn (<em>Citation Lock</em>), đến <strong>Giả lập Tổ Chấm thầu 3 Agent</strong> tách cứng Cổng Đủ Điều Kiện Xuất với điểm rà soát. <em>(Lưu ý minh bạch: Prototype Vòng 1 sử dụng dữ liệu mô phỏng, chưa kết nối API thực tế).</em>
</div>

<p>Thay vì xây dựng một chatbot tóm tắt PDF rời rạc dễ gây sai lệch thông số kỹ thuật và rò rỉ bí mật đơn giá lên nền tảng nước ngoài, AegisBid OS khởi đầu từ phân khúc đau nhất — <strong>các doanh nghiệp CNTT, Tích hợp hệ thống (SI), Cloud và Chuyển đổi số tại Việt Nam</strong> (nhóm thường xuyên đối mặt với hồ sơ RFP/E-HSMT hàng trăm trang scan và thiếu hụt nghiêm trọng kỹ sư Solutions Architect) — trước khi mở rộng ra toàn bộ hệ sinh thái <strong>220.360 nhà thầu</strong> trên Hệ thống mạng đấu thầu quốc gia (<span class="mono">muasamcong.mpi.gov.vn</span>).</p>

<h2 class="sub-title">Bản đồ Ánh xạ 1–1 với 6 Nhóm / 17 Tiêu chí Chấm điểm Vòng 1 (Track 1)</h2>
<table>
  <thead>
    <tr>
      <th style="width:16%;">Nhóm Tiêu chí</th>
      <th style="width:8%;" class="td-center">Điểm</th>
      <th style="width:46%;">Tiêu chí con đã giải quyết trực tiếp trong Proposal</th>
      <th style="width:30%;">Minh chứng &amp; Phụ lục đối chiếu</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phần 1.</strong> Tính phù hợp</td>
      <td class="td-center"><strong>20đ</strong></td>
      <td>1.1 Bám sát Đề 06 &amp; AI có chủ quyền · 1.2 Beachhead ICP &amp; 3 Personas · 1.3 Xác thực vấn đề bằng số liệu 2024–2025 &amp; Luật 22/2023.</td>
      <td>Báo Đấu thầu, Bộ TT&amp;TT, Dân Trí, Thanh Niên, Sheet <span class="mono">1_TAM_SAM_SOM</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 2.</strong> Giá trị &amp; Tiềm năng</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>2.1 Giá trị Before/After · 2.2 Mô hình TAM (5.288,6 tỷ) – SAM (1.027,4 tỷ) – SOM Y3 (56,51 tỷ) · 2.3 Tác động ROI &amp; năng suất.</td>
      <td>Công thức động tại Sheet <span class="mono">1_TAM_SAM_SOM</span> &amp; <span class="mono">2_Customer_ROI_Unit_Econ</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 3.</strong> Đổi mới sáng tạo</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>3.1 So sánh 4 đối thủ thực tế · 3.2 Chứng minh khác biệt <strong>72,2%–88,9%</strong> ngay trên 9 tính năng lõi (vượt ≥30%) · 3.3 SaaS Unit Economics (Biên gộp 68,4%–81,1%) &amp; Co-sell GTM.</td>
      <td>Ma trận 12 tính năng tại Sheet <span class="mono">3_Competitive_Matrix_30pct</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 4.</strong> Phương pháp AI</td>
      <td class="td-center"><strong>25đ</strong></td>
      <td>4.1 Triết lý Hybrid Neuro-Symbolic · 4.2 Khai thác 5 tài nguyên VNPT AI + mở rộng có chủ đích · 4.3 Khung KPI &amp; Benchmark AI (6 phân hệ).</td>
      <td>Bảng đánh giá chi tiết tại Sheet <span class="mono">4_AI_Eval_Metrics_KPI</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 5.</strong> Thiết kế &amp; Kiến trúc</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>5.1 Luồng nghiệp vụ 4 Module + Ảnh giao diện Prototype thật · 5.2 Sơ đồ Kiến trúc Dual-Sovereign · 5.3 Kế hoạch MVP 4 ngày &amp; Not Doing.</td>
      <td>Interactive Web Prototype &amp; 4 màn hình trực quan nhúng trong Phần 5.</td>
    </tr>
    <tr>
      <td><strong>Phần 6.</strong> Khả thi &amp; Rủi ro</td>
      <td class="td-center"><strong>10đ</strong></td>
      <td>6.1 Nguồn dữ liệu e-GP công khai hợp pháp · 6.2 Quản trị 7 rủi ro trọng yếu, thiết kế RBAC/PII theo Luật 91/2025/QH15 &amp; NĐ 356/2025/NĐ-CP và bản quyền Open-Source.</td>
      <td>Risk Register (giảm rủi ro 17,1 → 2,9, -83,3%) tại Sheet <span class="mono">5_Risk_Compliance_Register</span>.</td>
    </tr>
  </tbody>
</table>

<!-- ==================== SECTION 1: RELEVANCE (20 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 1. Tính phù hợp &amp; Xác thực Vấn đề Thực tiễn <span class="pts-pill">20 / 100 điểm</span></h1>

<h2 class="sub-title">1.1. Mức độ phù hợp với Đề bài 06 &amp; Tinh thần "Sovereign Intelligence, NOW!" (5đ)</h2>
<p>Đề bài 06 đặt ra hai yêu cầu đồng thời rất khắt khe: <em>(i) giúp doanh nghiệp tiếp cận nhiều cơ hội đấu thầu hơn</em> và <em>(ii) nâng cao khả năng thắng thầu mà không cần gia tăng tương ứng nguồn lực</em>, kèm câu hỏi chiến lược: <strong>"AI có thể tạo ra những đột phá nào trong toàn bộ quy trình đấu thầu?"</strong></p>
<p>AegisBid OS giải quyết trọn vẹn cả hai vế của bài toán đồng thời đánh trúng bản chất của chủ đề <strong>AI có chủ quyền (Sovereign Intelligence)</strong>: hồ sơ năng lực, báo cáo tài chính, hợp đồng khách hàng và đặc biệt là <strong>đơn giá chào thầu</strong> là tài sản bí mật kinh doanh sống còn. Doanh nghiệp Việt Nam (đặc biệt khối công nghệ, hạ tầng, viễn thông và tài chính) không thể gửi các tài liệu này lên công cụ AI công cộng lưu trữ ở nước ngoài. Do đó, việc xây dựng AegisBid OS vận hành bản địa trên <strong>VNPT AI + VNPT Cloud (ATTT cấp độ 3)</strong> hoặc <strong>AWS Private VPC (G-AsiaPacific)</strong> là điều kiện tiên quyết để doanh nghiệp dám ứng dụng AI vào thực chiến.</p>

<h2 class="sub-title">1.2. Xác định Đối tượng Mục tiêu (Beachhead ICP &amp; 3 Personas Trọng tâm) (5đ)</h2>
<ul>
  <li><strong>Phân khúc khởi đầu (Beachhead ICP — Giai đoạn 1):</strong> Các <strong>doanh nghiệp CNTT, Tích hợp hệ thống (SI), Cloud và Chuyển đổi số tại Việt Nam</strong> (từ quy mô vừa đến tập đoàn) thường xuyên tham dự đấu thầu B2G/B2B với giá trị gói thầu từ 2 tỷ đến trên 100 tỷ VNĐ. Đây là nhóm có độ phức tạp kỹ thuật cao nhất (RFP/E-HSMT dài 100–300 trang, nhiều tiêu chuẩn ISO 27001, ATTT cấp độ 3, SLA, bảng thông số phần cứng/cloud) và sẵn sàng chi trả cao cho công cụ tiết kiệm giờ công kỹ sư Solutions Architect (SA).</li>
  <li><strong>Lộ trình mở rộng (Giai đoạn 2–3):</strong> Mở rộng sang các doanh nghiệp SME &amp; Mid-market ngành Thiết bị y tế, Xây lắp, Tư vấn và Cung cấp hàng hóa trên toàn hệ sinh thái <strong>220.360 nhà thầu</strong> đăng ký trên e-GP.</li>
</ul>

<table>
  <thead>
    <tr>
      <th style="width:22%;">Persona người dùng</th>
      <th style="width:36%;">Bối cảnh &amp; Nỗi đau hàng ngày (JTBD)</th>
      <th style="width:42%;">Giá trị trực tiếp nhận từ AegisBid OS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Giám đốc Kinh doanh / Bid Sponsor</strong></td>
      <td>Thiếu thời gian đọc bộ E-HSMT 200 trang nhưng phải ra quyết định Go/No-Go nhanh, sợ mất cơ hội tốt hoặc lao vào gói có tiêu chí hạn chế cạnh tranh.</td>
      <td>Nhận <strong>Go/No-Go Score</strong>, cảnh báo bẫy và <strong>Audio Briefing 90 giây (SmartVoice TTS)</strong> để chốt chủ trương chính xác ngay trên di động.</td>
    </tr>
    <tr>
      <td><strong>Bid Manager / Solutions Architect (SA)</strong></td>
      <td>Quá tải 3–10 ngày/gói thầu để đọc phụ lục scan, dò datasheet, tìm hợp đồng tương tự và viết hàng trăm dòng bảng đáp ứng kỹ thuật.</td>
      <td><strong>SmartReader</strong> xé PDF thành Compliance Matrix &amp; theo dõi <strong>Phụ lục sửa đổi v1.0→v1.1</strong>; <strong>SmartBot+</strong> soạn thảo <strong>Citation Lock</strong>, mục tiêu giảm <strong>50–60%</strong> giờ công/hồ sơ.</td>
    </tr>
    <tr>
      <td><strong>Pháp chế &amp; Kiểm toán Hồ sơ Thầu</strong></td>
      <td>Áp lực tránh lỗi loại trực tiếp (bảo lãnh, nhân sự trùng lịch, lệch Webform↔PDF) và kịp rà soát tiêu chí hạn chế cạnh tranh trong 3 ngày làm việc.</td>
      <td>Rà soát dấu hiệu hạn chế cạnh tranh theo <strong>Luật 22/2023 &amp; TT 79/2025/TT-BTC</strong> + dự thảo công văn chờ duyệt; <strong>Adversarial 3-Agent</strong> tách cứng lỗi độc lập trước khi xuất.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">1.3. Phân tích &amp; Xác thực Vấn đề bằng Dữ liệu Thực chứng 2024–2025 (10đ)</h2>
<div class="stat-grid">
  <div class="stat-card">
    <div class="stat-val">99,99%</div>
    <div class="stat-lbl">Gói thầu đủ điều kiện đấu qua mạng e-GP năm 2025 (Báo Đấu thầu / Dân Trí)</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">1,435 Triệu Tỷ</div>
    <div class="stat-lbl">Tổng giá trị 124.304 gói thầu đăng tải 2025 (106.113 gói qua mạng ~1,2 triệu tỷ)</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">220.360</div>
    <div class="stat-lbl">Nhà thầu tranh đấu với 96.290 chủ đầu tư; cạnh tranh tăng 2,29 → 2,78 nhà thầu/gói</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">75.500+ DN</div>
    <div class="stat-lbl">Doanh nghiệp công nghệ số VN giữa 2025 (Bộ TT&amp;TT; cuối 2024: 73.788 DN)</div>
  </div>
</div>

<p><strong>4 nút thắt cấu trúc đang "bóp nghẹt" năng lực đấu thầu của doanh nghiệp Việt dưới khung pháp lý hiện hành (Luật 22/2023/QH15, NĐ 214/2025/NĐ-CP &amp; Thông tư 79/2025/TT-BTC thay thế TT 22/2024 từ 04/08/2025):</strong></p>
<ol>
  <li><strong>Nút thắt nhân lực &amp; xung đột nguồn lực đa gói:</strong> Thời gian chuẩn bị E-HSDT trong nước tối thiểu 10 ngày, thực tế một ê-kíp mất <strong>3–10 ngày làm việc (~52 giờ công)</strong> cho mỗi hồ sơ. Ngay cả khi thấy 2 gói GO hấp dẫn cùng lúc, đội thầu dễ rơi vào cảnh <strong>2 gói cùng tranh 1 Kiến trúc sư trưởng</strong> và buộc phải bỏ 1 gói.</li>
  <li><strong>Tỷ lệ bị loại trực tiếp ("Chết từ vòng gửi xe") rất cao (20%–50%+ ở gói phức tạp):</strong> Nhà thầu thường bị loại do các lỗi hoàn toàn kiểm tra được bằng quy tắc xác định: <em>lệch giá Webform e-GP ↔ file PDF</em>; <em>bảo lãnh thiếu ngày hiệu lực hoặc không đồng nhất thể thức liên danh</em>; <em>hợp đồng tương tự ngoài khung 36 tháng</em>; và <strong>nhân sự chủ chốt trùng lịch</strong>.</li>
  <li><strong>Tiêu chí có dấu hiệu hạn chế cạnh tranh &amp; Phụ lục sửa đổi E-HSMT giữa chừng:</strong> Các phụ lục scan vẫn dễ xuất hiện thông số định hướng hãng; đồng thời khi Chủ đầu tư phát hành Phụ lục sửa đổi sát ngày đóng thầu, việc đọc lại toàn bộ 200 trang dễ bỏ sót dòng thay đổi.</li>
  <li><strong>Rủi ro pháp lý khi dùng AI công cộng thiếu kiểm soát:</strong> Kê khai sai thông số do LLM hallucination có rủi ro bị xử lý gian lận theo Luật Đấu thầu, còn gửi CCCD nhân sự ra server nước ngoài tạo rủi ro lớn dưới khung <strong>Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 &amp; Nghị định 356/2025/NĐ-CP</strong> (hiệu lực 01/01/2026, thay thế NĐ 13/2023).</li>
</ol>

<!-- ==================== SECTION 2: VALUE & MARKET (15 PTS) ==================== -->
<h1 class="sec-title">Phần 2. Giá trị Đề xuất &amp; Tiềm năng Ứng dụng Thực tiễn <span class="pts-pill">15 / 100 điểm</span></h1>

<h2 class="sub-title">2.1. Giá trị Cốt lõi: Chuyển hóa Quy trình Đấu thầu (Before vs. After) (5đ)</h2>
<table>
  <thead>
    <tr>
      <th style="width:20%;">Giai đoạn đấu thầu</th>
      <th style="width:38%;">Quy trình Thủ công / Công cụ Hiện tại</th>
      <th style="width:42%;">Đột phá với AegisBid OS (Có Chủ quyền)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Sàng lọc Lô &amp; Điều phối Đa gói GO</strong></td>
      <td>Đọc thủ công từng bộ mất 1–2 ngày; 2 gói GO trùng lịch KTS trưởng phải bỏ bớt 1 gói.</td>
      <td><strong>Batch Opportunity Triage</strong> xếp hạng động &amp; <strong>Điều phối chuyên gia dự phòng eKYC giữa 2 gói GO</strong> + <strong>Audio Brief 90s</strong>.</td>
    </tr>
    <tr>
      <td><strong>2. Rà soát Hạn chế &amp; Phụ lục Sửa đổi</strong></td>
      <td>Khó phát hiện kịp điều khoản hạn chế; khi có Phụ lục sửa đổi phải đọc lại toàn bộ 200 trang.</td>
      <td><strong>Trap Radar (Luật 22/2023 &amp; TT 79/2025/TT-BTC)</strong> mời Pháp chế duyệt công văn + <strong>Addendum Diff (v1.0→v1.1)</strong> chỉ rà lại đúng 2/7 dòng đổi.</td>
    </tr>
    <tr>
      <td><strong>3. Họp &amp; Soạn E-HSDT Khóa Nguồn</strong></td>
      <td>Họp miệng mất dấu; SA sao chép 4–7 ngày; dùng ChatGPT dễ bịa thông số.</td>
      <td><strong>Voice War-Room</strong> đồng bộ action thẳng vào Ma trận; <strong>Citation Lock</strong> yêu cầu chọn tệp/xác minh mới mở khóa mục thiếu nguồn.</td>
    </tr>
    <tr>
      <td><strong>4. Kiểm toán Độc lập &amp; Cổng Xuất</strong></td>
      <td>Kiểm mắt thường sót hợp đồng ngoài hạn 36 tháng, bảo lãnh thiếu ngày, lệch Webform↔PDF.</td>
      <td><strong>Adversarial 3-Agent + Deterministic Engine</strong> tách độc lập từng lỗi (bảo lãnh riêng, Webform↔PDF riêng) &amp; khóa Cổng Xuất khi còn 1 lỗi chặn.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.2. Tiềm năng Ứng dụng Thực tiễn — Mô hình TAM · SAM · SOM (5đ)</h2>
<p>Mô hình định lượng theo phương pháp <em>Bottom-up</em> được xây dựng đầy đủ bằng công thức động tại Sheet <span class="mono">1_TAM_SAM_SOM</span> trong phụ lục <span class="mono">04_AegisBid_OS_Market_ROI_Eval_Model.xlsx</span> (tỷ giá tham chiếu 25.400 VNĐ/USD):</p>

<table>
  <thead>
    <tr>
      <th style="width:24%;">Phân tầng Thị trường</th>
      <th style="width:14%;" class="td-right">Số DN Mục tiêu</th>
      <th style="width:15%;" class="td-right">ARPA / Năm</th>
      <th style="width:16%;" class="td-right">Quy mô / Năm</th>
      <th style="width:31%;">Cơ sở dữ liệu &amp; Giả định bảo thủ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>TAM</strong> (Toàn thị trường e-GP VN)</td>
      <td class="td-right">220.360 DN</td>
      <td class="td-right">24,0 Tr VNĐ</td>
      <td class="td-right"><strong>5.288,6 Tỷ VNĐ</strong><br/><span class="mono">(~$208,2M)</span></td>
      <td>Toàn bộ 220.360 nhà thầu trên e-GP (2025) nhân mức cước bảo thủ cho đại trà SME (benchmark DauThau.info: 14–21 Tr/module/năm).</td>
    </tr>
    <tr>
      <td><strong>SAM</strong> (DN CNTT/SI đấu thầu tích cực)</td>
      <td class="td-right">13.590 DN</td>
      <td class="td-right">75,6 Tr VNĐ</td>
      <td class="td-right"><strong>1.027,4 Tỷ VNĐ</strong><br/><span class="mono">(~$40,4M)</span></td>
      <td>Lọc 18% trong 75.500 DN công nghệ số (Bộ TT&amp;TT 2025) có hoạt động đấu thầu B2B/B2G thường xuyên; Blended ARPA 6,3 Tr/tháng.</td>
    </tr>
    <tr class="ok">
      <td><strong>SOM Năm 3 (2029)</strong> (Mục tiêu 4,78% SAM)</td>
      <td class="td-right">650 DN</td>
      <td class="td-right">86,9 Tr VNĐ</td>
      <td class="td-right"><strong>56,51 Tỷ VNĐ</strong><br/><span class="mono">(~$2,22M ARR)</span></td>
      <td>Tăng trưởng qua 3 năm: <strong>Y1 (2027):</strong> 80 DN (6,05 tỷ) → <strong>Y2 (2028):</strong> 260 DN (21,23 tỷ) → <strong>Y3 (2029):</strong> 650 DN (56,51 tỷ ARR).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.3. Tác động Công suất Giờ công &amp; Dự phóng Lợi ích (0% Tính trùng) (5đ)</h2>
<p>Phân tích mô hình cho <strong>01 DN CNTT/SI điển hình</strong> (gói Pro <strong>72 Tr VNĐ/năm</strong>; kiểm chứng tại Sheet <span class="mono">2_Customer_ROI_Unit_Econ</span>). Khác với cách tính hay bị tính trùng (double-counting), mô hình tách bạch <strong>Quỹ giờ công suất thực sự còn dư</strong> sau khi đã tái đầu tư giờ cho các gói mới:</p>
<table>
  <thead>
    <tr>
      <th style="width:38%;">Chỉ số Công suất &amp; Tài chính Dự phóng (Giả định mô phỏng)</th>
      <th style="width:16%;" class="td-right">Hiện tại</th>
      <th style="width:23%;" class="td-right">Kịch bản Thận trọng</th>
      <th style="width:23%;" class="td-right">Kịch bản Mục tiêu</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Số hồ sơ dự thầu nộp / năm (trong trần triển khai SME)</td>
      <td class="td-right">48 gói (4/th)</td>
      <td class="td-right"><strong>72 gói (1,5x)</strong></td>
      <td class="td-right"><strong>96 gói (2,0x)</strong></td>
    </tr>
    <tr>
      <td>Giờ công/hồ sơ · Tổng quỹ giờ/năm · <strong>Giờ công suất dư thực</strong></td>
      <td class="td-right">52h · 2.496h · 0h</td>
      <td class="td-right">26h (-50%) · 1.872h · <strong>+624h</strong></td>
      <td class="td-right">20,8h (-60%) · 1.996,8h · <strong>+499,2h</strong></td>
    </tr>
    <tr>
      <td>Giá trị quy đổi Công suất giờ dư thực (0% tính trùng)*</td>
      <td class="td-right">—</td>
      <td class="td-right">280,8 Tr VNĐ/năm</td>
      <td class="td-right">224,6 Tr VNĐ/năm</td>
    </tr>
    <tr>
      <td>Tỷ lệ thắng giả định / Lợi nhuận tăng thêm (quy công 15%)*</td>
      <td class="td-right">18% / —</td>
      <td class="td-right">20% (+2%) / 553,0 Tr</td>
      <td class="td-right">22% (+4%) / 1.198,1 Tr</td>
    </tr>
    <tr class="ok">
      <td><strong>Lợi ích Ròng dự phóng / Tỷ lệ Ròng-trên-Phí / Hoàn vốn quy đổi*</strong></td>
      <td class="td-right">—</td>
      <td class="td-right"><strong>761,8 Tr · 10,6x · 1,0 tháng</strong></td>
      <td class="td-right"><strong>1.350,7 Tr · 18,8x · 0,6 tháng</strong></td>
    </tr>
    <tr>
      <td><em>Kiểm tra chặt: Chỉ tính lợi nhuận mới (định giá giờ dư = 0đ)</em></td>
      <td class="td-right">—</td>
      <td class="td-right"><strong>6,7x phí thuê bao</strong></td>
      <td class="td-right"><strong>15,6x phí thuê bao</strong></td>
    </tr>
  </tbody>
</table>
<p style="font-size:8pt; color:#475569;"><em>*Minh bạch giả định: Gói TB 8 tỷ, biên ròng 8%, quy công 15% cho phần mềm; giờ dư là công suất giải phóng (không mặc định là tiền mặt sa thải nhân sự); các chỉ số là dự phóng mô phỏng theo giả định, chưa xác nhận bằng thử nghiệm khách hàng.</em></p>

<!-- ==================== SECTION 3: INNOVATION & GTM (15 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 3. Tính Đổi mới Sáng tạo &amp; Mô hình Tiếp cận Thị trường <span class="pts-pill">15 / 100 điểm</span></h1>

<h2 class="sub-title">3.1 &amp; 3.2. Phân tích Cạnh tranh &amp; Chứng minh Khác biệt ≥ 30% Tính năng Cốt lõi (10đ)</h2>
<p>Thị trường phần mềm hỗ trợ đấu thầu hiện bị phân mảnh rõ rệt làm hai thái cực: <strong>DauThau.info</strong> thống trị mảng <em>săn tin &amp; khai thác dữ liệu lịch sử</em> tại Việt Nam (14–21 triệu/gói/năm) nhưng không bóc tách yêu cầu từ PDF scan, không soạn thảo và không kiểm lỗi E-HSDT; trong khi <strong>AutogenAI</strong> và <strong>Sweetspot</strong> rất mạnh ở thị trường Anh/Mỹ nhưng giá cao cấp Enterprise USD, không hiểu Luật Đấu thầu 22/2023/QH15 và không thể triển khai có chủ quyền tại Việt Nam. Các công cụ <strong>ChatGPT/Copilot thuần</strong> thì đối mặt rủi ro rò rỉ dữ liệu giá thầu và hallucination thông số kỹ thuật.</p>

<table>
  <thead>
    <tr>
      <th style="width:43%;">12 Tính năng Cốt lõi của Đấu thầu Có Chủ quyền tại Việt Nam</th>
      <th class="td-center" style="width:11%;">AegisBid OS</th>
      <th class="td-center" style="width:11%;">DauThau .info</th>
      <th class="td-center" style="width:11%;">AutogenAI</th>
      <th class="td-center" style="width:12%;">Sweetspot</th>
      <th class="td-center" style="width:12%;">ChatGPT thuần</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1. Bóc tách E-HSMT tiếng Việt PDF scan &amp; bảng phức tạp (SmartReader)</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td></tr>
    <tr><td>2. Rà soát dấu hiệu hạn chế cạnh tranh (Luật 22/2023 Đ44 &amp; TT 79/2025/TT-BTC)</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>3. Dự thảo Công văn Làm rõ &amp; Theo dõi tác động Phụ lục sửa đổi v1.0→v1.1</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td></tr>
    <tr><td>4. Batch Opportunity Triage &amp; Điều phối 2 gói GO cùng tranh 1 chuyên gia</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>5. Soạn E-HSDT &amp; Bảng Đáp ứng Kỹ thuật với Khóa Nguồn Citation Lock</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr><td>6. Giả lập Tổ Chấm thầu 3 Agent + Cổng tách rời điều kiện xuất hồ sơ</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>7. Deterministic Engine: Webform↔PDF độc lập, mốc 36 tháng, bảo lãnh liên danh</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr><td>8. Phát hiện Xung đột Lịch Huy động Nhân sự đa gói ("đeo nhiều tròng")</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>9. Triển khai Có Chủ quyền tại VN (VNPT Cloud ATTT L3 / AWS VPC)</td><td class="td-center ok">1,0</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>10. [Hệ sinh thái] Xác thực chuyên gia thuê ngoài/liên danh eKYC &amp; ẩn danh PII (NĐ 356/2025)</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>11. [Hệ sinh thái] Voice Bid War-Room &amp; Audio Brief 90s (SmartVoice)</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td></tr>
    <tr><td>12. [Hệ sinh thái] Giao diện thích ứng 3 vai trò theo hành vi + RBAC (SmartUX)</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr>
      <td><strong>TỔNG 12 TÍNH NĂNG / CHÊNH LỆCH KHÁC BIỆT</strong></td>
      <td class="td-center"><strong>12,0 (100%)</strong></td>
      <td class="td-center"><strong>2,5 (+79,2%)</strong></td>
      <td class="td-center"><strong>3,0 (+75,0%)</strong></td>
      <td class="td-center"><strong>3,0 (+75,0%)</strong></td>
      <td class="td-center"><strong>1,5 (+87,5%)</strong></td>
    </tr>
    <tr class="ok">
      <td><strong>KIỂM CHỨNG CHỐNG CHERRY-PICKING (CHỈ 9 TÍNH NĂNG LÕI 1–9)</strong></td>
      <td class="td-center"><strong>9,0 (Chuẩn)</strong></td>
      <td class="td-center"><strong>+77,8% ĐẠT</strong></td>
      <td class="td-center"><strong>+72,2% ĐẠT</strong></td>
      <td class="td-center"><strong>+72,2% ĐẠT</strong></td>
      <td class="td-center"><strong>+88,9% ĐẠT</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>4 Đột phá Độc quyền tạo rào cản cạnh tranh bền vững:</strong> (1) <em>Adversarial 3-Agent Tender Simulator</em> mô phỏng đúng quy trình chấm Đạt/Không đạt theo Luật 22/2023, NĐ 214/2025 &amp; TT 79/2025/TT-BTC; (2) <em>Hybrid Deterministic Rule Engine + Cross-Bid Personnel Conflict Graph</em> xử lý tuyệt đối chính xác những thứ LLM thường sai; (3) <em>Trap Radar &amp; Addendum Impact Tracker</em> chuyên biệt cho Luật Đấu thầu 22/2023; (4) <em>Zero-Hallucination Citation Lock</em> gắn chặt hạ tầng có chủ quyền VNPT AI &amp; Cloud.
</div>

<h2 class="sub-title">3.3. Mô hình Tạo Giá trị, Unit Economics &amp; Chiến lược Go-to-Market (5đ)</h2>
<ul>
  <li><strong>Cấu trúc doanh thu B2B SaaS + Sovereign Enterprise:</strong> 3 gói thuê bao minh bạch gồm <strong>Starter Sovereign (3 Tr VNĐ/tháng)</strong>, <strong>Pro Bid Team (6 Tr VNĐ/tháng)</strong> và <strong>Enterprise VPC (15 Tr VNĐ/tháng)</strong> — Blended ARPA đạt <strong>6,3 Tr VNĐ/tháng (75,6 Tr/năm)</strong>. Ngoài ra thu phí triển khai tích hợp Private VPC/ERP cho khối Tập đoàn.</li>
  <li><strong>Unit Economics ước tính theo độ nhạy sản lượng (Sheet 2 Excel):</strong> Chi phí biến đổi (COGS) VNPT AI + Cloud ước tính ~<strong>189.400 VNĐ/gói 186 trang</strong> <em>(giả định đơn giá, chưa xác nhận bằng hóa đơn thực)</em> → với gói Pro 6 Tr/tháng, biên lợi nhuận gộp đạt <strong>81,06%</strong> (ở 6 gói/tháng), <strong>74,75%</strong> (8 gói/tháng) và <strong>68,43%</strong> (10 gói/tháng — mức dùng cao).</li>
  <li><strong>Chiến lược Tiếp cận Thị trường (3 Giai đoạn):</strong>
    <ul>
      <li><em>Giai đoạn 1 (Q1–Q2/2027 — Co-sell Chiến lược):</em> Triển khai Pilot nội bộ &amp; đồng bán (Co-sell) qua hệ sinh thái khách hàng B2B của <strong>VNPT AI / VNPT Cloud</strong> và mạng lưới doanh nghiệp đối tác của <strong>G-AsiaPacific (AWS Premier Tier)</strong>; mục tiêu 20 pilot chuyển đổi 80 khách hàng năm 1.</li>
      <li><em>Giai đoạn 2 (Q3/2027–2028 — PLG &amp; Đối tác Tư vấn):</em> Tung công cụ miễn phí <em>"Quét nhanh 1 bộ E-HSMT soi bẫy miễn phí"</em> (Product-Led Growth) thu hút Bid Manager của khối Thiết bị y tế &amp; Xây lắp; kết nối đối tác đại lý chữ ký số VNPT-CA (vốn phục vụ hàng trăm nghìn doanh nghiệp nộp thầu e-GP!).</li>
      <li><em>Giai đoạn 3 (2029 — Platform Ecosystem):</em> Mở rộng tính năng Live e-GP Sync, <span class="mono">vnSocial</span> Competitor Intelligence và Mạng lưới Ghép Liên danh thông minh cho SME.</li>
    </ul>
  </li>
</ul>

<!-- ==================== SECTION 4: AI METHODOLOGY (25 PTS) ==================== -->
<h1 class="sec-title">Phần 4. Tính Phù hợp của Phương pháp &amp; Công nghệ AI <span class="pts-pill">25 / 100 điểm</span></h1>

<h2 class="sub-title">4.1. Cơ sở Ứng dụng AI &amp; Triết lý "Hybrid Neuro-Symbolic" (5đ)</h2>
<p>Một bộ E-HSMT kết hợp hai bản chất dữ liệu trái ngược: <strong>(a) dữ liệu phi cấu trúc phức tạp</strong> (hàng trăm trang tiếng Việt pháp lý, phụ lục scan kỹ thuật, ghi âm họp chiến lược) mà lập trình quy tắc cổ điển hoàn toàn bất lực — bắt buộc cần AI đa phương thức; và <strong>(b) các ràng buộc logic, số học, ngày tháng tuyệt đối</strong> (tính 150 ngày hiệu lực bảo lãnh, khung 36 tháng hợp đồng tương tự, phép cộng biểu giá, kiểm tra trùng lịch nhân sự) nơi <strong>LLM thuần rất dễ mắc lỗi ảo giác</strong>.</p>
<p>Do đó, AegisBid OS không dùng LLM "làm mọi thứ" mà áp dụng kiến trúc <strong>Hybrid Neuro-Symbolic</strong>: dùng <strong>VNPT AI (OCR, RAG, LLM, Voice, eKYC)</strong> để hiểu ngữ nghĩa, trích xuất cấu trúc và soạn thảo; đồng thời chuyển toàn bộ kiểm toán toán học, mốc thời gian và đồ thị xung đột nhân sự sang <strong>Deterministic Rule Engine (Python)</strong> đạt độ chính xác <strong>100%</strong>, cộng thêm lớp <strong>Citation Verifier</strong> chặn cứng mọi phát ngôn không có nguồn.</p>

<h2 class="sub-title">4.2. Khai thác Sâu 5 Tài nguyên VNPT AI &amp; Mở rộng Công nghệ Bổ trợ (15đ)</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">Công nghệ / API</th>
      <th style="width:27%;">Vai trò trong AegisBid OS</th>
      <th style="width:28%;">Ưu điểm khai thác &amp; Giới hạn nhận diện</th>
      <th style="width:28%;">Cơ chế phối hợp tối ưu &amp; Mở rộng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VNPT SmartReader</strong><br/><span class="mono">(VNPT AI)</span></td>
      <td>OCR phụ lục PDF scan tiếng Việt, bóc tách hợp đồng tương tự, biên bản nghiệm thu, BCTC và tóm tắt E-HSMT.</td>
      <td><em>Ưu:</em> Độ chính xác tiếng Việt dấu &amp; form hành chính VN vượt trội.<br/><em>Hạn chế:</em> Bảng ghép cột đa tầng trên bản scan mờ dễ lệch ô.</td>
      <td>Kết hợp tiền xử lý ảnh + Open-source Table Layout Parser (MIT/Apache) + UI hiện ảnh crop trang gốc cho kỹ sư xác nhận 1-click.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartBot Nâng cao</strong><br/><span class="mono">(VNPT AI · P0)</span></td>
      <td>Vận hành 2 kho RAG riêng: (1) Legal KB có quản trị phiên bản (Luật 22/2023, <strong>NĐ 214/2025 &amp; TT 79/2025/TT-BTC</strong> hiệu lực 04/08/2025); (2) Sovereign Vault để soạn E-HSDT.</td>
      <td><em>Ưu:</em> Hiểu sâu ngữ cảnh tiếng Việt, triển khai nội bộ bảo mật.<br/><em>Hạn chế:</em> LLM vẫn có xác suất suy diễn khi thiếu dữ liệu.</td>
      <td>Ép đầu ra Structured JSON + <strong>Citation Lock Middleware</strong> kiểm tra ID chunk nguồn; không khớp nguồn lập tức khóa cờ <span class="mono">[MISSING EVIDENCE]</span>.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartVoice</strong><br/><span class="mono">(VNPT AI · P1)</span></td>
      <td>STT + tóm tắt cuộc họp Go/No-Go (Bid War-Room) trích xuất Action Items; TTS tạo Audio Brief 90s cho Ban Giám đốc.</td>
      <td><em>Ưu:</em> Nhận diện giọng 3 miền Việt Nam &amp; tóm tắt GenAI tích hợp.<br/><em>Hạn chế:</em> Từ viết tắt CNTT tiếng Anh (HSM, FIPS, SLA) dễ sai chính tả.</td>
      <td>Bổ sung từ điển hậu xử lý thuật ngữ CNTT/Đấu thầu trước khi đẩy Action Items vào Compliance Matrix.</td>
    </tr>
    <tr>
      <td><strong>VNPT eKYC</strong><br/><span class="mono">(VNPT AI · P1)</span></td>
      <td>Xác thực CCCD/thật-giả hồ sơ <strong>chuyên gia thuê ngoài, cộng tác viên dự án &amp; nhân sự đối tác liên danh</strong> (nhóm có rủi ro giả chứng chỉ/mượn tên cao).</td>
      <td><em>Ưu:</em> Chuẩn xác thực định danh hàng đầu VN (không dùng gượng ép cho nhân viên nội bộ HR đã nắm).<br/><em>Hạn chế:</em> Chứa dữ liệu PII nhạy cảm.</td>
      <td>Gọi 1 lần khi onboarding chuyên gia/liên danh; ẩn danh PII theo RBAC (<span class="mono">001090***825</span>) &amp; tự che khi đổi vai trò theo khung Luật 91/2025 &amp; NĐ 356/2025.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartUX</strong><br/><span class="mono">(SDK · P1)</span></td>
      <td>Nhúng SDK vào Web App để tự động tối ưu bố cục theo <strong>hành vi thao tác thực tế + phân quyền RBAC</strong> cho 3 vai trò (GĐ / SA / Pháp chế).</td>
      <td><em>Ưu:</em> Giảm quá tải nhận thức trên màn hình nhiều bảng dữ liệu.<br/><em>Hạn chế:</em> Cung cấp dạng SDK frontend, không có REST API.</td>
      <td>Dropdown trên Prototype là <em>chế độ mô phỏng nhanh cho BGK</em>; bản Vòng 2/Production tích hợp trực tiếp SmartUX SDK theo hành vi người dùng.</td>
    </tr>
    <tr>
      <td><strong>Deterministic Engine &amp; Dual Cloud</strong><br/><span class="mono">(Mở rộng)</span></td>
      <td>Rule Engine (Python) + PostgreSQL/pgvector + Dual-Sovereign Deploy trên <strong>VNPT Cloud</strong> hoặc <strong>AWS Private VPC</strong>.</td>
      <td><em>Ưu:</em> 100% chính xác logic ngày/giá/trùng lịch; 0đ token; đạt chuẩn ATTT Cấp 3 &amp; AWS Well-Architected (G-AsiaPacific).</td>
      <td>Đóng gói Docker/Kubernetes chuẩn hóa, cho phép doanh nghiệp chọn VNPT Cloud hoặc AWS Private VPC mà không khóa công nghệ.</td>
    </tr>
  </tbody>
</table>
<p style="font-size:8.4pt;"><em>Mở rộng Phase 2 (sau MVP):</em> Tích hợp <strong>VNPT vnSocial</strong> (Sentiment Analysis API &amp; Trending) để tự động quét rủi ro dư luận, tranh chấp pháp lý của Chủ đầu tư và đối thủ liên danh.</p>

<h2 class="sub-title">4.3. Kế hoạch Đánh giá Chất lượng AI &amp; Thử nghiệm Đối chứng 10 Hồ sơ Ẩn danh (5đ)</h2>
<p>Ở Vòng 1, các chỉ số dưới đây là <strong>mục tiêu kiểm chứng thực nghiệm cho MVP Vòng 2</strong> (chưa đo trên dữ liệu thật). Để đánh giá khách quan ở Vòng 2, đội thiết kế <strong>Phép thử đối chứng đổi chéo trên 10 bộ E-HSMT thật đã ẩn danh</strong> (gồm ca đủ, thiếu &amp; sát mốc 36 tháng <span class="mono">07/08/09-01-2024</span>), nhờ chuyên gia nghiệp vụ lập đáp án trước, đổi chéo 2 nhóm 5+5 giữa đọc tay và dùng công cụ để đo: <em>thời gian trung vị tới quyết định, số lỗi bắt buộc bỏ sót, tỷ lệ cảnh báo nhầm và tỷ lệ mở đúng trang nguồn</em> — công bố kết quả từng ca và không suy diễn sớm thành tỷ lệ thắng thầu:</p>
<table>
  <thead>
    <tr>
      <th style="width:24%;">Phân hệ kiểm thử</th>
      <th style="width:25%;">Chỉ số đo lường (Metric)</th>
      <th style="width:18%;">Mục tiêu MVP V2</th>
      <th style="width:33%;">Phương pháp &amp; Bộ Benchmark kiểm thử</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>SmartReader OCR &amp; Shredder</td><td>CER &amp; Table Cell F1 trên scan</td><td class="ok">CER ≤ 3% · F1 ≥ 90%</td><td>Đối chiếu ground-truth trên 5 bộ E-HSMT thật (150+ trang scan).</td></tr>
    <tr><td>Trap Radar (Legal RAG)</td><td>Recall bẫy &amp; Precision trích luật</td><td class="ok">Recall ≥ 85% · Prec ≥ 80%</td><td>30 kịch bản tiêu chí hạn chế cạnh tranh chuẩn hóa đánh giá chéo cùng chuyên gia pháp chế.</td></tr>
    <tr><td>Citation-Locked Drafting</td><td>Unsupported Claim Rate (bịa số)</td><td class="ok">&lt; 1,0% (Abstention ≥ 95%)</td><td>100 câu kỹ thuật (70 có nguồn, 30 cố tình thiếu nguồn kiểm tra khóa cờ).</td></tr>
    <tr><td>Deterministic Rule Engine</td><td>Precision &amp; Recall bắt lỗi biên</td><td class="ok">100% / 100%</td><td>50 unit &amp; property-based test cases (thiếu 1 ngày bảo lãnh, trùng lịch).</td></tr>
    <tr><td>SmartVoice War-Room</td><td>WER tiếng Việt &amp; Action Recall</td><td class="ok">WER ≤ 10% · Recall ≥ 85%</td><td>10 file ghi âm mô phỏng họp Go/No-Go giàu thuật ngữ CNTT/đấu thầu.</td></tr>
    <tr><td>Hiệu năng End-to-End</td><td>Tổng thời gian phân tích 186 trang</td><td class="ok">P95 ≤ 90 giây</td><td>Locust load test xử lý đồng thời 10 hồ sơ E-HSMT PDF + scan.</td></tr>
  </tbody>
</table>

<!-- ==================== SECTION 5: DESIGN, ARCHITECTURE & MVP (15 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 5. Thiết kế, Kiến trúc Giải pháp &amp; Phạm vi MVP Vòng 2 <span class="pts-pill">15 / 100 điểm</span></h1>

<h2 class="sub-title">5.1. Thiết kế Chức năng, Luồng Nghiệp vụ 4 Module &amp; Minh họa Prototype Thật (5đ)</h2>
<p>Đội thi đã xây dựng sẵn <strong>Interactive Clickable Web Prototype v3.1</strong> chuẩn WCAG 2.1 AA tách dữ liệu độc lập theo từng gói thầu (<em>Đồng Nai 48,5 tỷ &amp; Cần Thơ 22,0 tỷ</em>): <strong>(1) Batch Triage &amp; Điều phối 2 gói GO dùng 2 KTS độc lập</strong> → <strong>(2) Shredder, Rà soát TT 79/2025 &amp; Phụ lục sửa đổi v1.0→v1.1 (chuyển KT-11 sang chờ kiểm lại)</strong> → <strong>(3) Citation-Locked Drafting (tách chọn tệp ngoài khỏi xác minh nguồn) &amp; Voice War-Room</strong> → <strong>(4) Giả lập Tổ Chấm thầu 3 Agent tách Cổng Xuất khỏi điểm rà soát (68% → 97%, kiểm đồng thời ngày 36 tháng &amp; giá trị NL-03)</strong> &amp; <strong>(5) Sovereign Vault eKYC với RBAC ẩn danh PII theo Luật 91/2025 &amp; NĐ 356/2025</strong>.</p>

<div class="figure-grid">
  <div class="figure">
    <img src="{shot_triage}" alt="Màn hình Batch Opportunity Triage và Điều phối 2 gói GO tranh 1 chuyên gia" />
    <div class="figure-cap"><strong>Hình 5.1:</strong> <em>Batch Opportunity Triage</em> (dữ liệu mô phỏng tính toán động) — Xếp hạng 5 gói E-HSMT, tự cộng tổng GO (70,5 Tỷ) &amp; <strong>Điều phối xung đột 2 gói GO cùng cần 1 Kiến trúc sư trưởng</strong>.</div>
  </div>
  <div class="figure">
    <img src="{shot_shredder}" alt="Màn hình Shredder, Trap Radar TT 79/2025 và Theo dõi Phụ lục Sửa đổi" />
    <div class="figure-cap"><strong>Hình 5.2:</strong> <em>Shredder &amp; Addendum Diff (v1.0 → v1.1)</em> — Khoanh đúng 2/7 dòng thay đổi (KT-11 chờ kiểm lại SLA 99,98% &amp; mốc 36 tháng NL-03), giữ nguyên trạng thái 5/7 dòng không đổi theo Luật 22/2023 + <strong>TT 79/2025/TT-BTC</strong>.</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_before}" alt="Hội đồng Giả lập Tổ Chấm thầu tách độc lập bảo lãnh và Webform PDF" />
    <div class="figure-cap"><strong>Hình 5.3:</strong> <em>Adversarial 3-Agent</em> tách <strong>Cổng Đủ Điều Kiện Xuất</strong> khỏi điểm rà soát (68%); Agent 1 tách riêng 2 nút xử lý độc lập cho hạn bảo lãnh (138 &lt; 150) và lệch Webform↔PDF (48,12 vs 48,135 Tỷ).</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_after}" alt="Mở cổng xuất báo cáo kiểm toán khi 0 lỗi chặn" />
    <div class="figure-cap"><strong>Hình 5.4:</strong> Chỉ khi đóng sạch toàn bộ điều kiện chặn (0 lỗi chặn, 97% điểm rà soát minh họa) thì nút <strong>Xuất Báo cáo Kiểm toán (.json)</strong> mới mở khóa &amp; đồng bộ sang Ma trận.</div>
  </div>
</div>

<h2 class="sub-title">5.2. Kiến trúc Hệ thống Tổng thể &amp; Luồng Dữ liệu Có Chủ quyền (5đ)</h2>
<div class="svg-wrap">
  {arch_svg}
  <div style="font-size:7.8pt; color:#475569; margin-top:4px;"><strong>Hình 5.5:</strong> Kiến trúc 5 tầng của AegisBid OS — Tách biệt lớp cổng bảo mật/ẩn danh PII (Luật 91/2025 &amp; NĐ 356/2025), lớp điều phối Lai (Deterministic + 3-Agent LLM + Citation Lock), 5 dịch vụ VNPT AI và tùy chọn hạ tầng Dual-Sovereign (VNPT Cloud ATTT Cấp 3 / AWS Private VPC – G-AsiaPacific).</div>
</div>

<h2 class="sub-title">5.3. Kế hoạch &amp; Phạm vi MVP Vòng 2 (Sprint 4 Ngày: 29/12/2026 – 02/01/2027) (5đ)</h2>
<p>Để đảm bảo bàn giao sản phẩm MVP <strong>chạy thật End-to-End 100%</strong> trong điều kiện chỉ có 4 ngày (vắt qua Tết Dương lịch), đội thi đã dựng sẵn khung giao diện Frontend từ Vòng 1 và phân tầng ưu tiên rõ ràng <strong>P0 (Bắt buộc live 100%: SmartReader + SmartBot+ + Deterministic Engine + 3-Agent + Batch Triage)</strong> và <strong>P1 (Tích hợp tăng cường có fallback an toàn: SmartVoice, VNPT eKYC, SmartUX SDK)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:14%;">Lịch Sprint</th>
      <th style="width:46%;">Hạng mục bàn giao thực tế (In-Scope MVP)</th>
      <th style="width:40%;">Kiểm chứng đầu ra (Exit Criteria)</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Ngày 1</strong><br/>(29/12)</td><td>Tích hợp thật <strong>VNPT SmartReader</strong> OCR + Parser bảng + dựng PostgreSQL/pgvector nạp Legal KB (Luật 22/2023, NĐ 214/2025 &amp; TT 79/2025/TT-BTC) và 1 bộ Sovereign Vault mẫu.</td><td>Upload thành công PDF E-HSMT thật từ e-GP, trích xuất JSON Compliance Matrix &lt; 60s.</td></tr>
    <tr><td><strong>Ngày 2</strong><br/>(30/12)</td><td>Tích hợp <strong>VNPT SmartBot nâng cao</strong> (Trap Radar + Citation-Locked Drafting + sinh Công văn <span class="mono">.docx</span>) &amp; <strong>VNPT SmartVoice</strong> (War-Room STT/Summary + Audio Brief).</td><td>Khóa thành công 100% yêu cầu thiếu datasheet; sinh chuẩn Công văn làm rõ &amp; trích Action Items họp.</td></tr>
    <tr><td><strong>Ngày 3</strong><br/>(31/12)</td><td>Hoàn thiện <strong>Deterministic Rule Engine</strong> + <strong>Adversarial 3-Agent Simulator</strong> + tích hợp <strong>VNPT eKYC</strong> (ẩn danh PII NĐ 356/2025) + nhúng <strong>VNPT SmartUX SDK</strong> vào Web App.</td><td>Chạy trọn luồng kiểm toán tách Cổng Xuất live; pass 50/50 unit test kiểm tra biên (mốc 36 tháng, bảo lãnh).</td></tr>
    <tr><td><strong>Ngày 4</strong><br/>(01–02/01)</td><td>Triển khai lên Cloud (Docker), chạy bộ benchmark KPI 6 phân hệ, quay Video Demo End-to-End và hoàn thiện Tài liệu thuyết minh MVP song ngữ (VN + EN).</td><td>URL demo công khai ổn định, 0 lỗi console, bộ hồ sơ Vòng 2 đầy đủ trước hạn 02/01/2027.</td></tr>
  </tbody>
</table>
<div class="callout warn">
  <strong>Danh sách Not Doing có chủ đích ở MVP (tránh vỡ phạm vi trong 4 ngày):</strong> (1) <em>Không xây live scraper</em> cào liên tục <span class="mono">muasamcong.mpi.gov.vn</span> (dùng 3–5 gói E-HSMT thật đã tải hợp pháp + chức năng upload PDF trực tiếp); (2) <em>Không xây mô hình ML dự báo giá bỏ thầu</em> ở MVP (tránh sai số do thiếu tập BOQ lịch sử đa ngành); (3) <em>Không tự động ký số/nộp thầu</em> lên e-GP (giữ nguyên tắc pháp lý Human-in-the-loop); (4) <em>Không xây sàn ghép liên danh</em> đa doanh nghiệp ở MVP (đưa sang Roadmap Phase 3).
</div>

<!-- ==================== SECTION 6: FEASIBILITY & RISK (10 PTS) ==================== -->
<div class="page-break"></div>
<div class="compact-s6">
<h1 class="sec-title">Phần 6. Tính Khả thi về Dữ liệu, Quản trị Rủi ro &amp; Tuân thủ <span class="pts-pill">10 / 100 điểm</span></h1>

<h2 class="sub-title">6.1. Tính Khả thi, Nguồn gốc &amp; Quyền Sử dụng Dữ liệu (5đ)</h2>
<table>
  <thead>
    <tr>
      <th style="width:24%;">Tập dữ liệu</th>
      <th style="width:28%;">Nguồn cung cấp &amp; Pháp lý</th>
      <th style="width:48%;">Phương án xử lý, Chuẩn hóa &amp; Bảo mật</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Bộ E-HSMT CNTT thật (3–5 gói)</strong></td>
      <td>Tải công khai hợp pháp từ Hệ thống mạng đấu thầu quốc gia (<span class="mono">muasamcong.mpi.gov.vn</span>).</td>
      <td>Phân loại trang text vs trang scan; gọi SmartReader OCR cho phụ lục bảng biểu; lưu metadata nguồn trang phục vụ đối chiếu 1-click.</td>
    </tr>
    <tr>
      <td><strong>2. Kho Tri thức Pháp lý Đấu thầu</strong></td>
      <td>Văn bản QPPL công khai: Luật 22/2023/QH15, NĐ 214/2025/NĐ-CP &amp; TT 79/2025/TT-BTC (hiệu lực 04/08/2025).</td>
      <td>Chunking theo Chương – Điều – Khoản gắn nhãn phiên bản hiệu lực (Rule Versioning), đánh chỉ mục hybrid vector + BM25 trên pgvector.</td>
    </tr>
    <tr>
      <td><strong>3. Sovereign Enterprise Vault (Demo)</strong></td>
      <td>Hồ sơ năng lực doanh nghiệp CNTT giả lập theo chuẩn thực tế (HĐ tương tự, BCTC, Datasheet Cloud, Nhân sự).</td>
      <td><strong>Bảo vệ dữ liệu cá nhân (Luật 91/2025 &amp; NĐ 356/2025):</strong> Dữ liệu nhân sự giả lập; hạn chế xem số giấy tờ ở vai trò Pháp chế theo RBAC &amp; tự ẩn lại khi đổi vai trò (đề nghị Pháp chế rà soát trước vận hành thực).</td>
    </tr>
    <tr>
      <td><strong>4. Bộ Benchmark &amp; 10 Hồ sơ Đối chứng</strong></td>
      <td>Đội thi tự xây dựng (10 E-HSMT ẩn danh + 30 ca hạn chế cạnh tranh + 100 câu Citation + 50 unit test biên).</td>
      <td>Tách biệt hoàn toàn khỏi tập prompt mẫu nhằm đánh giá khách quan Recall, Precision, thời gian trung vị và Hallucination Rate trước khi nộp Vòng 2.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">6.2. Quản trị Rủi ro, An toàn Thông tin, Tuân thủ &amp; Bản quyền (5đ)</h2>
<p style="margin:3px 0 5px;">Đội thi quản trị chặt 7 Rủi ro Trọng yếu (Sheet <span class="mono">5_Risk_Compliance_Register</span>), giảm điểm rủi ro trung bình từ <strong>17,1/25 xuống 2,9/25 (giảm 83,3%)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:22%;">Rủi ro Trọng yếu</th>
      <th style="width:10%;" class="td-center">Gốc → Sau</th>
      <th style="width:68%;">Biện pháp Kiểm soát Kỹ thuật &amp; Pháp lý Cụ thể</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>R-01. AI Hallucination &amp; Cổng Xuất</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Bắt buộc <strong>Citation Lock</strong> <span class="mono">[Source#Page]</span>; tách cứng Cổng Đủ Điều Kiện Xuất (0 lỗi chặn) khỏi điểm rà soát; Deterministic Engine kiểm 100% số/ngày.</td>
    </tr>
    <tr>
      <td><strong>R-02. Văn bản Pháp lý Lỗi thời</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Quản trị phiên bản Legal KB theo ngày phát hành E-HSMT (<strong>TT 79/2025/TT-BTC</strong> thay TT 22/2024 từ 04/08/2025); trích yêu cầu trực tiếp từ hồ sơ &amp; Pháp chế duyệt.</td>
    </tr>
    <tr>
      <td><strong>R-03. Rò rỉ Bí mật Giá thầu</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Triển khai 100% nội địa trên <strong>VNPT Cloud (ISO 27001, ATTT Cấp 3)</strong> hoặc <strong>AWS Private VPC</strong>; zero retention bên thứ ba; mã hóa AES-256 &amp; BYOK.</td>
    </tr>
    <tr>
      <td><strong>R-04. Dữ liệu cá nhân (NĐ 356/2025)</strong></td>
      <td class="td-center"><strong>16 → 2</strong></td>
      <td>Hạn chế xem CCCD ở vai trò Pháp chế theo RBAC, mặc định ẩn (<span class="mono">001090***825</span>) &amp; <strong>tự ẩn khi đổi vai trò</strong>; demo dùng dữ liệu giả lập; Pháp chế rà soát khung <strong>Luật 91/2025 &amp; NĐ 356/2025</strong> (hiệu lực 01/01/2026) trước triển khai.</td>
    </tr>
    <tr>
      <td><strong>R-05. OCR mờ &amp; Phụ lục Sửa đổi</strong></td>
      <td class="td-center"><strong>16 → 4</strong></td>
      <td>Hiển thị ảnh crop trang gốc 1-click verify + <strong>Theo dõi Tác động Phụ lục Sửa đổi (v1.0→v1.1)</strong> khoanh đúng dòng đổi và bảo toàn mục đã duyệt.</td>
    </tr>
    <tr>
      <td><strong>R-06. Ngôn ngữ Công văn Làm rõ</strong></td>
      <td class="td-center"><strong>12 → 2</strong></td>
      <td>Chuẩn hóa giọng văn trung lập (<em>"có dấu hiệu hạn chế cạnh tranh — mời Pháp chế đối chiếu &amp; duyệt"</em>); bắt buộc cổng duyệt Human-in-the-loop.</td>
    </tr>
    <tr>
      <td><strong>R-07. Tiến độ Sprint 4 ngày &amp; OSS</strong></td>
      <td class="td-center"><strong>16 → 3</strong></td>
      <td>Phân tầng P0/P1 có fallback an toàn, khóa danh sách Not Doing; chỉ dùng thư viện MIT/Apache 2.0/BSD-3 kiểm tra tự động qua <span class="mono">pip-licenses</span>.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">Danh mục Nguồn Tài liệu Tham khảo &amp; Trích dẫn Chính thức</h2>
<ol style="font-size:7.6pt; color:#334155;">
  <li><strong>Quốc hội nước CHXHCN Việt Nam (2023):</strong> <em>Luật Đấu thầu số 22/2023/QH15</em> (Điều 44), <strong>Chính phủ (2025):</strong> <em>Nghị định số 214/2025/NĐ-CP</em> &amp; <strong>Bộ Tài chính (2025):</strong> <em>Thông tư số 79/2025/TT-BTC</em> (hiệu lực từ 04/08/2025, thay thế Thông tư 22/2024/TT-BKHĐT; quy định mẫu E-HSMT và cam kết bảo đảm dự thầu dưới 50 triệu theo điều kiện mẫu).</li>
  <li><strong>Quốc hội (2025) &amp; Chính phủ nước CHXHCN Việt Nam (2025):</strong> <em>Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15</em> &amp; <em>Nghị định số 356/2025/NĐ-CP</em> (hiệu lực từ 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP; quy định bảo vệ dữ liệu cá nhân trong AI, Big Data, Cloud).</li>
  <li><strong>Báo Đấu thầu / Dân Trí / Thanh Niên / Công Lý (2025):</strong> Số liệu tổng kết Hệ thống mạng đấu thầu quốc gia e-GP 2024–2025 (99,99% đấu thầu qua mạng, 106.113 gói qua mạng / 124.304 gói đăng tải, 1,2–1,435 triệu tỷ VNĐ, 220.360 nhà thầu, 96.290 chủ đầu tư, 2,78 nhà thầu/gói, tiết kiệm 7,29%).</li>
  <li><strong>Bộ Thông tin và Truyền thông / Báo Đấu thầu / HTV (2024–2025):</strong> Thống kê hệ sinh thái doanh nghiệp công nghệ số Việt Nam (73.788 DN cuối 2024; 75.000–76.000 DN giữa 2025; doanh thu gần 158 tỷ USD).</li>
  <li><strong>Bộ Tài chính &amp; DauThau.asia (2024–2025):</strong> Quy định chi phí nộp E-HSDT, thời hạn làm rõ 3 ngày làm việc, phân tích lỗi loại trực tiếp và bảng giá công khai các gói phần mềm DauThau.info (14–21 triệu VNĐ/gói/năm).</li>
</ol>
</div>

</body>
</html>
"""
