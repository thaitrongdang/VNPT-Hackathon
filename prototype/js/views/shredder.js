import { REQUIREMENTS } from '../data.js';

function statusBadge(req) {
  if (req.isTrap) return '<span class="badge badge-danger">⚠ BẪY HẠN CHẾ CẠNH TRANH</span>';
  if (req.status === 'matched') return '<span class="badge badge-success">✓ ĐÁP ỨNG (CÓ NGUỒN)</span>';
  if (req.status === 'conflict') return '<span class="badge badge-warning">! XUNG ĐỘT NHÂN SỰ</span>';
  return '<span class="badge badge-danger">✕ THIẾU / LỖI TIÊN QUYẾT</span>';
}

export function renderShredder(state) {
  const filters = [
    { id: 'all', label: `Tất cả (${REQUIREMENTS.length})` },
    { id: 'trap', label: `Bẫy E-HSMT (${REQUIREMENTS.filter(r => r.isTrap).length})` },
    { id: 'pass_fail', label: `Tiên quyết Pass/Fail (${REQUIREMENTS.filter(r => r.tier === 'pass_fail').length})` },
    { id: 'missing', label: `Cần bổ sung / Xử lý (${REQUIREMENTS.filter(r => r.status !== 'matched').length})` }
  ];

  const filtered = REQUIREMENTS.filter(r => {
    if (state.shredderFilter === 'trap') return r.isTrap;
    if (state.shredderFilter === 'pass_fail') return r.tier === 'pass_fail';
    if (state.shredderFilter === 'missing') return r.status !== 'matched';
    return true;
  });

  const selected = filtered.find(r => r.id === state.selectedReqId) || filtered[0];

  const rows = filtered.map(r => `
    <tr class="is-selectable ${selected && selected.id === r.id ? 'is-selected' : ''}" data-select-req="${r.id}" tabindex="0">
      <td class="mono" style="font-weight:700; white-space:nowrap;">${r.id}</td>
      <td>
        <div style="font-weight:600; color:var(--color-text-primary); margin-bottom:0.2rem;">${r.title}</div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);">${r.sourceLoc} · OCR ${r.ocrConfidence}</div>
      </td>
      <td>${statusBadge(r)}</td>
    </tr>
  `).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">E-HSMT Deep Shredder &amp; Trap Radar</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          VNPT SmartReader OCR tự động xé 186 trang PDF/scan thành Ma trận Tuân thủ và đối chiếu điều khoản hạn chế cạnh tranh theo Luật Đấu thầu 22/2023/QH15.
        </p>
      </div>
      <button class="btn btn-primary" data-action="open-letter">⚡ Sinh Công văn Làm rõ E-HSMT (2 Bẫy)</button>
    </div>

    <div class="tab-bar" role="tablist" aria-label="Bộ lọc yêu cầu E-HSMT">
      ${filters.map(f => `
        <button class="tab-btn" role="tab" aria-selected="${state.shredderFilter === f.id}" data-filter-req="${f.id}">
          ${f.label}
        </button>
      `).join('')}
    </div>

    <section class="grid-split">
      <article class="card">
        <div class="card-header">
          <h2 class="card-title">Ma trận Yêu cầu Trích xuất (Compliance Matrix)</h2>
          <span class="badge badge-primary">SmartReader OCR + Legal RAG</span>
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
            <tbody>${rows}</tbody>
          </table>
        </div>
      </article>

      <article class="card" aria-live="polite">
        <div class="card-header">
          <div>
            <h2 class="card-title">Soi Chi tiết &amp; Căn cứ Pháp lý (${selected.id})</h2>
            <div class="card-subtitle">${selected.category} · Độ tin cậy OCR ${selected.ocrConfidence}</div>
          </div>
          ${selected.isTrap ? '<span class="badge badge-danger">ĐIỀU KHOẢN BẪY</span>' : '<span class="badge badge-neutral">ĐỐI CHIẾU VAULT</span>'}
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
              Kết quả Đối chiếu Sovereign Capability Vault
            </div>
            <div style="margin-bottom:0.5rem;">${selected.vaultMatch}</div>
            ${selected.citation
              ? `<span class="citation-tag">Nguồn: ${selected.citation}</span>`
              : `<span class="missing-lock">🔒 MISSING EVIDENCE — KHÓA BỊA THÔNG SỐ</span>`}
          </div>

          <div class="evidence-box" style="border-left-color:var(--color-brand-teal);">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-brand-teal); margin-bottom:0.3rem;">
              Tham chiếu Luật 22/2023 · NĐ 24/2024 · Phụ lục 10 TT 22/2024/TT-BKHĐT
            </div>
            <div>${selected.legalRef}</div>
          </div>

          <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
            ${selected.isTrap
              ? `<button class="btn btn-danger-outline btn-sm" data-action="open-letter">Đưa vào Công văn Làm rõ E-HSMT →</button>`
              : `<button class="btn btn-secondary btn-sm" data-action="go-drafting">Mở bản nháp Citation-Lock →</button>`}
          </div>
        </div>
      </article>
    </section>
  `;
}
