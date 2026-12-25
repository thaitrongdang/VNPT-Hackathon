import { ADDENDUM_DIFF, LEGAL_VERSION_NOTE, WAR_ROOM_TRANSCRIPT } from '../data.js';

function statusBadge(req, tState) {
  if (req.isTrap) return '<span class="badge badge-warning">⚠ DẤU HIỆU HẠN CHẾ (CHỜ PHÁP CHẾ)</span>';
  if (req.needsAddendumRecheck) return '<span class="badge badge-warning">⏳ CHỜ KIỂM TRA LẠI (PHỤ LỤC v1.1)</span>';
  if (req.id === 'KT-14' && tState.kt14Status === 'pending_review') {
    return '<span class="badge badge-warning">⏳ ĐÃ CHỌN TỆP · CHỜ ĐỐI CHIẾU</span>';
  }
  if (req.resolved) return '<span class="badge badge-success">✓ ĐÃ XÁC MINH (CÓ NGUỒN)</span>';
  if (req.id === 'NS-02') return '<span class="badge badge-warning">! XUNG ĐỘT NHÂN SỰ</span>';
  return '<span class="badge badge-danger">✕ THIẾU / CHƯA XÁC MINH</span>';
}

export function renderShredder(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const reqs = state.getRequirements();

  const filters = [
    { id: 'all', label: `Tất cả (${reqs.length})` },
    { id: 'trap', label: `Cần Pháp chế rà soát (${reqs.filter(r => r.isTrap).length})` },
    { id: 'pass_fail', label: `Tiên quyết Pass/Fail (${reqs.filter(r => r.tier === 'pass_fail').length})` },
    { id: 'missing', label: `Cần bổ sung / Xử lý (${reqs.filter(r => !r.resolved).length})` }
  ];

  const filtered = reqs.filter(r => {
    if (tState.shredderFilter === 'trap') return r.isTrap;
    if (tState.shredderFilter === 'pass_fail') return r.tier === 'pass_fail';
    if (tState.shredderFilter === 'missing') return !r.resolved;
    return true;
  });

  const selected = filtered.find(r => r.id === tState.selectedReqId) || filtered[0] || reqs[0];

  const rows = filtered.map(r => {
    const syncedTask = (tState.warRoomSynced && tender.id === 'IB2500489210-00')
      ? WAR_ROOM_TRANSCRIPT.actionItems.find(a => a.reqId === r.id)
      : null;
    return `
      <tr class="is-selectable ${selected && selected.id === r.id ? 'is-selected' : ''}" data-select-req="${r.id}" tabindex="0" role="button" aria-label="Xem chi tiết yêu cầu ${r.id}">
        <td class="mono" style="font-weight:700; white-space:nowrap;">${r.id}</td>
        <td>
          <div style="font-weight:600; color:var(--color-text-primary); margin-bottom:0.2rem;">${r.title}</div>
          <div style="font-size:0.75rem; color:var(--color-text-muted);">${r.sourceLoc} · OCR ${r.ocrConfidence}</div>
          ${syncedTask ? `<div style="margin-top:0.25rem;"><span class="badge badge-teal">✓ War-Room (${syncedTask.owner} · ${syncedTask.due}): ${syncedTask.text}</span></div>` : ''}
        </td>
        <td>${statusBadge(r, tState)}</td>
      </tr>
    `;
  }).join('');

  const addendumPanel = (tender.hasAddendum && tState.showAddendumDiff) ? `
    <article class="card" style="border-left:4px solid var(--color-brand-primary);">
      <div class="card-header">
        <div>
          <h2 class="card-title">Theo dõi Tác động Phụ lục Sửa đổi E-HSMT (${ADDENDUM_DIFF.versionFrom} → ${ADDENDUM_DIFF.versionTo})</h2>
          <div class="card-subtitle">Chỉ <strong>${ADDENDUM_DIFF.affectedCount}/${ADDENDUM_DIFF.totalReqs} dòng bị ảnh hưởng</strong> chuyển sang chờ kiểm tra lại · Giữ nguyên trạng thái rà soát của <strong>${ADDENDUM_DIFF.preservedCount}/${ADDENDUM_DIFF.totalReqs} dòng không đổi</strong></div>
        </div>
        <button class="btn btn-secondary btn-sm" data-action="toggle-addendum">Ẩn bảng so sánh ✕</button>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Mã</th>
              <th>Nội dung Thay đổi</th>
              <th>Bản cũ (v1.0) → Bản mới (v1.1)</th>
              <th>Minh chứng cần kiểm tra lại</th>
              <th>Phụ trách &amp; Hạn</th>
            </tr>
          </thead>
          <tbody>
            ${ADDENDUM_DIFF.changes.map(ch => `
              <tr>
                <td class="mono" style="font-weight:700;">${ch.reqId}</td>
                <td><span class="badge badge-warning">${ch.changeType}</span></td>
                <td style="font-size:0.8125rem;"><span style="text-decoration:line-through; color:var(--color-text-muted);">${ch.before}</span><br/><strong>→ ${ch.after}</strong></td>
                <td class="mono" style="font-size:0.75rem;">${ch.evidenceToRecheck}</td>
                <td style="font-size:0.8125rem; white-space:nowrap;"><strong>${ch.owner}</strong><br/><span class="mono">${ch.due}</span></td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    </article>
  ` : '';

  const detailResolved = selected.resolved && !selected.needsAddendumRecheck;

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">E-HSMT Deep Shredder, Trap Radar &amp; Theo dõi Phụ lục Sửa đổi</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Gói ${tender.id} · Đồng bộ trực tiếp với trạng thái Kiểm toán &amp; Kho năng lực (${LEGAL_VERSION_NOTE}). Nhấn Click hoặc phím Enter trên từng dòng để soi chi tiết.
        </p>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        ${tender.hasAddendum
          ? `<button class="btn btn-secondary" data-action="toggle-addendum">⇄ ${tState.showAddendumDiff ? 'Ẩn' : 'Xem'} Tác động Phụ lục Sửa đổi (v1.0 → v1.1)</button>`
          : '<span class="badge badge-neutral">Chưa có Phụ lục sửa đổi cho gói này</span>'}
        ${tender.hasClarificationLetter
          ? `<button class="btn btn-primary" data-action="open-letter">⚡ Mở Dự thảo Công văn Làm rõ (${tender.trapCount} mục)</button>`
          : '<span class="badge badge-success">Không ghi nhận tiêu chí hạn chế cạnh tranh</span>'}
      </div>
    </div>

    ${addendumPanel}

    <div class="tab-bar" role="tablist" aria-label="Bộ lọc yêu cầu E-HSMT">
      ${filters.map(f => `
        <button class="tab-btn" role="tab" aria-selected="${tState.shredderFilter === f.id}" data-filter-req="${f.id}">
          ${f.label}
        </button>
      `).join('')}
    </div>

    <section class="grid-split">
      <article class="card">
        <div class="card-header">
          <h2 class="card-title">Ma trận Yêu cầu Trích xuất (Compliance Matrix)</h2>
          <span class="badge badge-primary">Single Source of Truth</span>
        </div>
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr>
                <th>Mã</th>
                <th>Nội dung Yêu cầu &amp; Vị trí Gốc</th>
                <th>Trạng thái</th>
              </tr>
            </thead>
            <tbody>
              ${rows || '<tr><td colspan="3" style="text-align:center; padding:1.5rem; color:var(--color-success); font-weight:600;">✓ Không còn yêu cầu nào chưa xử lý trong bộ lọc này!</td></tr>'}
            </tbody>
          </table>
        </div>
      </article>

      <article class="card" aria-live="polite">
        <div class="card-header">
          <div>
            <h2 class="card-title">Soi Chi tiết &amp; Căn cứ Pháp lý (${selected.id})</h2>
            <div class="card-subtitle">${selected.category} · OCR ${selected.ocrConfidence}</div>
          </div>
          ${selected.isTrap
            ? '<span class="badge badge-warning">MỜI PHÁP CHẾ ĐỐI CHIẾU</span>'
            : (selected.needsAddendumRecheck
              ? '<span class="badge badge-warning">CHỜ KIỂM LẠI v1.1</span>'
              : (detailResolved ? '<span class="badge badge-success">ĐÃ XÁC MINH</span>' : '<span class="badge badge-danger">CẦN XÁC MINH</span>'))}
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:1rem;">
          <div class="evidence-box ${selected.isTrap ? 'trap' : ''}">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted); margin-bottom:0.3rem;">
              Trích xuất nguyên văn (${selected.sourceLoc})
            </div>
            <div>"${selected.title}"</div>
          </div>

          <div class="evidence-box">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted); margin-bottom:0.3rem;">
              Trạng thái Đối chiếu Sovereign Capability Vault
            </div>
            <div style="margin-bottom:0.5rem;">${detailResolved ? selected.vaultMatchResolved : selected.vaultMatchUnresolved}</div>
            ${(selected.id === 'KT-14' || selected.id === 'YT-09') && !selected.resolved
              ? `<span class="missing-lock">🔒 MISSING EVIDENCE — KHÓA BỊA THÔNG SỐ</span>`
              : `<button class="citation-tag" data-action="inspect-citation" data-citation="${selected.citation}">Nguồn: ${selected.citation}</button>`}
          </div>

          <div class="evidence-box" style="border-left-color:var(--color-brand-teal);">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-brand-teal); margin-bottom:0.3rem;">
              Tham chiếu Khung Pháp lý Hiện hành (Luật 22/2023 · NĐ 214/2025 · TT 79/2025/TT-BTC)
            </div>
            <div>${selected.legalRef}</div>
          </div>

          <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
            ${selected.isTrap && tender.hasClarificationLetter
              ? `<button class="btn btn-danger-outline btn-sm" data-action="open-letter">Mở Dự thảo Công văn Làm rõ →</button>`
              : (selected.needsAddendumRecheck
                ? `<button class="btn btn-primary btn-sm" data-action="verify-kt11-addendum">✓ Xác nhận lại SLA 99,98% (v1.1)</button>`
                : (selected.id === 'NL-03' && !selected.resolved
                  ? `<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Mô phỏng nạp HĐ 09/2024 (15/05/2024)</button>`
                  : `<button class="btn btn-secondary btn-sm" data-action="go-drafting">Mở bản nháp Citation-Lock →</button>`))}
          </div>
        </div>
      </article>
    </section>
  `;
}
