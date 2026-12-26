import { WAR_ROOM_TRANSCRIPT } from '../data.js';
import { ICON_FILE, ICON_LOCK, ICON_UPLOAD } from '../icons.js';
import { escapeHtml, icon } from '../ui.js';

function draftSections(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const isDongNai = tender.id === 'IB2500489210-00';
  const sections = [];

  if (isDongNai) {
    sections.push({
      code: 'KT-11',
      title: 'Dịch vụ đám mây',
      instruction: 'ISO/IEC 27001, ISO/IEC 27017 và an toàn thông tin cấp độ 3.',
      text: tState.kt11AddendumVerified
        ? 'Nhà thầu triển khai dữ liệu nhạy cảm trên phân vùng VNPT Cloud đạt ISO/IEC 27001, ISO/IEC 27017 và an toàn thông tin cấp độ 3. Kiến trúc Active-Active đáp ứng SLA 99,98% và RPO ≤ 15 phút theo phụ lục v1.1.'
        : 'Bản gốc yêu cầu SLA 99,95%. Phụ lục v1.1 nâng ngưỡng lên 99,98% và yêu cầu RPO ≤ 15 phút. Kỹ sư cần đối chiếu trang 14 của Cat-SovCloud-2025 trước ngày 04/01/2027.',
      citations: ['Vault:Cat-SovCloud-2025#p.14', 'Vault:Cert-ATTT-L3#p.2'],
      recheck: !tState.kt11AddendumVerified
    });
  }

  const contracts = state.getValidContractsForTender();
  const minimum = String(tender.nl03MinBillion).replace('.', ',');
  const missing = contracts.length < 2;
  sections.push({
    code: 'NL-03',
    title: 'Hợp đồng tương tự',
    instruction: `Hai hợp đồng từ ${minimum} tỷ đồng mỗi hợp đồng, nghiệm thu từ ${tender.cutoff36m} đến ${tender.closingDate}.`,
    text: missing
      ? `Đã có ${contracts.length}/2 hợp đồng hợp lệ. Bổ sung hợp đồng để soạn thuyết minh.`
      : `Nhà thầu đã hoàn thành hai hợp đồng đáp ứng yêu cầu về thời hạn và giá trị.\n${contracts.slice(0, 2).map(c => `• ${c.code} (${c.value}), nghiệm thu ngày ${c.completedDate}.`).join('\n')}`,
    citations: missing ? ['Vault:HD-2024-14#p.22'] : ['Vault:HD-2024-14#p.22', 'Vault:HD-2024-09#p.17'],
    locked: missing
  });

  const verified = tState.flags['RED-03'].resolved;
  const pending = tState.kt14Status === 'pending_review';
  const commitment = isDongNai
    ? 'Thiết bị Thales Luna HSM v7.4 đạt chứng nhận FIPS 140-2 Level 3 và hỗ trợ quản lý khóa khách hàng BYOK.'
    : 'Hệ thống hỗ trợ liên thông dữ liệu y tế HL7 FHIR R4 và mã hóa dữ liệu lưu trữ bằng AES-256.';
  const requirement = isDongNai
    ? 'Đính kèm tài liệu HSM để chứng minh FIPS 140-2 Level 3 và khả năng hỗ trợ BYOK.'
    : 'Đính kèm chứng nhận HL7 FHIR R4 để xác minh khả năng liên thông của cổng dịch vụ bệnh nhân.';
  sections.push({
    code: isDongNai ? 'KT-14' : 'YT-09',
    title: isDongNai ? 'Bảo mật phần cứng HSM' : 'Liên thông dữ liệu y tế',
    instruction: requirement,
    text: verified
      ? `${commitment} Tài liệu đối chiếu là ${tState.kt14FileName}.`
      : pending ? `Đã chọn “${tState.kt14FileName}”. Kỹ sư cần đối chiếu tệp trước khi mở khóa.` : 'Chưa có tài liệu nguồn để xác minh cam kết kỹ thuật.',
    citations: verified
      ? [tender.auditSpec.techSampleCitation, ...(isDongNai ? ['Vault:Partner-Auth-2026#p.1'] : [])]
      : [],
    pending,
    locked: !verified
  });

  return sections;
}

function sectionControls(item) {
  if (item.pending || (item.locked && item.code !== 'NL-03')) {
    return `
      <input type="file" id="kt14FileInput" accept=".pdf,.png,.jpg,.jpeg" hidden />
      <button class="btn btn-primary btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-03">
        ${ICON_UPLOAD} ${item.pending ? 'Chọn tệp khác' : 'Chọn tài liệu'}
      </button>
      <button class="btn btn-secondary btn-sm" type="button" data-action="confirm-kt14-sample">Dùng tệp mẫu</button>`;
  }
  if (item.locked) {
    return '<button class="btn btn-primary btn-sm" type="button" data-action="add-valid-contract">Bổ sung HĐ 09/2024</button>';
  }
  if (item.recheck) {
    return '<button class="btn btn-primary btn-sm" type="button" data-action="verify-kt11-addendum">Xác nhận SLA 99,98%</button>';
  }
  return '';
}

function editorSection(item, tenderState) {
  const field = item.locked
    ? `<p class="editor-locked">${ICON_LOCK}<span>${escapeHtml(item.text)}</span></p>`
    : `<textarea class="editor-text" data-draft-edit="${item.code}" rows="4" aria-label="Thuyết minh ${item.code}">${escapeHtml(tenderState.customDrafts[item.code] ?? item.text)}</textarea>`;
  const status = item.pending ? 'CHỜ OCR' : item.locked ? 'Chờ tài liệu' : item.recheck ? 'Xác nhận phụ lục' : 'Có thể sửa';
  return `
    <article class="editor-section" id="draft-${item.code}" tabindex="-1">
      <div class="editor-line">
        <h2><span class="code-id">${item.code}</span> ${item.title}</h2>
        <span class="editor-status">${status}</span>
      </div>
      <p class="editor-instruction">${item.instruction}</p>
      ${field}
      <div class="editor-line">
        <div class="editor-sources">
          ${item.citations.map(citation => `
            <button class="citation-tag" type="button" data-action="inspect-citation" data-citation="${citation}" title="${citation}">
              ${ICON_FILE}<span>${citation.replace(/^Vault:/, '').replace('#p.', ' · tr. ')}</span>
            </button>`).join('')}
        </div>
        ${item.locked ? '' : `<button class="editor-reset" type="button" data-action="reset-draft-text" data-code="${item.code}">Khôi phục mẫu</button>`}
      </div>
      <div class="editor-controls">${sectionControls(item)}</div>
    </article>`;
}

function meetingPanel(tenderState) {
  const { actionItems, meetingTitle, duration, summary } = WAR_ROOM_TRANSCRIPT;
  const completed = actionItems.filter(task => tenderState.checkedActions[task.id]).length;
  return `
    <aside class="editor-tasks" aria-label="Đầu việc từ biên bản họp">
      <div class="editor-line">
        <h2>Việc sau cuộc họp</h2>
        <span class="code-id">${completed}/${actionItems.length}</span>
      </div>
      <progress value="${completed}" max="${actionItems.length}" aria-label="Tiến độ công việc"></progress>
      ${actionItems.map(task => `
        <label class="editor-task">
          <input type="checkbox" data-toggle-action-item="${task.id}" ${tenderState.checkedActions[task.id] ? 'checked' : ''} />
          <span>
            <span class="editor-line"><strong>${task.owner}</strong> <span class="num">${task.due}</span></span>
            <span class="editor-task-text">${task.text}</span>
          </span>
        </label>`).join('')}
      <button class="btn btn-secondary" type="button" data-action="sync-warroom" ${tenderState.warRoomSynced ? 'disabled' : ''}>
        ${tenderState.warRoomSynced ? 'Đã gắn việc vào điều khoản' : 'Gắn việc vào điều khoản'}
      </button>
      <details>
        <summary>Xem biên bản họp <span class="disclosure">${icon('down')}</span></summary>
        <p><strong>${meetingTitle}</strong></p>
        <p>${summary}</p>
        <small>${duration}</small>
      </details>
    </aside>`;
}

function sourcesPanel(sections) {
  return `
    <aside class="editor-tasks" aria-label="Điều khoản trong hồ sơ mời thầu">
      <h2>Tra cứu điều khoản</h2>
      ${sections.map(item => `
        <button type="button" class="editor-jump" data-action="go-shredder" data-req-id="${item.code}">
          ${ICON_FILE} <span>${item.title}</span><span class="code-id">${item.code}</span>
        </button>`).join('')}
    </aside>`;
}

export function renderDrafting(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const sections = draftSections(state);
  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Soạn thuyết minh</h1>
      </div>
      <div class="page-actions">
        <button class="btn btn-primary" type="button" data-action="go-audit">Kiểm tra trước nộp ${icon('arrow')}</button>
      </div>
    </div>
    <section class="editor-grid editor-draft" aria-label="Bản thảo và tài liệu đối chiếu">
      <div class="editor-paper">${sections.map(item => editorSection(item, tState)).join('')}</div>
      ${tender.id === 'IB2500489210-00' ? meetingPanel(tState) : sourcesPanel(sections)}
    </section>`;
}
