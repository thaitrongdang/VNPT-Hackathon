import { WAR_ROOM_TRANSCRIPT } from '../data.js';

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
      requirement: 'Hạ tầng Cloud đạt chuẩn ISO/IEC 27001, ISO/IEC 27017, ATTT Cấp độ 3 và SLA ≥ 99,95% (v1.1: 99,98%).',
      draftText: tState.kt11AddendumVerified
        ? 'Nhà thầu triển khai lớp dữ liệu nhạy cảm trên phân vùng VNPT Cloud đạt chứng nhận ISO/IEC 27001, ISO/IEC 27017 và hồ sơ ATTT cấp độ 3; kiến trúc Active-Active đảm bảo SLA 99,98% kèm RPO ≤ 15 phút (đã xác minh lại theo Phụ lục v1.1).'
        : '[CHỜ RÀ SOÁT LẠI PHỤ LỤC v1.1] Bản v1.0 đã trích dẫn SLA 99,95%. Phụ lục v1.1 (02/01/2027) nâng yêu cầu lên SLA ≥ 99,98% & RPO ≤ 15 phút — mời SA kiểm tra lại nguồn Cat-SovCloud-2025#p.14 trước 04/01/2027.',
      citations: ['Vault:Cat-SovCloud-2025#p.14', 'Vault:Cert-ATTT-L3#p.2'],
      locked: false,
      recheckPending: !tState.kt11AddendumVerified
    });
  }

  draftItems.push({
    code: 'NL-03',
    requirement: `Kê khai 02 hợp đồng tương tự ≥ ${minValLabel} tỷ VNĐ nghiệm thu trong 36 tháng (${tender.cutoff36m} – ${tender.closingDate}).`,
    draftText: nl03Ok
      ? `Đạt 2/2 hợp đồng đủ mốc 36 tháng & giá trị ≥ ${minValLabel} tỷ: (1) ${validContracts[0].code} (${validContracts[0].value}, nghiệm thu ${validContracts[0].completedDate}); (2) ${validContracts[1].code} (${validContracts[1].value}, nghiệm thu ${validContracts[1].completedDate}). Đã tự động loại các hợp đồng ngoài hạn hoặc dưới ngưỡng.`
      : `[CẦN XÁC MINH — MỚI ĐẠT ${validContracts.length}/2 HỢP ĐỒNG] Chỉ những hợp đồng có ngày nghiệm thu từ ${tender.cutoff36m} đến ${tender.closingDate} VÀ giá trị ≥ ${minValLabel} tỷ mới được đưa vào dự thảo. Vui lòng nạp thêm hợp đồng đáp ứng cả hai điều kiện.`,
    citations: nl03Ok ? ['Vault:HD-2024-14#p.22', 'Vault:HD-2024-09#p.17'] : ['Vault:HD-2024-14#p.22'],
    locked: !nl03Ok,
    lockType: 'nl03'
  });

  // Strictly separate uploaded external file (pending_review, NO fabricated citation) from verified sample
  let techDraftText;
  let techCitations = [];
  if (hsmUnlocked) {
    techDraftText = isDongNai
      ? `Nhà thầu tích hợp thiết bị mã hóa khóa phần cứng Thales Luna HSM v7.4 đạt chứng nhận FIPS 140-2 Level 3, hỗ trợ quản lý khóa BYOK. (Mô phỏng đã đối chiếu tài liệu mẫu: ${tState.kt14FileName}).`
      : `Hệ thống đáp ứng chuẩn liên thông dữ liệu y tế HL7 FHIR R4 và mã hóa AES-256. (Mô phỏng đã đối chiếu tài liệu mẫu: ${tState.kt14FileName}).`;
    techCitations = isDongNai
      ? ['Vault:DS-Thales-HSM-v7.4#p.3', 'Vault:Partner-Auth-2026#p.1']
      : ['Vault:Cert-HL7-FHIR-R4#p.4'];
  } else if (kt14PendingExternal) {
    techDraftText = `[ĐÃ CHỌN TỆP NGOÀI — CHỜ OCR & KỸ SƯ ĐỐI CHIẾU] Đã nhận tệp "${tState.kt14FileName}". Prototype Vòng 1 chưa chạy OCR/đọc nội dung thực tế nên KHÔNG tự xác minh và KHÔNG gắn trích dẫn tài liệu mẫu. Để kiểm thử luồng đã đối chiếu nguồn, dùng nút "Mô phỏng nạp tệp mẫu".`;
    techCitations = [];
  } else {
    techDraftText = isDongNai
      ? '[BỊ KHÓA BỞI CITATION LOCK] AegisBid OS từ chối tự sinh cam kết FIPS 140-2 Level 3 do chưa có datasheet gốc được đối chiếu trong Sovereign Vault.'
      : '[BỊ KHÓA BỞI CITATION LOCK] AegisBid OS từ chối tự sinh cam kết HL7 FHIR R4 do chưa có chứng nhận gốc được đối chiếu cho gói Cần Thơ.';
    techCitations = [];
  }

  draftItems.push({
    code: techCode,
    requirement: isDongNai
      ? 'Module mã hóa khóa phần cứng HSM đạt chuẩn FIPS 140-2 Level 3, hỗ trợ quản lý khóa khách hàng (BYOK).'
      : 'Cổng dịch vụ bệnh nhân & kho dữ liệu hỗ trợ chuẩn liên thông HL7 FHIR R4, mã hóa AES-256.',
    draftText: techDraftText,
    citations: techCitations,
    locked: !hsmUnlocked,
    pendingExternal: kt14PendingExternal,
    lockType: 'kt14'
  });

  const draftCards = draftItems.map(item => {
    const borderColor = item.pendingExternal || item.recheckPending
      ? 'var(--color-warning)'
      : (item.locked ? 'var(--color-danger)' : 'var(--color-success)');
    const badgeClass = item.pendingExternal || item.recheckPending
      ? 'badge-warning'
      : (item.locked ? 'badge-danger' : 'badge-success');
    const badgeText = item.pendingExternal
      ? '⏳ ĐÃ CHỌN TỆP · CHỜ ĐỐI CHIẾU NỘI DUNG'
      : (item.recheckPending
        ? '⏳ CHỜ KIỂM TRA LẠI (PHỤ LỤC v1.1)'
        : (item.locked ? '🔒 KHÓA / CHƯA ĐỦ MINH CHỨNG' : '✓ ĐÁP ỨNG ĐẦY ĐỦ (ĐÃ TRÍCH DẪN)'));

    return `
      <article class="card" style="border-left:4px solid ${borderColor};">
        <div class="card-header">
          <div>
            <div class="card-title">
              <span class="mono">${item.code}</span>
              <span class="badge ${badgeClass}">${badgeText}</span>
            </div>
            <div class="card-subtitle">${item.requirement}</div>
          </div>
          ${item.locked && item.lockType === 'kt14'
            ? `<div style="display:flex; gap:0.4rem; flex-wrap:wrap; align-items:center;">
                 <input type="file" id="kt14FileInput" accept=".pdf,.png,.jpg" class="sr-only" aria-label="Chọn tệp tài liệu kỹ thuật" />
                 <button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-03">+ Chọn Tệp Từ Máy</button>
                 <button class="btn btn-secondary btn-sm" data-action="confirm-kt14-sample">Mô phỏng nạp tệp mẫu</button>
               </div>`
            : (item.locked && item.lockType === 'nl03'
              ? `<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Nạp HĐ 09/2024 (15/05/2024)</button>`
              : (item.recheckPending
                ? `<button class="btn btn-primary btn-sm" data-action="verify-kt11-addendum">✓ Xác nhận lại SLA 99,98%</button>`
                : `<span class="badge badge-neutral">SmartBot Nâng cao (Mô phỏng)</span>`))}
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:0.75rem;">
          <p style="font-size:0.875rem; color:${item.locked && !item.pendingExternal ? 'var(--color-danger)' : 'var(--color-text-primary)'};">${item.draftText}</p>
          <div style="display:flex; gap:0.5rem; flex-wrap:wrap; align-items:center;">
            ${item.citations.length > 0
              ? item.citations.map(c => `<button class="citation-tag" data-action="inspect-citation" data-citation="${c}">📄 ${c}</button>`).join('')
              : `<span class="missing-lock">${item.pendingExternal ? 'CHỜ OCR & KỸ SƯ XÁC MINH NỘI DUNG TỆP TẢI LÊN' : 'KHÔNG TỰ BỊA THÔNG SỐ · YÊU CẦU ĐỐI CHIẾU TÀI LIỆU GỐC'}</span>`}
          </div>
        </div>
      </article>
    `;
  }).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Soạn thảo Citation-Lock &amp; Voice Bid War-Room</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Gói ${tender.id} · Tách bạch "Đã chọn tệp ngoài" (chờ OCR/kỹ sư đối chiếu) với "Đã xác minh nguồn" để tránh bịa trích dẫn.
        </p>
      </div>
      <button class="btn btn-primary" data-action="go-audit">Chuyển sang Giả lập Tổ Chấm thầu →</button>
    </div>

    <section class="grid-split">
      <div style="display:flex; flex-direction:column; gap:1rem;">
        ${draftCards}
      </div>

      <article class="card">
        <div class="card-header">
          <div>
            <h2 class="card-title">Voice Bid War-Room (Họp Chốt Chiến lược)</h2>
            <div class="card-subtitle">${WAR_ROOM_TRANSCRIPT.duration}</div>
          </div>
          <span class="badge badge-teal">SmartVoice STT (Mô phỏng)</span>
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:1rem;">
          <div class="evidence-box">
            <div style="font-weight:700; margin-bottom:0.3rem;">${WAR_ROOM_TRANSCRIPT.meetingTitle}</div>
            <div style="font-size:0.8125rem; color:var(--color-text-secondary);">${WAR_ROOM_TRANSCRIPT.summary}</div>
          </div>

          <div style="display:flex; flex-direction:column; gap:0.6rem;">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted);">
              Action Items trích xuất (${WAR_ROOM_TRANSCRIPT.actionItems.length})
            </div>
            ${WAR_ROOM_TRANSCRIPT.actionItems.map(a => `
              <div style="padding:0.65rem 0.8rem; border:1px solid var(--color-border-default); border-radius:6px; font-size:0.8125rem;">
                <div style="display:flex; justify-content:space-between; margin-bottom:0.2rem;">
                  <strong>${a.owner} (${a.reqId})</strong>
                  <span class="mono" style="color:var(--color-text-muted);">Hạn: ${a.due}</span>
                </div>
                <div>${a.text}</div>
              </div>
            `).join('')}
          </div>

          <button class="btn ${tState.warRoomSynced ? 'btn-success' : 'btn-primary'}" data-action="sync-warroom" ${tState.warRoomSynced ? 'disabled' : ''}>
            ${tState.warRoomSynced ? '✓ Đã đồng bộ 3 Action Items sang Ma trận Tuân thủ' : '⚡ Đẩy 3 Action Items vào Ma trận Tuân thủ'}
          </button>
        </div>
      </article>
    </section>
  `;
}
