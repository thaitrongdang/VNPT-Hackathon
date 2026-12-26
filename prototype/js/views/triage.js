import { BATCH_OPPORTUNITIES } from '../data.js';
import { ICON_SEARCH } from '../icons.js?v=7.0';

export function parseBudgetBillion(str) {
  const m = String(str || '').replace(/\./g, '').replace(',', '.').match(/[\d.]+/);
  return m ? parseFloat(m[0]) : 0;
}

function fmtBillion(val) {
  return val.toFixed(1).replace('.', ',');
}

function recStatus(rec) {
  if (rec === 'GO') {
    return '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đề xuất tham gia</span></span>';
  }
  if (rec === 'CONDITIONAL') {
    return '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Cần liên danh</span></span>';
  }
  if (rec === 'RISK') {
    return '<span class="status-inline"><span class="status-dot dot-err"></span><span class="text-err">Chờ Pháp chế rà soát</span></span>';
  }
  return '<span class="status-inline"><span class="status-dot"></span><span>Không tham gia</span></span>';
}

export function renderTriage(state) {
  const sorted = [...BATCH_OPPORTUNITIES].sort((a, b) => b.fitScore - a.fitScore);
  const goItems = sorted.filter(x => x.recommendation === 'GO');
  const goTotal = goItems.reduce((acc, x) => acc + parseBudgetBillion(x.budget), 0);
  const goTotalStr = fmtBillion(goTotal);
  const condCount = sorted.filter(x => x.recommendation === 'CONDITIONAL').length;
  const riskCount = sorted.filter(x => x.recommendation === 'RISK').length;
  const noGoCount = sorted.filter(x => x.recommendation === 'NO_GO').length;
  const topItem = sorted[0];

  const dongNaiValidCount = state.getValidContractsForTender('IB2500489210-00').length;
  const query = (state.triageSearch || '').trim().toLowerCase();

  const filtered = sorted.filter(item => {
    if (state.triageRecFilter === 'GO' && item.recommendation !== 'GO') return false;
    if (state.triageRecFilter === 'CONDITIONAL' && item.recommendation !== 'CONDITIONAL') return false;
    if (state.triageRecFilter === 'OTHER' && item.recommendation !== 'RISK' && item.recommendation !== 'NO_GO') return false;
    if (!query) return true;
    return (
      item.id.toLowerCase().includes(query) ||
      item.name.toLowerCase().includes(query) ||
      item.investor.toLowerCase().includes(query) ||
      item.gapSummary.toLowerCase().includes(query)
    );
  });

  const rows = filtered.map(item => {
    const isCanTho = item.id === 'IB2500491044-00';
    const isDongNai = item.id === 'IB2500489210-00';
    const isConflictBlocked = isCanTho && !state.sharedArchitectResolved;
    const isActive = item.id === state.activeTenderId;

    let dynamicGap = item.gapSummary.replace(/->/g, '—');
    if (isDongNai && dongNaiValidCount >= 2) {
      dynamicGap = 'Đủ 2/2 hợp đồng tương tự hợp lệ trong 36 tháng (từ 08/01/2024, ≥ 24,25 tỷ); còn 2 điều khoản chờ Pháp chế làm rõ và kiểm tra trước nộp.';
    }

    let staffLine = '';
    if (isConflictBlocked) {
      staffLine = '<div style="margin-top:5px;"><span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Trùng lịch KTS trưởng Q1/2027 với gói Đồng Nai</span></span></div>';
    } else if (isCanTho && state.sharedArchitectResolved) {
      staffLine = '<div style="margin-top:5px;"><span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đã bố trí chuyên gia dự phòng Trần Q. T. (eKYC)</span></span></div>';
    } else if (isDongNai && state.sharedArchitectResolved) {
      staffLine = '<div style="margin-top:5px;"><span class="status-inline"><span class="status-dot dot-info"></span><span>Phân công riêng KTS nội bộ Phạm Q. B.</span></span></div>';
    }

    return `
      <tr class="${isActive ? 'is-selected' : ''}">
        <td>
          <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:3px;">
            <span class="code-id" style="color:var(--accent-link);">${item.id}</span>
            <span class="num" style="font-size:var(--fs-xs); color:var(--text-muted);">Đóng thầu ${item.deadline}</span>
          </div>
          <div class="row-title">${item.name}</div>
          <div class="row-sub">${item.investor}</div>
          ${staffLine}
        </td>
        <td class="num-col num" style="font-weight:500; white-space:nowrap; color:var(--text-bright);">${item.budget}</td>
        <td>
          <div style="display:flex; flex-direction:column; gap:5px; width:72px;">
            <span class="num" style="font-weight:600; color:var(--text-bright);">${item.fitScore}%</span>
            <div class="progress-track">
              <div class="progress-fill ${item.fitScore >= 80 ? 'success' : item.fitScore >= 65 ? 'warning' : 'danger'}" style="width:${item.fitScore}%"></div>
            </div>
          </div>
        </td>
        <td><div class="row-prose">${dynamicGap}</div></td>
        <td class="num-col">
          <div style="display:flex; flex-direction:column; align-items:flex-end; gap:7px;">
            ${recStatus(item.recommendation)}
            <div style="display:flex; gap:6px; justify-content:flex-end; flex-wrap:wrap;">
              ${item.hasDeepProfile
                ? `<button class="btn btn-secondary btn-sm" type="button" data-action="go-overview" data-tender-id="${item.id}">${isActive ? 'Đang mở' : 'Mở hồ sơ'}</button>`
                : `<button class="btn btn-ghost btn-sm" type="button" data-action="triage-inspect" data-tender-id="${item.id}">Xem nhận định</button>`}
            </div>
          </div>
        </td>
      </tr>
    `;
  }).join('');

  const goBudgetsLabel = goItems.map(g => g.budget).join(' và ');

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Danh sách gói thầu</h1>
        <div class="page-meta">
          <span class="meta-item">Đối chiếu tự động ${sorted.length} hồ sơ mời thầu với Kho năng lực doanh nghiệp</span>
        </div>
      </div>
      <div class="page-actions">
        <button class="btn btn-primary" type="button" data-action="go-overview" data-tender-id="${topItem.id}">
          Mở hồ sơ ưu tiên (${topItem.fitScore}%)
        </button>
      </div>
    </div>

    <section class="summary-strip" aria-label="Tổng hợp danh mục gói thầu">
      <article class="kpi-card">
        <div class="kpi-label"><span>Tổng số gói thầu</span></div>
        <div class="kpi-value">${sorted.length}</div>
        <div class="kpi-meta">Độ phù hợp ${sorted[sorted.length - 1].fitScore}% – ${sorted[0].fitScore}%</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Đề xuất tham gia</span></div>
        <div class="kpi-value text-ok">${goItems.length}</div>
        <div class="kpi-meta">Tổng giá trị ${goTotalStr} tỷ VNĐ</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Cần liên danh</span></div>
        <div class="kpi-value text-warn">${condCount}</div>
        <div class="kpi-meta">Thiếu 1 hợp đồng tương tự mảng SOC</div>
      </article>
      <article class="kpi-card">
        <div class="kpi-label"><span>Rà soát / Không dự</span></div>
        <div class="kpi-value">${riskCount}<span class="kpi-unit"> / ${noGoCount}</span></div>
        <div class="kpi-meta">Tách riêng gói ngoài ngành xây lắp</div>
      </article>
    </section>

    <section class="alert ${state.sharedArchitectResolved ? 'alert-success' : 'alert-warning'}" role="region" aria-label="Điều phối nhân sự giữa các gói GO">
      <div class="prose-measure" style="flex:1; min-width:240px; max-width:78ch;">
        <strong>${state.sharedArchitectResolved
          ? `Đã tách lịch nhân sự cho ${goItems.length} gói đề xuất tham gia (${goTotalStr} tỷ VNĐ):`
          : `Trùng nhân sự chủ chốt giữa ${goItems.length} gói đề xuất tham gia (${goBudgetsLabel}, tổng ${goTotalStr} tỷ VNĐ):`}</strong>
        <span style="color:var(--text-secondary);">
          ${state.sharedArchitectResolved
            ? ' Gói Đồng Nai giữ KTS nội bộ Phạm Q. B.; gói Cần Thơ phân công riêng chuyên gia dự phòng Trần Q. T. (VNPT eKYC).'
            : ' Cả hai gói đều triển khai Q1/2027. KTS Nguyễn M. H. đang bận dự án khác; cần phân công chuyên gia dự phòng Trần Q. T. cho gói Cần Thơ.'}
        </span>
      </div>
      <button class="btn btn-secondary btn-sm" type="button" data-action="toggle-shared-architect">
        ${state.sharedArchitectResolved ? 'Hoàn tác phân bổ' : 'Phân bổ Trần Q. T. cho Cần Thơ'}
      </button>
    </section>

    <div class="toolbar-row">
      <div class="search-field">
        ${ICON_SEARCH}
        <input
          type="search"
          class="search-input"
          data-search="triage"
          value="${state.triageSearch.replace(/"/g, '&quot;')}"
          placeholder="Tìm mã TBMT, tên gói thầu, chủ đầu tư..."
          aria-label="Tìm kiếm gói thầu"
        />
      </div>
      <div class="tab-bar" role="tablist" aria-label="Lọc theo khuyến nghị">
        <button class="tab-btn" type="button" role="tab" aria-selected="${state.triageRecFilter === 'all'}" data-triage-filter="all">Tất cả (${sorted.length})</button>
        <button class="tab-btn" type="button" role="tab" aria-selected="${state.triageRecFilter === 'GO'}" data-triage-filter="GO">Đề xuất tham gia (${goItems.length})</button>
        <button class="tab-btn" type="button" role="tab" aria-selected="${state.triageRecFilter === 'CONDITIONAL'}" data-triage-filter="CONDITIONAL">Cần liên danh (${condCount})</button>
        <button class="tab-btn" type="button" role="tab" aria-selected="${state.triageRecFilter === 'OTHER'}" data-triage-filter="OTHER">Rủi ro &amp; Loại (${riskCount + noGoCount})</button>
      </div>
    </div>

    <section class="panel">
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Mã TBMT &amp; Gói thầu</th>
              <th class="num-col">Giá gói</th>
              <th>Độ phù hợp</th>
              <th>Nhận định năng lực &amp; Pháp lý</th>
              <th class="num-col">Khuyến nghị</th>
            </tr>
          </thead>
          <tbody>
            ${rows || '<tr><td colspan="5" class="empty-cell">Không tìm thấy gói thầu nào khớp với từ khóa lọc.</td></tr>'}
          </tbody>
        </table>
      </div>
    </section>
  `;
}
