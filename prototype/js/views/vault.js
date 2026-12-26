import { PRIVACY_LEGAL_NOTE, VAULT_PERSONNEL } from '../data.js';
import { ICON_LOCK, ICON_SEARCH } from '../icons.js?v=7.0';

export function renderVault(state) {
  const tender = state.getActiveTender();
  const canUnmask = state.role === 'admin';
  const showFullId = canUnmask && !state.maskPii;
  const minValLabel = String(tender.nl03MinBillion).replace('.', ',');
  const query = (state.vaultSearch || '').trim().toLowerCase();

  const filteredPersonnel = VAULT_PERSONNEL.filter(p => {
    if (!query) return true;
    return (
      p.name.toLowerCase().includes(query) ||
      p.role.toLowerCase().includes(query) ||
      p.certs.toLowerCase().includes(query) ||
      p.allocation.toLowerCase().includes(query)
    );
  });

  const personnelRows = filteredPersonnel.map(p => `
    <tr>
      <td>
        <div class="row-title">${p.name}</div>
        <div class="row-sub">CCCD: <span class="code-id">${showFullId ? p.fullId : p.maskedId}</span></div>
      </td>
      <td>
        <div style="color:var(--text-primary); font-weight:500;">${p.role}</div>
        <div class="row-sub">${p.certs}</div>
      </td>
      <td>
        <span class="status-inline">
          <span class="status-dot ${p.ekycStatus.includes('eKYC') ? 'dot-info' : 'dot-ok'}"></span>
          <span>${p.ekycStatus}</span>
        </span>
      </td>
      <td>
        <span class="status-inline">
          <span class="status-dot ${p.available ? 'dot-ok' : 'dot-err'}"></span>
          <span class="${p.available ? 'text-ok' : 'text-err'}">${p.allocation}</span>
        </span>
      </td>
    </tr>
  `).join('');

  const contractsWithEval = state.getEvaluatedContracts();
  const validCount = contractsWithEval.filter(c => c.isValid).length;

  const filteredContracts = contractsWithEval.filter(c => {
    if (!query) return true;
    return (
      c.code.toLowerCase().includes(query) ||
      c.title.toLowerCase().includes(query) ||
      c.completedDate.toLowerCase().includes(query) ||
      c.validityLabel.toLowerCase().includes(query)
    );
  });

  const contractRows = filteredContracts.map(c => `
    <tr>
      <td class="code-id" style="color:var(--accent-link); white-space:nowrap;">${c.code}</td>
      <td>
        <div class="row-title">${c.title}</div>
        <div class="row-sub">${c.ocrSource}</div>
      </td>
      <td class="num-col num" style="font-weight:500; white-space:nowrap; color:var(--text-bright);">${c.value}</td>
      <td class="num" style="white-space:nowrap; color:var(--text-secondary);">${c.completedDate}</td>
      <td>
        <span class="status-inline">
          <span class="status-dot ${c.isValid ? 'dot-ok' : 'dot-err'}"></span>
          <span class="${c.isValid ? 'text-ok' : 'text-err'}">${c.validityLabel}</span>
        </span>
      </td>
    </tr>
  `).join('');

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Kho năng lực &amp; Nhân sự</h1>
        <div class="page-meta">
          <span class="meta-item">Lưu trữ trên <strong>${state.cloud === 'vnpt' ? 'VNPT Cloud (ATTT Cấp 3)' : 'AWS Private VPC (GAPV)'}</strong></span>
          <span class="meta-item">${PRIVACY_LEGAL_NOTE}</span>
        </div>
      </div>
      <div class="page-actions">
        <button class="btn btn-secondary" type="button" data-action="toggle-pii">
          ${ICON_LOCK}<span>Hiển thị CCCD gốc (Chỉ Admin)</span>
        </button>
      </div>
    </div>

    <div class="toolbar-row">
      <div class="search-field">
        ${ICON_SEARCH}
        <input
          type="search"
          class="search-input"
          data-search="vault"
          value="${state.vaultSearch.replace(/"/g, '&quot;')}"
          placeholder="Tìm nhân sự, chứng chỉ, số hợp đồng..."
          aria-label="Tìm kiếm trong Kho năng lực"
        />
      </div>
      <span class="num" style="font-size:var(--fs-xs); color:var(--text-muted);">
        Đang tính hiệu lực 36 tháng theo gói <span class="code-id" style="color:var(--text-primary);">${tender.id}</span> (${tender.cutoff36m} – ${tender.closingDate})
      </span>
    </div>

    <section class="panel" aria-label="Danh sách nhân sự chủ chốt">
      <div class="panel-header">
        <div style="display:flex; align-items:center; gap:10px;">
          <span class="ld-index-chip ld-chip-cyan">NS</span>
          <div>
            <h2 class="panel-title">Nhân sự chủ chốt &amp; Xác thực hồ sơ (${VAULT_PERSONNEL.length})</h2>
            <div class="panel-sub">Tách bạch hồ sơ nhân sự nội bộ (HR) và chuyên gia liên danh xác thực qua VNPT eKYC</div>
          </div>
        </div>
        <span class="status-inline"><span class="status-dot dot-ok"></span><span>Đang che số CCCD theo NĐ 356/2025</span></span>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Họ tên &amp; Định danh</th>
              <th>Chức danh &amp; Chứng chỉ</th>
              <th>Nguồn xác thực</th>
              <th>Lịch phân bổ dự án</th>
            </tr>
          </thead>
          <tbody>
            ${personnelRows || '<tr><td colspan="4" class="empty-cell">Không tìm thấy nhân sự khớp từ khóa.</td></tr>'}
          </tbody>
        </table>
      </div>
    </section>

    <section class="panel" aria-label="Danh mục hợp đồng tương tự">
      <div class="panel-header">
        <div>
          <h2 class="panel-title num">Hợp đồng tương tự — Đối chiếu gói ${tender.id}</h2>
          <div class="panel-sub num">
            Yêu cầu NL-03: Nghiệm thu từ ${tender.cutoff36m} đến ${tender.closingDate} và giá trị ≥ ${minValLabel} tỷ VNĐ · Hiện đạt <strong>${validCount}/2 hợp đồng</strong>
          </div>
        </div>
        ${validCount < 2
          ? '<button class="btn btn-primary btn-sm" type="button" data-action="add-valid-contract">Bổ sung HĐ 09/2024 (15/05/2024)</button>'
          : '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đủ 2/2 hợp đồng hợp lệ</span></span>'}
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Số hợp đồng</th>
              <th>Tên dự án &amp; Nguồn đối chiếu</th>
              <th class="num-col">Giá trị nghiệm thu</th>
              <th>Hoàn thành</th>
              <th>Kết luận hiệu lực</th>
            </tr>
          </thead>
          <tbody>
            ${contractRows || '<tr><td colspan="5" class="empty-cell">Không tìm thấy hợp đồng khớp từ khóa.</td></tr>'}
          </tbody>
        </table>
      </div>
    </section>
  `;
}
