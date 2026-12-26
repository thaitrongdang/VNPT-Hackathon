"""Builds the complete v4.0 Vietnamese Round 1 Proposal HTML for AegisBid OS (14 balanced A4 pages, mapped 1-1 to all 6 categories / 17 sub-criteria)."""
from proposal_styles import (
    PROPOSAL_CSS,
    ai_pipeline_svg,
    architecture_svg,
    capacity_chart_svg,
    img_data_uri,
    user_flow_svg,
)

TEAM_NAME = "Hustler"
TEAM_MEMBERS = "Thái Trọng Đăng (Leader) · Vi Tuấn Khoa · Lê Huỳnh Tấn Vũ"


def build_vn_html() -> str:
    shot_overview = img_data_uri("01_overview_gonogo.png")
    shot_triage = img_data_uri("00_batch_opportunity_triage.png")
    shot_shredder = img_data_uri("02_shredder_trap_radar.png")
    shot_drafting = img_data_uri("03_drafting_warroom.png")
    shot_audit_before = img_data_uri("04_audit_simulator_redflags.png")
    shot_audit_after = img_data_uri("04b_audit_simulator_resolved.png")
    shot_vault = img_data_uri("05_sovereign_vault_ekyc.png")

    svg_cap = capacity_chart_svg("vi")
    svg_pipe = ai_pipeline_svg("vi")
    svg_flow = user_flow_svg("vi")
    svg_arch = architecture_svg("vi")

    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8" />
<title>AegisBid OS v4.0 — Proposal Dự thi Vòng 1 (Tiếng Việt)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
<style>{PROPOSAL_CSS}</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER ==================== -->
<section class="cover">
  <div class="cover-top">
    <div class="cover-eyebrow">VNPT AI Hackathon 2026 · Sovereign Intelligence, NOW! · Track 1 – The Dreamer</div>
    <h1 class="cover-title">AegisBid OS</h1>
    <div class="cover-subtitle">Hệ điều hành Đấu thầu Có Chủ quyền &amp; Kiểm toán Phản biện Đa tác nhân AI cho Doanh nghiệp Việt Nam</div>
    <div class="cover-tagline">
      <strong>Chủ đề 06 (Giải thưởng riêng từ G-AsiaPacific):</strong> Xây dựng giải pháp AI giúp doanh nghiệp tiếp cận nhiều cơ hội đấu thầu hơn, nâng cao khả năng thắng thầu mà không cần gia tăng tương ứng nguồn lực — đồng thời bảo vệ tuyệt đối chủ quyền dữ liệu giá thầu và hồ sơ năng lực trên hạ tầng <strong>VNPT Cloud ATTT Cấp 3</strong> &amp; <strong>AWS Private VPC</strong>.
    </div>

    <div class="cover-kpis">
      <div class="cover-kpi">
        <div class="cover-kpi-val">1,5x – 2,0x</div>
        <div class="cover-kpi-lbl">Mục tiêu 48 → 72–96 hồ sơ/năm trên cùng quỹ 2.496h</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">72% – 89%</div>
        <div class="cover-kpi-lbl">Khác biệt ngay trên 9 tính năng lõi thuần đấu thầu (&gt;30%)</div>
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

    <div class="cover-badges">
      <span class="cover-badge">✓ Prototype Focus UX: 19/19 E2E · 32/32 Cổng Xuất · 9 Độ rộng (320–1440px)</span>
      <span class="cover-badge">✓ Pháp lý 2026: Luật 22/2023 · NĐ 214/2025 · TT 79/2025/TT-BTC</span>
      <span class="cover-badge">✓ Dữ liệu cá nhân: Luật 91/2025/QH15 &amp; NĐ 356/2025/NĐ-CP</span>
    </div>
  </div>

  <div class="cover-meta">
    <div>
      <strong>Hạng mục:</strong> Track 1 – The Dreamer (Vòng 1: Heat It Up)<br/>
      <strong>Mã chủ đề:</strong> 06 — AI Đột phá Quy trình Đấu thầu<br/>
      <strong>Phiên bản tài liệu:</strong> Proposal v4.0 Bản Tiếng Việt (Kèm bản Tiếng Anh song song)
    </div>
    <div>
      <strong>Đội thi:</strong> {TEAM_NAME}<br/>
      <strong>Thành viên:</strong> {TEAM_MEMBERS}<br/>
      <strong>Phụ lục đi kèm:</strong> Proposal EN · Pitch Deck (12 slide) · Excel Model (.xlsx) · 12/2026
    </div>
  </div>
</section>

<!-- ==================== PAGE 2: EXECUTIVE SUMMARY & RUBRIC MAP ==================== -->
<h1 class="sec-title">Tóm tắt Điều hành &amp; Bản đồ Ánh xạ 17 Tiêu chí Chấm điểm <span class="pts-pill">100 / 100 điểm</span></h1>

<div class="callout teal">
  <strong>Tuyên ngôn giải pháp:</strong> <strong>AegisBid OS</strong> là Hệ điều hành Đấu thầu Có Chủ quyền kết hợp <strong>Kiến trúc Lai Hybrid Neuro-Symbolic (Python Deterministic Rule Engine + Multi-Agent LLM)</strong> và <strong>5 tài nguyên VNPT AI</strong> để tự động hóa toàn trình: từ <strong>Sàng lọc Hàng loạt (Batch Triage) &amp; Điều phối 2 gói GO dùng 2 KTS độc lập</strong>, bóc tách E-HSMT, <strong>Theo dõi tác động Phụ lục sửa đổi (v1.0 → v1.1)</strong>, rà soát dấu hiệu hạn chế cạnh tranh theo <em>Luật Đấu thầu 22/2023/QH15 (Điều 44), NĐ 214/2025/NĐ-CP &amp; Thông tư 79/2025/TT-BTC (hiệu lực 04/08/2025)</em>, soạn thảo khóa nguồn (<em>Citation Lock</em>), đến <strong>Giả lập Tổ Chấm thầu 3 Agent</strong> tách cứng Cổng Đủ Điều Kiện Xuất với điểm rà soát. <em>(Minh bạch khoa học: Prototype Vòng 1 chạy dữ liệu mô phỏng đã kiểm định tự động, chưa gọi API AI thực tế; mọi KPI AI là mục tiêu đo kiểm thực nghiệm ở Vòng 2).</em>
</div>

<p>Thay vì xây một chatbot tóm tắt PDF rời rạc dễ gây ảo giác thông số kỹ thuật và rò rỉ bí mật đơn giá bỏ thầu ra máy chủ nước ngoài, AegisBid OS khởi đầu từ phân khúc đau nhất — <strong>các doanh nghiệp CNTT, Tích hợp hệ thống (SI), Cloud và Chuyển đổi số tại Việt Nam</strong> (nhóm thường xuyên đối mặt với hồ sơ RFP/E-HSMT 100–300 trang trộn scan và thiếu hụt kỹ sư Solutions Architect) — trước khi mở rộng ra toàn bộ <strong>220.360 nhà thầu</strong> trên Hệ thống mạng đấu thầu quốc gia (<span class="mono">muasamcong.mpi.gov.vn</span>).</p>

<h2 class="sub-title">Chứng thực Kỹ thuật Prototype Vòng 1 (Đã kiểm thử tự động trong kho mã nguồn)</h2>
<div class="stat-grid">
  <div class="stat-card teal">
    <div class="stat-val">19 / 19 PASS</div>
    <div class="stat-lbl">Kiểm thử E2E nghiệp vụ (tách state Đồng Nai 48,5T ∥ Cần Thơ 22T, 0 lỗi JS)</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">32 / 32</div>
    <div class="stat-lbl">Tổ hợp trạng thái Ma trận &amp; Cổng Xuất JSON (gồm NL-03 ngày &amp; giá)</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">9 Độ rộng</div>
    <div class="stat-lbl">Focus UX 0px tràn ngang &amp; 0 lỗi chồng chữ từ 320px đến 1440px</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">0% Tính trùng</div>
    <div class="stat-lbl">Mô hình Excel kiểm toán độc lập (Net Benefit/Fee 10,6x–18,8x · 6,7x–15,6x thuần LN)</div>
  </div>
</div>

<h2 class="sub-title">Bản đồ Ánh xạ 1–1 với 6 Nhóm / 17 Tiêu chí Chấm điểm Vòng 1 (Track 1)</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">Nhóm Tiêu chí</th>
      <th style="width:7%;" class="td-center">Điểm</th>
      <th style="width:46%;">Nội dung Chiều sâu đã Giải trình trong Proposal v4.0</th>
      <th style="width:30%;">Trang &amp; Phụ lục Đối chiếu</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phần 1.</strong> Tính phù hợp</td>
      <td class="td-center"><strong>20đ</strong></td>
      <td>1.1 Bám sát Đề 06 &amp; Sovereign AI · 1.2 Beachhead ICP &amp; 3 Personas · 1.3 Xác thực bằng số liệu e-GP 2025 + <strong>Bảng Phân rã Time-Motion 52h → 20,8h</strong>.</td>
      <td>Trang 3–4 · Sheet <span class="mono">1_TAM_SAM_SOM</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 2.</strong> Giá trị &amp; Tiềm năng</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>2.1 Before/After · 2.2 TAM (5.288,6T) – SAM (1.027,4T, giải trình phễu 18%) – SOM Y3 (56,51T) · 2.3 Công suất <strong>0% tính trùng</strong> + Biểu đồ SVG 2.496h.</td>
      <td>Trang 5 · Sheet <span class="mono">1</span> &amp; <span class="mono">2_Customer_ROI</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 3.</strong> Đổi mới sáng tạo</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>3.1 4 đối thủ (kèm thang chấm 0/0,5/1) · 3.2 Khác biệt <strong>72,2%–88,9%</strong> ngay trên 9 lõi thuần · 3.3 Biên gộp 68,4%–81,1%, LTV:CAC &amp; Co-sell VNPT/G-AsiaPacific.</td>
      <td>Trang 6–7 · Sheet <span class="mono">3_Competitive_Matrix</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 4.</strong> Phương pháp AI</td>
      <td class="td-center"><strong>25đ</strong></td>
      <td>4.1 Hybrid Neuro-Symbolic · 4.2 <strong>Pipeline AI SVG + Đặc tả 3-Agent + Citation Lock 3 bước + 4 Quy tắc Deterministic + Addendum Diff + 5 VNPT AI + 6 Failure Modes</strong> · 4.3 Thử nghiệm đổi chéo 10 hồ sơ ẩn danh.</td>
      <td>Trang 7–10 · Sheet <span class="mono">4_AI_Eval_Metrics_KPI</span>.</td>
    </tr>
    <tr>
      <td><strong>Phần 5.</strong> Thiết kế &amp; Kiến trúc</td>
      <td class="td-center"><strong>15đ</strong></td>
      <td>5.1 <strong>User Flow SVG + Đủ 7 ảnh Focus UX mới</strong> · 5.2 <strong>Kiến trúc 5 tầng (Async Queue) + Bảng ánh xạ VNPT Cloud ↔ AWS Private VPC</strong> · 5.3 Sprint 4 ngày P0/P1 (Đăng–Khoa–Vũ) &amp; Not Doing.</td>
      <td>Trang 11–13 · Web Prototype &amp; Deck 12 slide.</td>
    </tr>
    <tr>
      <td><strong>Phần 6.</strong> Khả thi &amp; Rủi ro</td>
      <td class="td-center"><strong>10đ</strong></td>
      <td>6.1 Dữ liệu e-GP hợp pháp + <strong>Vòng đời NĐ 356/2025</strong> · 6.2 <strong>Danh mục OSS 0-AGPL</strong> + Ma trận 7 rủi ro (giảm <strong>17,1 → 2,9 / -83,3%</strong>).</td>
      <td>Trang 14 · Sheet <span class="mono">5_Risk_Compliance</span>.</td>
    </tr>
  </tbody>
</table>

<!-- ==================== PAGE 3: SECTION 1 (1.1, 1.2, 1.3 START) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 1. Tính phù hợp &amp; Xác thực Vấn đề Thực tiễn <span class="pts-pill">20 / 100 điểm</span></h1>

<h2 class="sub-title">1.1. Mức độ phù hợp với Đề bài 06 &amp; Tinh thần "Sovereign Intelligence, NOW!" (5đ)</h2>
<p>Đề bài 06 đặt ra bài toán kép rất thực tế: <em>(i) giúp doanh nghiệp tiếp cận nhiều cơ hội đấu thầu hơn</em> và <em>(ii) nâng cao khả năng thắng thầu mà không cần gia tăng tương ứng nguồn lực</em>, kèm câu hỏi chiến lược: <strong>"AI có thể tạo ra những đột phá nào trong toàn bộ quy trình đấu thầu?"</strong></p>
<p>AegisBid OS giải quyết trọn vẹn cả hai vế đồng thời chạm đúng cốt lõi của chủ đề <strong>AI có chủ quyền (Sovereign Intelligence)</strong>: bảng đơn giá chào thầu, báo cáo tài chính, hợp đồng khách hàng và hồ sơ nhân sự là tài sản bí mật kinh doanh sống còn. Doanh nghiệp Việt Nam (đặc biệt khối công nghệ, hạ tầng, viễn thông và BFSI) không thể gửi hồ sơ thầu lên các công cụ AI công cộng ở nước ngoài. Triển khai bản địa trên <strong>VNPT AI + VNPT Cloud (ATTT Cấp 3)</strong> hoặc <strong>AWS Private VPC (G-AsiaPacific Well-Architected)</strong> không chỉ là yêu cầu bảo mật mà là điều kiện tiên quyết để doanh nghiệp dám đưa AI vào thực chiến.</p>

<h2 class="sub-title">1.2. Xác định Đối tượng Mục tiêu (Beachhead ICP &amp; 3 Personas Trọng tâm) (5đ)</h2>
<ul>
  <li><strong>Phân khúc khởi đầu (Beachhead ICP — Giai đoạn 1):</strong> Các <strong>doanh nghiệp CNTT, Tích hợp hệ thống (SI), Cloud và Chuyển đổi số tại Việt Nam</strong> (quy mô vừa đến tập đoàn) thường xuyên tham dự gói thầu B2G/B2B giá trị 2–100+ tỷ VNĐ. Đây là phân khúc có độ phức tạp kỹ thuật cao nhất (RFP/E-HSMT 100–300 trang, nhiều tiêu chuẩn ISO 27001, ATTT Cấp 3, SLA, bảng thông số phần cứng/cloud), khan hiếm kỹ sư Solutions Architect (SA) và có mức sẵn sàng chi trả cao nhất.</li>
  <li><strong>Lộ trình mở rộng (Giai đoạn 2–3):</strong> Mở rộng sang các SME &amp; Mid-market ngành Thiết bị y tế, Xây lắp, Tư vấn kỹ thuật và Cung cấp hàng hóa trên toàn hệ sinh thái <strong>220.360 nhà thầu</strong> đăng ký trên Hệ thống mạng đấu thầu quốc gia e-GP.</li>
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
      <td>Thiếu thời gian đọc bộ E-HSMT 200 trang nhưng phải ra quyết định Go/No-Go nhanh, sợ bỏ lỡ gói tốt hoặc lao vào gói có tiêu chí hạn chế cạnh tranh.</td>
      <td>Nhận <strong>Xếp hạng Batch Triage</strong>, đồng hồ phù hợp <strong>86/100</strong>, phân bổ 2 gói GO và <strong>Audio Briefing 90s (SmartVoice TTS)</strong> để chốt chủ trương ngay trên di động.</td>
    </tr>
    <tr>
      <td><strong>Bid Manager / Solutions Architect (SA)</strong></td>
      <td>Quá tải 3–10 ngày/gói (~52h) để đọc phụ lục scan, tìm hợp đồng tương tự, rà lại cả 200 trang khi có Phụ lục sửa đổi và viết bảng đáp ứng kỹ thuật.</td>
      <td><strong>SmartReader</strong> bóc Compliance Matrix &amp; <strong>Addendum Diff (v1.0→v1.1)</strong> khoanh đúng 2/7 dòng đổi; <strong>SmartBot+</strong> soạn thảo <strong>Citation Lock</strong>, mục tiêu giảm <strong>50–60%</strong> giờ công.</td>
    </tr>
    <tr>
      <td><strong>Pháp chế &amp; Kiểm toán Hồ sơ Thầu</strong></td>
      <td>Áp lực chặn lỗi loại trực tiếp (bảo lãnh, nhân sự trùng lịch, lệch Webform↔PDF, hợp đồng ngoài hạn 36 tháng) và kịp gửi đề nghị làm rõ trong 3 ngày làm việc.</td>
      <td>Rà soát dấu hiệu hạn chế theo <strong>Luật 22/2023 &amp; TT 79/2025/TT-BTC</strong> + dự thảo công văn trung lập chờ duyệt; <strong>Cổng Xuất Cứng</strong> tách độc lập từng lỗi bắt buộc.</td>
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

<!-- ==================== PAGE 4: SECTION 1.3 CONT (4 BOTTLENECKS + TIME-MOTION) ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">4 Nút thắt Cấu trúc dưới Khung Pháp lý Hiện hành 2025–2026</h2>
<p>Dưới tác động đồng thời của <strong>Luật Đấu thầu 22/2023/QH15, Nghị định 214/2025/NĐ-CP &amp; Thông tư 79/2025/TT-BTC</strong> (hiệu lực từ 04/08/2025, thay thế TT 22/2024/TT-BKHĐT) và <strong>Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 &amp; Nghị định 356/2025/NĐ-CP</strong> (hiệu lực từ 01/01/2026, thay thế NĐ 13/2023), doanh nghiệp CNTT/SI đối mặt 4 nút thắt trực tiếp:</p>
<ol>
  <li><strong>Trần công suất nhân lực &amp; xung đột chuyên gia giữa các gói GO:</strong> Thời gian chuẩn bị E-HSDT trong nước tối thiểu 10 ngày, thực tế một ê-kíp 3–4 người mất <strong>~52 giờ công (3–10 ngày)</strong> cho mỗi hồ sơ phức tạp. Khi có 2 gói GO hấp dẫn mở cùng quý (ví dụ gói Đồng Nai 48,5 tỷ và Cần Thơ 22,0 tỷ), việc cùng phụ thuộc 1 Kiến trúc sư trưởng buộc doanh nghiệp phải bỏ bớt cơ hội.</li>
  <li><strong>Tỷ lệ bị loại trực tiếp ở vòng đánh giá năng lực/kỹ thuật còn cao (20%–50%+ ở gói thiết bị/CNTT phức tạp, theo tổng hợp thực tiễn Báo Đấu thầu &amp; DauThau.asia):</strong> Phần lớn là lỗi hoàn toàn kiểm tra được bằng quy tắc xác định: <em>lệch số liệu giữa Webform e-GP và biểu giá PDF</em>; <em>bảo lãnh thiếu ngày hiệu lực hoặc không đồng nhất thể thức liên danh</em>; <em>hợp đồng tương tự ngoài khung 36 tháng hoặc thiếu ngưỡng giá trị tối thiểu</em>; và <strong>nhân sự chủ chốt trùng lịch huy động đa gói</strong>.</li>
  <li><strong>Dấu hiệu hạn chế cạnh tranh trong phụ lục scan &amp; Phụ lục sửa đổi E-HSMT sát hạn:</strong> Nhiều yêu cầu thông số định hướng hãng ẩn trong phụ lục PDF scan dài hàng chục trang; đồng thời khi Chủ đầu tư phát hành Phụ lục sửa đổi sát ngày đóng thầu, đội thầu phải đọc lại toàn bộ 200 trang dễ bỏ sót ngưỡng SLA hoặc mốc thời gian thay đổi.</li>
  <li><strong>Rủi ro pháp lý khi dùng công cụ AI công cộng lưu trữ ở nước ngoài:</strong> Bịa thông số kỹ thuật (LLM hallucination) tạo rủi ro bị xử lý hành vi gian lận theo Luật Đấu thầu, trong khi đẩy CCCD/hồ sơ nhân sự ra máy chủ công cộng nước ngoài tạo rủi ro tuân thủ nghiêm trọng theo <strong>Luật 91/2025/QH15 &amp; Nghị định 356/2025/NĐ-CP</strong>.</li>
</ol>

<h2 class="sub-title">Phân rã Giờ công Thực tế (Time-Motion Breakdown): 52,0 giờ → 20,8 giờ / 01 bộ E-HSDT 186 trang</h2>
<p>Để tránh tuyên bố "AI tiết kiệm 50–60% thời gian" một cách chung chung, bảng dưới bóc tách chi tiết 52 giờ công chuẩn của một đội thầu CNTT (1 Bid Manager + 1 Solutions Architect + 1 Pháp chế/Tài chính hỗ trợ) theo từng khâu nghiệp vụ — thể hiện rõ <strong>AI tự động hóa mạnh khâu đọc/đối chiếu cơ học (-62% đến -83%)</strong> trong khi <strong>vẫn giữ 55% thời gian kỹ sư cho tư duy kiến trúc &amp; phê duyệt con người</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:27%;">Khâu lập hồ sơ E-HSDT (186 trang)</th>
      <th style="width:10%;" class="td-right">Thủ công</th>
      <th style="width:11%;" class="td-right">Mục tiêu AI</th>
      <th style="width:10%;" class="td-center">Mức giảm</th>
      <th style="width:42%;">Cơ chế rút ngắn &amp; Điểm giữ Human-in-the-loop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Sàng lọc cơ hội &amp; Chốt Go/No-Go</strong></td>
      <td class="td-right">6,0h</td>
      <td class="td-right"><strong>1,0h</strong></td>
      <td class="td-center ok">-83,3%</td>
      <td>Batch Triage xếp hạng 5 gói + kiểm trùng KTS liên gói + Audio Brief 90s; Giám đốc chốt chủ trương.</td>
    </tr>
    <tr>
      <td><strong>2. Đọc E-HSMT, OCR bảng &amp; Phụ lục sửa đổi</strong></td>
      <td class="td-right">12,0h</td>
      <td class="td-right"><strong>3,8h</strong></td>
      <td class="td-center ok">-68,3%</td>
      <td>SmartReader OCR + Table Parser + Addendum Diff (chỉ rà lại 2/7 điều khoản đổi); Bid Mgr duyệt ma trận.</td>
    </tr>
    <tr>
      <td><strong>3. Rà dấu hiệu hạn chế &amp; Công văn làm rõ</strong></td>
      <td class="td-right">6,0h</td>
      <td class="td-right"><strong>2,0h</strong></td>
      <td class="td-center ok">-66,7%</td>
      <td>Legal RAG (Đ44 Luật 22/2023 &amp; TT 79/2025) dựng dự thảo trung lập; Pháp chế đối chiếu &amp; ký gửi.</td>
    </tr>
    <tr>
      <td><strong>4. Tìm chứng từ Vault &amp; Soạn kỹ thuật</strong></td>
      <td class="td-right">20,0h</td>
      <td class="td-right"><strong>11,0h</strong></td>
      <td class="td-center mid">-45,0%</td>
      <td>SmartBot+ soạn nháp có thẻ nguồn Citation Lock; <strong>SA giữ quyền thiết kế kiến trúc &amp; kiểm duyệt</strong>.</td>
    </tr>
    <tr>
      <td><strong>5. Kiểm toán trước nộp (Đạt/Không đạt)</strong></td>
      <td class="td-right">8,0h</td>
      <td class="td-right"><strong>3,0h</strong></td>
      <td class="td-center ok">-62,5%</td>
      <td>Deterministic Engine bắt lệch Webform↔PDF, bảo lãnh, 36 tháng, trùng lịch; Pháp chế kiểm cuối &amp; ký số.</td>
    </tr>
    <tr class="ok">
      <td><strong>TỔNG CỘNG / 01 BỘ E-HSDT</strong></td>
      <td class="td-right"><strong>52,0h</strong></td>
      <td class="td-right"><strong>20,8h</strong></td>
      <td class="td-center"><strong>-60,0%</strong></td>
      <td><strong>Kịch bản Thận trọng đặt mức bảo thủ hơn: 26,0h/hồ sơ (-50,0%)</strong> — đồng bộ 100% Sheet 2 Excel.</td>
    </tr>
  </tbody>
</table>
<p class="foot-note"><em>*Ghi chú minh bạch: Phân rã giờ công trên là giả định mô phỏng theo quy trình thầu CNTT thực tế làm đầu vào cho mô hình tài chính Vòng 1, sẽ được kiểm chứng định lượng bằng phép thử đổi chéo 10 hồ sơ ẩn danh ở Vòng 2 (xem Mục 4.3).</em></p>

<!-- ==================== PAGE 5: SECTION 2 (VALUE, TAM-SAM-SOM, CAPACITY 0% DOUBLE-COUNT) ==================== -->
<div class="page-break"></div>
<div class="compact compact-p5">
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
      <td>Đọc thủ công từng bộ mất 1–2 ngày; 2 gói GO trùng lịch KTS trưởng buộc bỏ bớt 1 gói.</td>
      <td><strong>Batch Opportunity Triage</strong> xếp hạng động &amp; <strong>Phân bổ 2 KTS độc lập</strong> (Phạm Q. B. ∥ Trần Q. T. eKYC) + Audio Brief 90s.</td>
    </tr>
    <tr>
      <td><strong>2. Rà soát Hạn chế &amp; Phụ lục Sửa đổi</strong></td>
      <td>Bỏ sót tiêu chí hạn chế trong scan; khi có Phụ lục sửa đổi phải đọc lại toàn bộ 200 trang.</td>
      <td><strong>Legal Review Radar (TT 79/2025/TT-BTC)</strong> mời Pháp chế duyệt công văn + <strong>Addendum Diff (v1.0→v1.1)</strong> khoanh đúng 2/7 dòng đổi.</td>
    </tr>
    <tr>
      <td><strong>3. Họp &amp; Soạn E-HSDT Khóa Nguồn</strong></td>
      <td>Họp miệng thất lạc đầu việc; SA sao chép 4–7 ngày; dùng ChatGPT dễ bịa thông số.</td>
      <td><strong>Voice War-Room</strong> đồng bộ action thẳng vào Ma trận; <strong>Citation Lock</strong> tách tệp ngoài chờ OCR khỏi minh chứng đã xác minh.</td>
    </tr>
    <tr>
      <td><strong>4. Kiểm toán Độc lập &amp; Cổng Xuất</strong></td>
      <td>Kiểm mắt thường sót hợp đồng ngoài hạn 36 tháng hoặc dưới ngưỡng, bảo lãnh thiếu ngày, lệch giá.</td>
      <td><strong>Adversarial 3-Agent + Deterministic Engine</strong> tách độc lập từng lỗi (bảo lãnh, Webform↔PDF, NL-03, nhân sự, kỹ thuật) &amp; khóa cứng Cổng Xuất.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.2. Tiềm năng Ứng dụng Thực tiễn — Mô hình TAM · SAM · SOM (5đ)</h2>
<p>Mô hình <em>Bottom-up</em> tính động tại Sheet <span class="mono">1_TAM_SAM_SOM</span> (<span class="mono">04_AegisBid_OS_Market_ROI_Eval_Model.xlsx</span>, tỷ giá 25.400 VNĐ/USD). <strong>Giải trình phễu lọc SAM 18%:</strong> Từ <strong>75.500 DN công nghệ số</strong> (Bộ TT&amp;TT 2025), loại ~60% nhóm siêu nhỏ/gia công thuần xuất khẩu/ứng dụng B2C còn <strong>~30.200 DN CNTT/SI/phần cứng</strong> phục vụ thị trường B2B/B2G nội địa; tiếp tục lọc 45% nhóm có hoạt động dự thầu e-GP thường xuyên (≥ 2 gói/tháng) ra đúng <strong>13.590 DN (18,0%)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:23%;">Phân tầng Thị trường</th>
      <th style="width:14%;" class="td-right">Số DN Mục tiêu</th>
      <th style="width:14%;" class="td-right">ARPA / Năm</th>
      <th style="width:17%;" class="td-right">Quy mô / Năm</th>
      <th style="width:32%;">Cơ sở dữ liệu &amp; Giả định bảo thủ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>TAM</strong> (Toàn thị trường e-GP)</td>
      <td class="td-right">220.360 DN</td>
      <td class="td-right">24,0 Tr VNĐ</td>
      <td class="td-right"><strong>5.288,6 Tỷ</strong> <span class="mono">(~$208,2M)</span></td>
      <td>Toàn bộ 220.360 nhà thầu e-GP (2025) × mức cước đại trà bảo thủ (benchmark DauThau.info: 14–21 Tr/module/năm).</td>
    </tr>
    <tr>
      <td><strong>SAM</strong> (DN CNTT/SI đấu thầu)</td>
      <td class="td-right">13.590 DN</td>
      <td class="td-right">75,6 Tr VNĐ</td>
      <td class="td-right"><strong>1.027,4 Tỷ</strong> <span class="mono">(~$40,4M)</span></td>
      <td>Phễu lọc 18% trong 75.500 DN công nghệ số (giải trình trên); Blended ARPA 6,3 Tr/tháng (Starter/Pro/Enterprise).</td>
    </tr>
    <tr class="ok">
      <td><strong>SOM Năm 3 (2029 · 4,78% SAM)</strong></td>
      <td class="td-right">650 DN</td>
      <td class="td-right">86,9 Tr VNĐ</td>
      <td class="td-right"><strong>56,51 Tỷ</strong> <span class="mono">(~$2,22M ARR)</span></td>
      <td>Lộ trình 3 năm: <strong>Y1 (2027):</strong> 80 DN (6,05 tỷ) → <strong>Y2 (2028):</strong> 260 DN (21,23 tỷ) → <strong>Y3 (2029):</strong> 650 DN (56,51 tỷ ARR).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.3. Tác động Công suất Giờ công &amp; Dự phóng Lợi ích (0% Tính trùng) (5đ)</h2>
<p>Mô hình cho <strong>01 DN CNTT/SI điển hình</strong> dùng gói Pro <strong>72 Tr VNĐ/năm</strong> (liên kết công thức động Sheet 1 → Sheet 2). Mọi giờ tái đầu tư để làm thêm 24–48 gói mới đều bị <strong>trừ ra trước</strong>; chỉ phần <strong>Quỹ giờ công suất thực sự còn dư</strong> mới được định giá (0% double-counting):</p>

<div class="svg-wrap">
  {svg_cap}
</div>

<table>
  <thead>
    <tr>
      <th style="width:40%;">Chỉ số Công suất &amp; Tài chính Dự phóng (Giả định mô phỏng)</th>
      <th style="width:14%;" class="td-right">Hiện tại</th>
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
      <td>Giờ công/hồ sơ · Tổng giờ dùng · <strong>Giờ công suất dư thực</strong></td>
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
<p class="foot-note"><em>*Minh bạch giả định: Gói TB 8 tỷ, biên ròng 8%, quy công 15% cho phần mềm; giờ dư là công suất giải phóng (không mặc định cắt giảm nhân sự); mọi chỉ số tài chính là dự phóng theo giả định mô phỏng, chưa xác nhận bằng thử nghiệm khách hàng.</em></p>
</div>

<!-- ==================== PAGE 6: SECTION 3.1 & 3.2 (COMPETITIVE >= 30%) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 3. Tính Đổi mới Sáng tạo &amp; Mô hình Tiếp cận Thị trường <span class="pts-pill">15 / 100 điểm</span></h1>

<h2 class="sub-title">3.1 &amp; 3.2. Phân tích Cạnh tranh &amp; Chứng minh Khác biệt ≥ 30% Tính năng Cốt lõi (10đ)</h2>
<p>Thị trường phần mềm đấu thầu hiện phân mảnh thành hai thái cực: <strong>DauThau.info</strong> thống trị mảng <em>săn tin &amp; lịch sử đấu thầu</em> tại Việt Nam (14–21 triệu/module/năm) nhưng không bóc phụ lục PDF scan, không soạn thảo và không kiểm lỗi E-HSDT; trong khi <strong>AutogenAI</strong> và <strong>Sweetspot</strong> mạnh ở thị trường Anh/Mỹ (SAM.gov) nhưng giá Enterprise USD cao, không hiểu <strong>Luật Đấu thầu 22/2023 &amp; TT 79/2025/TT-BTC</strong> và không thể triển khai có chủ quyền nội địa. Các công cụ <strong>ChatGPT/Copilot thuần</strong> đối mặt rủi ro rò rỉ giá thầu và hallucination thông số.</p>
<p class="foot-note"><strong>Quy ước chấm điểm minh bạch (tài liệu công khai 12/2026 · chưa kiểm thử trả phí độc lập):</strong> <span class="mono">1,0</span> = Hỗ trợ đầy đủ chuyên biệt · <span class="mono">0,5</span> = Hỗ trợ sơ bộ/thủ công một phần · <span class="mono">0,0</span> = Không hỗ trợ. Cột <em>Trạng thái</em> phân rõ tính năng đã chạy trên Prototype mô phỏng (<span class="mono">Proto</span>) vs cần nối API thực ở Vòng 2 (<span class="mono">MVP V2</span>).</p>

<table>
  <thead>
    <tr>
      <th style="width:40%;">12 Tính năng Cốt lõi của Đấu thầu Có Chủ quyền tại Việt Nam</th>
      <th class="td-center" style="width:10%;">Trạng thái</th>
      <th class="td-center" style="width:10%;">AegisBid OS</th>
      <th class="td-center" style="width:10%;">DauThau .info</th>
      <th class="td-center" style="width:10%;">AutogenAI</th>
      <th class="td-center" style="width:10%;">Sweetspot</th>
      <th class="td-center" style="width:10%;">ChatGPT thuần</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1. Bóc tách E-HSMT tiếng Việt PDF scan &amp; bảng phức tạp (SmartReader)</td><td class="td-center mono">MVP V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td></tr>
    <tr><td>2. Rà soát dấu hiệu hạn chế cạnh tranh (Luật 22/2023 Đ44 &amp; TT 79/2025)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>3. Dự thảo Công văn Làm rõ &amp; Theo dõi tác động Phụ lục sửa đổi v1.0→v1.1</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td></tr>
    <tr><td>4. Batch Opportunity Triage &amp; Điều phối 2 gói GO dùng 2 KTS độc lập</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>5. Soạn E-HSDT &amp; Bảng Đáp ứng Kỹ thuật với Khóa Nguồn Citation Lock</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr><td>6. Giả lập Tổ Chấm thầu 3 Agent + Cổng Xuất JSON tách rời điểm rà soát</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>7. Deterministic Engine: Webform↔PDF độc lập, mốc 36 tháng &amp; giá trị NL-03</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr><td>8. Phát hiện Xung đột Lịch Huy động Nhân sự đa gói ("đeo nhiều tròng")</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>9. Triển khai Có Chủ quyền tại VN (VNPT Cloud ATTT L3 / AWS Private VPC)</td><td class="td-center mono">MVP V2</td><td class="td-center ok">1,0</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>10. [Hệ sinh thái P1] Xác thực chuyên gia liên danh eKYC &amp; RBAC NĐ 356/2025</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td></tr>
    <tr><td>11. [Hệ sinh thái P1] Voice Bid War-Room &amp; Audio Brief 90s (SmartVoice)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center no">0,0</td><td class="td-center mid">0,5</td></tr>
    <tr><td>12. [Hệ sinh thái P1] Giao diện Focus UX thích ứng 3 vai trò + RBAC (SmartUX)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1,0</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center mid">0,5</td><td class="td-center no">0,0</td></tr>
    <tr>
      <td colspan="2"><strong>TỔNG 12 TÍNH NĂNG / CHÊNH LỆCH KHÁC BIỆT AEGISBID OS</strong></td>
      <td class="td-center"><strong>12,0 (100%)</strong></td>
      <td class="td-center"><strong>2,5 (+79,2%)</strong></td>
      <td class="td-center"><strong>3,0 (+75,0%)</strong></td>
      <td class="td-center"><strong>3,0 (+75,0%)</strong></td>
      <td class="td-center"><strong>1,5 (+87,5%)</strong></td>
    </tr>
    <tr class="ok">
      <td colspan="2"><strong>KIỂM CHỨNG CHỐNG CHERRY-PICKING (CHỈ 9 TÍNH NĂNG LÕI 1–9)</strong></td>
      <td class="td-center"><strong>9,0 (Chuẩn)</strong></td>
      <td class="td-center"><strong>+77,8% ĐẠT</strong></td>
      <td class="td-center"><strong>+72,2% ĐẠT</strong></td>
      <td class="td-center"><strong>+72,2% ĐẠT</strong></td>
      <td class="td-center"><strong>+88,9% ĐẠT</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>4 Rào cản Cạnh tranh Bền vững (Defensible Moat):</strong> (1) <em>Adversarial 3-Agent + Hard Export Gate</em> chuẩn hóa đúng quy trình chấm Đạt/Không đạt theo Luật 22/2023, NĐ 214/2025 &amp; TT 79/2025/TT-BTC; (2) <em>Deterministic Rule Engine + Cross-Bid Personnel Graph</em> xử lý chính xác 100% những logic số/ngày/trùng lịch mà LLM thuần dễ sai; (3) <em>Addendum Dependency Diff (v1.0→v1.1)</em> cắt giảm 71% công sức rà lại khi có phụ lục sửa đổi; (4) <em>Citation Lock + Dual-Sovereign Deployment</em> gắn chặt hệ sinh thái VNPT AI, VNPT Cloud và AWS Private VPC (G-AsiaPacific).
</div>

<!-- ==================== PAGE 7: SECTION 3.3 (GTM & SAAS P&L) + SECTION 4.1 ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">3.3. Mô hình Tạo Giá trị, Unit Economics (Khách hàng &amp; AegisBid) và Chiến lược Co-Sell GTM (5đ)</h2>
<ul>
  <li><strong>Cấu trúc doanh thu B2B SaaS + Sovereign Enterprise:</strong> 3 gói thuê bao minh bạch gồm <strong>Starter Sovereign (3 Tr VNĐ/tháng)</strong>, <strong>Pro Bid Team (6 Tr VNĐ/tháng)</strong> và <strong>Enterprise VPC (15 Tr VNĐ/tháng)</strong> — Blended ARPA đạt <strong>6,3 Tr VNĐ/tháng (75,6 Tr/năm)</strong>, kèm phí triển khai tích hợp Private VPC/ERP cho khối Tập đoàn.</li>
  <li><strong>Độ nhạy Biên lợi nhuận Gộp theo sản lượng (Sheet 2 Excel):</strong> Chi phí biến đổi (COGS) VNPT AI + Cloud ước tính <strong>~189.400 VNĐ/gói 186 trang</strong> <em>(SmartReader 70k + SmartBot+ 54k + SmartVoice 20,4k + eKYC 20k + Cloud 25k; giả định đơn giá chưa xác nhận hóa đơn)</em> → trên gói Pro 6 Tr/tháng, biên gộp dự phóng đạt <strong>81,06%</strong> (6 gói/tháng), <strong>74,75%</strong> (8 gói/tháng) và <strong>68,43%</strong> (10 gói/tháng — tải cao).</li>
  <li><strong>Kinh tế Đơn vị phía AegisBid SaaS (Dự phóng Giai đoạn 1):</strong> Với Blended ARPA 75,6 Tr/năm, biên gộp trung vị ~74,8%, vòng đời khách hàng kỳ vọng 36 tháng (LTV gộp ~169,6 Tr VNĐ) và chi phí thu hút khách hàng qua kênh đồng bán ấm (Co-sell CAC dự phóng 18–25 Tr VNĐ/DN) → tỷ lệ <strong>LTV:CAC dự phóng đạt 6,8x–9,4x</strong>, <strong>CAC Payback ~4–5 tháng</strong> <em>(giả định mô hình cần kiểm chứng qua 20 pilot năm 1)</em>.</li>
</ul>

<table>
  <thead>
    <tr>
      <th style="width:18%;">Giai đoạn GTM</th>
      <th style="width:28%;">Kênh Phân phối &amp; Đối tác Chiến lược</th>
      <th style="width:32%;">Cơ chế Hợp tác Giá trị (Win-Win Value Share)</th>
      <th style="width:22%;">Mục tiêu Chuyển đổi</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Giai đoạn 1</strong><br/>(Q1–Q2/2027)</td>
      <td><strong>Co-sell VNPT Cloud &amp; G-AsiaPacific (AWS Premier Tier)</strong></td>
      <td>AegisBid OS trở thành workload AI có chủ quyền kéo tăng tiêu thụ hạ tầng VNPT Cloud &amp; AWS Private VPC của tập khách hàng doanh nghiệp SI/BFSI/Cloud sẵn có; chia sẻ doanh thu giới thiệu 15%–20%.</td>
      <td>20 Pilot → <strong>80 DN trả phí</strong> (6,05 Tỷ ARR).</td>
    </tr>
    <tr>
      <td><strong>Giai đoạn 2</strong><br/>(Q3/2027–2028)</td>
      <td><strong>PLG Wedge + Kênh Đại lý Chữ ký số VNPT-CA</strong></td>
      <td>Cung cấp công cụ miễn phí <em>"Quét nhanh 1 bộ E-HSMT soi dấu hiệu hạn chế cạnh tranh"</em> thu hút Bid Manager Thiết bị y tế &amp; Xây lắp; bán chéo trực tiếp qua hàng trăm nghìn doanh nghiệp đang gia hạn VNPT-CA để nộp e-GP.</td>
      <td>Mở rộng đa ngành → <strong>260 DN trả phí</strong> (21,23 Tỷ ARR).</td>
    </tr>
    <tr>
      <td><strong>Giai đoạn 3</strong><br/>(2029)</td>
      <td><strong>Enterprise Platform Ecosystem</strong></td>
      <td>Ra mắt Live e-GP Sync, <span class="mono">vnSocial</span> Competitor Risk Intelligence và Mạng lưới Ghép Liên danh SME xác thực eKYC.</td>
      <td>Chiếm 4,78% SAM → <strong>650 DN</strong> (56,51 Tỷ ARR).</td>
    </tr>
  </tbody>
</table>

<h1 class="sec-title" style="margin-top:10px;">Phần 4. Tính Phù hợp của Phương pháp &amp; Công nghệ AI <span class="pts-pill">25 / 100 điểm</span></h1>

<h2 class="sub-title">4.1. Cơ sở Ứng dụng AI &amp; Triết lý Kiến trúc "Hybrid Neuro-Symbolic" (5đ)</h2>
<p>Một bộ E-HSMT thực tế luôn chứa <strong>hai bản chất dữ liệu đối nghịch</strong> khiến cả lập trình quy tắc thuần lẫn LLM thuần đều thất bại nếu đứng một mình:</p>
<div class="algo-grid">
  <div class="algo-box">
    <h3>(A) Bài toán Phi cấu trúc Đa phương thức → Giao VNPT AI</h3>
    Hàng trăm trang tiếng Việt pháp lý, phụ lục bảng thông số kỹ thuật scan mờ, biên bản nghiệm thu hợp đồng khác mẫu, ghi âm cuộc họp chiến lược 3 miền và hồ sơ định danh chuyên gia liên danh. <strong>Lập trình luật cứng bất lực hoàn toàn</strong> → bắt buộc dùng AI đa phương thức (OCR, Legal/Vault RAG, Speech, eKYC, SmartUX).
  </div>
  <div class="algo-box">
    <h3>(B) Bài toán Logic, Toán học &amp; Lịch Tuyệt đối → Giao Python Tất định</h3>
    Tính mốc 36 tháng lùi đúng từ ngày đóng thầu (<span class="mono">08/01/2024</span> vs <span class="mono">07/01/2024</span>), kiểm ngưỡng giá trị <span class="mono">≥ 24,25 tỷ</span>, cộng biểu giá đối chiếu Webform↔PDF lệch 15 triệu, đếm 150 ngày hiệu lực bảo lãnh, phát hiện trùng lịch nhân sự đa gói. <strong>LLM thuần dễ mắc ảo giác số học</strong> → tách 100% sang Deterministic Rule Engine (0đ token, kiểm chứng 100%).
  </div>
</div>
<p>Nguyên tắc thiết kế bất di bất dịch của AegisBid OS: <strong>AI hiểu ngôn ngữ, trích cấu trúc và dự thảo; Python tất định kiểm chứng toán học, ngày tháng và nắm khóa Cổng Xuất; Con người (Pháp chế / SA / Giám đốc) giữ quyền phê duyệt cuối cùng.</strong></p>

<!-- ==================== PAGE 8: SECTION 4.2 PART 1 (AI PIPELINE SVG + 3-AGENT SPEC) ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">4.2. Thiết kế Kỹ thuật AI Chuyên sâu: Pipeline End-to-End &amp; Hội đồng 3 Tác nhân Phản biện (15đ)</h2>

<div class="svg-wrap">
  {svg_pipe}
  <div class="svg-cap"><strong>Hình 4.1:</strong> Pipeline AI lai 5 chặng xử lý trọn gói 01 bộ E-HSMT 186 trang — tách biệt hoàn toàn hai kho RAG (<span class="mono">Legal KB</span> có phiên bản hiệu lực vs <span class="mono">Sovereign Vault</span> cô lập theo <span class="mono">tenant_id</span>), chạy song song 3 Agent chuyên biệt và kiểm chứng cưỡng bức qua Middleware Citation Lock + Deterministic Gate.</div>
</div>

<h2 class="sub-title">Đặc tả Kiến trúc Hội đồng 3 Tác nhân (Tại sao 3 Agent Chuyên biệt vượt trội 1 Prompt Đơn lẻ?)</h2>
<p>Thay vì nhồi toàn bộ 186 trang E-HSMT vào một ngữ cảnh LLM duy nhất (gây hiện tượng suy giảm chú ý giữa chừng <em>lost-in-the-middle</em> và trộn lẫn tiêu chí pháp lý với kỹ thuật), AegisBid OS phân rã theo đúng cơ cấu <strong>Tổ Chuyên gia Chấm thầu thực tế tại Việt Nam</strong> — mỗi Agent có phạm vi ngữ cảnh hẹp, bộ công cụ xác định riêng và hợp đồng JSON đầu ra nghiêm ngặt:</p>

<table>
  <thead>
    <tr>
      <th style="width:17%;">Tác nhân (Agent)</th>
      <th style="width:23%;">Đầu vào (Context cô lập)</th>
      <th style="width:29%;">Công cụ Gọi (RAG + Python Tools)</th>
      <th style="width:31%;">Hợp đồng JSON Đầu ra &amp; Tiêu chí Chặn</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Agent 1</strong><br/>Pháp lý, Bảo lãnh &amp; Biểu giá</td>
      <td>Chương II (BDL), Dự thảo Bảo lãnh, Webform JSON, Biểu giá PDF, Phụ lục scan.</td>
      <td>• RAG <span class="mono">Legal KB</span> (Đ44 Luật 22/2023 &amp; TT 79/2025)<br/>• <span class="mono">check_bond_validity()</span><br/>• <span class="mono">check_webform_pdf_parity()</span></td>
      <td><span class="mono">{{bond_ok, bond_gap_days, price_delta_vnd, restrictive_flags[], neutral_draft}}</span><br/>Tách độc lập lỗi <strong>1A</strong> (bảo lãnh) và <strong>1B</strong> (lệch giá).</td>
    </tr>
    <tr>
      <td><strong>Agent 2</strong><br/>Năng lực, NL-03 &amp; Nhân sự</td>
      <td>Chương III (Kinh nghiệm &amp; Nhân sự), Kho Hợp đồng Vault, Lịch nhân sự đa gói, hồ sơ eKYC.</td>
      <td>• <span class="mono">eval_contracts_36m_value()</span><br/>• <span class="mono">staff_interval_overlap()</span><br/>• <span class="mono">allocate_backup_ekyc()</span></td>
      <td><span class="mono">{{nl03_valid_count, rejected_contracts[], staff_conflicts[], exclusive_assignment}}</span><br/>Chặn nếu <span class="mono">nl03_valid &lt; 2</span> hoặc trùng lịch KTS.</td>
    </tr>
    <tr>
      <td><strong>Agent 3</strong><br/>Kỹ thuật, Phụ lục &amp; Citation Lock</td>
      <td>Chương V (Kỹ thuật), Phụ lục sửa đổi v1.1, Datasheet Vault, tệp tải lên của SA.</td>
      <td>• <span class="mono">clause_dependency_diff()</span><br/>• RAG <span class="mono">Sovereign Vault</span> (Dense+BM25+RRF)<br/>• <span class="mono">citation_verifier_3step()</span></td>
      <td><span class="mono">{{tech_drafts[], recheck_v11_ids[], locked_missing_ids[], pending_ocr_files[]}}</span><br/>Khóa cứng nếu thiếu nguồn hoặc tệp ngoài chưa OCR.</td>
    </tr>
    <tr class="ok">
      <td><strong>Deterministic Supervisor</strong></td>
      <td>Hợp nhất 3 JSON đầu ra + Ma trận Yêu cầu gốc (<span class="mono">Single Source of Truth</span>).</td>
      <td><strong>100% Python tất định (0 gọi LLM):</strong> Đếm trực tiếp toàn bộ yêu cầu <span class="mono">tier="pass_fail"</span> chưa đạt.</td>
      <td><span class="mono">CanExport = ∀r∈PassFail: (r.rule_pass ∧ r.evidence_verified ∧ ¬r.pending_ocr)</span><br/>Tách cứng khỏi <em>Điểm rà soát minh họa</em>.</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Cơ chế Tìm kiếm Lai (Hybrid Retrieval) trên Hai Kho RAG Cô lập:</strong> Tài liệu đấu thầu Việt Nam có mật độ cao các mã hiệu kỹ thuật chính xác (<em>Forti-NP7X, FIPS 140-2 Level 3, HL7 FHIR R4, Thông tư 79/2025/TT-BTC</em>) mà tìm kiếm vector thuần dễ bỏ sót. Hệ thống kết hợp <strong>Dense Embedding (pgvector) + BM25 Lexical Search</strong> hợp nhất qua <strong>Reciprocal Rank Fusion (RRF)</strong> kèm bộ lọc cứng theo <span class="mono">tenant_id</span> (Vault) và <span class="mono">effective_date</span> (Legal KB) để không bao giờ lẫn dữ liệu giữa khách hàng hoặc viện dẫn thông tư hết hiệu lực.
</div>

<!-- ==================== PAGE 9: SECTION 4.2 PART 2 (ALGORITHMS + 5 VNPT AI) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Đặc tả Thuật toán Lõi: Citation Lock 3 Bước · 4 Quy tắc Deterministic · Đồ thị Phụ lục Diff</h2>

<div class="algo-grid">
  <div class="algo-box">
    <h3>1. Thuật toán Citation Lock 3 Bước (Không tin LLM tự kiểm)</h3>
    <div class="code-pill">Step 1 [Constrained Gen]: SmartBot+ (T≤0.1) -&gt; JSON
  {{req_id, claim, chunk_ids[], nums[], quote}}
Step 2 [Deterministic Verifier]:
  assert chunk_ids ⊆ retrieved_vault_chunks
  assert token_overlap(quote, chunk_text) &gt;= 0.85
  assert all(n in chunk_text for n in nums)
  assert file_status != "EXTERNAL_PENDING_OCR"
Step 3 [Hard Abstention]:
  if any_fail -&gt; strip(claim); status="LOCKED_MISSING"</div>
    Mục tiêu khống chế <strong>Unsupported Claim Rate &lt; 1,0%</strong> và chặn tuyệt đối việc chọn ảnh chụp màn hình tự biến thành trích dẫn datasheet.
  </div>
  <div class="algo-box">
    <h3>2. Bốn Quy tắc Tất định (Python) &amp; Đồ thị Phụ lục v1.0→v1.1</h3>
    <div class="code-pill">R1 [NL-03]: dt ∈ [T_close-36m, T_close] ∧ val ≥ V_min
R2 [Bond]:  exp ≥ T_close+D_req ∧ amt ≥ B_min (&lt;50Tr)
R3 [Price]: |P_webform - P_pdf| == 0 (cùng VAT/ĐVT)
R4 [Staff]: ¬overlap(A, B) · tối đa 1 gói GO / KTS
Diff [v1.1]: AlignTree(v1.0,v1.1) -&gt; Delta(KT-11,NL-03)
  -&gt; Chỉ ép kiểm lại nhánh đổi (giữ nguyên 5/7 dòng)</div>
    Phụ lục sửa đổi chỉ ép kiểm lại đúng nhánh có ngưỡng thay đổi (<span class="mono">KT-11</span> SLA 99,98% hạn 04/01/2027), tiết kiệm ~71% công sức rà lại.
  </div>
</div>

<h2 class="sub-title">Khai thác Chính xác 5 Tài nguyên VNPT AI (Đối chiếu Danh mục BTC) &amp; Phần Mở rộng Có Chủ đích</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">Tài nguyên / Lớp</th>
      <th style="width:27%;">Năng lực Chính thức &amp; Vai trò trong AegisBid OS</th>
      <th style="width:27%;">Ưu điểm Khai thác &amp; Giới hạn Nhận diện</th>
      <th style="width:29%;">Cơ chế Phối hợp Tối ưu &amp; Mở rộng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VNPT SmartReader</strong><br/><span class="tag-p0">P0 · Bắt buộc</span></td>
      <td><em>OCR scan/ảnh · Bóc tách mẫu · Tóm tắt:</em> Đọc phụ lục scan E-HSMT, hợp đồng tương tự, biên bản nghiệm thu, BCTC.</td>
      <td><em>Ưu:</em> Chuẩn dấu tiếng Việt &amp; biểu mẫu hành chính VN.<br/><em>Hạn chế:</em> Bảng ghép cột đa tầng trên scan mờ dễ lệch ô.</td>
      <td>Tiền xử lý ảnh + <span class="mono">pdfplumber</span> (text-PDF) + Table Layout Parser + UI hiện ảnh crop gốc 1-click xác nhận.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartBot Nâng cao</strong><br/><span class="tag-p0">P0 · Bắt buộc</span></td>
      <td><em>Hỏi đáp LLM trên tài liệu nạp (RAG):</em> Vận hành Legal KB (Luật 22/2023, NĐ 214/2025, TT 79/2025) &amp; Sovereign Vault.</td>
      <td><em>Ưu:</em> Hiểu sâu ngữ nghĩa pháp lý tiếng Việt, triển khai nội địa.<br/><em>Hạn chế:</em> LLM vẫn có xác suất suy diễn khi thiếu dữ liệu.</td>
      <td>Ép Structured JSON + <strong>Citation Lock Middleware 3 bước</strong> kiểm ID nguồn &amp; số học; thiếu nguồn lập tức khóa cứng.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartVoice</strong><br/><span class="tag-p1">P1 · Tăng cường</span></td>
      <td><em>STT · TTS · Tóm tắt hội thoại:</em> Tóm tắt họp Go/No-Go (War-Room) trích 3 Action Items; TTS tạo Audio Brief 90s cho GĐ.</td>
      <td><em>Ưu:</em> Nhận diện giọng 3 miền tốt, tích hợp sẵn tóm tắt GenAI.<br/><em>Hạn chế:</em> Thuật ngữ CNTT tiếng Anh (HSM, FIPS, HL7) dễ sai chữ.</td>
      <td>Từ điển hậu xử lý thuật ngữ CNTT/Đấu thầu + checklist cho phép Bid Mgr sửa nhanh trước khi gắn vào Ma trận.</td>
    </tr>
    <tr>
      <td><strong>VNPT eKYC</strong><br/><span class="tag-p1">P1 · Tăng cường</span></td>
      <td><em>OCR giấy tờ · Liveness card · Compare face:</em> Xác thực <strong>chuyên gia thuê ngoài &amp; nhân sự đối tác liên danh</strong> (chống mượn tên/giả chứng chỉ).</td>
      <td><em>Ưu:</em> Chuẩn định danh hàng đầu VN; dùng đúng nhóm rủi ro (không ép dùng cho nhân sự cơ hữu HR đã nắm).<br/><em>Hạn chế:</em> Dữ liệu PII nhạy cảm.</td>
      <td>Gọi 1 lần khi onboarding chuyên gia/liên danh; ẩn danh CCCD theo RBAC (<span class="mono">001090***825</span>) &amp; tự che khi đổi vai trò theo Luật 91/2025 &amp; NĐ 356/2025.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartUX</strong><br/><span class="tag-p1">P1 · SDK</span></td>
      <td><em>SDK cá nhân hóa UI/UX theo hành vi (không có API):</em> Tối ưu mật độ hiển thị &amp; lối tắt ưu tiên theo 3 vai trò (GĐ / SA / Pháp chế).</td>
      <td><em>Ưu:</em> Giảm quá tải nhận thức trên bảng tuân thủ dày đặc.<br/><em>Hạn chế:</em> Dạng frontend SDK, cần kết hợp RBAC backend.</td>
      <td>Prototype dùng bộ chuyển vai trò góc trên phải (<span class="mono">BM/Exec/Pháp chế</span>) &amp; Focus UX 9 độ rộng; Vòng 2/Prod nhúng live SmartUX SDK.</td>
    </tr>
    <tr>
      <td><strong>Deterministic Core &amp; Dual Cloud</strong><br/><span class="tag-p0">P0 · Mở rộng</span></td>
      <td>Python Rule Engine + PostgreSQL/pgvector + Async Worker Queue triển khai trên <strong>VNPT Cloud</strong> hoặc <strong>AWS Private VPC</strong>.</td>
      <td><em>Ưu:</em> 100% xác định cho số/ngày/trùng lịch; 0đ token; đạt chuẩn ATTT Cấp 3 &amp; AWS Well-Architected (G-AsiaPacific).</td>
      <td>Đóng gói Docker/Kubernetes chuẩn hóa, cho phép khách hàng chọn hạ tầng nội địa mong muốn mà không bị khóa công nghệ.</td>
    </tr>
  </tbody>
</table>
<p class="foot-note"><em>Mở rộng Phase 2 (sau MVP):</em> Tích hợp <strong>VNPT vnSocial</strong> (Trending &amp; Sentiment Analysis API) để tự động quét rủi ro dư luận, tranh chấp pháp lý của Chủ đầu tư và đối tác liên danh.</p>
</div>

<!-- ==================== PAGE 10: FAILURE MODES + SECTION 4.3 (EVAL & 10-TENDER PROTOCOL) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Chế độ Xử lý Lỗi &amp; Thoát lỗi An toàn (Failure Modes &amp; Graceful Degradation)</h2>
<table>
  <thead>
    <tr>
      <th style="width:24%;">Tình huống Lỗi Thực tế</th>
      <th style="width:28%;">Tín hiệu Phát hiện Tự động</th>
      <th style="width:48%;">Hành vi Fallback An toàn (Không để lọt lỗi ra hồ sơ nộp)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Bản scan mờ / bảng ghép cột lệch</strong></td>
      <td>SmartReader OCR confidence &lt; 85% hoặc lệch số cột bảng.</td>
      <td>Gắn cờ vàng <span class="mono">LOW_CONFIDENCE</span>, mở song song ảnh crop vùng trang gốc cho SA xác nhận 1-click trước khi đưa vào Rule Engine.</td>
    </tr>
    <tr>
      <td><strong>2. Người dùng tải nhầm tệp ngoài</strong></td>
      <td>Tải ảnh chụp màn hình/tệp chưa qua OCR ở mục <span class="mono">KT-14</span>.</td>
      <td>Giữ trạng thái <span class="mono">Chờ OCR &amp; kỹ sư đối chiếu</span>; <strong>không tự mở khóa Cổng Xuất</strong> và <strong>tuyệt đối không gắn trích dẫn mẫu</strong> (đã kiểm thử tự động).</td>
    </tr>
    <tr>
      <td><strong>3. SmartBot+ timeout / sai JSON</strong></td>
      <td>HTTP timeout &gt; 25s hoặc JSON không khớp Pydantic schema.</td>
      <td>Exponential backoff (tối đa 2 lượt) → bộ sửa JSON schema → fallback sang khung nhập liệu thủ công có lưu sẵn đoạn trích nguồn, không mất dữ liệu.</td>
    </tr>
    <tr>
      <td><strong>4. Điều khoản pháp lý giao thời</strong></td>
      <td>Ngày phát hành E-HSMT rơi sát mốc chuyển tiếp văn bản.</td>
      <td>Không kết luận cáo buộc; giữ giọng trung lập (<em>"có dấu hiệu hạn chế — mời Pháp chế đối chiếu ngày phát hành &amp; quy định chuyển tiếp"</em>).</td>
    </tr>
    <tr>
      <td><strong>5. Sai từ viết tắt CNTT trên Voice</strong></td>
      <td>SmartVoice STT nhận nhầm <span class="mono">HSM, FIPS, HL7, SLA</span>.</td>
      <td>Hậu xử lý bằng từ điển thuật ngữ CNTT/Đấu thầu + hiển thị dạng checklist chỉnh sửa được trước khi đồng bộ sang Ma trận.</td>
    </tr>
    <tr>
      <td><strong>6. Gián đoạn API nhóm P1 khi demo</strong></td>
      <td>Healthcheck Voice / eKYC / SmartUX trả lỗi hoặc chậm.</td>
      <td>Circuit-breaker tự ngắt P1 kèm thông báo minh bạch, giữ <strong>100% luồng lõi P0</strong> (OCR + RAG + Rule Engine + 3-Agent + Cổng Xuất) chạy thông suốt.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">4.3. Kế hoạch Đánh giá Chất lượng AI &amp; Thử nghiệm Đối chứng Đổi chéo 10 Hồ sơ Ẩn danh (5đ)</h2>
<p>Ở Vòng 1, toàn bộ KPI dưới đây là <strong>mục tiêu kiểm chứng thực nghiệm cho MVP Vòng 2</strong> (chưa đo trên API thực). Để đánh giá khách quan ở Vòng 2, đội thiết kế <strong>Phép thử đối chứng đổi chéo mù trên 10 bộ E-HSMT CNTT thật đã ẩn thông tin nhạy cảm</strong> (gồm ca đủ, thiếu và sát mốc 36 tháng <span class="mono">07/08/09-01-2024</span>, trong đó có ít nhất 5 bộ chứa phụ lục scan dày 150+ trang). Chuyên gia nghiệp vụ lập đáp án chuẩn trước; chia đổi chéo 2 nhóm <strong>5+5</strong> giữa đọc thủ công và dùng AegisBid OS (tránh hiệu ứng nhớ đáp án) để đo 4 chỉ số cốt lõi: <em>thời gian trung vị tới quyết định, số điều kiện bắt buộc bỏ sót, tỷ lệ cảnh báo nhầm (FPR) và tỷ lệ trích dẫn mở đúng trang nguồn</em> — công bố kết quả đủ 10/10 ca và <strong>không suy diễn sớm thành tỷ lệ thắng thầu</strong>:</p>

<table>
  <thead>
    <tr>
      <th style="width:23%;">Phân hệ Kiểm thử</th>
      <th style="width:24%;">Chỉ số Đo lường (Metric)</th>
      <th style="width:18%;">Mục tiêu MVP V2</th>
      <th style="width:35%;">Bộ Dữ liệu &amp; Phương pháp Đánh giá Đối chứng</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SmartReader OCR &amp; Shredder</strong> <span class="tag-p0">P0</span></td>
      <td>CER, Table Cell F1 &amp; độ chính xác mở đúng trang</td>
      <td class="ok">CER ≤ 3% · F1 ≥ 90%</td>
      <td>So khớp ground-truth trên tập con ≥ 5/10 bộ E-HSMT có phụ lục scan dày (150+ trang) trong bộ 10 hồ sơ ẩn danh.</td>
    </tr>
    <tr>
      <td><strong>Legal Review Radar</strong> <span class="tag-p0">P0</span></td>
      <td>Recall dấu hiệu hạn chế &amp; Tỷ lệ cảnh báo nhầm (FPR)</td>
      <td class="ok">Recall ≥ 85% · FPR ≤ 20%</td>
      <td>30 kịch bản tiêu chí hạn chế cạnh tranh đối chiếu Luật 22/2023 (Đ44) &amp; TT 79/2025/TT-BTC, thẩm định chéo bởi chuyên gia pháp chế.</td>
    </tr>
    <tr>
      <td><strong>Citation-Locked Drafting</strong> <span class="tag-p0">P0</span></td>
      <td>Unsupported Claim Rate &amp; Tỷ lệ từ chối an toàn</td>
      <td class="ok">&lt; 1,0% · Abstain ≥ 95%</td>
      <td>100 câu hỏi kỹ thuật CNTT/Cloud (70 có nguồn trong Vault, 30 cố tình thiếu nguồn + tệp ngoài sai loại để đo tỷ lệ khóa cứng).</td>
    </tr>
    <tr>
      <td><strong>Deterministic Rule Engine</strong> <span class="tag-p0">P0</span></td>
      <td>Precision &amp; Recall bắt lỗi biên ngày/giá/trùng lịch</td>
      <td class="ok">100% / 100%</td>
      <td>50 unit &amp; property-based test cases bằng Pytest (sát biên 1 ngày 36 tháng, giá 24,24 vs 24,25 tỷ, bảo lãnh, lệch Webform↔PDF).</td>
    </tr>
    <tr>
      <td><strong>Thử nghiệm 10 Hồ sơ Đổi chéo</strong> <span class="tag-p0">P0</span></td>
      <td>Thời gian trung vị tới quyết định &amp; Lỗi bắt buộc bỏ sót</td>
      <td class="ok">Giảm ≥ 50% thời gian · 0 lỗi sót</td>
      <td>Đổi chéo 5+5 trên bộ 10 E-HSMT ẩn danh (đọc tay vs có công cụ); công bố đầy đủ kết quả từng ca 1–10.</td>
    </tr>
    <tr>
      <td><strong>SmartVoice, eKYC &amp; Hiệu năng</strong> <span class="tag-p1">P1</span></td>
      <td>WER tiếng Việt, Action Recall &amp; độ trễ 186 trang</td>
      <td class="ok">WER ≤ 10% · P95 ≤ 90s</td>
      <td>10 file họp mô phỏng (JiWER) + hồ sơ eKYC giả lập + Locust load test xử lý đồng thời 10 hồ sơ qua Async Worker Queue.</td>
    </tr>
  </tbody>
</table>
</div>

<!-- ==================== PAGE 11: SECTION 5.1 PART 1 (USER FLOW SVG + FIRST 4 FOCUS UX SCREENS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Phần 5. Thiết kế UX, Kiến trúc Giải pháp &amp; Phạm vi MVP Vòng 2 <span class="pts-pill">15 / 100 điểm</span></h1>

<h2 class="sub-title">5.1. Thiết kế Chức năng, Luồng Focus UX 6 Màn hình &amp; Minh họa Prototype Thực tế (5đ)</h2>
<p>Đội thi đã xây dựng hoàn chỉnh <strong>Interactive Web Prototype v3.1 (Focus UX)</strong> đạt chuẩn WCAG 2.1 AA, đóng gói font <span class="mono">Inter Vietnamese</span> cục bộ, tách hoàn toàn trạng thái theo mã gói (<span class="mono">Đồng Nai 48,5 tỷ ∥ Cần Thơ 22,0 tỷ</span>) và vượt qua kiểm thử tự động <strong>19/19 E2E · 32/32 cổng xuất · 0px tràn ngang trên 9 độ rộng (320px–1440px)</strong>:</p>

<div class="svg-wrap">
  {svg_flow}
</div>

<div class="figure-grid">
  <div class="figure">
    <img src="{shot_overview}" alt="Màn hình Tổng quan Focus UX với đồng hồ phù hợp 86/100 và Việc cần xử lý" />
    <div class="figure-cap"><strong>Hình 5.1 — Tổng quan (Focus UX):</strong> Đồng hồ phù hợp <strong>86/100</strong>, nút phát <em>Tóm tắt Audio 90s</em> và danh sách <strong>4 Việc cần xử lý 1-click</strong> (<span class="mono">Thêm HĐ 09/2024</span>, <span class="mono">Đối chiếu</span>, <span class="mono">Phân công</span>, <span class="mono">Mở bản thảo</span>).</div>
  </div>
  <div class="figure">
    <img src="{shot_triage}" alt="Màn hình Danh sách gói thầu Batch Triage và phân công chuyên gia dự phòng" />
    <div class="figure-cap"><strong>Hình 5.2 — Gói thầu (Batch Triage):</strong> Xếp hạng động 5 gói, tự cộng 2 gói GO (<strong>70,5 tỷ</strong>), tách 1 gói chờ pháp chế &amp; 1 gói loại; thanh phân công riêng <strong>Trần Q. T.</strong> cho Cần Thơ để giữ cả 2 gói GO.</div>
  </div>
  <div class="figure">
    <img src="{shot_shredder}" alt="Màn hình Rà soát điều khoản và bảng so sánh Phụ lục sửa đổi v1.0 sang v1.1" />
    <div class="figure-cap"><strong>Hình 5.3 — Rà soát &amp; Phụ lục Diff (v1.0 → v1.1):</strong> Khoanh đúng <strong>2/7 điều khoản đổi</strong> (<span class="mono">KT-11</span> nâng SLA 99,98% hạn 04/01/2027 &amp; <span class="mono">NL-03</span>), giữ nguyên 5 dòng không đổi, nút mở dự thảo Công văn TT 79/2025.</div>
  </div>
  <div class="figure">
    <img src="{shot_drafting}" alt="Màn hình Soạn thuyết minh Citation Lock và Việc sau cuộc họp War-Room" />
    <div class="figure-cap"><strong>Hình 5.4 — Soạn thảo &amp; War-Room:</strong> Gắn thẻ nguồn <span class="mono">[File · Trang]</span>, <span class="mono">KT-11</span> hiện nút <em>Xác nhận SLA 99,98%</em>, <span class="mono">KT-14</span> tách tệp ngoài chờ OCR khỏi trích dẫn mẫu; cột phải đồng bộ 3 đầu việc họp vào Ma trận.</div>
  </div>
</div>

<!-- ==================== PAGE 12: SECTION 5.1 PART 2 (3 SCREENS) + SECTION 5.2 ARCHITECTURE SVG ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">Minh họa Cổng Kiểm tra Trước nộp (68% → 97% Hard Gate) &amp; Kho Năng lực Chuẩn NĐ 356/2025</h2>

<div class="figure-grid-3">
  <div class="figure">
    <img src="{shot_audit_before}" alt="Kiểm tra trước nộp khi còn 4 điều kiện bắt buộc chưa đạt" />
    <div class="figure-cap"><strong>Hình 5.5 — Kiểm tra (Chưa đủ · 68%):</strong> Hiển thị rõ <strong>0/5 kiểm tra đã đạt</strong>; tách riêng <em>Thời hạn bảo lãnh (138 &lt; 150 ngày)</em>, <em>Giá lệch 15 triệu</em>, <em>HĐ tương tự NL-03</em> &amp; <em>KTS trưởng</em> — khóa cứng nút Xuất JSON.</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_after}" alt="Kiểm tra trước nộp khi đạt 5/5 và mở khóa nút Xuất báo cáo JSON" />
    <div class="figure-cap"><strong>Hình 5.6 — Kiểm tra (Đủ điều kiện · 97%):</strong> Chỉ khi đóng sạch <strong>5/5 kiểm tra bắt buộc</strong> (gồm NL-03 đủ ngày &amp; giá) thì nút <strong>Xuất báo cáo JSON</strong> mới mở khóa &amp; đồng bộ về Tổng quan, Rà soát, Gói thầu.</div>
  </div>
  <div class="figure">
    <img src="{shot_vault}" alt="Kho năng lực với nhân sự eKYC, lịch phân bổ và hợp đồng tương tự" />
    <div class="figure-cap"><strong>Hình 5.7 — Kho năng lực &amp; eKYC:</strong> Lịch 4 nhân sự rõ ràng (<strong>Phạm Q. B.</strong> cho Đồng Nai, <strong>Trần Q. T.</strong> eKYC cho Cần Thơ), chặn Pháp chế xem CCCD &amp; tự che theo RBAC (Luật 91/2025 · NĐ 356/2025).</div>
  </div>
</div>

<h2 class="sub-title">5.2. Kiến trúc Hệ thống 5 Tầng Có Chủ quyền Kép &amp; Hàng đợi Xử lý Bất đồng bộ (5đ)</h2>
<div class="svg-wrap">
  {svg_arch}
  <div class="svg-cap"><strong>Hình 5.8:</strong> Kiến trúc 5 tầng của AegisBid OS nằm trọn trong ranh giới Private VPC (<em>Zero Public LLM Egress</em>) — tách luồng API đồng bộ khỏi <strong>Async OCR/Audit Worker Queue</strong> để xử lý mượt các lô E-HSMT 186 trang mà không timeout, vận hành linh hoạt trên <strong>VNPT Cloud ATTT Cấp 3</strong> hoặc <strong>AWS Private VPC (G-AsiaPacific)</strong>.</div>
</div>

<!-- ==================== PAGE 13: DUAL-SOVEREIGN BLUEPRINT + SECTION 5.3 MVP 4-DAY SPRINT ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Bảng Ánh xạ Hạ tầng Chủ quyền Kép (Dual-Sovereign Blueprint: VNPT Cloud ↔ AWS Private VPC)</h2>
<p>Thiết kế đóng gói Container (Docker/Kubernetes) cho phép doanh nghiệp triển khai 100% nội địa trên hạ tầng ưa thích mà không bị khóa nhà cung cấp — tạo đòn bẩy đồng bán trực tiếp với cả <strong>VNPT Cloud</strong> lẫn hệ sinh thái khách hàng AWS của <strong>G-AsiaPacific Việt Nam</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:20%;">Tầng Hạ tầng</th>
      <th style="width:38%;">VNPT Cloud Private Region (Chính phủ · Viễn thông)</th>
      <th style="width:42%;">AWS Private VPC – G-AsiaPacific (CNTT/SI · BFSI · Enterprise)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Compute &amp; Scaling</strong></td>
      <td>VNPT Cloud Kubernetes Engine (VKE) · Auto-scaling pods</td>
      <td><strong>Amazon EKS / ECS Fargate</strong> trong Private Subnet (tự mở rộng Worker OCR)</td>
    </tr>
    <tr>
      <td><strong>CSDL &amp; Vector Store</strong></td>
      <td>Managed PostgreSQL + <span class="mono">pgvector</span> (Row-Level Security theo <span class="mono">tenant_id</span>)</td>
      <td><strong>Amazon RDS for PostgreSQL (<span class="mono">pgvector</span>)</strong> Multi-AZ · mã hóa tĩnh</td>
    </tr>
    <tr>
      <td><strong>Lưu trữ Tài liệu Vault</strong></td>
      <td>VNPT Object Storage (S3-compatible · AES-256)</td>
      <td><strong>Amazon S3</strong> (SSE-KMS + Object Lock bất biến cho Audit Log)</td>
    </tr>
    <tr>
      <td><strong>Hàng đợi Bất đồng bộ</strong></td>
      <td>Redis Streams / Celery Worker Pool (tác vụ OCR 186 trang)</td>
      <td><strong>Amazon SQS + Dead-Letter Queue (DLQ)</strong> cô lập lỗi từng trang scan</td>
    </tr>
    <tr>
      <td><strong>Bảo mật, Khóa &amp; Mạng</strong></td>
      <td>VNPT IAM · BYOK HSM · Chứng nhận ISO 27001/27017 &amp; ATTT Cấp 3</td>
      <td><strong>AWS KMS (BYOK) + AWS PrivateLink / VPC Endpoints</strong> · 0 lưu lượng ra internet công cộng</td>
    </tr>
    <tr>
      <td><strong>Giám sát &amp; Kiểm toán</strong></td>
      <td>SIEM tập trung + SHA-256 Audit Trail mọi thao tác xem PII/xuất file</td>
      <td><strong>Amazon CloudWatch + AWS CloudTrail</strong> · cảnh báo độ trễ P95 &amp; truy cập trái phép</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">5.3. Kế hoạch &amp; Phạm vi MVP Vòng 2 (Sprint 4 Ngày: 29/12/2026 – 02/01/2027) (5đ)</h2>
<p>Để đảm bảo bàn giao sản phẩm MVP <strong>chạy thật End-to-End 100%</strong> trong 4 ngày vắt qua Tết Dương lịch, toàn bộ vỏ giao diện Focus UX đã hoàn thiện và kiểm thử ở Vòng 1; phạm vi tích hợp được phân tầng chặt <strong><span class="tag-p0">P0</span> (Bắt buộc live 100%: SmartReader + SmartBot+ + Deterministic Engine + 3-Agent + Batch Triage)</strong> và <strong><span class="tag-p1">P1</span> (Tích hợp tăng cường có fallback an toàn: SmartVoice, VNPT eKYC, SmartUX SDK)</strong> với phân công rõ từng thành viên đội <strong>Hustler</strong>:</p>

<table>
  <thead>
    <tr>
      <th style="width:11%;">Ngày</th>
      <th style="width:14%;">Tầng / Phụ trách</th>
      <th style="width:43%;">Hạng mục Bàn giao Kỹ thuật Thực tế (In-Scope MVP)</th>
      <th style="width:32%;">Tiêu chí Nghiệm thu (Exit Criteria)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Ngày 1</strong><br/>(29/12)</td>
      <td><span class="tag-p0">P0</span><br/><strong>Đăng</strong> (Backend)<br/><strong>Vũ</strong> (Data/Legal)</td>
      <td>Dựng FastAPI + Async Queue + PostgreSQL/pgvector; nối live <strong>VNPT SmartReader</strong> (OCR + Table Parser); nạp Versioned Legal KB (Luật 22/2023, NĐ 214/2025, TT 79/2025) &amp; Sovereign Vault mẫu.</td>
      <td>Upload E-HSMT thật từ e-GP, trích JSON Compliance Matrix kèm tọa độ <span class="mono">[page, bbox]</span> trong &lt; 60s.</td>
    </tr>
    <tr>
      <td><strong>Ngày 2</strong><br/>(30/12)</td>
      <td><span class="tag-p0">P0</span> <span class="tag-p1">P1</span><br/><strong>Đăng</strong> (RAG)<br/><strong>Khoa</strong> (UI/Voice)</td>
      <td><strong>[P0]</strong> Nối live <strong>VNPT SmartBot+</strong> (Rà soát Đ44 + Citation Lock 3 bước + Phụ lục Diff v1.0→v1.1 + xuất Công văn <span class="mono">.docx</span>).<br/><strong>[P1]</strong> Nối <strong>VNPT SmartVoice</strong> (War-Room STT/Summary + Audio Brief) có fallback cache.</td>
      <td>Khóa cứng 100% mục thiếu nguồn &amp; tệp ngoài chưa OCR; xuất chuẩn Công văn làm rõ &amp; đồng bộ Action vào Ma trận.</td>
    </tr>
    <tr>
      <td><strong>Ngày 3</strong><br/>(31/12)</td>
      <td><span class="tag-p0">P0</span> <span class="tag-p1">P1</span><br/><strong>Vũ</strong> (Rule/Audit)<br/><strong>Khoa</strong> (SDK/UI)</td>
      <td><strong>[P0]</strong> Hoàn thiện Python <strong>Deterministic Rule Engine</strong> + <strong>3-Agent Hard Export Gate</strong> tách độc lập theo mã gói.<br/><strong>[P1]</strong> Nối <strong>VNPT eKYC</strong> (chuyên gia liên danh, ẩn danh RBAC NĐ 356/2025) + nhúng <strong>VNPT SmartUX SDK</strong>.</td>
      <td>Pass 50/50 unit test biên Pytest; 32/32 trạng thái cổng xuất live; giao diện Focus UX chạy xuyên suốt API thật.</td>
    </tr>
    <tr>
      <td><strong>Ngày 4</strong><br/>(01–02/01)</td>
      <td><span class="tag-p0">P0</span><br/><strong>Cả đội Hustler</strong><br/>(Đăng·Khoa·Vũ)</td>
      <td>Deploy Docker lên Cloud (VNPT Cloud / AWS VPC); chạy <strong>phép thử đổi chéo 10 hồ sơ ẩn danh</strong> &amp; đo KPI 6 phân hệ; quay Video Demo live End-to-End và chốt bộ hồ sơ MVP song ngữ (VN + EN).</td>
      <td>URL demo công khai ổn định, 0 lỗi console, công bố đủ 10/10 ca kiểm chứng trước hạn 02/01/2027.</td>
    </tr>
  </tbody>
</table>

<div class="callout warn">
  <strong>Danh sách Not Doing Có chủ đích ở MVP (Bảo vệ tuyệt đối Sprint 4 ngày):</strong> (1) <em>Không xây live scraper</em> cào liên tục <span class="mono">muasamcong.mpi.gov.vn</span> (dùng bộ E-HSMT thật tải hợp pháp + upload trực tiếp; live sync đưa sang Phase 2); (2) <em>Không xây mô hình ML dự báo giá bỏ thầu</em> ở MVP (tránh sai số do thiếu tập BOQ lịch sử đa ngành; chỉ kiểm logic &amp; lệch Webform↔PDF); (3) <em>Không tự động ký số/nộp thầu</em> lên e-GP (giữ trách nhiệm pháp lý Human-in-the-loop của đại diện pháp luật); (4) <em>Không xây sàn ghép liên danh</em> đa doanh nghiệp ở MVP (đưa sang Roadmap Phase 3).
</div>
</div>

<!-- ==================== PAGE 14: SECTION 6 (DATA, NĐ 356/2025, OSS 0-AGPL, RISK & REFS) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h1 class="sec-title">Phần 6. Tính Khả thi Dữ liệu, Quản trị Rủi ro &amp; Tuân thủ <span class="pts-pill">10 / 100 điểm</span></h1>

<h2 class="sub-title">6.1. Nguồn Dữ liệu Hợp pháp, Vòng đời Bảo vệ NĐ 356/2025 &amp; Danh mục Open-Source (5đ)</h2>
<table>
  <thead>
    <tr>
      <th style="width:23%;">Tập dữ liệu</th>
      <th style="width:27%;">Nguồn cung cấp &amp; Quyền sử dụng</th>
      <th style="width:50%;">Xử lý, Vòng đời Dữ liệu &amp; Kiểm soát Quyền riêng tư</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Bộ E-HSMT CNTT thật</strong> (10 gói ẩn danh)</td>
      <td>Tải công khai hợp pháp từ Hệ thống mạng đấu thầu quốc gia (<span class="mono">muasamcong.mpi.gov.vn</span>).</td>
      <td>Tách trang text vs scan; gọi SmartReader OCR lưu tọa độ <span class="mono">[page, bbox]</span>; tự động xóa (Auto-Purge) tệp tạm theo chính sách lưu giữ sau kỳ đóng thầu.</td>
    </tr>
    <tr>
      <td><strong>2. Kho Tri thức Pháp lý Đấu thầu</strong></td>
      <td>Văn bản QPPL công khai: Luật 22/2023/QH15, NĐ 214/2025/NĐ-CP &amp; TT 79/2025/TT-BTC (04/08/2025).</td>
      <td>Chunking theo Chương–Điều–Khoản gắn metadata <span class="mono">effective_from/to</span> (Rule Versioning), đánh chỉ mục lai vector + BM25 trên pgvector.</td>
    </tr>
    <tr>
      <td><strong>3. Sovereign Vault (Demo)</strong></td>
      <td>Hồ sơ năng lực DN CNTT giả lập hoàn toàn (hợp đồng, BCTC, Datasheet, 4 nhân sự mẫu).</td>
      <td><strong>Bám khung Luật 91/2025/QH15 &amp; NĐ 356/2025/NĐ-CP (01/01/2026):</strong> Cô lập <span class="mono">tenant_id</span>, chặn Pháp chế xem CCCD qua RBAC, tự ẩn khi đổi vai trò, thiết kế sẵn quy trình phản hồi/chỉnh sửa/xóa dữ liệu cá nhân <em>(Pháp chế rà soát trước triển khai thực)</em>.</td>
    </tr>
    <tr>
      <td><strong>4. Bộ Eval &amp; OSS An toàn Thương mại</strong></td>
      <td>Đội thi tự gán nhãn (10 E-HSMT + 30 ca hạn chế + 100 Citation + 50 test biên) · <strong>0 thư viện AGPL</strong>.</td>
      <td>Chỉ dùng mã nguồn mở thân thiện thương mại: <span class="mono">FastAPI</span> (MIT), <span class="mono">PostgreSQL/pgvector</span> (PostgreSQL), <span class="mono">pdfplumber</span> (MIT), <span class="mono">pypdf</span> (BSD-3), <span class="mono">Playwright</span> (Apache 2.0), <span class="mono">Inter Font</span> (SIL OFL 1.1) — kiểm tự động qua <span class="mono">pip-licenses</span>.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">6.2. Quản trị Rủi ro, An toàn Thông tin &amp; Tuân thủ Pháp lý (5đ)</h2>
<p>Đội thi quản trị chặt 7 Rủi ro Trọng yếu (Sheet <span class="mono">5_Risk_Compliance_Register</span>), giảm điểm rủi ro trung bình từ <strong>17,1/25 xuống 2,9/25 (giảm 83,3%)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:22%;">Rủi ro Trọng yếu</th>
      <th style="width:9%;" class="td-center">Gốc → Sau</th>
      <th style="width:69%;">Biện pháp Kiểm soát Kỹ thuật &amp; Pháp lý Cụ thể</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>R-01. AI Hallucination &amp; Cổng Xuất</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Thuật toán <strong>Citation Lock 3 bước</strong>; tách cứng Cổng Đủ Điều Kiện Xuất (0 lỗi chặn) khỏi điểm rà soát; tệp ngoài chưa OCR không được tự xác minh; Deterministic Engine kiểm 100% số/ngày.</td>
    </tr>
    <tr>
      <td><strong>R-02. Văn bản Pháp lý Lỗi thời</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Quản trị phiên bản Legal KB theo ngày phát hành E-HSMT (<strong>TT 79/2025/TT-BTC</strong> thay TT 22/2024 từ 04/08/2025); trích yêu cầu trực tiếp từ hồ sơ &amp; bắt buộc Pháp chế duyệt.</td>
    </tr>
    <tr>
      <td><strong>R-03. Rò rỉ Bí mật Giá thầu</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Triển khai 100% nội địa trên <strong>VNPT Cloud (ISO 27001, ATTT Cấp 3)</strong> hoặc <strong>AWS Private VPC</strong> (PrivateLink, 0 lưu lượng LLM công cộng); mã hóa AES-256 &amp; BYOK.</td>
    </tr>
    <tr>
      <td><strong>R-04. Dữ liệu cá nhân (NĐ 356/2025)</strong></td>
      <td class="td-center"><strong>16 → 2</strong></td>
      <td>Chặn vai trò Pháp chế xem CCCD qua RBAC, mặc định ẩn (<span class="mono">001090***825</span>) &amp; <strong>tự ẩn khi đổi vai trò</strong>; demo dùng dữ liệu giả lập; Pháp chế đối chiếu đầy đủ <strong>Luật 91/2025 &amp; NĐ 356/2025</strong> trước triển khai.</td>
    </tr>
    <tr>
      <td><strong>R-05. OCR mờ &amp; Phụ lục Sửa đổi</strong></td>
      <td class="td-center"><strong>16 → 4</strong></td>
      <td>Cảnh báo <span class="mono">OCR &lt; 85%</span> kèm ảnh crop trang gốc 1-click verify + <strong>Addendum Diff (v1.0→v1.1)</strong> chỉ chuyển mục bị tác động sang chờ kiểm lại, giữ nguyên dòng không đổi.</td>
    </tr>
    <tr>
      <td><strong>R-06. Ngôn ngữ Công văn Làm rõ</strong></td>
      <td class="td-center"><strong>12 → 2</strong></td>
      <td>Chuẩn hóa giọng văn trung lập (<em>"có dấu hiệu hạn chế cạnh tranh — mời Pháp chế đối chiếu &amp; duyệt"</em>); tách biệt công văn theo đúng mã gói &amp; bắt buộc cổng duyệt Human-in-the-loop.</td>
    </tr>
    <tr>
      <td><strong>R-07. Tiến độ Sprint 4 ngày &amp; OSS</strong></td>
      <td class="td-center"><strong>16 → 3</strong></td>
      <td>Phân tầng P0/P1 có circuit-breaker fallback, phân công rõ Đăng–Khoa–Vũ, khóa danh sách Not Doing; 100% thư viện OSS sạch (MIT/Apache 2.0/BSD-3, 0 AGPL).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">Danh mục Nguồn Tài liệu Tham khảo &amp; Trích dẫn Chính thức</h2>
<ol style="font-size:7.35pt; color:#334155;">
  <li><strong>Quốc hội nước CHXHCN Việt Nam (2023):</strong> <em>Luật Đấu thầu số 22/2023/QH15</em> (Điều 44), <strong>Chính phủ (2025):</strong> <em>Nghị định số 214/2025/NĐ-CP</em> &amp; <strong>Bộ Tài chính (2025):</strong> <em>Thông tư số 79/2025/TT-BTC</em> (hiệu lực 04/08/2025, thay thế Thông tư 22/2024/TT-BKHĐT; quy định mẫu E-HSMT và cam kết bảo đảm dự thầu dưới 50 triệu theo điều kiện mẫu).</li>
  <li><strong>Quốc hội (2025) &amp; Chính phủ nước CHXHCN Việt Nam (2025):</strong> <em>Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15</em> &amp; <em>Nghị định số 356/2025/NĐ-CP</em> (hiệu lực từ 01/01/2026, thay thế Nghị định 13/2023/NĐ-CP; quy định bảo vệ dữ liệu cá nhân trong AI, Big Data, Cloud và thời hạn thực thi quyền chủ thể dữ liệu).</li>
  <li><strong>Báo Đấu thầu / Dân Trí / Thanh Niên / Công Lý (2025):</strong> Số liệu tổng kết Hệ thống mạng đấu thầu quốc gia e-GP 2024–2025 (99,99% đấu thầu qua mạng, 106.113 gói qua mạng / 124.304 gói đăng tải, 1,2–1,435 triệu tỷ VNĐ, 220.360 nhà thầu, 96.290 chủ đầu tư, 2,78 nhà thầu/gói, tiết kiệm 7,29%).</li>
  <li><strong>Bộ Thông tin và Truyền thông / Báo Đấu thầu / HTV (2024–2025):</strong> Thống kê hệ sinh thái doanh nghiệp công nghệ số Việt Nam (73.788 DN cuối 2024; 75.000–76.000 DN giữa 2025; doanh thu gần 158 tỷ USD).</li>
  <li><strong>Bộ Tài chính &amp; DauThau.asia (2024–2025):</strong> Quy định chi phí nộp E-HSDT, thời hạn làm rõ 3 ngày làm việc, phân tích lỗi loại trực tiếp và bảng giá công khai các gói phần mềm DauThau.info (14–21 triệu VNĐ/gói/năm).</li>
</ol>
</div>

</body>
</html>
"""
