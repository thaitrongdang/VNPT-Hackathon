import { VAULT_CONTRACTS, VAULT_PERSONNEL } from '../data.js';

export function renderVault(state) {
  const personnelRows = VAULT_PERSONNEL.map(p => `
    <tr>
      <td>
        <div style="font-weight:700;">${p.name}</div>
        <div class="mono" style="font-size:0.75rem; color:var(--color-text-muted);">CCCD: ${state.maskPii ? p.maskedId : p.fullId}</div>
      </td>
      <td>
        <div style="font-weight:600;">${p.role}</div>
        <div style="font-size:0.75rem; color:var(--color-text-secondary);">${p.certs}</div>
      </td>
      <td><span class="badge badge-teal">✓ ${p.ekycStatus}</span></td>
      <td><span class="badge ${p.available ? 'badge-success' : 'badge-danger'}">${p.allocation}</span></td>
    </tr>
  `).join('');

  const contractRows = VAULT_CONTRACTS.map(c => {
    const expired = c.validity.includes('Quá hạn');
    return `
      <tr>
        <td class="mono" style="font-weight:700;">${c.code}</td>
        <td>
          <div style="font-weight:600;">${c.title}</div>
          <div style="font-size:0.75rem; color:var(--color-text-muted);">${c.ocrSource}</div>
        </td>
        <td class="mono" style="font-weight:600;">${c.value}</td>
        <td class="mono">${c.completedDate}</td>
        <td><span class="badge ${expired ? 'badge-neutral' : 'badge-success'}">${c.validity}</span></td>
      </tr>
    `;
  }).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Sovereign Capability Vault &amp; Xác thực VNPT eKYC</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Kho năng lực số hóa có chủ quyền (lưu trữ 100% nội bộ trên ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC — G-AsiaPacific'}), tự động ẩn danh dữ liệu cá nhân theo Nghị định 13/2023/NĐ-CP.
        </p>
      </div>
      <button class="btn btn-secondary btn-sm" data-action="toggle-pii">
        ${state.maskPii ? '🔒 Đang ẩn danh PII (NĐ 13/2023) · Bấm để kiểm tra Admin' : '👁 Đang hiện CCCD (Chỉ quyền Admin) · Bấm để ẩn danh'}
      </button>
    </div>

    <article class="card">
      <div class="card-header">
        <div>
          <h2 class="card-title">Nhân sự Chủ chốt &amp; Đồ thị Lịch Huy động (Cross-Bid Conflict Graph)</h2>
          <div class="card-subtitle">VNPT eKYC xác thực giấy tờ chuyên gia thuê ngoài &amp; đối tác liên danh (chống giả mạo/mượn tên) · Tự phát hiện xung đột đa gói</div>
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
          <h2 class="card-title">Hợp đồng Tương tự Đã Số hóa (SmartReader OCR)</h2>
          <div class="card-subtitle">Deterministic Rule Engine tự lọc khung 3–5 năm &amp; kiểm tra biên bản nghiệm thu</div>
        </div>
        <span class="badge badge-primary">SmartReader OCR</span>
      </div>
      <div class="table-wrap">
        <table class="data-table">
          <thead>
            <tr>
              <th>Số HĐ</th>
              <th>Tên dự án &amp; Nguồn OCR</th>
              <th>Giá trị</th>
              <th>Ngày nghiệm thu</th>
              <th>Đánh giá hiệu lực</th>
            </tr>
          </thead>
          <tbody>${contractRows}</tbody>
        </table>
      </div>
    </article>
  `;
}
