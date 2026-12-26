import { ADDENDUM_DIFF, LEGAL_VERSION_NOTE, WAR_ROOM_TRANSCRIPT } from '../data.js';
import { ICON_DIFF, ICON_FILE, ICON_LOCK, ICON_SEARCH } from '../icons.js?v=7.0';

function reqStatusInline(req, tState) {
  if (req.isTrap) {
    return '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Cần làm rõ</span></span>';
  }
  if (req.needsAddendumRecheck) {
    return '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Chờ kiểm lại v1.1</span></span>';
  }
  if ((req.id === 'KT-14' || req.id === 'YT-09') && tState.kt14Status === 'pending_review') {
    return '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Chờ OCR</span></span>';
  }
  if (req.resolved) {
    return '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">ĐÃ XÁC MINH</span></span>';
  }
  if (req.id === 'NS-02') {
    return '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Trùng lịch</span></span>';
  }
  return '<span class="status-inline"><span class="status-dot dot-err"></span><span class="text-err">Chưa đạt</span></span>';
}

export function renderShredder(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const reqs = state.getRequirements();
  const query = (state.shredderSearch || '').trim().toLowerCase();

  const filters = [
    { id: 'all', label: `Tất cả (${reqs.length})` },
    { id: 'trap', label: `Hạn chế cạnh tranh (${reqs.filter(r => r.isTrap).length})` },
    { id: 'pass_fail', label: `Tiên quyết (${reqs.filter(r => r.tier === 'pass_fail').length})` },
    { id: 'missing', label: `Chưa hoàn tất (${reqs.filter(r => !r.resolved).length})` }
  ];

  const filtered = reqs.filter(r => {
    if (tState.shredderFilter === 'trap' && !r.isTrap) return false;
    if (tState.shredderFilter === 'pass_fail' && r.tier !== 'pass_fail') return false;
    if (tState.shredderFilter === 'missing' && r.resolved) return false;
    if (!query) return true;
    return (
      r.id.toLowerCase().includes(query) ||
      r.title.toLowerCase().includes(query) ||
      r.category.toLowerCase().includes(query) ||
      r.sourceLoc.toLowerCase().includes(query)
    );
  });

  const selected = filtered.find(r => r.id === tState.selectedReqId) || filtered[0] || reqs[0];
  const detailResolved = selected.resolved && !selected.needsAddendumRecheck;

  const rows = filtered.map(r => {
    const syncedTask = (tState.warRoomSynced && tender.id === 'IB2500489210-00')
      ? WAR_ROOM_TRANSCRIPT.actionItems.find(a => a.reqId === r.id)
      : null;

    return `
      <tr
        class="is-selectable ${selected && selected.id === r.id ? 'is-selected' : ''}"
        data-select-req="${r.id}"
        tabindex="0"
        role="button"
        aria-label="Chọn yêu cầu ${r.id}"
      >
        <td style="padding:13px 16px;">
          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:4px; flex-wrap:wrap;">
            <span class="code-id" style="color:var(--accent-link);">${r.id}</span>
            ${reqStatusInline(r, tState)}
          </div>
          <div class="row-title">${r.title}</div>
          <div class="row-sub num">${r.sourceLoc} · Độ tin cậy OCR ${r.ocrConfidence}</div>
          ${syncedTask ? `<div style="margin-top:5px; font-size:var(--fs-xs); color:var(--accent-link);">Phân công cuộc họp: ${syncedTask.owner} (hạn ${syncedTask.due})</div>` : ''}
        </td>
      </tr>
    `;
  }).join('');

  const addendumPanel = (tender.hasAddendum && tState.showAddendumDiff) ? `
    <section class="panel" aria-label="Bảng so sánh Phụ lục sửa đổi E-HSMT">
      <div class="panel-header">
        <div>
          <h2 class="panel-title">So sánh thay đổi: ${ADDENDUM_DIFF.versionFrom} sang ${ADDENDUM_DIFF.versionTo}</h2>
          <div class="panel-sub num">Khoanh vùng ${ADDENDUM_DIFF.affectedCount}/${ADDENDUM_DIFF.totalReqs} điều khoản thay đổi · Giữ nguyên ${ADDENDUM_DIFF.preservedCount} điều khoản không đổi</div>
        </div>
        <button class="btn btn-ghost btn-sm" type="button" data-action="toggle-addendum">Đóng so sánh</button>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Mã</th>
              <th>Bản gốc v1.0</th>
              <th>Phụ lục sửa đổi v1.1</th>
              <th>Phụ trách &amp; Tài liệu kiểm lại</th>
            </tr>
          </thead>
          <tbody>
            ${ADDENDUM_DIFF.changes.map(ch => `
              <tr>
                <td class="code-id" style="color:var(--accent-link); white-space:nowrap;">${ch.reqId}</td>
                <td style="color:var(--text-muted); text-decoration:line-through;">${ch.before}</td>
                <td class="row-title">${ch.after}</td>
                <td style="font-size:var(--fs-xs); color:var(--text-secondary);">
                  <div class="num"><strong style="font-weight:500;">${ch.owner}</strong> · Hạn ${ch.due}</div>
                  <div class="code-id" style="color:var(--text-muted); margin-top:3px;">${ch.evidenceToRecheck.replace(/->/g, '—')}</div>
                </td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    </section>
  ` : '';

  let detailActionHtml = `<button class="btn btn-secondary btn-sm" type="button" data-action="go-drafting">Mở trình soạn thảo</button>`;
  if (selected.isTrap && tender.hasClarificationLetter) {
    detailActionHtml = `<button class="btn btn-primary btn-sm" type="button" data-action="open-letter">Xem dự thảo Công văn làm rõ</button>`;
  } else if (selected.needsAddendumRecheck) {
    detailActionHtml = `<button class="btn btn-primary btn-sm" type="button" data-action="verify-kt11-addendum">Xác nhận SLA 99,98% (v1.1)</button>`;
  } else if (selected.id === 'NL-03' && !selected.resolved) {
    detailActionHtml = `<button class="btn btn-primary btn-sm" type="button" data-action="add-valid-contract">Bổ sung HĐ 09/2024 (15/05/2024)</button>`;
  } else if (!selected.resolved) {
    detailActionHtml = `<button class="btn btn-primary btn-sm" type="button" data-action="go-audit">Đi tới Kiểm tra &amp; Khắc phục</button>`;
  }

  const vaultMatchText = (detailResolved ? selected.vaultMatchResolved : selected.vaultMatchUnresolved)
    .replace(/^\[MISSING EVIDENCE\]\s*/i, 'Chưa có tài liệu gốc: ');

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Rà soát yêu cầu E-HSMT</h1>
        <div class="page-meta">
          <span class="meta-item">Bóc tách điều khoản tiên quyết, rà soát hạn chế cạnh tranh và đối chiếu phụ lục sửa đổi</span>
        </div>
      </div>
      <div class="page-actions">
        ${tender.hasAddendum
          ? `<button class="btn btn-secondary" type="button" data-action="toggle-addendum">${ICON_DIFF}<span>${tState.showAddendumDiff ? 'Ẩn' : 'So sánh'} Phụ lục v1.1</span></button>`
          : ''}
        ${tender.hasClarificationLetter
          ? `<button class="btn btn-primary" type="button" data-action="open-letter">Công văn làm rõ (${tender.trapCount} mục)</button>`
          : ''}
      </div>
    </div>

    <div class="toolbar-row">
      <div class="search-field">
        ${ICON_SEARCH}
        <input
          type="search"
          class="search-input"
          data-search="shredder"
          value="${state.shredderSearch.replace(/"/g, '&quot;')}"
          placeholder="Tìm mã điều khoản, nội dung, vị trí trang..."
          aria-label="Tìm kiếm điều khoản E-HSMT"
        />
      </div>
      <div class="tab-bar" role="tablist" aria-label="Bộ lọc yêu cầu E-HSMT">
        ${filters.map(f => `
          <button class="tab-btn" type="button" role="tab" aria-selected="${tState.shredderFilter === f.id}" data-filter-req="${f.id}">
            ${f.label}
          </button>
        `).join('')}
      </div>
    </div>

    ${addendumPanel}

    <section class="inspector-split" aria-label="Trình đối chiếu điều khoản E-HSMT">
      <!-- Left Master Clause List -->
      <div class="inspector-list">
        <div class="panel-header" style="background:#fafbf9;">
          <div>
            <span class="panel-title" style="font-size:var(--fs-sm);">Danh mục điều khoản (${filtered.length}/${reqs.length})</span>
          </div>
          <span style="font-size:var(--fs-xs); color:var(--text-muted);">Chọn dòng để xem chi tiết</span>
        </div>
        <div class="table-wrap">
          <table class="data-table">
            <thead class="sr-only"><tr><th>Điều khoản trích xuất</th></tr></thead>
            <tbody>
              ${rows || '<tr><td class="empty-cell">Không có điều khoản nào trong bộ lọc này.</td></tr>'}
            </tbody>
          </table>
        </div>
      </div>

      <!-- Right Detail Inspector -->
      <article class="inspector-pane" aria-live="polite">
        <div class="inspector-pane-sticky">
          <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:12px; flex-wrap:wrap; padding-bottom:12px; border-bottom:1px solid var(--border-subtle);">
            <div>
              <div class="num" style="font-size:var(--fs-xs); color:var(--text-muted); margin-bottom:3px;">
                ${selected.category} · Độ tin cậy OCR ${selected.ocrConfidence}
              </div>
              <h2 class="panel-title" style="font-size:1rem;">
                Chi tiết điều khoản <span class="code-id" style="font-size:0.92rem; color:var(--accent-link);">${selected.id}</span>
              </h2>
            </div>
            ${reqStatusInline(selected, tState)}
          </div>

          <div class="doc-section">
            <div class="doc-label">
              <span>Trích nguyên văn E-HSMT</span>
              <span class="num" style="color:var(--text-secondary);">${selected.sourceLoc}</span>
            </div>
            <blockquote class="doc-quote">${selected.title}</blockquote>
          </div>

          <div class="doc-section ${selected.isTrap || !detailResolved ? 'is-warn' : ''}">
            <div class="doc-label"><span>Kết quả đối chiếu Kho năng lực</span></div>
            <div class="prose-measure" style="margin-bottom:10px;">${vaultMatchText}</div>
            <div>
              ${(selected.id === 'KT-14' || selected.id === 'YT-09') && !selected.resolved
                ? `<span class="missing-lock">${ICON_LOCK}<span>Chưa có tài liệu gốc trong kho — Khóa tự động sinh cam kết</span></span>`
                : `<button class="citation-tag" type="button" data-action="inspect-citation" data-citation="${selected.citation}">${ICON_FILE}<span>${selected.citation}</span></button>`}
            </div>
          </div>

          <div class="doc-section is-legal">
            <div class="doc-label"><span>Căn cứ pháp lý &amp; Quy tắc kiểm tra</span></div>
            <div class="prose-measure">${selected.legalRef}</div>
            <div style="font-size:var(--fs-xs); color:var(--text-faint); margin-top:8px;">${LEGAL_VERSION_NOTE}</div>
          </div>

          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap; padding-top:2px;">
            <span style="font-size:var(--fs-xs); color:var(--text-muted);">Nhóm: ${selected.isTrap ? 'Dấu hiệu hạn chế cạnh tranh' : (selected.tier === 'pass_fail' ? 'Điều kiện tiên quyết (Pass/Fail)' : 'Tiêu chí chấm điểm kỹ thuật')}</span>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              ${detailActionHtml}
            </div>
          </div>
        </div>
      </article>
    </section>
  `;
}
