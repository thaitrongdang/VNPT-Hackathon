export function renderAudit(state) {
  const survival = state.getSurvivalScore();
  const resolvedCount = state.redFlags.filter(f => f.resolved).length;
  const openCount = state.redFlags.length - resolvedCount;
  const tone = survival >= 90 ? 'success' : survival >= 75 ? 'warning' : 'danger';

  const agentCards = state.redFlags.map(flag => `
    <article class="agent-card ${flag.resolved ? 'status-pass' : 'status-fail'}">
      <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; flex-wrap:wrap;">
        <span style="font-weight:700; font-size:0.875rem;">${flag.agentName}</span>
        <span class="badge ${flag.resolved ? 'badge-success' : 'badge-danger'}">
          ${flag.resolved ? '✓ ĐẠT KIỂM TOÁN' : `✕ ${flag.severity}`}
        </span>
      </div>
      <div style="font-size:0.75rem; color:var(--color-text-muted);" class="mono">${flag.engine}</div>
      <div style="font-weight:700; font-size:0.9375rem; color:${flag.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
        ${flag.resolved ? `[ĐÃ KHẮC PHỤC] ${flag.title}` : flag.title}
      </div>
      <p style="font-size:0.8125rem; color:var(--color-text-secondary); flex:1;">${flag.detail}</p>
      <div style="display:flex; justify-content:space-between; align-items:center; padding-top:0.5rem; border-top:1px solid var(--color-border-default);">
        <span class="mono" style="font-size:0.75rem; font-weight:700; color:var(--color-brand-primary);">+${flag.scoreDelta}% Survival Score</span>
        ${flag.resolved
          ? `<span class="badge badge-success">Đã xác minh</span>`
          : `<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="${flag.id}">Áp dụng khắc phục →</button>`}
      </div>
    </article>
  `).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Hội đồng Giả lập Tổ Chuyên gia Chấm thầu (3 Adversarial Agents)</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Kết hợp Hybrid Deterministic Rule Engine (kiểm toán ngày, giá trị, xung đột nhân sự 100% chính xác) + LLM Phản biện theo NĐ 24/2024/NĐ-CP.
        </p>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <button class="btn btn-secondary" data-action="reset-audit">↺ Chạy lại Giả lập từ đầu</button>
        ${openCount > 0
          ? `<button class="btn btn-primary" data-action="fix-all-flags">⚡ Khắc phục nhanh toàn bộ (${openCount} lỗi)</button>`
          : `<button class="btn btn-success" data-action="export-ready">✓ Xuất gói E-HSDT Sẵn sàng Ký số</button>`}
      </div>
    </div>

    <section class="card">
      <div class="card-body" style="display:flex; align-items:center; justify-content:space-between; gap:1.5rem; flex-wrap:wrap;">
        <div style="min-width:240px;">
          <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted);">
            Tỷ lệ Sống sót qua Vòng Kỹ thuật (Bid Survival Score)
          </div>
          <div style="display:flex; align-items:baseline; gap:0.75rem; margin-top:0.25rem;">
            <span class="mono" style="font-size:2.25rem; font-weight:800; color:var(--color-${tone});">${survival}%</span>
            <span class="badge badge-${tone}">
              ${openCount === 0 ? 'SẴN SÀNG NỘP TRÊN e-GP (0 LỖI LOẠI TRỰC TIẾP)' : `CÒN ${openCount}/3 LỖI PASS/FAIL CHÍ MẠNG`}
            </span>
          </div>
        </div>
        <div style="flex:1; min-width:260px;">
          <div class="progress-track" style="height:12px;">
            <div class="progress-fill ${tone}" style="width:${survival}%"></div>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:0.75rem; color:var(--color-text-muted); margin-top:0.4rem;">
            <span>0% (Loại ngay)</span>
            <span>Ngưỡng an toàn kiến nghị: ≥ 90%</span>
            <span>100%</span>
          </div>
        </div>
      </div>
    </section>

    <section class="grid-3" aria-label="Kết quả kiểm toán của 3 tác nhân phản biện">
      ${agentCards}
    </section>
  `;
}
