import { LEGAL_VERSION_NOTE, PRIVACY_LEGAL_NOTE, ROLES } from '../data.js';
import { ICON_PAUSE, ICON_PLAY } from '../icons.js?v=7.0';

function fmtTime(sec) {
  const m = String(Math.floor(sec / 60)).padStart(2, '0');
  const s = String(sec % 60).padStart(2, '0');
  return `${m}:${s}`;
}

function cleanStatusTitle(str) {
  return String(str || '').replace(/^\[ĐÃ ĐÓNG\]\s*/i, '');
}

export function renderOverview(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const role = ROLES[state.role];
  const openBlockers = state.getOpenBlockerCount();
  const reviewScore = state.getReviewScore();
  const isReadyToExport = openBlockers === 0;

  const validContractCount = state.getValidContractsForTender().length;
  const minValLabel = String(tender.nl03MinBillion).replace('.', ',');
  const techDoneCount = tState.flags['RED-03'].resolved ? tender.totalTechItems : tender.totalTechItems - 1;

  const fitBreakdown = [
    {
      label: 'Tư cách hợp lệ & Pháp lý nhà thầu',
      score: 100,
      ok: true,
      note: 'Đáp ứng Điều 5 Luật Đấu thầu 22/2023/QH15, không nợ thuế, hạch toán độc lập.',
      actionHtml: '<span class="status-inline"><span class="status-dot dot-ok"></span><span>Đạt</span></span>'
    },
    {
      label: 'Năng lực tài chính (3 năm gần nhất)',
      score: 95,
      ok: true,
      note: 'Doanh thu bình quân 142 tỷ VNĐ/năm (Báo cáo tài chính kiểm toán đã đối chiếu).',
      actionHtml: '<span class="status-inline"><span class="status-dot dot-ok"></span><span>Đạt</span></span>'
    },
    {
      label: `Hợp đồng tương tự ≥ ${minValLabel} tỷ (36 tháng từ ${tender.cutoff36m})`,
      score: validContractCount >= 2 ? 95 : 55,
      ok: validContractCount >= 2,
      note: validContractCount >= 2
        ? `Đạt ${validContractCount}/2 hợp đồng hợp lệ trong khung ${tender.cutoff36m} – ${tender.closingDate}.`
        : `Mới đạt ${validContractCount}/2 hợp đồng (HĐ 08/2023 nghiệm thu 22/09/2023 bị loại do ngoài mốc 36 tháng).`,
      actionHtml: validContractCount >= 2
        ? '<button class="btn btn-ghost btn-sm" type="button" data-action="go-vault">Xem hợp đồng</button>'
        : '<button class="btn btn-secondary btn-sm" type="button" data-action="add-valid-contract">Chọn HĐ 09/2024</button>'
    },
    {
      label: 'Nhân sự chủ chốt (Kiến trúc sư trưởng)',
      score: tState.flags['RED-02'].resolved ? 96 : 78,
      ok: tState.flags['RED-02'].resolved,
      note: tState.flags['RED-02'].resolved
        ? cleanStatusTitle(tender.auditSpec.staffResolvedTitle)
        : tender.auditSpec.staffConflictTitle,
      actionHtml: tState.flags['RED-02'].resolved
        ? '<span class="status-inline"><span class="status-dot dot-ok"></span><span>Đã bố trí</span></span>'
        : '<button class="btn btn-secondary btn-sm" type="button" data-action="go-audit">Đổi nhân sự</button>'
    },
    {
      label: 'Tài liệu chứng minh kỹ thuật (Citation Lock)',
      score: tState.flags['RED-03'].resolved ? 96 : 82,
      ok: tState.flags['RED-03'].resolved,
      note: tState.flags['RED-03'].resolved
        ? `Đủ ${tender.totalTechItems}/${tender.totalTechItems} hạng mục kỹ thuật có trích dẫn trang nguồn.`
        : `Đã đối chiếu ${techDoneCount}/${tender.totalTechItems} mục; còn 1 mục đang khóa chờ đính kèm datasheet gốc.`,
      actionHtml: tState.flags['RED-03'].resolved
        ? '<button class="btn btn-ghost btn-sm" type="button" data-action="go-drafting">Xem bản thảo</button>'
        : '<button class="btn btn-secondary btn-sm" type="button" data-action="go-drafting">Đính kèm tài liệu</button>'
    }
  ];

  const fitRows = fitBreakdown.map(item => `
    <tr>
      <td>
        <div class="row-title">${item.label}</div>
        <div class="row-sub">${item.note}</div>
      </td>
      <td style="width:108px;">
        <div style="display:flex; flex-direction:column; gap:5px;">
          <span class="num" style="font-size:var(--fs-xs); font-weight:600; color:${item.ok ? 'var(--text-primary)' : 'var(--status-err)'};">${item.score}<span style="font-weight:400; color:var(--text-muted);">/100</span></span>
          <div class="progress-track">
            <div class="progress-fill ${item.ok ? 'success' : 'danger'}" style="width:${item.score}%"></div>
          </div>
        </div>
      </td>
      <td class="num-col" style="white-space:nowrap;">${item.actionHtml}</td>
    </tr>
  `).join('');

  const waveHeights = [35, 60, 85, 50, 95, 70, 40, 80, 100, 65, 55, 90, 45, 75, 60, 85, 50, 40];
  const activeBars = Math.min(waveHeights.length, Math.floor((state.voiceElapsedSec / 90) * waveHeights.length) + (state.voiceBriefPlaying ? 1 : 0));
  const waveBars = waveHeights.map((h, i) => `
    <div class="wave-bar ${state.voiceBriefPlaying && i < activeBars ? 'active' : ''}" style="height:${h}%"></div>
  `).join('');

  const smartUxTarget = (role.primaryTarget === 'open-letter' && !tender.hasClarificationLetter) ? 'go-audit' : role.primaryTarget;
  const smartUxAction = (role.primaryTarget === 'open-letter' && !tender.hasClarificationLetter) ? 'Mở Kiểm tra trước nộp' : role.primaryAction;

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">${tender.shortName}</h1>
        <div class="page-meta">
          <span class="meta-item">Mã TBMT <span class="code-id" style="color:var(--text-primary);">${tender.id}</span></span>
          <span class="meta-item">${tender.investor}</span>
          <span class="meta-item num">${tender.sourcePages} trang E-HSMT (${tender.scannedAppendices} trang scan)</span>
        </div>
      </div>
      <div class="page-actions">
        <button class="btn btn-secondary" type="button" data-action="go-shredder">Rà soát E-HSMT</button>
        <button class="btn btn-primary" type="button" data-action="go-audit">
          ${isReadyToExport ? 'Kiểm tra & Xuất hồ sơ' : `Xử lý ${openBlockers} lỗi chặn`}
        </button>
      </div>
    </div>

    <section class="summary-strip" aria-label="Chỉ số tổng quan hồ sơ">
      <article class="kpi-card">
        <div class="kpi-label">
          <span>Điểm phù hợp</span>
          <span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đề xuất dự thầu</span></span>
        </div>
        <div class="kpi-value">${tender.goNoGoScore}<span class="kpi-unit">/100</span></div>
        <div class="kpi-meta">Giá gói ${tender.budgetShort}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label">
          <span>Độ sẵn sàng nộp thầu</span>
          <span class="status-inline">
            <span class="status-dot ${isReadyToExport ? 'dot-ok' : 'dot-err'}"></span>
            <span class="${isReadyToExport ? 'text-ok' : 'text-err'}">${isReadyToExport ? 'Đạt' : `Còn ${openBlockers} chặn`}</span>
          </span>
        </div>
        <div class="kpi-value">${reviewScore}<span class="kpi-unit">%</span></div>
        <div class="kpi-meta">Đóng thầu ${tender.deadline}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label">
          <span>Điều khoản cần làm rõ</span>
          <span class="status-inline">
            <span class="status-dot ${tender.trapCount > 0 ? 'dot-warn' : 'dot-ok'}"></span>
            <span>${tender.trapCount > 0 ? 'Chờ Pháp chế' : 'Không có'}</span>
          </span>
        </div>
        <div class="kpi-value">${tender.trapCount}</div>
        <div class="kpi-meta">Hạn làm rõ ${tender.clarificationDeadline.split(' (')[0]}</div>
      </article>

      <article class="kpi-card">
        <div class="kpi-label">
          <span>Tài liệu chứng minh</span>
          <span class="status-inline"><span class="status-dot ${tState.flags['RED-03'].resolved ? 'dot-ok' : 'dot-warn'}"></span><span>Citation Lock</span></span>
        </div>
        <div class="kpi-value">${techDoneCount}<span class="kpi-unit">/${tender.totalTechItems}</span></div>
        <div class="kpi-meta">${tState.flags['RED-03'].resolved ? 'Đã đính kèm đủ nguồn' : 'Thiếu 1 tài liệu gốc'}</div>
      </article>
    </section>

    <section class="alert ${isReadyToExport ? 'alert-success' : 'alert-warning'}" role="alert">
      <div class="prose-measure" style="flex:1; min-width:240px; max-width:78ch;">
        <strong>${isReadyToExport
          ? `Hồ sơ ${tender.id} đã vượt qua toàn bộ kiểm tra bắt buộc:`
          : `Hồ sơ ${tender.id} đang khóa xuất (${openBlockers} điều kiện tiên quyết chưa đạt):`}</strong>
        <span style="color:var(--text-secondary);">
          ${isReadyToExport
            ? ' Bảo lãnh dự thầu, giá dự thầu Webform và PDF, hợp đồng NL-03, nhân sự chủ chốt và tài liệu kỹ thuật đã hợp lệ.'
            : ` Cần rà soát lại thời hạn bảo lãnh, chênh lệch giá giữa Webform và PDF${validContractCount < 2 ? `, bổ sung hợp đồng NL-03 (${validContractCount}/2)` : ''} cùng tài liệu kỹ thuật trước giờ đóng thầu.`}
        </span>
      </div>
      <div style="display:flex; gap:8px; flex-wrap:wrap;">
        ${tender.hasClarificationLetter ? '<button class="btn btn-secondary btn-sm" type="button" data-action="open-letter">Xem công văn làm rõ</button>' : ''}
        <button class="btn btn-secondary btn-sm" type="button" data-action="go-audit">Mở bảng kiểm tra</button>
      </div>
    </section>

    <div class="overview-grid">
      <!-- Left Main Table: 5 Eligibility Conditions -->
      <section class="panel">
        <div class="panel-header">
          <div>
            <h2 class="panel-title">Đối chiếu 5 nhóm điều kiện năng lực &amp; kỹ thuật</h2>
            <div class="panel-sub num">Khung tính hợp đồng tương tự 36 tháng: ${tender.cutoff36m} – ${tender.closingDate}</div>
          </div>
          <button class="btn btn-secondary btn-sm" type="button" data-action="go-shredder">Chi tiết điều khoản</button>
        </div>
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Nhóm điều kiện &amp; Kết quả đối chiếu</th>
                <th>Mức đáp ứng</th>
                <th class="num-col">Thao tác</th>
              </tr>
            </thead>
            <tbody>${fitRows}</tbody>
          </table>
        </div>
      </section>

      <!-- Right Sidebar Stack: Audio Briefing + Properties -->
      <div style="display:flex; flex-direction:column; gap:var(--s-4);">
        <section class="panel-dark" aria-label="Bản tin tóm tắt bằng giọng nói">
          <div class="panel-header">
            <div>
              <h2 class="panel-title">Tóm tắt điều hành (SmartVoice)</h2>
              <div class="panel-sub">Bản đọc 90 giây tổng hợp rủi ro và điểm nghẽn</div>
            </div>
            <span class="num" id="voiceTimer" style="font-size:var(--fs-xs); color:var(--ld-lime); font-weight:600;">${fmtTime(state.voiceElapsedSec)} / 01:30</span>
          </div>
          <div class="panel-body" style="display:flex; flex-direction:column; gap:var(--s-3);">
            <div class="voice-player">
              <button class="btn btn-primary btn-sm" type="button" data-action="toggle-voice">
                ${state.voiceBriefPlaying ? `${ICON_PAUSE}<span>Tạm dừng</span>` : `${ICON_PLAY}<span>Nghe 90s</span>`}
              </button>
              <div class="waveform" aria-hidden="true">${waveBars}</div>
            </div>
            <p class="prose-measure" style="font-size:var(--fs-sm); color:#d1d5db;">
              ${tender.audioSummary}
            </p>
          </div>
        </section>

        <section class="panel" aria-label="Thông tin hồ sơ và cấu hình tuân thủ">
          <div class="panel-header">
            <div>
              <h2 class="panel-title">Thông tin hồ sơ &amp; Tuân thủ</h2>
            </div>
            <button class="btn btn-ghost btn-sm" type="button" data-action="${smartUxTarget}">${smartUxAction}</button>
          </div>
          <div class="panel-body" style="padding-top:6px; padding-bottom:6px;">
            <div class="prop-list">
              <div class="prop-row">
                <span class="prop-key">Hình thức lựa chọn</span>
                <span class="prop-val">${tender.method}</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Giá gói thầu</span>
                <span class="prop-val num">${tender.budgetVnd}</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Ngưỡng HĐ tương tự (NL-03)</span>
                <span class="prop-val num">≥ ${minValLabel} tỷ (${validContractCount}/2 HĐ)</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Vai trò đang xem</span>
                <span class="prop-val">${role.label}</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Hạ tầng dữ liệu</span>
                <span class="prop-val">${state.cloud === 'vnpt' ? 'VNPT Cloud (ATTT Cấp 3)' : 'AWS Private VPC (GAPV)'}</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Khung pháp lý</span>
                <span class="prop-val" style="font-weight:400; color:var(--text-secondary); max-width:235px;">${LEGAL_VERSION_NOTE}</span>
              </div>
              <div class="prop-row">
                <span class="prop-key">Dữ liệu cá nhân</span>
                <span class="prop-val" style="font-weight:400; color:var(--text-secondary); max-width:235px;">${PRIVACY_LEGAL_NOTE}</span>
              </div>
            </div>
          </div>
        </section>
      </div>
    </div>
  `;
}
