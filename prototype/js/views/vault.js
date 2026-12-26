import { PRIVACY_LEGAL_NOTE, VAULT_PERSONNEL } from '../data.js';
import { escapeHtml, icon } from '../ui.js';

const staffAssignments = {
  'Phạm Q. B.': { id: 'IB2500489210-00', project: 'Đồng Nai', pending: 'Ưu tiên' },
  'Trần Q. T.': { id: 'IB2500491044-00', project: 'Cần Thơ', pending: 'Dự phòng' }
};

function assignment(person, state) {
  const slot = staffAssignments[person.name];
  if (!slot) return person.allocation;
  const assigned = state.getTenderState(slot.id).flags['RED-02'].resolved;
  return `${assigned ? 'Đã bố trí' : slot.pending} — ${slot.project} · Q1/2027`;
}

function normalize(value) {
  return value.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd');
}

function personRow(person, showFullId) {
  const { name, role, certs, ekycStatus, schedule } = person;
  const initials = name[0] + name.split(' ').at(-1)[0];
  const [availability, project] = schedule.split(' — ');
  return `
    <tr>
      <td>
        <div class="vault-person">
          <span class="vault-initials" aria-hidden="true">${escapeHtml(initials)}</span>
          <div>
            <strong>${escapeHtml(name)}</strong>
            <small class="code-id">CCCD: ${escapeHtml(showFullId ? person.fullId : person.maskedId)}</small>
          </div>
        </div>
      </td>
      <td>
        <span title="${escapeHtml(role)}">${escapeHtml(role.split(' (')[0])}</span>
        <small>${escapeHtml(certs)}</small>
      </td>
      <td>
        <span class="flag" title="${escapeHtml(ekycStatus)}">${icon('shield', 16)}
          ${ekycStatus.includes('eKYC') ? 'VNPT eKYC' : 'HR nội bộ'}
        </span>
      </td>
      <td>
        <strong>${escapeHtml(availability)}</strong>
        ${project ? `<small>${escapeHtml(project)}</small>` : ''}
      </td>
    </tr>`;
}

function contractRow(contract) {
  const { code, title, ocrSource, value, completedDate, validityLabel, isValid } = contract;
  return `
    <tr>
      <td>
        <div class="vault-document">
          <span class="code-id">${escapeHtml(code)}</span>
          <strong>${escapeHtml(title)}</strong>
          <small>${escapeHtml(ocrSource)}</small>
        </div>
      </td>
      <td class="num"><strong>${escapeHtml(value)}</strong></td>
      <td class="num">${escapeHtml(completedDate)}</td>
      <td>
        <span class="${isValid ? 'done-label' : 'vault-expired'}">
          ${icon(isValid ? 'check' : 'clock', 16)} ${escapeHtml(validityLabel)}
        </span>
      </td>
    </tr>`;
}

export function renderVault(state) {
  const tender = state.getActiveTender();
  const showFullId = state.role === 'admin' && !state.maskPii;
  const query = normalize(state.vaultSearch.trim());
  const matches = (...fields) => !query || fields.some(value => normalize(value).includes(query));
  const people = VAULT_PERSONNEL
    .map(p => ({ ...p, schedule: assignment(p, state) }))
    .filter(p => matches(p.name, p.role, p.certs, p.ekycStatus, p.schedule));
  const contracts = state.getEvaluatedContracts();
  const validCount = contracts.filter(c => c.isValid).length;
  const results = contracts.filter(c => matches(c.code, c.title, c.completedDate, c.value, c.validityLabel));
  const minimum = tender.nl03MinBillion.toLocaleString('vi-VN');

  return `
    <div class="page-bar">
      <div>
        <div class="eyebrow">${state.cloud === 'vnpt' ? 'VNPT Cloud · ATTT cấp 3' : 'AWS Private VPC · GAPV'}</div>
        <h1 class="page-title">Kho năng lực</h1>
      </div>
      <label class="search-field">
        <span class="search-icon">${icon('search')}</span>
        <input class="search-input" type="search" data-search="vault"
               value="${escapeHtml(state.vaultSearch)}" placeholder="Tìm người, chứng chỉ, hợp đồng…"
               aria-label="Tìm kiếm trong kho năng lực">
      </label>
    </div>

    <section class="slab vault-people" aria-labelledby="staff-heading">
      <div class="block-head">
        <h2 id="staff-heading">Nhân sự chủ chốt <span class="vault-count num">${people.length}</span></h2>
        <button class="btn btn-secondary btn-sm" type="button" data-action="toggle-pii"
                title="${escapeHtml(PRIVACY_LEGAL_NOTE)}" aria-pressed="${showFullId}">
          ${icon('shield')} ${showFullId ? 'Ẩn số CCCD' : 'Xem CCCD · Admin'}
        </button>
      </div>
      <table class="vault-table" aria-labelledby="staff-heading">
        <thead><tr><th>Nhân sự</th><th>Chuyên môn</th><th>Xác thực</th><th>Lịch phân bổ</th></tr></thead>
        <tbody>${people.map(p => personRow(p, showFullId)).join('') ||
            '<tr><td colspan="4">Không tìm thấy nhân sự phù hợp.</td></tr>'}</tbody>
      </table>
    </section>

    <section class="paper vault-contracts" aria-labelledby="contracts-heading">
      <div class="block-head">
        <div>
          <h2 id="contracts-heading">Hợp đồng tương tự <span class="vault-count num">${validCount}/2</span></h2>
          <p class="num">NL-03 yêu cầu hai hợp đồng từ ${minimum} tỷ đồng, nghiệm thu trong kỳ ${tender.cutoff36m} – ${tender.closingDate}.</p>
        </div>
        ${validCount < 2 && !state.getTenderState().standbyContractAdded
          ? `<button class="btn btn-primary" type="button" data-action="add-valid-contract">${icon('plus')} Bổ sung HĐ 09/2024</button>`
          : validCount >= 2 ? `<span class="done-label">${icon('check')} Đủ hợp đồng</span>`
            : '<strong>Chưa đủ hợp đồng hợp lệ</strong>'}
      </div>
      <table class="vault-table" aria-labelledby="contracts-heading">
        <thead><tr><th>Hợp đồng và nguồn</th><th>Giá trị</th><th>Nghiệm thu</th><th>Đối chiếu</th></tr></thead>
        <tbody>${results.map(contractRow).join('') ||
            '<tr><td colspan="4">Không tìm thấy hợp đồng phù hợp.</td></tr>'}</tbody>
      </table>
    </section>`;
}
