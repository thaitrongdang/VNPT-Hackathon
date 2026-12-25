import { BATCH_OPPORTUNITIES } from '../data.js';

export function parseBudgetBillion(str) {
  const m = String(str || '').replace(/\./g, '').replace(',', '.').match(/[\d.]+/);
  return m ? parseFloat(m[0]) : 0;
}

function fmtBillion(val) {
  return val.toFixed(1).replace('.', ',');
}

function recBadge(rec) {
  if (rec === 'GO') return '<span class="badge badge-success">✓ KHUYẾN NGHỊ: GO</span>';
  if (rec === 'CONDITIONAL') return '<span class="badge badge-warning">! GO CÓ ĐIỀU KIỆN</span>';
  if (rec === 'RISK') return '<span class="badge badge-danger">⚠ CHỜ PHÁP CHẾ (RISK)</span>';
  return '<span class="badge badge-neutral">✕ NO-GO (LỆCH NĂNG LỰC)</span>';
}

export function renderTriage(state) {
  const sorted = [...BATCH_OPPORTUNITIES].sort((a, b) => b.fitScore - a.fitScore);
  const goItems = sorted.filter(x => x.recommendation === 'GO');
  const goTotal = goItems.reduce((acc, x) => acc + parseBudgetBillion(x.budget), 0);
  const condItem = sorted.find(x => x.recommendation === 'CONDITIONAL');
  const riskCount = sorted.filter(x => x.recommendation === 'RISK').length;
  const noGoCount = sorted.filter(x => x.recommendation === 'NO_GO').length;
  const topItem = sorted[0];

  const rows = sorted.map((item, idx) => {
    const isConflictBlocked = item.id === 'IB2500491044-00' && !state.sharedArchitectResolved;
    const isActive = item.id === state.activeTenderId;
    return `
      <tr class="${isActive ? 'is-selected' : ''}">
        <td class="mono" style="font-weight:700; white-space:nowrap;">${item.id}</td>
        <td>
          <div style="font-weight:700; color:var(--color-text-primary);">${item.name}</div>
          <div style="font-size:0.75rem; color:var(--color-text-muted);">${item.investor} · Đóng thầu: ${item.deadline}</div>
          ${isConflictBlocked
            ? '<div style="margin-top:0.25rem;"><span class="badge badge-warning">! Trùng KTS trưởng với gói 48,5 Tỷ · Chờ phân bổ dự phòng</span></div>'
            : (item.needsSharedArchitect && state.sharedArchitectResolved
              ? '<div style="margin-top:0.25rem;"><span class="badge badge-teal">✓ Đã bố trí chuyên gia dự phòng Trần Q. T. (eKYC)</span></div>'
              : '')}
        </td>
        <td class="mono" style="font-weight:600; white-space:nowrap;">${item.budget}</td>
        <td>
          <div style="display:flex; align-items:center; gap:0.5rem;">
            <strong class="mono" style="min-width:38px;">${item.fitScore}%</strong>
            <div class="progress-track" style="min-width:64px;">
              <div class="progress-fill ${item.fitScore >= 80 ? 'success' : item.fitScore >= 65 ? 'warning' : 'danger'}" style="width:${item.fitScore}%"></div>
            </div>
          </div>
        </td>
        <td style="font-size:0.8125rem; color:var(--color-text-secondary);">${item.gapSummary}</td>
        <td>${recBadge(item.recommendation)}</td>
        <td style="white-space:nowrap;">
          <div style="display:flex; flex-direction:column; gap:0.3rem; align-items:stretch;">
            ${item.recommendation === 'GO' && item.hasDeepProfile
              ? `<button class="btn ${idx === 0 ? 'btn-primary' : 'btn-secondary'} btn-sm" data-action="go-overview" data-tender-id="${item.id}">Phân tích sâu →</button>`
              : ''}
            ${idx > 0
              ? `<button class="btn btn-secondary btn-sm" data-action="triage-inspect" data-tender-id="${item.id}">Xem Gap</button>`
              : ''}
          </div>
        </td>
      </tr>
    `;
  }).join('');

  const availableGoCount = state.sharedArchitectResolved ? goItems.length : Math.max(1, goItems.length - 1);
  const hoursRemaining = state.sharedArchitectResolved ? '624h–499h quỹ giờ dư dự phóng/năm' : '1 gói đang chờ bố trí chuyên gia';

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Batch Opportunity Triage — Sàng lọc Ngữ nghĩa Hàng loạt</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Dữ liệu minh họa · Tính toán động từ danh sách gói nạp vào: tự động xếp hạng theo độ khớp Sovereign Vault, cộng tổng cơ hội GO và phát hiện xung đột nhân sự giữa nhiều gói GO.
        </p>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <span class="badge badge-teal">Prototype · Dữ liệu mô phỏng</span>
        <button class="btn btn-primary btn-sm" data-action="go-overview" data-tender-id="${topItem.id}">Mở Gói Ưu tiên #1 (${topItem.fitScore}%) →</button>
      </div>
    </div>

    <section class="grid-kpi" aria-label="Thống kê phiên sàng lọc hàng loạt">
      <article class="kpi-card">
        <div class="kpi-label"><span>Số gói đã nạp lô này</span><span class="badge badge-primary">DỮ LIỆU MINH HỌA</span></div>
        <div class="kpi-value mono">${String(sorted.length).padStart(2, '0')}</div>
        <div class="kpi-meta">Tự động xếp hạng giảm dần từ ${sorted[0].fitScore}% → ${sorted[sorted.length - 1].fitScore}%</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Gói khuyến nghị GO</span><span class="badge badge-success">ƯU TIÊN ĐÁNH</span></div>
        <div class="kpi-value mono">${String(goItems.length).padStart(2, '0')}</div>
        <div class="kpi-meta">Tổng giá trị cơ hội đạt chuẩn: ${fmtBillion(goTotal)} Tỷ VNĐ</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>GO Có điều kiện (Gap)</span><span class="badge badge-warning">CẦN HỢP ĐỒNG / LIÊN DANH</span></div>
        <div class="kpi-value mono">${condItem ? '01' : '00'}</div>
        <div class="kpi-meta">${condItem ? `Đạt ${condItem.fitScore}% — ${condItem.gapSummary}` : 'Không có gói cần điều kiện bổ sung'}</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Loại sớm (NO-GO)</span><span class="badge badge-neutral">KHÔNG THAM GIA</span></div>
        <div class="kpi-value mono">${String(noGoCount).padStart(2, '0')}</div>
        <div class="kpi-meta">Tách riêng ${riskCount} gói RISK đang chờ Pháp chế rà soát trước khi quyết định</div>
      </article>
    </section>

    <section class="alert ${state.sharedArchitectResolved ? 'alert-success' : 'alert-warning'}" role="region" aria-label="Điều phối chuyên gia giữa hai gói GO">
      <div>
        <div style="font-weight:700; margin-bottom:0.2rem;">
          ${state.sharedArchitectResolved
            ? 'Điều phối Đa gói GO: Đã giải phóng xung đột — Cả 2/2 gói GO (70,5 Tỷ) sẵn sàng triển khai song song!'
            : 'Phát hiện 2 gói GO (48,5 Tỷ & 22,0 Tỷ) cùng cần 1 Kiến trúc sư trưởng trong lịch chồng lấn Q1/2027'}
        </div>
        <div style="font-size:0.84rem;">
          ${state.sharedArchitectResolved
            ? `Đã bố trí chuyên gia dự phòng Trần Q. T. (VNPT eKYC Verified) cho gói thứ hai -> khả dụng ${availableGoCount}/${goItems.length} gói GO (${hoursRemaining}).`
            : `Nếu giữ nguyên 1 nhân sự nội bộ, đội chỉ theo đuổi được ${availableGoCount}/${goItems.length} gói GO (gói 22,0 Tỷ chuyển sang chờ nhân sự). Thử phân bổ chuyên gia dự phòng Trần Q. T. để mở rộng cơ hội trên cùng đội ngũ.`}
        </div>
      </div>
      <button class="btn ${state.sharedArchitectResolved ? 'btn-secondary' : 'btn-primary'} btn-sm" data-action="toggle-shared-architect">
        ${state.sharedArchitectResolved ? '↺ Hoàn tác mô phỏng phân bổ' : '⚡ Thử phân bổ chuyên gia dự phòng Trần Q. T.'}
      </button>
    </section>

    <article class="card">
      <div class="card-header">
        <div>
          <h2 class="card-title">Bảng Xếp hạng Cơ hội Đấu thầu &amp; Phân tích Khoảng thiếu (Gap Analysis)</h2>
          <div class="card-subtitle">Phạm vi mẫu chi tiết: 2 gói GO có hồ sơ phân tích sâu; 3 gói còn lại xem nhanh Gap Analysis</div>
        </div>
        <span class="badge badge-primary">Sắp xếp động theo % khớp</span>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Mã TBMT</th>
              <th>Tên Gói thầu &amp; Chủ đầu tư</th>
              <th>Giá gói</th>
              <th>Độ khớp Vault</th>
              <th>Gap Analysis &amp; Tín hiệu Pháp lý</th>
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
