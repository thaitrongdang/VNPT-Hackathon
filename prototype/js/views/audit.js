import { escapeHtml, icon } from '../ui.js';

function checkRow({target, symbol, title, note, done, action, info}) {
  return `<div class="action-row${done ? ' done' : ''}" id="${target}">
    <span class="symbol">${icon(done ? 'check' : symbol, 22)}</span>
    <div class="action-body">
      <strong>${title}</strong><p>${note}</p>
      ${info ? `<details id="source-${target}"><summary>Chi tiết ${icon('down',14)}</summary><p>${info}</p></details>` : ''}
    </div>
    ${done ? `<span class="done-label">${icon('check')} Đã đạt</span>` : action}
  </div>`;
}

function fix(id, label) {
  return `<button class="btn btn-secondary btn-sm" data-action="fix-flag" data-flag-id="${id}">${label} ${icon('arrow',16)}</button>`;
}

export function renderAudit(state) {
  const t = state.getActiveTender();
  const s = t.auditSpec;
  const local = state.getTenderState();
  const ok = id => local.flags[id].resolved;
  const bond = ok('RED-01'), price = ok('RED-01B'), staff = ok('RED-02'), tech = ok('RED-03');
  const count = state.getValidContractsForTender().length;
  const contract = count >= 2;
  const pending = local.kt14Status === 'pending_review';
  const score = state.getReviewScore();
  const blocked = state.getOpenBlockerCount();
  const passed = [bond, price, contract, staff, tech].filter(Boolean).length;
  const staffName = t.id === 'IB2500489210-00' ? 'Phạm Q. B.' : 'Trần Q. T.';
  return `<div class="page-bar">
    <h1 class="page-title">Kiểm tra trước nộp</h1>
    <div class="page-actions">
      <button class="btn btn-secondary" data-action="reset-audit">${icon('refresh')} Đặt lại</button>
      ${blocked
        ? `<button class="btn btn-primary" data-action="fix-all-flags">${icon('layers')} Mô phỏng xử lý tất cả</button>`
        : `<button class="btn btn-primary" data-action="export-ready">${icon('download')} Xuất báo cáo JSON</button>`}
    </div>
  </div>
  <section class="review-progress slab" aria-label="Kết quả kiểm tra">
    <div><span>Điểm rà soát</span><b>${score}%</b></div>
    <div class="progress-detail">
      <strong>${passed}/5 kiểm tra đã đạt</strong>
      <div class="segments" aria-hidden="true">${Array.from({length:5},(_,i) => `<i class="${i<passed?'complete':''}"></i>`).join('')}</div>
    </div>
    <div class="gate">${icon(blocked ? 'clock' : 'check',23)}
      ${blocked ? `Còn ${blocked} điều kiện bắt buộc` : 'Đã mở khóa xuất báo cáo'}
    </div>
  </section>
  <section class="paper checks">
    <div class="block-head">
      <h2>Điều kiện bắt buộc</h2>
      <span class="num">Hạn nộp · ${t.deadline}</span>
    </div>
    <article class="agent-card" aria-label="Bảo lãnh và giá dự thầu">
      ${checkRow({
        target: 'bond', symbol: 'shield', title: 'Thời hạn bảo lãnh', done: bond,
        note: `${bond ? s.bondFixedDays : s.bondReadDays} ngày · Tối thiểu ${s.bondReqDays} ngày${bond ? '' : ` · Thiếu ${s.bondReqDays - s.bondReadDays} ngày`}`,
        info: `Giá trị ${s.bondAmount}. Bản ban đầu có hiệu lực đến ${s.bondReadUntil}, yêu cầu đến ${s.bondReqUntil}. Nguồn ${s.bondSource}.`,
        action:fix('RED-01', `Cập nhật ${s.bondFixedDays} ngày`)
      })}
      ${checkRow({
        target: 'price', symbol: 'money', title: price ? 'Giá dự thầu đã khớp' : `Giá dự thầu lệch ${s.priceGap}`, done: price,
        note: `Webform ${s.webformPrice} · PDF ${price ? s.webformPrice : s.pdfPrice}`,
        info: `Biểu giá gốc ${s.pdfPrice} · ${s.priceSource}`,
        action:fix('RED-01B','Đồng bộ giá')
      })}
    </article>
    <article class="agent-card" aria-label="Kinh nghiệm và nhân sự">
      ${checkRow({
        target: 'experience', symbol: 'contract', title: 'Hợp đồng tương tự', done:contract,
        note: `${count}/2 hợp đồng từ ${String(t.nl03MinBillion).replace('.',',')} tỷ đồng · Nghiệm thu từ ${t.cutoff36m}`,
        info: `NL-03 · Chỉ tính các hợp đồng đủ giá trị và thời hạn. <button class="inline-action" data-action="go-vault">Xem kho hợp đồng</button>`,
        action: local.standbyContractAdded
          ? '<button class="btn btn-secondary btn-sm" data-action="go-vault">Rà soát hợp đồng</button>'
          : `<button class="btn btn-secondary btn-sm" data-action="add-valid-contract">Thêm HĐ 09/2024 ${icon('plus',16)}</button>`
      })}
      ${checkRow({
        target: 'staff', symbol: 'people', title: 'Kiến trúc sư trưởng', done: staff,
        note: staff ? `Đã phân công ${staffName}` : s.staffConflictTitle,
        info: staff ? s.staffResolvedTitle.replace('[ĐÃ ĐÓNG] ', '') : s.staffConflictDetail,
        action:fix('RED-02',`Chọn ${staffName}`)
      })}
    </article>
    <article class="agent-card" aria-label="Minh chứng kỹ thuật">
      ${checkRow({
        target:'technical', symbol:'layers', title:'Minh chứng kỹ thuật', done:tech,
        note: tech ? s.techSampleFile : pending ? `${escapeHtml(local.kt14FileName)} · Đang chờ đối chiếu` : s.techMissingTitle,
        info:tech
          ? `<button class="inline-action" data-action="inspect-citation" data-citation="${s.techSampleCitation}">${s.techSampleCitation}</button>`
          : `${s.techMissingDetail} <button class="inline-action" data-action="go-drafting">Chọn tài liệu</button>`,
        action:fix('RED-03','Dùng tệp mẫu')
      })}
    </article>
  </section>`;
}
