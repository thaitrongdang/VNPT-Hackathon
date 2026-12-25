import { BATCH_OPPORTUNITIES } from '../data.js';

function recBadge(rec) {
  if (rec === 'GO') return '<span class="badge badge-success">✓ KHUYẾN NGHỊ: GO</span>';
  if (rec === 'CONDITIONAL') return '<span class="badge badge-warning">! GO CÓ ĐIỀU KIỆN</span>';
  if (rec === 'RISK') return '<span class="badge badge-danger">⚠ RỦI RO BẪY CAO</span>';
  return '<span class="badge badge-neutral">✕ NO-GO (LỆCH NĂNG LỰC)</span>';
}

export function renderTriage(state) {
  const rows = BATCH_OPPORTUNITIES.map(item => `
    <tr class="${item.featured ? 'is-selected' : ''}">
      <td class="mono" style="font-weight:700; white-space:nowrap;">${item.id}</td>
      <td>
        <div style="font-weight:700; color:var(--color-text-primary);">${item.name}</div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);">${item.investor} · Đóng thầu: ${item.deadline}</div>
      </td>
      <td class="mono" style="font-weight:600; white-space:nowrap;">${item.budget}</td>
      <td>
        <div style="display:flex; align-items:center; gap:0.5rem;">
          <strong class="mono" style="min-width:38px;">${item.fitScore}%</strong>
          <div class="progress-track" style="min-width:72px;">
            <div class="progress-fill ${item.fitScore >= 80 ? 'success' : item.fitScore >= 65 ? 'warning' : 'danger'}" style="width:${item.fitScore}%"></div>
          </div>
        </div>
      </td>
      <td style="font-size:0.8125rem; color:var(--color-text-secondary);">${item.gapSummary}</td>
      <td>${recBadge(item.recommendation)}</td>
      <td style="white-space:nowrap;">
        ${item.featured
          ? `<button class="btn btn-primary btn-sm" data-action="go-overview">Mở Phân tích sâu →</button>`
          : `<button class="btn btn-secondary btn-sm" data-action="triage-inspect" data-tender-id="${item.id}">Xem Gap</button>`}
      </td>
    </tr>
  `).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Batch Opportunity Triage — Sàng lọc Ngữ nghĩa Hàng loạt</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Nạp hàng loạt 5–10 bộ E-HSMT / danh mục TBMT tải từ e-GP hoặc RFP email → AI chấm khớp ngữ nghĩa với Sovereign Vault &amp; phát hiện Gap trong 2 phút, giúp tiếp cận gấp 1,5x–2,0x cơ hội chất lượng mà không tăng nhân sự.
        </p>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <span class="badge badge-teal">SmartReader + Semantic Vault Matching</span>
        <button class="btn btn-primary btn-sm" data-action="go-overview">Mở Gói Ưu tiên #1 (86%) →</button>
      </div>
    </div>

    <section class="grid-kpi" aria-label="Thống kê phiên sàng lọc hàng loạt">
      <article class="kpi-card">
        <div class="kpi-label"><span>Số gói đã nạp lô này</span><span class="badge badge-primary">BATCH SCAN</span></div>
        <div class="kpi-value mono">05</div>
        <div class="kpi-meta">Tổng 842 trang E-HSMT xử lý trong 1 phút 54 giây</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Gói khuyến nghị GO</span><span class="badge badge-success">ƯU TIÊN ĐÁNH</span></div>
        <div class="kpi-value mono">02</div>
        <div class="kpi-meta">Tổng giá trị cơ hội đạt chuẩn: 70,5 Tỷ VNĐ</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>GO Có điều kiện (Gap)</span><span class="badge badge-warning">GỢI Ý LIÊN DANH</span></div>
        <div class="kpi-value mono">01</div>
        <div class="kpi-meta">Đạt 74% — thiếu 1 chứng chỉ ATTT chuyên sâu</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Loại sớm tiết kiệm công</span><span class="badge badge-danger">TIẾT KIỆM ~14 NGÀY</span></div>
        <div class="kpi-value mono">02</div>
        <div class="kpi-meta">1 gói có 3 bẫy Phụ lục 10 TT 22/2024; 1 gói lệch năng lực</div>
      </article>
    </section>

    <article class="card">
      <div class="card-header">
        <div>
          <h2 class="card-title">Bảng Xếp hạng Cơ hội Đấu thầu &amp; Phân tích Khoảng thiếu (Gap Analysis)</h2>
          <div class="card-subtitle">Tự động xếp ưu tiên từ cao xuống thấp theo độ khớp năng lực thực tế trong Sovereign Vault (không lọc từ khóa thô)</div>
        </div>
        <span class="badge badge-primary">Đã đồng bộ Sovereign Vault</span>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Mã TBMT</th>
              <th>Tên Gói thầu &amp; Chủ đầu tư</th>
              <th>Giá gói</th>
              <th>Độ khớp Vault</th>
              <th>Gap Analysis &amp; Tín hiệu Bẫy</th>
              <th>Khuyến nghị</th>
              <th>Thao tác</th>
            </tr>
          </thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    </article>
  `;
}
