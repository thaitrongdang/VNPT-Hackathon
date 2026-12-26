import { WAR_ROOM_TRANSCRIPT } from '../data.js';
import { ICON_FILE, ICON_LOCK, ICON_UPLOAD } from '../icons.js?v=7.0';

export function renderDrafting(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const hsmUnlocked = tState.flags['RED-03'].resolved;
  const kt14PendingExternal = tState.kt14Status === 'pending_review';
  const validContracts = state.getValidContractsForTender();
  const nl03Ok = validContracts.length >= 2;
  const minValLabel = String(tender.nl03MinBillion).replace('.', ',');
  const techCode = tender.id === 'IB2500491044-00' ? 'YT-09' : 'KT-14';
  const isDongNai = tender.id === 'IB2500489210-00';

  const draftItems = [];

  if (isDongNai) {
    draftItems.push({
      code: 'KT-11',
      title: 'Cam kết SLA Hạ tầng Cloud & An toàn thông tin Cấp độ 3',
      requirement: 'Hạ tầng Cloud đạt chuẩn ISO/IEC 27001, ISO/IEC 27017, ATTT Cấp độ 3 và SLA ≥ 99,95% (v1.1 nâng lên 99,98%).',
      defaultText: tState.kt11AddendumVerified
        ? 'Nhà thầu triển khai lớp dữ liệu nhạy cảm trên phân vùng VNPT Cloud đạt chứng nhận ISO/IEC 27001, ISO/IEC 27017 và hồ sơ ATTT cấp độ 3; kiến trúc Active-Active đảm bảo SLA 99,98% kèm RPO ≤ 15 phút theo đúng Phụ lục sửa đổi v1.1.'
        : 'Bản dự thảo theo E-HSMT v1.0 đang cam kết SLA 99,95%. Do Phụ lục sửa đổi v1.1 (02/01/2027) nâng ngưỡng lên SLA ≥ 99,98% và RPO ≤ 15 phút, kỹ sư giải pháp cần xác nhận lại theo tài liệu Cat-SovCloud-2025#p.14 trước ngày 04/01/2027.',
      citations: ['Vault:Cat-SovCloud-2025#p.14', 'Vault:Cert-ATTT-L3#p.2'],
      locked: false,
      recheckPending: !tState.kt11AddendumVerified
    });
  }

  draftItems.push({
    code: 'NL-03',
    title: 'Thuyết minh Năng lực Hợp đồng tương tự (Khung 36 tháng)',
    requirement: `Kê khai 02 hợp đồng tương tự ≥ ${minValLabel} tỷ VNĐ nghiệm thu trong 36 tháng (${tender.cutoff36m} – ${tender.closingDate}).`,
    defaultText: nl03Ok
      ? `Nhà thầu kê khai 02 hợp đồng hoàn thành đáp ứng mốc 36 tháng và giá trị ≥ ${minValLabel} tỷ VNĐ: (1) Hợp đồng ${validContracts[0].code} (${validContracts[0].value}, nghiệm thu ngày ${validContracts[0].completedDate}); (2) Hợp đồng ${validContracts[1].code} (${validContracts[1].value}, nghiệm thu ngày ${validContracts[1].completedDate}).`
      : `Tạm khóa soạn thảo (mới đạt ${validContracts.length}/2 hợp đồng hợp lệ): Hệ thống chỉ cho phép đưa vào thuyết minh các hợp đồng nghiệm thu từ ${tender.cutoff36m} đến ${tender.closingDate} và có giá trị ≥ ${minValLabel} tỷ VNĐ. Vui lòng đính kèm thêm hợp đồng đủ điều kiện.`,
    citations: nl03Ok ? ['Vault:HD-2024-14#p.22', 'Vault:HD-2024-09#p.17'] : ['Vault:HD-2024-14#p.22'],
    locked: !nl03Ok,
    lockType: 'nl03'
  });

  let techDefaultText;
  let techCitations = [];
  if (hsmUnlocked) {
    techDefaultText = isDongNai
      ? `Nhà thầu cung cấp thiết bị mã hóa khóa phần cứng Thales Luna HSM v7.4 đạt chứng nhận FIPS 140-2 Level 3, hỗ trợ cơ chế quản lý khóa khách hàng BYOK (đã đối chiếu hồ sơ kỹ thuật: ${tState.kt14FileName}).`
      : `Hệ thống đáp ứng đầy đủ chuẩn liên thông dữ liệu y tế HL7 FHIR R4 và mã hóa lưu trữ AES-256 (đã đối chiếu hồ sơ kỹ thuật: ${tState.kt14FileName}).`;
    techCitations = isDongNai
      ? ['Vault:DS-Thales-HSM-v7.4#p.3', 'Vault:Partner-Auth-2026#p.1']
      : ['Vault:Cert-HL7-FHIR-R4#p.4'];
  } else if (kt14PendingExternal) {
    techDefaultText = `Đã tiếp nhận tệp tải lên "${tState.kt14FileName}" (trạng thái CHỜ OCR và kỹ sư giải pháp đối chiếu nội dung). Hệ thống chưa tự động sinh cam kết khi tệp ngoài chưa được xác thực trang nguồn. Chọn "Dùng datasheet mẫu từ Kho" để kiểm thử luồng đã xác minh.`;
    techCitations = [];
  } else {
    techDefaultText = isDongNai
      ? 'Tạm khóa soạn thảo (Citation Lock): Chưa có datasheet chứng nhận FIPS 140-2 Level 3 trong Kho năng lực. Hệ thống không tự sinh cam kết kỹ thuật khi thiếu tài liệu chứng minh gốc.'
      : 'Tạm khóa soạn thảo (Citation Lock): Chưa có chứng nhận kiểm định chuẩn HL7 FHIR R4 trong Kho năng lực. Hệ thống không tự sinh cam kết kỹ thuật khi thiếu tài liệu chứng minh gốc.';
    techCitations = [];
  }

  draftItems.push({
    code: techCode,
    title: isDongNai ? 'Đặc tả Kỹ thuật Module bảo mật HSM (FIPS 140-2 Level 3)' : 'Đặc tả Liên thông dữ liệu Y tế HL7 FHIR R4',
    requirement: isDongNai
      ? 'Module mã hóa khóa phần cứng HSM đạt chuẩn FIPS 140-2 Level 3, hỗ trợ quản lý khóa khách hàng (BYOK).'
      : 'Cổng dịch vụ bệnh nhân & kho dữ liệu hỗ trợ chuẩn liên thông HL7 FHIR R4, mã hóa AES-256.',
    defaultText: techDefaultText,
    citations: techCitations,
    locked: !hsmUnlocked,
    pendingExternal: kt14PendingExternal,
    lockType: 'kt14'
  });

  const chipTones = ['ld-chip-lime', 'ld-chip-violet', 'ld-chip-coral'];

  const editorPanels = draftItems.map((item, idx) => {
    const currentText = (!item.locked && tState.customDrafts[item.code] !== undefined)
      ? tState.customDrafts[item.code]
      : item.defaultText;
    const isCustomized = !item.locked && tState.customDrafts[item.code] !== undefined;

    let statusHtml;
    if (item.pendingExternal) {
      statusHtml = '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">CHỜ OCR</span></span>';
    } else if (item.recheckPending) {
      statusHtml = '<span class="status-inline"><span class="status-dot dot-warn"></span><span class="text-warn">Chờ xác nhận Phụ lục v1.1</span></span>';
    } else if (item.locked) {
      statusHtml = '<span class="status-inline"><span class="status-dot dot-err"></span><span class="text-err">Đang khóa (Thiếu tài liệu gốc)</span></span>';
    } else {
      statusHtml = '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đã mở khóa soạn thảo</span></span>';
    }

    let controlHtml = '';
    if (item.locked && item.lockType === 'kt14') {
      controlHtml = `
        <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
          <input type="file" id="kt14FileInput" accept=".pdf,.png,.jpg" class="sr-only" aria-label="Tải tệp tài liệu kỹ thuật" />
          <button class="btn btn-ghost btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-03">${ICON_UPLOAD}<span>Tải tệp lên</span></button>
          <button class="btn btn-secondary btn-sm" type="button" data-action="confirm-kt14-sample">Dùng datasheet mẫu từ Kho</button>
        </div>
      `;
    } else if (item.locked && item.lockType === 'nl03') {
      controlHtml = `<button class="btn btn-secondary btn-sm" type="button" data-action="add-valid-contract">Đính kèm HĐ 09/2024</button>`;
    } else if (item.recheckPending) {
      controlHtml = `<button class="btn btn-secondary btn-sm" type="button" data-action="verify-kt11-addendum">Xác nhận SLA 99,98%</button>`;
    } else if (isCustomized) {
      controlHtml = `<button class="btn btn-ghost btn-sm" type="button" data-action="reset-draft-text" data-code="${item.code}">Khôi phục bản mẫu</button>`;
    }

    return `
      <article class="panel">
        <div class="panel-header">
          <div>
            <div style="display:flex; align-items:center; gap:9px; flex-wrap:wrap;">
              <span class="ld-index-chip ${chipTones[idx % chipTones.length]}">0${idx + 1}</span>
              <span class="code-id" style="color:var(--accent-link);">${item.code}</span>
              <h2 class="panel-title">${item.title}</h2>
              ${statusHtml}
            </div>
            <div class="panel-sub" style="margin-top:4px;">Yêu cầu E-HSMT: ${item.requirement}</div>
          </div>
          ${controlHtml}
        </div>
        <div class="panel-body" style="display:flex; flex-direction:column; gap:10px;">
          <textarea
            class="draft-textarea"
            data-draft-edit="${item.code}"
            rows="4"
            aria-label="Nội dung thuyết minh mục ${item.code}"
            ${item.locked ? 'readonly' : ''}
          >${currentText}</textarea>

          <div style="display:flex; justify-content:space-between; align-items:center; gap:8px; flex-wrap:wrap;">
            <div style="display:flex; gap:6px; flex-wrap:wrap; align-items:center;">
              ${item.citations.length > 0
                ? item.citations.map(c => `<button class="citation-tag" type="button" data-action="inspect-citation" data-citation="${c}">${ICON_FILE}<span>${c}</span></button>`).join('')
                : `<span class="missing-lock">${ICON_LOCK}<span>${item.pendingExternal ? 'CHỜ OCR — Cần kỹ sư đối chiếu tệp tải lên trước khi mở khóa' : 'Cần đính kèm tài liệu nguồn trước khi mở khóa chỉnh sửa'}</span></span>`}
            </div>
            <span style="font-size:var(--fs-xs); color:var(--text-faint);">
              ${item.locked ? 'Chỉ đọc (Citation Lock)' : (isCustomized ? 'Đã chỉnh sửa thủ công' : 'Cho phép sửa trực tiếp')}
            </span>
          </div>
        </div>
      </article>
    `;
  }).join('');

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Soạn thảo thuyết minh đáp ứng</h1>
        <div class="page-meta">
          <span class="meta-item">Mỗi đoạn cam kết kỹ thuật đều bắt buộc gắn nguồn tài liệu thực tế từ Kho năng lực</span>
        </div>
      </div>
      <div class="page-actions">
        <button class="btn btn-primary" type="button" data-action="go-audit">Kiểm tra trước nộp</button>
      </div>
    </div>

    <section class="editor-split">
      <!-- Left Column: Editable & Citation-Locked Response Blocks -->
      <div style="display:flex; flex-direction:column; gap:var(--s-4);">
        ${editorPanels}
      </div>

      <!-- Right Column: Meeting Notes & Action Checklist -->
      <aside class="panel" aria-label="Biên bản họp và đầu việc">
        <div class="panel-header">
          <div>
            <h2 class="panel-title">Biên bản họp &amp; Đầu việc</h2>
            <div class="panel-sub num">${WAR_ROOM_TRANSCRIPT.duration}</div>
          </div>
        </div>
        <div class="panel-body" style="display:flex; flex-direction:column; gap:var(--s-4);">
          <div>
            <div class="row-title" style="margin-bottom:5px;">
              ${WAR_ROOM_TRANSCRIPT.meetingTitle}
            </div>
            <p class="prose-measure" style="font-size:var(--fs-xs); color:var(--text-secondary);">
              ${WAR_ROOM_TRANSCRIPT.summary}
            </p>
          </div>

          <div>
            <div class="doc-label">
              <span>Đầu việc cần xử lý (${WAR_ROOM_TRANSCRIPT.actionItems.length})</span>
              <span>Đánh dấu khi hoàn tất</span>
            </div>
            <div class="check-task-list">
              ${WAR_ROOM_TRANSCRIPT.actionItems.map(a => {
                const checked = Boolean(tState.checkedActions[a.id]);
                return `
                  <label class="check-task-item ${checked ? 'is-done' : ''}">
                    <input type="checkbox" data-toggle-action-item="${a.id}" ${checked ? 'checked' : ''} />
                    <div style="flex:1; min-width:0;">
                      <div style="display:flex; justify-content:space-between; align-items:baseline; gap:8px;">
                        <span class="row-title" style="font-size:var(--fs-sm);">${a.owner} · <span class="code-id" style="color:var(--accent-link);">${a.reqId}</span></span>
                        <span class="num" style="font-size:0.70rem; color:var(--text-muted);">${a.due}</span>
                      </div>
                      <div style="color:var(--text-secondary); font-size:var(--fs-xs); margin-top:3px; line-height:1.5;">
                        ${a.text}
                      </div>
                    </div>
                  </label>
                `;
              }).join('')}
            </div>
          </div>

          <button
            class="btn btn-secondary"
            type="button"
            style="width:100%;"
            data-action="sync-warroom"
            ${tState.warRoomSynced ? 'disabled' : ''}
          >
            ${tState.warRoomSynced ? 'Đã gắn đầu việc sang Rà soát E-HSMT' : 'Đồng bộ 3 đầu việc sang Rà soát E-HSMT'}
          </button>
        </div>
      </aside>
    </section>
  `;
}
