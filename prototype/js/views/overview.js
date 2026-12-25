import { LEGAL_VERSION_NOTE, PRIVACY_LEGAL_NOTE, ROLES } from '../data.js';

function fmtTime(sec) {
  const m = String(Math.floor(sec / 60)).padStart(2, '0');
  const s = String(sec % 60).padStart(2, '0');
  return `${m}:${s}`;
}

export function renderOverview(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const role = ROLES[state.role];
  const openBlockers = state.getOpenBlockerCount();
  const reviewScore = state.getReviewScore();
  const isReadyToExport = openBlockers === 0;
  const gateClass = isReadyToExport ? 'success' : openBlockers <= 2 ? 'warning' : 'danger';
  const gateLabel = isReadyToExport ? 'ĐỦ ĐIỀU KIỆN XUẤT HỒ SƠ' : `CHƯA THỂ NỘP · CÒN ${openBlockers} LỖI CHẶN`;

  const validContractCount = state.getValidContractsForTender().length;
  const minValLabel = String(tender.nl03MinBillion).replace('.', ',');
  const techDoneCount = tState.flags['RED-03'].resolved ? tender.totalTechItems : tender.totalTechItems - 1;

  const fitBreakdown = [
    { label: 'Tư cách hợp lệ & Pháp lý', score: 100, note: 'Đạt theo Điều 5 Luật Đấu thầu 22/2023/QH15' },
    { label: 'Năng lực Tài chính (3 năm)', score: 95, note: 'Doanh thu TB 142 tỷ đáp ứng yêu cầu E-HSMT (BCTC kiểm toán)' },
    {
      label: `Hợp đồng tương tự ≥ ${minValLabel} Tỷ (36 tháng từ ${tender.cutoff36m})`,
      score: validContractCount >= 2 ? 95 : 55,
      note: validContractCount >= 2
        ? `Đạt ${validContractCount}/2 hợp đồng trong khung 36 tháng (≥ ${tender.cutoff36m}) & đạt ngưỡng ≥ ${minValLabel} tỷ`
        : `${validContractCount}/2 hợp đồng phù hợp · HĐ 08/2023 (22/09/2023) NGOÀI KHUNG 36 tháng — cần bổ sung!`
    },
    {
      label: 'Nhân sự chủ chốt & Chuyên gia',
      score: tState.flags['RED-02'].resolved ? 96 : 78,
      note: tState.flags['RED-02'].resolved
        ? tender.auditSpec.staffResolvedTitle
        : tender.auditSpec.staffConflictTitle
    },
    {
      label: 'Yêu cầu Kỹ thuật & Khóa Nguồn Citation',
      score: tState.flags['RED-03'].resolved ? 96 : 82,
      note: tState.flags['RED-03'].resolved
        ? `${tender.totalTechItems}/${tender.totalTechItems} hạng mục kỹ thuật đã gắn thẻ nguồn Citation Lock`
        : `${techDoneCount}/${tender.totalTechItems} hạng mục đạt; còn 1 hạng mục bị Citation Lock chờ đối chiếu tài liệu gốc`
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

  // For Legal role on a tender without traps (Can Tho), route primary CTA to Audit instead of hidden letter
  const smartUxTarget = (role.primaryTarget === 'open-letter' && !tender.hasClarificationLetter) ? 'go-audit' : role.primaryTarget;
  const smartUxAction = (role.primaryTarget === 'open-letter' && !tender.hasClarificationLetter) ? 'Mở Giả lập Tổ Chấm thầu' : role.primaryAction;

  return `
    <section class="smartux-banner" aria-label="Thích ứng giao diện SmartUX">
      <div>
        <div class="badge badge-teal" style="margin-bottom:0.35rem;">SmartUX · ${role.label}</div>
        <p>${role.smartUxNote}</p>
      </div>
      <button class="btn btn-primary btn-sm" data-action="${smartUxTarget}">${smartUxAction} →</button>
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
        <div class="kpi-meta">${isReadyToExport ? 'Đã xác minh toàn bộ điều kiện bắt buộc (sẵn sàng xuất bản nháp)' : `Còn ${openBlockers} mục bắt buộc chưa xác minh — tách riêng khỏi điểm phù hợp`}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Rà Soát Hạn Chế Cạnh Tranh</span><span class="badge ${tender.trapCount > 0 ? 'badge-warning' : 'badge-success'}">${tender.trapCount > 0 ? `${tender.trapCount} TIÊU CHÍ CẦN DUYỆT` : 'KHÔNG GHI NHẬN'}</span></div>
        <div class="kpi-value mono">${String(tender.trapCount).padStart(2, '0')}</div>
        <div class="kpi-meta">Hạn làm rõ: ${tender.clarificationDeadline}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label"><span>Độ Phủ Minh Chứng Citation</span><span class="badge badge-primary">ZERO-HALLUCINATION</span></div>
        <div class="kpi-value mono">${techDoneCount}/${tender.totalTechItems}</div>
        <div class="kpi-meta">${tState.flags['RED-03'].resolved ? `${tender.totalTechItems}/${tender.totalTechItems} cam kết kỹ thuật đã gắn thẻ nguồn Vault` : 'Còn 1 minh chứng bị Citation Lock chờ đối chiếu tài liệu gốc'}</div>
      </article>
    </section>

    <section class="alert ${isReadyToExport ? 'alert-success' : 'alert-warning'}" role="alert">
      <div>
        <div style="font-weight:700; margin-bottom:0.25rem;">
          ${isReadyToExport
            ? `Cổng Xuất Hồ Sơ Đã Mở (${tender.id}): Toàn bộ điều kiện bắt buộc đã được xác minh!`
            : `Chưa thể nộp hồ sơ (${tender.id}): Còn ${openBlockers} điều kiện bắt buộc chưa xác minh${tender.trapCount > 0 ? ` & ${tender.trapCount} tiêu chí chờ Pháp chế làm rõ` : ''}`}
        </div>
        <div style="font-size:0.875rem;">
          ${isReadyToExport
            ? 'Tất cả điều kiện chặn (bảo lãnh, Webform↔PDF, hợp đồng NL-03, nhân sự, tài liệu kỹ thuật) đã hoàn tất cho gói này.'
            : `Hệ thống phát hiện ${validContractCount < 2 ? `NL-03 mới đạt ${validContractCount}/2 hợp đồng trong khung 36 tháng, ` : ''}còn ${openBlockers} mục bắt buộc chưa đóng trong Giả lập Tổ Chấm thầu (${LEGAL_VERSION_NOTE}).`}
        </div>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        ${tender.hasClarificationLetter ? '<button class="btn btn-secondary btn-sm" data-action="open-letter">Mở Dự thảo Công văn Làm rõ</button>' : ''}
        <button class="btn btn-primary btn-sm" data-action="go-audit">Mở Giả lập Tổ Chấm thầu →</button>
      </div>
    </section>

    <section class="grid-2">
      <article class="card">
        <div class="card-header">
          <div>
            <h1 class="card-title">Đánh giá Năng lực Đáp ứng (Go/No-Go Matrix)</h1>
            <div class="card-subtitle">Gói ${tender.id} · Mốc 36 tháng: ${tender.cutoff36m} – ${tender.closingDate} · Ngưỡng NL-03 ≥ ${minValLabel} Tỷ</div>
          </div>
          ${validContractCount < 2
            ? '<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Nạp HĐ 09/2024 (15/05/2024)</button>'
            : `<span class="badge badge-success">NL-03: ${validContractCount}/2 Hợp đồng Đạt</span>`}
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
            <div class="evidence-box"><strong>Hạ tầng &amp; Dữ liệu cá nhân:</strong><br/>${state.cloud === 'vnpt' ? 'VNPT Cloud Private Region (ISO 27001 · ATTT Cấp 3)' : 'AWS Private VPC — G-AsiaPacific'}<br/><span style="font-size:0.75rem; color:var(--color-text-muted);">${PRIVACY_LEGAL_NOTE}</span></div>
            <div class="evidence-box"><strong>Quy tắc Đấu thầu:</strong><br/>${LEGAL_VERSION_NOTE}</div>
          </div>
        </article>
      </div>
    </section>
  `;
}
