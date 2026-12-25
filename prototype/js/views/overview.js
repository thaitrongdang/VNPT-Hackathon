import { LEGAL_VERSION_NOTE, ROLES } from '../data.js';

function fmtTime(sec) {
  const m = String(Math.floor(sec / 60)).padStart(2, '0');
  const s = String(sec % 60).padStart(2, '0');
  return `${m}:${s}`;
}

export function renderOverview(state) {
  const tender = state.getActiveTender();
  const role = ROLES[state.role];
  const openBlockers = state.getOpenBlockerCount();
  const reviewScore = state.getReviewScore();
  const isReadyToExport = openBlockers === 0;
  const gateClass = isReadyToExport ? 'success' : openBlockers <= 2 ? 'warning' : 'danger';
  const gateLabel = isReadyToExport ? 'ĐỦ ĐIỀU KIỆN XUẤT HỒ SƠ' : `CHƯA THỂ NỘP · CÒN ${openBlockers} LỖI CHẶN`;

  const validContractCount = state.getValidContractsForTender().length;
  const fitBreakdown = [
    { label: 'Tư cách hợp lệ & Pháp lý', score: 100, note: 'Đạt theo Điều 5 Luật Đấu thầu 22/2023/QH15' },
    { label: 'Năng lực Tài chính (3 năm)', score: 95, note: 'Doanh thu TB 142 tỷ > yêu cầu 72,75 tỷ (BCTC kiểm toán)' },
    {
      label: `Hợp đồng tương tự (36 tháng từ ${tender.cutoff36m})`,
      score: validContractCount >= 2 ? 95 : 55,
      note: validContractCount >= 2
        ? `Đạt ${validContractCount}/2 hợp đồng trong khung 36 tháng (≥ ${tender.cutoff36m})`
        : `1/2 hợp đồng phù hợp · HĐ 08/2023 (22/09/2023) NGOÀI KHUNG 36 tháng — cần bổ sung!`
    },
    {
      label: 'Nhân sự chủ chốt & Chuyên gia (8 vị trí)',
      score: state.flags['RED-02'].resolved ? 96 : 78,
      note: state.flags['RED-02'].resolved
        ? '8/8 sẵn sàng (đã hoán đổi chuyên gia Trần Q. T. xác thực eKYC)'
        : '7/8 sẵn sàng; 1 vị trí trùng lịch cần hoán đổi sang chuyên gia dự phòng'
    },
    {
      label: 'Yêu cầu Kỹ thuật CNTT & ATTT Cấp 3',
      score: state.flags['RED-03'].resolved ? 96 : 82,
      note: state.flags['RED-03'].resolved
        ? '22/22 hạng mục kỹ thuật đã gắn thẻ nguồn Citation Lock'
        : '21/22 hạng mục đạt; 1 hạng mục HSM bị Citation Lock chờ datasheet'
    }
  ];

  const fitRows = fitBreakdown.map(item => {
    const tone = item.score >= 90 ? 'success' : item.score >= 75 ? '' : 'danger';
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
  const activeBars = Math.min(waveHeights.length, Math.floor((state.voiceElapsedSec / 90) * waveHeights.length) + (state.voiceBriefPlaying ? 1 : 0));
  const waveBars = waveHeights.map((h, i) => `
    <div class="wave-bar ${state.voiceBriefPlaying && i < activeBars ? 'active' : ''}" style="height:${h}%"></div>
  `).join('');

  return `
    <section class="smartux-banner" aria-label="Thích ứng giao diện SmartUX">
      <div>
        <div class="badge badge-teal" style="margin-bottom:0.35rem;">SmartUX · ${role.label}</div>
        <p>${role.smartUxNote}</p>
      </div>
      <button class="btn btn-primary btn-sm" data-action="${role.primaryTarget}">${role.primaryAction} →</button>
    </section>

    <section class="grid-kpi" aria-label="Chỉ số cốt lõi gói thầu">
      <article class="kpi-card">
        <div class="kpi-label"><span>Điểm Phù Hợp Cơ Hội</span><span class="badge badge-primary">XEM XÉT: GO</span></div>
        <div class="kpi-value mono">${tender.goNoGoScore}<span style="font-size:1rem;color:var(--color-text-muted)">/100</span></div>
        <div class="kpi-meta">${tender.sourcePages} trang E-HSMT (${tender.scannedAppendices} trang scan · dữ liệu minh họa)</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Điểm Rà Soát Minh Họa</span><span class="badge badge-${gateClass}">${gateLabel}</span></div>
        <div class="kpi-value mono">${reviewScore}%</div>
        <div class="kpi-meta">${isReadyToExport ? 'Đã xác minh toàn bộ điều kiện bắt buộc (sẵn sàng xuất bản nháp)' : `Còn ${openBlockers} lỗi chặn chưa xác minh — tách riêng khỏi điểm phù hợp`}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Rà Soát Hạn Chế Cạnh Tranh</span><span class="badge badge-warning">2 TIÊU CHÍ CẦN DUYỆT</span></div>
        <div class="kpi-value mono">02</div>
        <div class="kpi-meta">Hạn làm rõ: ${tender.clarificationDeadline}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Độ Phủ Minh Chứng Citation</span><span class="badge badge-primary">ZERO-HALLUCINATION</span></div>
        <div class="kpi-value mono">${state.flags['RED-03'].resolved ? '22/22' : '21/22'}</div>
        <div class="kpi-meta">${state.flags['RED-03'].resolved ? '22/22 cam kết kỹ thuật đã gắn thẻ nguồn Vault' : 'Còn 1 minh chứng HSM bị Citation Lock chờ tệp datasheet'}</div>
      </article>
    </section>

    <section class="alert ${isReadyToExport ? 'alert-success' : 'alert-warning'}" role="alert">
      <div>
        <div style="font-weight:700; margin-bottom:0.25rem;">
          ${isReadyToExport
            ? 'Cổng Xuất Hồ Sơ Đã Mở: Toàn bộ điều kiện chặn bắt buộc đã được xác minh minh chứng!'
            : `Chưa thể nộp hồ sơ: Còn ${openBlockers} điều kiện bắt buộc chưa xác minh & 2 tiêu chí chờ Pháp chế làm rõ`}
        </div>
        <div style="font-size:0.875rem;">
          ${isReadyToExport
            ? 'Tất cả điều kiện chặn (bảo lãnh, Webform↔PDF, nhân sự, datasheet HSM) đã hoàn tất. Chuyển Pháp chế duyệt công văn làm rõ & ký số.'
            : `Hệ thống phát hiện ${validContractCount < 2 ? 'HĐ 08/2023 ngoài khung 36 tháng (NL-03), ' : ''}còn ${openBlockers} mục chặn trong Giả lập Tổ Chấm thầu và 2 tiêu chí có dấu hiệu hạn chế cạnh tranh cần Pháp chế đối chiếu theo ${LEGAL_VERSION_NOTE}.`}
        </div>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <button class="btn btn-secondary btn-sm" data-action="open-letter">Mở Dự thảo Công văn Làm rõ</button>
        <button class="btn btn-primary btn-sm" data-action="go-audit">Mở Giả lập Tổ Chấm thầu →</button>
      </div>
    </section>

    <section class="grid-2">
      <article class="card">
        <div class="card-header">
          <div>
            <h1 class="card-title">Đánh giá Năng lực Đáp ứng (Go/No-Go Matrix)</h1>
            <div class="card-subtitle">Đối chiếu tự động E-HSMT với Sovereign Capability Vault · Mốc 36 tháng: ${tender.cutoff36m}</div>
          </div>
          ${validContractCount < 2
            ? '<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Nạp HĐ 09/2024 (15/05/2024)</button>'
            : '<span class="badge badge-success">NL-03: 2/2 Hợp đồng Đạt</span>'}
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:1rem;">
          ${fitRows}
        </div>
      </article>

      <div style="display:flex; flex-direction:column; gap:1.25rem;">
        <article class="card">
          <div class="card-header">
            <div>
              <h2 class="card-title">Tóm tắt Điều hành bằng Giọng nói (Audio Brief)</h2>
              <div class="card-subtitle">Mô phỏng VNPT SmartVoice TTS · Trình phát đếm giây trực tiếp</div>
            </div>
            <span class="badge badge-teal">SmartVoice TTS (Mô phỏng)</span>
          </div>
          <div class="card-body" style="display:flex; flex-direction:column; gap:0.85rem;">
            <div class="voice-player">
              <button class="btn btn-primary btn-sm" data-action="toggle-voice">
                ${state.voiceBriefPlaying ? '⏸ Tạm dừng' : '▶ Nghe tóm tắt 90s'}
              </button>
              <div class="waveform" aria-hidden="true">${waveBars}</div>
              <span class="mono" id="voiceTimer" style="font-size:0.75rem; color:var(--color-text-secondary);">${fmtTime(state.voiceElapsedSec)} / 01:30</span>
            </div>
            <div class="evidence-box">
              <strong>Nội dung tóm lược (minh họa):</strong> "${tender.audioSummary}"
            </div>
          </div>
        </article>

        <article class="card">
          <div class="card-header">
            <div>
              <h2 class="card-title">Chủ quyền Dữ liệu &amp; Phiên bản Quy tắc Pháp lý</h2>
              <div class="card-subtitle">Thiết kế triển khai nội địa · Chưa kết nối API thực ở bản mẫu Vòng 1</div>
            </div>
            <span class="badge badge-teal">PROTOTYPE · MÔ PHỎNG</span>
          </div>
          <div class="card-body" style="display:grid; grid-template-columns:1fr 1fr; gap:0.75rem; font-size:0.8125rem;">
            <div class="evidence-box"><strong>Hạ tầng mục tiêu:</strong><br/>${state.cloud === 'vnpt' ? 'VNPT Cloud Private Region (ISO 27001 · ATTT Cấp 3)' : 'AWS Private VPC — G-AsiaPacific Well-Architected'}</div>
            <div class="evidence-box"><strong>Phiên bản quy tắc:</strong><br/>${LEGAL_VERSION_NOTE}</div>
          </div>
        </article>
      </div>
    </section>
  `;
}
