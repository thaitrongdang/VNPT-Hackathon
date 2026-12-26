import { LEGAL_VERSION_NOTE, PRIVACY_LEGAL_NOTE, ROLES } from '../data.js';
import { icon } from '../ui.js';

function fitGauge(score) {
  // 100 notches along a 270° dial. Each mark represents one point.
  const marks = Array.from({length:100}, (_, i) => {
    const rotation = -135 + (270 * i / 99);
    return `<path d="M0 -144v${i % 5 === 0 ? 22 : 16}" transform="rotate(${rotation})"
      stroke="${i < score ? 'currentColor' : '#40404c'}"/>`;
  }).join('');
  return `<div class="dial" role="img" aria-label="Độ phù hợp ${score} trên 100, đề xuất tham gia">
    <svg viewBox="-170 -170 340 340" fill="none" aria-hidden="true">
      <defs>
        <linearGradient id="beam" x1="0" y1="1" x2="1" y2="0">
          <stop stop-color="#5261ff"/><stop offset=".6" stop-color="#879dff"/><stop offset="1" stop-color="#b3bbff"/>
        </linearGradient>
      </defs>
      <circle r="158" stroke="#8589bd" stroke-opacity=".43" stroke-dasharray="1 6"/>
      <path d="M-78 78a110.3 110.3 0 1 1 156 0" stroke="#ffffff24" />
      <g stroke-width="3.8" class="ticks">${marks}</g>
      <path d="M-83.44 83.44a118 118 0 1 1 166.88 0" stroke="url(#beam)" stroke-width="2" pathLength="100" stroke-dasharray="${score} 100"/>
      <g transform="rotate(${-135 + 2.7 * score})"><circle cy="-118" r="7" fill="#8799ff" opacity=".32"/><circle cy="-118" r="3.5" fill="white"/></g>
    </svg>
    <div class="dial-value"><span>Độ phù hợp</span><b>${score}<small>/100</small></b></div>
    <div class="dial-label">${icon('check',16)} Đề xuất tham gia</div>
  </div>`;
}

function tasks(state) {
  const tender = state.getActiveTender();
  const local = state.getTenderState();
  const flags = local.flags;
  const count = state.getValidContractsForTender().length;
  const spec = tender.auditSpec;
  const priceOK = flags['RED-01B'].resolved;
  const bondOK = flags['RED-01'].resolved;
  const isDN = tender.id === 'IB2500489210-00';
  const pending = local.kt14Status === 'pending_review';
  const need = [
    !bondOK && `Bảo lãnh thiếu ${spec.bondReqDays - spec.bondReadDays} ngày`,
    !priceOK && `Giá lệch ${parseInt(spec.priceGap, 10)} triệu đồng`
  ].filter(Boolean).join(' · ');

  return [
    ['contract', 'Hợp đồng tương tự', 'NL-03', count >= 2,
      `Đạt ${count}/2 hợp đồng từ ${String(tender.nl03MinBillion).replace('.',',')} tỷ đồng trong 36 tháng`,
      local.standbyContractAdded ? 'Xem hợp đồng' : 'Thêm HĐ 09/2024',
      local.standbyContractAdded ? 'go-vault' : 'add-valid-contract'],
    ['shield', 'Bảo lãnh và giá dự thầu', 'PL-01', bondOK && priceOK,
      need || 'Bảo lãnh đủ hạn và giá đã khớp', 'Đối chiếu', 'go-audit', 'bond'],
    ['people', 'Nhân sự chủ chốt', 'NS-02', flags['RED-02'].resolved,
      flags['RED-02'].resolved ? spec.staffResolvedTitle.replace('[ĐÃ ĐÓNG] ', '') : 'Kiến trúc sư trưởng trùng lịch với dự án khác',
      'Phân công', 'go-audit', 'staff'],
    ['layers', 'Minh chứng kỹ thuật', isDN ? 'KT-14' : 'YT-09', flags['RED-03'].resolved,
      flags['RED-03'].resolved ? `Đủ ${tender.totalTechItems} tài liệu` : pending ? 'Chờ đối chiếu tài liệu đã chọn' :
      `Thiếu ${isDN ? 'tài liệu HSM' : 'chứng nhận HL7 FHIR R4'} · Đã có ${tender.totalTechItems-1}/${tender.totalTechItems} nguồn`,
      'Mở bản thảo', 'go-drafting', isDN ? 'KT-14' : 'YT-09'],
    ['shield', 'Tư cách hợp lệ', 'Pháp lý', true, 'Hạch toán độc lập và không nợ thuế'],
    ['money', 'Năng lực tài chính', 'Tài chính', true, 'Doanh thu bình quân 142 tỷ đồng mỗi năm trong ba năm gần nhất']
  ];
}

function details(state) {
  const tender = state.getActiveTender();
  const role = ROLES[state.role];
  const canWrite = tender.hasClarificationLetter;
  const flag = state.getTenderState().flags;
  const stats = [
    ['Tư cách hợp lệ',100], ['Tài chính',95], ['Kinh nghiệm',state.getValidContractsForTender().length >= 2 ? 95 : 55],
    ['Nhân sự', flag['RED-02'].resolved ? 96 : 78], ['Kỹ thuật', flag['RED-03'].resolved ? 96 : 82]
  ];
  const lines = [
    ['Tên đầy đủ', tender.name], ['Bên mời thầu', tender.investor], ['Hình thức', tender.method],
    ['Hồ sơ mời thầu', `${tender.sourcePages} trang · ${tender.scannedAppendices} trang quét`],
    ['Hạn làm rõ', tender.clarificationDeadline], ['Đóng thầu', tender.deadline],
    ['Vai trò', role.label], ['Căn cứ', LEGAL_VERSION_NOTE], ['Dữ liệu cá nhân', PRIVACY_LEGAL_NOTE]
  ];
  return `<div class="more-info">
    <details id="assessment">
      <summary>${icon('layers')} Đánh giá năng lực <span class="disclosure">${icon('down')}</span></summary>
      ${stats.map(([label, val])=>`<div class="capability"><span>${label}</span><div class="meter"><i style="width:${val}%"></i></div><b>${val}</b></div>`).join('')}
      <button class="btn btn-secondary btn-sm" data-action="${role.primaryTarget === 'open-letter' && !canWrite ? 'go-audit' : role.primaryTarget}">${role.primaryTarget === 'open-letter' && !canWrite ? 'Kiểm tra hồ sơ' : role.primaryAction}</button>
    </details>
    <details id="profile">
      <summary>${icon('folder')} Thông tin gói thầu <span class="disclosure">${icon('down')}</span></summary>
      <dl>${lines.map(([key,val])=>`<div><dt>${key}</dt><dd>${val}</dd></div>`).join('')}</dl>
    </details>
  </div>`;
}

export function renderOverview(state) {
  const tender = state.getActiveTender();
  const dn = tender.id === 'IB2500489210-00';
  const left = state.getOpenBlockerCount();
  const showAll = !left || state.overviewFilter === 'all';
  const visible = tasks(state).filter(row => showAll || !row[3]);
  const rows = visible.map(([symbol, title, id, done, note, label, action, target]) =>
    `<div class="action-row ${done ? 'done' : ''}">
      <span class="symbol">${icon(done ? 'check' : symbol, 23)}</span>
      <div class="action-body">
        <strong>${title}</strong><span class="code-id">${id}</span><p>${note}</p>
      </div>
      ${done ? `<span class="done-label">${icon('check')} Đã đạt</span>` :
        `<button class="btn btn-secondary btn-sm" data-action="${action}" ${target ? `data-check="${target}"` : ''}>${label} ${icon(action === 'add-valid-contract' ? 'plus' : 'right',16)}</button>`}
    </div>`).join('');
  return `<section class="hero">
    <div class="hero-copy">
      <h1 class="${dn ? '' : 'long-title'}">${dn ? 'Nền tảng dữ liệu' : 'Kho dữ liệu y tế'}<br><span>${dn ? 'và đám mây lai' : 'và cổng bệnh nhân'}</span></h1>
      <div class="hero-meta">
        <span class="kpi-card">${icon('money',20)} ${tender.budgetShort.replace('Tỷ','tỷ')}</span>
        <span class="kpi-card">${icon('calendar',19)} Đóng thầu ${tender.closingDate}</span>
      </div>
      <div class="hero-actions">
        <button class="btn btn-primary" data-action="go-audit">${left ? 'Kiểm tra hồ sơ' : 'Đến bước xuất'} ${icon('arrow',19)}</button>
        <button class="btn btn-secondary" data-action="open-summary">${icon('sound',20)} Tóm tắt</button>
      </div>
    </div>
    <div class="hero-art kpi-card">${fitGauge(tender.goNoGoScore)}</div>
  </section>
  <section class="paper worklist" aria-labelledby="todoTitle">
    <div class="block-head">
      <h2 id="todoTitle">${left ? (showAll ? 'Tất cả điều kiện' : 'Việc cần xử lý') : 'Đủ điều kiện xuất'} <span class="kpi-card">${left ? visible.length : icon('check')}</span></h2>
      ${left ? `<div class="filter-group" aria-label="Lọc điều kiện bắt buộc">
        <button data-action="overview-filter" data-filter="todo" aria-pressed="${!showAll}">Chưa xong</button>
        <button data-action="overview-filter" data-filter="all" aria-pressed="${showAll}">Tất cả</button>
      </div>` : `<button class="btn btn-primary" data-action="export-ready">${icon('download')} Xuất báo cáo</button>`}
    </div>
    ${rows}
  </section>
  ${tender.hasClarificationLetter ? `<section class="legal-line">
    ${icon('send',21)} <span><b>${tender.trapCount} điều khoản cần làm rõ</b> · Trước ${tender.clarificationDeadline.split(' ')[0]}</span>
    <button class="btn btn-secondary btn-sm" data-action="open-letter">Xem công văn ${icon('arrow',16)}</button>
  </section>` : ''}
  ${details(state)}`;
}
