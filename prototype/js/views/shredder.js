import { ADDENDUM_DIFF, LEGAL_VERSION_NOTE, WAR_ROOM_TRANSCRIPT } from '../data.js';
import { ICON_DIFF, ICON_FILE, ICON_LOCK, ICON_SEARCH } from '../icons.js';
import { escapeHtml, icon } from '../ui.js';

const names = {
  'PL-01': 'Bảo lãnh và giá dự thầu',
  'KT-07': 'Xuất xứ thiết bị tường lửa',
  'NS-02': 'Kiến trúc sư trưởng',
  'KT-11': 'Cam kết dịch vụ đám mây',
  'KT-14': 'Bảo mật phần cứng HSM',
  'YT-09': 'Liên thông dữ liệu y tế',
  'NL-03': 'Hợp đồng tương tự',
  'NS-06': 'BHXH và chứng chỉ kỹ sư'
};

function statusText(req, tenderState) {
  if (req.isTrap) return 'Cần làm rõ';
  if (req.needsAddendumRecheck) return 'Kiểm lại v1.1';
  if (req.resolved) return 'Đã xác minh';
  if (req.linkedFlags.includes('RED-03') && tenderState.kt14Status === 'pending_review') return 'Chờ OCR';
  if (req.id === 'NS-02') return 'Trùng lịch';
  return 'Chưa đạt';
}

function reviewAction(req, tender) {
  if (req.isTrap && tender.hasClarificationLetter) return ['open-letter', 'Xem dự thảo công văn'];
  if (req.needsAddendumRecheck) return ['verify-kt11-addendum', 'Xác nhận SLA 99,98%'];
  if (req.id === 'NL-03' && !req.resolved) return ['add-valid-contract', 'Bổ sung HĐ 09/2024'];
  if (!req.resolved && !req.linkedFlags.includes('RED-03')) return ['go-audit', 'Xử lý trong bảng kiểm'];
  return ['go-drafting', req.resolved ? 'Mở bản thảo' : 'Bổ sung tài liệu'];
}

function comparison() {
  const { versionFrom, versionTo, changes, affectedCount, totalReqs, preservedCount } = ADDENDUM_DIFF;
  return `
    <section class="editor-diff" aria-label="So sánh phụ lục">
      <div class="editor-line">
        <h2>${affectedCount}/${totalReqs} điều khoản thay đổi</h2>
        <span>${preservedCount} điều khoản giữ nguyên</span>
      </div>
      <div class="editor-revisions">
        ${changes.map(change => `
          <article>
            <h3><span class="code-id">${change.reqId}</span> ${change.changeType}</h3>
            <p><del>${change.before}</del></p>
            <p>${change.after}</p>
            <details>
              <summary>${change.owner} · Hạn ${change.due} <span class="disclosure">${icon('down')}</span></summary>
              <p>${change.evidenceToRecheck.replace(/->/g, '→')}</p>
            </details>
          </article>`).join('')}
      </div>
      <small>${versionFrom} → ${versionTo}</small>
    </section>`;
}

function matchText(req, tender, tState) {
  if (req.resolved && !req.needsAddendumRecheck) return req.vaultMatchResolved;
  if (req.id === 'PL-01') {
    const { bondFixedDays, bondReqDays, bondReadDays, webformPrice, pdfPrice, priceGap } = tender.auditSpec;
    const bond = tState.flags['RED-01'].resolved
      ? `Bảo lãnh đã đủ thời hạn (${bondFixedDays} ngày).`
      : `Bảo lãnh còn thiếu ${bondReqDays - bondReadDays} ngày (${bondReadDays}/${bondReqDays} ngày).`;
    const price = tState.flags['RED-01B'].resolved
      ? `Giá trên Webform và PDF đã khớp ở mức ${webformPrice}.`
      : `Giá trên Webform (${webformPrice}) và PDF (${pdfPrice}) lệch ${priceGap}.`;
    return `${bond} ${price}`;
  }
  if (req.linkedFlags.includes('RED-03') && tState.kt14Status === 'pending_review') {
    return 'Đã chọn tệp. Cần kỹ sư đối chiếu nội dung sau khi nhận dạng văn bản.';
  }
  return req.vaultMatchUnresolved.replace(/^\[MISSING EVIDENCE\]\s*/i, '').replace(/->/g, '→');
}

function detail(req, tender, tState) {
  const [action, label] = reviewAction(req, tender);
  const locked = req.linkedFlags.includes('RED-03') && !req.resolved;
  const kind = req.isTrap ? 'Cần pháp chế rà soát' : req.tier === 'pass_fail' ? 'Bắt buộc' : 'Chấm điểm kỹ thuật';
  return `
    <article class="editor-paper editor-detail" aria-live="polite" id="requirementDetail">
      <div class="editor-line">
        <span class="editor-kicker">${kind}</span>
        <span class="editor-ocr num">OCR ${req.ocrConfidence}</span>
      </div>
      <h2><span class="code-id">${req.id}</span> ${names[req.id] || req.category}</h2>
      <blockquote>${req.title}</blockquote>
      <div class="editor-location">${req.sourceLoc}</div>
      <div class="editor-finding">
        <h3>Kết quả đối chiếu</h3>
        <p>${matchText(req, tender, tState)}</p>
        ${locked
          ? `<span class="editor-locked">${ICON_LOCK} Bản thảo đang khóa</span>`
          : `<button class="citation-tag" type="button" data-action="inspect-citation" data-citation="${req.citation}">${ICON_FILE}<span>${req.citation}</span></button>`}
      </div>
      <div class="editor-line editor-next">
        <button class="btn btn-primary" type="button" data-action="${action}" data-check="${req.id === 'PL-01' ? 'bond' : req.id === 'NS-02' ? 'staff' : req.id}">${label} ${icon('arrow')}</button>
        <a href="#requirementList" class="editor-back">Về danh sách</a>
      </div>
      <details>
        <summary>Căn cứ và quy tắc kiểm tra <span class="disclosure">${icon('down')}</span></summary>
        <p>${req.legalRef}</p>
        <small>${LEGAL_VERSION_NOTE}</small>
      </details>
    </article>`;
}

export function renderShredder(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const reqs = state.getRequirements();
  const query = state.shredderSearch.trim().toLowerCase();
  const filters = [
    ['all', 'Tất cả', () => true],
    ['pass_fail', 'Bắt buộc', r => r.tier === 'pass_fail'],
    ['missing', 'Chưa đạt', r => !r.resolved],
    ['trap', 'Cần làm rõ', r => r.isTrap]
  ];
  const active = filters.find(([id]) => id === tState.shredderFilter) || filters[0];
  const filtered = reqs.filter(active[2]).filter(r =>
    [r.id, names[r.id], r.title, r.category, r.sourceLoc].join(' ').toLowerCase().includes(query)
  );
  const selected = filtered.find(r => r.id === tState.selectedReqId) || filtered[0];
  const rows = filtered.map(req => {
    const current = req === selected;
    const task = tState.warRoomSynced && tender.hasAddendum
      ? WAR_ROOM_TRANSCRIPT.actionItems.find(item => item.reqId === req.id)
      : null;
    return `
      <tr data-select-req="${req.id}" tabindex="0" role="button" aria-pressed="${current}"
          aria-controls="requirementDetail" aria-label="${req.id} · ${names[req.id] || req.category} · ${statusText(req, tState)}">
        <td>
          <div class="editor-line">
            <span class="code-id">${req.id}</span>
            <span class="editor-status">${statusText(req, tState)}</span>
          </div>
          <div class="editor-clause">${names[req.id] || req.category}</div>
          ${task ? `<small>${task.owner} · ${tState.checkedActions[task.id] ? 'Đã xong' : 'Hạn ' + task.due}</small>` : ''}
        </td>
      </tr>`;
  }).join('');

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Rà soát điều khoản</h1>
      </div>
      <div class="page-actions">
        ${tender.hasAddendum ? `
          <button class="btn btn-secondary" type="button" data-action="toggle-addendum" aria-expanded="${tState.showAddendumDiff}">
            ${ICON_DIFF} ${tState.showAddendumDiff ? 'Đóng so sánh' : 'So sánh phụ lục'}
          </button>` : ''}
        ${tender.hasClarificationLetter
          ? `<button class="btn btn-secondary" type="button" data-action="open-letter">${ICON_FILE} Công văn làm rõ</button>`
          : '<button class="btn btn-secondary" type="button" data-action="go-drafting">Mở bản thảo</button>'}
      </div>
    </div>
    ${tender.hasAddendum && tState.showAddendumDiff ? comparison() : ''}
    <div class="toolbar-row" id="requirementList">
      <div class="search-field">
        ${ICON_SEARCH}
        <input type="search" class="search-input" data-search="shredder"
               value="${escapeHtml(state.shredderSearch)}"
               placeholder="Tìm mã, nội dung, trang…" aria-label="Tìm điều khoản E-HSMT" />
      </div>
      <div class="tab-bar" role="tablist" aria-label="Lọc điều khoản">
        ${filters.map(([id, label, test]) => `
          <button class="tab-btn" type="button" role="tab" aria-selected="${active[0] === id}" data-filter-req="${id}">
            ${label} (${reqs.filter(test).length})
          </button>`).join('')}
      </div>
    </div>
    ${selected ? `
      <section class="editor-grid editor-review" aria-label="Đối chiếu điều khoản">
        <div class="editor-list">
          <table>
            <thead class="sr-only"><tr><th>Điều khoản</th></tr></thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
        ${detail(selected, tender, tState)}
      </section>` : `
      <div class="editor-empty" role="status">
        <h2>Không có điều khoản phù hợp</h2>
        <p>${query ? 'Thử tìm theo mã điều khoản hoặc số trang.' : 'Chọn bộ lọc khác để xem thêm điều khoản.'}</p>
      </div>`}
  `;
}
