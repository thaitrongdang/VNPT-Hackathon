import { WAR_ROOM_TRANSCRIPT } from '../data.js';

export function renderDrafting(state) {
  const hsmUnlocked = state.flags['RED-03'].resolved;
  const validContracts = state.getValidContractsForTender();
  const nl03Ok = validContracts.length >= 2;

  const draftItems = [
    {
      code: 'KT-11',
      requirement: 'Hạ tầng Cloud đạt chuẩn ISO/IEC 27001, ISO/IEC 27017, ATTT Cấp độ 3 và SLA ≥ 99,95% (v1.1: 99,98%).',
      draftText: 'Nhà thầu triển khai lớp dữ liệu nhạy cảm trên phân vùng VNPT Cloud đạt chứng nhận ISO/IEC 27001, ISO/IEC 27017 và hồ sơ ATTT cấp độ 3; kiến trúc Active-Active đa vùng sẵn sàng đảm bảo SLA 99,98% kèm RPO ≤ 15 phút.',
      citations: ['Vault:Cat-SovCloud-2025#p.14', 'Vault:Cert-ATTT-L3#p.2'],
      locked: false
    },
    {
      code: 'NL-03',
      requirement: 'Kê khai 02 hợp đồng tương tự ≥ 24,25 tỷ VNĐ nghiệm thu trong 36 tháng (08/01/2024 – 08/01/2027).',
      draftText: nl03Ok
        ? `Đạt 2/2 hợp đồng trong khung 36 tháng: (1) ${validContracts[0].code} (${validContracts[0].value}, nghiệm thu ${validContracts[0].completedDate}); (2) ${validContracts[1].code} (${validContracts[1].value}, nghiệm thu ${validContracts[1].completedDate}). Đã loại tự động HĐ 08/2023 (22/09/2023) do ngoài hạn.`
        : '[CẦN XÁC MINH — MỚI ĐẠT 1/2 HỢP ĐỒNG] Chỉ HĐ 14/2024 (18/11/2024) nằm trong khung 36 tháng kể từ 08/01/2027. HĐ 08/2023 (22/09/2023) bị Rule Engine loại vì trước mốc 08/01/2024. Vui lòng nạp thêm 01 hợp đồng hợp lệ.',
      citations: nl03Ok ? ['Vault:HD-2024-14#p.22', 'Vault:HD-2024-09#p.17'] : ['Vault:HD-2024-14#p.22'],
      locked: !nl03Ok,
      lockType: 'nl03'
    },
    {
      code: 'KT-14',
      requirement: 'Module mã hóa khóa phần cứng HSM đạt chuẩn FIPS 140-2 Level 3, hỗ trợ quản lý khóa khách hàng (BYOK).',
      draftText: hsmUnlocked
        ? `Nhà thầu tích hợp thiết bị mã hóa khóa phần cứng Thales Luna HSM v7.4 đạt chứng nhận FIPS 140-2 Level 3, hỗ trợ quản lý khóa BYOK. (Minh chứng đã xác minh: ${state.kt14FileName}).`
        : '[BỊ KHÓA BỞI CITATION LOCK] AegisBid OS từ chối tự sinh cam kết FIPS 140-2 Level 3 do chưa có datasheet gốc trong Sovereign Vault. Vui lòng chọn tệp hoặc xác minh minh chứng để mở khóa.',
      citations: hsmUnlocked ? ['Vault:DS-Thales-HSM-v7.4#p.3', 'Vault:Partner-Auth-2026#p.1'] : [],
      locked: !hsmUnlocked,
      lockType: 'kt14'
    }
  ];

  const draftCards = draftItems.map(item => `
    <article class="card" style="border-left:4px solid ${item.locked ? 'var(--color-danger)' : 'var(--color-success)'};">
      <div class="card-header">
        <div>
          <div class="card-title">
            <span class="mono">${item.code}</span>
            <span class="badge ${item.locked ? 'badge-danger' : 'badge-success'}">
              ${item.locked ? '🔒 KHÓA / CHƯA ĐỦ MINH CHỨNG' : '✓ ĐÁP ỨNG ĐẦY ĐỦ (ĐÃ TRÍCH DẪN)'}
            </span>
          </div>
          <div class="card-subtitle">${item.requirement}</div>
        </div>
        ${item.locked && item.lockType === 'kt14'
          ? `<div style="display:flex; gap:0.4rem; flex-wrap:wrap; align-items:center;">
               <input type="file" id="kt14FileInput" accept=".pdf,.png,.jpg" class="sr-only" aria-label="Chọn tệp datasheet HSM" />
               <button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-03">+ Chọn Tệp Datasheet HSM</button>
               <button class="btn btn-secondary btn-sm" data-action="confirm-kt14-sample">Mô phỏng nạp tệp mẫu</button>
             </div>`
          : (item.locked && item.lockType === 'nl03'
            ? `<button class="btn btn-primary btn-sm" data-action="add-valid-contract">+ Nạp HĐ 09/2024 (15/05/2024)</button>`
            : `<span class="badge badge-neutral">SmartBot Nâng cao (Mô phỏng)</span>`)}
      </div>
      <div class="card-body" style="display:flex; flex-direction:column; gap:0.75rem;">
        <p style="font-size:0.875rem; color:${item.locked ? 'var(--color-danger)' : 'var(--color-text-primary)'};">${item.draftText}</p>
        <div style="display:flex; gap:0.5rem; flex-wrap:wrap; align-items:center;">
          ${item.citations.length > 0
            ? item.citations.map(c => `<button class="citation-tag" data-action="inspect-citation" data-citation="${c}">📄 ${c}</button>`).join('')
            : `<span class="missing-lock">KHÔNG TỰ BỊA THÔNG SỐ · YÊU CẦU CHỌN TỆP &amp; XÁC MINH</span>`}
        </div>
      </div>
    </article>
  `).join('');

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Soạn thảo Citation-Lock &amp; Voice Bid War-Room</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Mọi thông số trong E-HSDT bắt buộc gắn thẻ nguồn từ Sovereign Vault. Mở khóa mục thiếu minh chứng yêu cầu chọn tệp hoặc hộp thoại xác minh con người.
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

          <button class="btn ${state.warRoomSynced ? 'btn-success' : 'btn-primary'}" data-action="sync-warroom" ${state.warRoomSynced ? 'disabled' : ''}>
            ${state.warRoomSynced ? '✓ Đã đồng bộ 3 Action Items sang Ma trận Tuân thủ' : '⚡ Đẩy 3 Action Items vào Ma trận Tuân thủ'}
          </button>
        </div>
      </article>
    </section>
  `;
}
