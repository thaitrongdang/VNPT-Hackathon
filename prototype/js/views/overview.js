import { ACTIVE_TENDER, ROLES } from '../data.js';

export function renderOverview(state) {
  const role = ROLES[state.role];
  const openRedFlags = state.redFlags.filter(f => !f.resolved).length;
  const survivalScore = state.getSurvivalScore();
  const survivalClass = survivalScore >= 90 ? 'success' : survivalScore >= 75 ? 'warning' : 'danger';
  const survivalLabel = survivalScore >= 90 ? 'SẴN SÀNG NỘP THẦU' : 'NGUY CƠ LOẠI CAO';

  const fitRows = ACTIVE_TENDER.fitBreakdown.map(item => {
    const tone = item.score >= 90 ? 'success' : item.score >= 80 ? '' : 'warning';
    return `
      <div style="display:flex; flex-direction:column; gap:0.35rem;">
        <div style="display:flex; justify-content:space-between; font-size:0.875rem; font-weight:600;">
          <span>${item.label}</span>
          <span class="mono">${item.score}/100</span>
        </div>
        <div class="progress-track"><div class="progress-fill ${tone}" style="width:${item.score}%"></div></div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);">${item.note}</div>
      </div>
    `;
  }).join('');

  const waveHeights = [35, 60, 85, 50, 95, 70, 40, 80, 100, 65, 55, 90, 45, 75, 60, 85, 50, 40, 70, 55];
  const waveBars = waveHeights.map((h, i) => `
    <div class="wave-bar ${state.voiceBriefPlaying && i < 12 ? 'active' : ''}" style="height:${h}%"></div>
  `).join('');

  return `
    <section class="smartux-banner" aria-label="Thích ứng giao diện SmartUX">
      <div>
        <div class="badge badge-teal" style="margin-bottom:0.35rem;">SmartUX SDK · Chế độ ${role.label}</div>
        <p>${role.smartUxNote}</p>
      </div>
      <button class="btn btn-primary btn-sm" data-action="go-audit">${role.primaryAction} →</button>
    </section>

    <section class="grid-kpi" aria-label="Chỉ số cốt lõi gói thầu">
      <article class="kpi-card">
        <div class="kpi-label"><span>Điểm Phù Hợp Go/No-Go</span><span class="badge badge-success">KHUYẾN NGHỊ: GO</span></div>
        <div class="kpi-value mono">${ACTIVE_TENDER.goNoGoScore}<span style="font-size:1rem;color:var(--color-text-muted)">/100</span></div>
        <div class="kpi-meta">Phân tích ${ACTIVE_TENDER.sourcePages} trang E-HSMT (${ACTIVE_TENDER.scannedAppendices} trang scan) trong 48 giây</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Bid Survival Score</span><span class="badge badge-${survivalClass}">${survivalLabel}</span></div>
        <div class="kpi-value mono">${survivalScore}%</div>
        <div class="kpi-meta">${openRedFlags === 0 ? 'Đã khắc phục toàn bộ lỗi loại trực tiếp' : `Còn ${openRedFlags} lỗi Red-Flag cần xử lý trước khi nộp`}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Radar Soi Bẫy E-HSMT</span><span class="badge badge-danger">2 BẪY PHÁT HIỆN</span></div>
        <div class="kpi-value mono">02</div>
        <div class="kpi-meta">Hạn gửi kiến nghị làm rõ: ${ACTIVE_TENDER.clarificationDeadline}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Độ Phủ Minh Chứng Citation</span><span class="badge badge-primary">ZERO-HALLUCINATION</span></div>
        <div class="kpi-value mono">${state.redFlags[2].resolved ? '22/22' : '21/22'}</div>
        <div class="kpi-meta">${state.redFlags[2].resolved ? '100% cam kết kỹ thuật đã gắn thẻ nguồn Vault' : '1 hạng mục HSM bị Citation Lock chờ datasheet'}</div>
      </article>
    </section>

    <section class="alert ${openRedFlags > 0 ? 'alert-warning' : 'alert-success'}" role="alert">
      <div>
        <div style="font-weight:700; margin-bottom:0.25rem;">
          ${openRedFlags > 0
            ? 'Cảnh báo Chiến lược trước khi triển khai E-HSDT: Phát hiện 2 điều khoản hạn chế cạnh tranh & 3 lỗi loại trực tiếp'
            : 'Trạng thái Sẵn sàng Nộp thầu: Toàn bộ 3 lỗi Red-Flag đã được xử lý & xác thực minh chứng nguồn!'}
        </div>
        <div style="font-size:0.875rem;">
          ${openRedFlags > 0
            ? 'SmartReader & Legal RAG (Luật Đấu thầu 22/2023/QH15) đã chỉ ra điều khoản chỉ định chip "Forti-NP7X" tại phụ lục scan trang 142 và yêu cầu chứng chỉ 6 tháng tại trang 51. Bạn có thể sinh Công văn làm rõ ngay lập tức.'
            : 'Hồ sơ dự thảo E-HSDT đạt Bid Survival Score 97%, đồng bộ Webform e-GP và sẵn sàng chuyển Pháp chế ký số.'}
        </div>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <button class="btn btn-secondary btn-sm" data-action="open-letter">Xem Công văn Làm rõ E-HSMT</button>
        <button class="btn btn-primary btn-sm" data-action="go-audit">Mở Giả lập Tổ Chấm thầu →</button>
      </div>
    </section>

    <section class="grid-2">
      <article class="card">
        <div class="card-header">
          <div>
            <h1 class="card-title">Đánh giá Năng lực Đáp ứng (Go/No-Go Matrix)</h1>
            <div class="card-subtitle">Đối chiếu tự động E-HSMT với Sovereign Capability Vault</div>
          </div>
          <span class="badge badge-primary">SmartReader + SmartBot RAG</span>
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:1rem;">
          ${fitRows}
        </div>
      </article>

      <div style="display:flex; flex-direction:column; gap:1.25rem;">
        <article class="card">
          <div class="card-header">
            <div>
              <h2 class="card-title">Tóm tắt Điều hành bằng Giọng nói (Executive Audio Brief)</h2>
              <div class="card-subtitle">VNPT SmartVoice TTS · Dành cho Ban Giám đốc chốt Go/No-Go trong 90 giây</div>
            </div>
            <span class="badge badge-teal">SmartVoice TTS</span>
          </div>
          <div class="card-body" style="display:flex; flex-direction:column; gap:0.85rem;">
            <div class="voice-player">
              <button class="btn btn-primary btn-sm" data-action="toggle-voice">
                ${state.voiceBriefPlaying ? '⏸ Tạm dừng' : '▶ Nghe tóm tắt 90s'}
              </button>
              <div class="waveform" aria-hidden="true">${waveBars}</div>
              <span class="mono" style="font-size:0.75rem; color:var(--color-text-secondary);">${state.voiceBriefPlaying ? '00:42 / 01:30' : '00:00 / 01:30'}</span>
            </div>
            <div class="evidence-box">
              <strong>Nội dung tóm lược tự động:</strong> "Gói thầu 48,5 tỷ của Sở KH&amp;CN Đồng Nai đạt độ phù hợp 86/100 với 2 hợp đồng tương tự đã nghiệm thu. Tuy nhiên cần lưu ý 2 rủi ro: phải gửi làm rõ điều khoản chip Forti-NP7X trước ngày 05/01 và đổi nhân sự Kiến trúc sư trưởng do trùng lịch dự án."
            </div>
          </div>
        </article>

        <article class="card">
          <div class="card-header">
            <div>
              <h2 class="card-title">Trạng thái Chủ quyền Dữ liệu & Tuân thủ Pháp lý</h2>
              <div class="card-subtitle">Kiến trúc triển khai riêng tư cho bí mật giá thầu & hồ sơ năng lực</div>
            </div>
            <span class="badge badge-success">ZERO LEAKAGE</span>
          </div>
          <div class="card-body" style="display:grid; grid-template-columns:1fr 1fr; gap:0.75rem; font-size:0.8125rem;">
            <div class="evidence-box"><strong>Hạ tầng đang chạy:</strong><br/>${state.cloud === 'vnpt' ? 'VNPT Cloud Private Region (ISO 27001 · ATTT Cấp 3)' : 'AWS Private VPC — G-AsiaPacific Well-Architected'}</div>
            <div class="evidence-box"><strong>Bảo vệ Dữ liệu Cá nhân:</strong><br/>Tự động ẩn danh CCCD/PII nhân sự theo NĐ 13/2023/NĐ-CP</div>
          </div>
        </article>
      </div>
    </section>
  `;
}
