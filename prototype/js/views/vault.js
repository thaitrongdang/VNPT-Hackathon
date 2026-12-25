import { VAULT_PERSONNEL } from '../data.js';

export function renderVault(state) {
  const tender = state.getActiveTender();
  const canUnmask = state.role === 'admin';
  const showFullId = canUnmask && !state.maskPii;

  const personnelRows = VAULT_PERSONNEL.map(p => `
    <tr>
      <td>
        <div style="font-weight:700;">${p.name}</div>
        <div class="mono" style="font-size:0.75rem; color:var(--color-text-muted);">CCCD: ${showFullId ? p.fullId : p.maskedId}</div>
      </td>
      <td>
        <div style="font-weight:600;">${p.role}</div>
        <div style="font-size:0.75rem; color:var(--color-text-secondary);">${p.certs}</div>
      </td>
      <td><span class="badge badge-teal">✓ ${p.ekycStatus}</span></td>
      <td><span class="badge ${p.available ? 'badge-success' : 'badge-danger'}">${p.allocation}</span></td>
    </tr>
  `).join('');

  const contractsWithEval = state.getEvaluatedContracts();
  const validCount = contractsWithEval.filter(c => c.isValid).length;

  const contractRows = contractsWithEval.map(c => `
    <tr>
      <td class="mono" style="font-weight:700;">${c.code}</td>
      <td>
        <div style="font-weight:600;">${c.title}</div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);">${c.ocrSource}</div>
      </td>
      <td class="mono" style="font-weight:600;">${c.value}</td>
      <td class="mono">${c.completedDate}</td>
      <td><span class="badge ${c.isValid ? 'badge-success' : 'badge-danger'}">${c.validityLabel}</span></td>
    </tr>
  `).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Sovereign Capability Vault &amp; Xác thực VNPT eKYC</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Triển khai mục tiêu: ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC — G-AsiaPacific'} · Dữ liệu nhân sự hoàn toàn giả lập, tự động che CCCD theo Nghị định 13/2023/NĐ-CP và khóa quyền mở theo RBAC.
        </p>
      </div>
      <button class="btn btn-secondary btn-sm" data-action="toggle-pii">
        🔒 Đang ẩn danh PII (NĐ 13/2023) · Chỉ quyền Admin mới được mở
      </button>
    </div>

    <article class="card">
      <div class="card-header">
        <div>
          <h2 class="card-title">Nhân sự Chủ chốt &amp; Đồ thị Lịch Huy động (Cross-Bid Conflict Graph)</h2>
          <div class="card-subtitle">VNPT eKYC xác thực giấy tờ chuyên gia thuê ngoài &amp; đối tác liên danh (chống giả mạo/mượn tên) · Tự che lại khi đổi vai trò</div>
        </div>
        <span class="badge badge-teal">VNPT eKYC · Chuyên gia/Liên danh</span>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Nhân sự &amp; CCCD</th>
              <th>Vai trò &amp; Chứng chỉ</th>
              <th>Xác thực eKYC</th>
              <th>Trạng thái Huy động</th>
            </tr>
          </thead>
          <tbody>${personnelRows}</tbody>
        </table>
      </div>
    </article>

    <article class="card">
      <div class="card-header">
        <div>
          <h2 class="card-title">Hợp đồng Tương tự Đã Số hóa (Kiểm tra 36 Tháng từ ${tender.cutoff36m} → ${tender.closingDate})</h2>
          <div class="card-subtitle">Deterministic Date Rule Engine tự kiểm mốc ngày nghiệm thu (Ca sát biên: 07/01/2024 Loại · 08/01/2024 Đạt · 09/01/2024 Đạt) · Hiện đạt <strong>${validCount}/2 hợp đồng</strong></div>
        </div>
        ${validCount < 2
          ? '<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Mô phỏng nạp HĐ 09/2024 (15/05/2024)</button>'
          : '<span class="badge badge-success">✓ Đạt 2/2 hợp đồng trong khung 36 tháng</span>'}
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Số HĐ</th>
              <th>Tên dự án &amp; Nguồn OCR</th>
              <th>Giá trị</th>
              <th>Ngày nghiệm thu</th>
              <th>Đánh giá hiệu lực (Deterministic)</th>
            </tr>
          </thead>
          <tbody>${contractRows}</tbody>
        </table>
      </div>
    </article>
  `;
}
