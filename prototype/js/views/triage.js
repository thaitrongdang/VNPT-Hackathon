import { BATCH_OPPORTUNITIES } from '../data.js';
import { ICON_SEARCH } from '../icons.js';
import { escapeHtml, icon } from '../ui.js';

export function parseBudgetBillion(str) {
  const amount = String(str || '').replace(/\./g, '').replace(',', '.').match(/[\d.]+/);
  return amount ? Number.parseFloat(amount[0]) : 0;
}

const recommendations = {
  GO: 'Nên tham gia', CONDITIONAL: 'Có điều kiện',
  RISK: 'Chờ pháp chế', NO_GO: 'Không tham gia'
};
function normalize(value) {
  return value.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replaceAll('đ', 'd');
}

function bidRow(item, state) {
  const canTho = item.id === 'IB2500491044-00';
  const detailed = item.hasDeepProfile;
  let gap = item.gapSummary;
  if (detailed) {
    const requirements = state.getOpenBlockerCount(item.id);
    const contracts = state.getValidContractsForTender(item.id).length;
    gap = `${contracts}/2 hợp đồng hợp lệ · ${requirements ? `Còn ${requirements} điều kiện bắt buộc` : 'Đủ điều kiện xuất báo cáo'}`;
  }
  const staff = canTho && state.sharedArchitectResolved ? 'Đã bố trí chuyên gia dự phòng Trần Q. T.' : '';
  return `<tr>
    <td>
      <span class="code-id">${item.id}</span>
      <h3>${item.name}</h3><p>${item.investor}</p>
      ${staff ? `<p class="assigned">${staff}</p>` : ''}
      <details id="gap-${item.id}">
        <summary>Nhận định ${icon('down',14)}</summary><p>${gap.replaceAll('->','→')}</p>
      </details>
    </td>
    <td class="num"><strong>${item.budget.replace('Tỷ','tỷ')}</strong><p>${item.deadline}</p></td>
    <td class="num"><strong>${item.fitScore}%</strong><div class="meter"><i style="width:${item.fitScore}%"></i></div></td>
    <td><span class="rec rec-${item.recommendation}">${recommendations[item.recommendation]}</span></td>
    <td>
      <button class="btn btn-secondary btn-sm" data-action="${detailed ? 'go-overview' : 'triage-inspect'}" data-tender-id="${item.id}">
        ${detailed ? 'Mở hồ sơ' : 'Chi tiết'} ${icon('right',15)}
      </button>
    </td>
  </tr>`;
}

export function renderTriage(state) {
  const bids = [...BATCH_OPPORTUNITIES].sort((a,b) => b.fitScore - a.fitScore);
  const go = bids.filter(item => item.recommendation === 'GO');
  const total = go.reduce((sum,item) => sum + parseBudgetBillion(item.budget),0).toFixed(1).replace('.',',');
  const best = go.find(item => item.hasDeepProfile);
  const assigned = state.sharedArchitectResolved;
  const search = normalize(state.triageSearch.trim());
  const rec = state.triageRecFilter;
  const filters = [
    ['all', 'Tất cả', bids],
    ['GO', 'Nên tham gia', go],
    ['CONDITIONAL', 'Có điều kiện', bids.filter(i => i.recommendation === 'CONDITIONAL')],
    ['OTHER', 'Chờ duyệt hoặc loại', bids.filter(i => ['RISK','NO_GO'].includes(i.recommendation))]
  ];
  const rows = filters.find(group => group[0] === rec)[2].filter(item =>
    normalize([item.name,item.investor,item.gapSummary,item.id].join(' ')).includes(search)
  );
  return `<div class="page-bar">
    <h1 class="page-title">Danh sách gói thầu</h1>
    ${best ? `<button class="btn btn-primary" data-action="go-overview" data-tender-id="${best.id}">
      Mở gói ưu tiên · ${best.fitScore}% ${icon('arrow')}</button>` : ''}
  </div>
  <div class="bid-filters slab" role="group" aria-label="Lọc theo khuyến nghị">
    ${filters.map(([id,label,items])=>`<button class="kpi-card" data-triage-filter="${id}" aria-pressed="${id === rec}">
      <span>${label}</span><b>${items.length}</b>${id === 'GO' ? `<small>${total} tỷ</small>` : ''}
    </button>`).join('')}
  </div>
  <section class="alert assignment">
    <span>${icon('people',22)}</span>
    <div><strong>${assigned ? 'Đã phân công Trần Q. T. cho Cần Thơ' : 'Cần Thơ cần kiến trúc sư dự phòng'}</strong>
      <p>${go.length} gói đề xuất trị giá ${total} tỷ đồng cùng triển khai trong quý I/2027.</p></div>
    <button class="btn btn-secondary btn-sm" data-action="toggle-shared-architect">
      ${assigned ? 'Hoàn tác phân công' : 'Phân công Trần Q. T.'} ${icon(assigned ? 'refresh' : 'arrow',16)}
    </button>
  </section>
  <div class="toolbar-row">
    <h2>${rows.length} gói thầu</h2>
    <div class="search-field">${ICON_SEARCH}
      <input type="search" class="search-input" data-search="triage" aria-label="Tìm gói thầu"
        value="${escapeHtml(state.triageSearch)}" placeholder="Tìm tên gói, mã hoặc chủ đầu tư">
    </div>
  </div>
  <section class="paper bids">
    <table aria-label="Các gói theo độ phù hợp giảm dần">
      <thead><tr><th>Gói thầu</th><th>Giá / Đóng thầu</th><th>Phù hợp ↓</th><th>Đề xuất</th><th><span class="sr-only">Thao tác</span></th></tr></thead>
      <tbody>${rows.map(item=>bidRow(item,state)).join('') ||
      '<tr><td colspan="5" class="no-result">Không có gói phù hợp. Thử đổi từ khóa hoặc bộ lọc.</td></tr>'}</tbody>
    </table>
  </section>`;
}
