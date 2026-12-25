import { DRAFT_ITEMS, WAR_ROOM_TRANSCRIPT } from '../data.js';

export function renderDrafting(state) {
  const hsmUnlocked = state.redFlags[2].resolved;

  const draftCards = DRAFT_ITEMS.map(item => {
    const isLocked = item.locked && !hsmUnlocked;
    const text = item.code === 'KT-14' && hsmUnlocked
      ? 'Nhà thầu tích hợp thiết bị mã hóa khóa phần cứng Thales Luna HSM v7.4 đạt chứng nhận FIPS 140-2 Level 3, hỗ trợ đầy đủ quản lý khóa BYOK theo phân quyền tách biệt với nhà cung cấp hạ tầng Cloud.'
      : item.draftText;
    const citations = item.code === 'KT-14' && hsmUnlocked
      ? ['Vault:DS-Thales-HSM-v7.4#p.3', 'Vault:Partner-Auth-2026#p.1']
      : item.citations;

    return `
      <article class="card" style="border-left:4px solid ${isLocked ? 'var(--color-danger)' : 'var(--color-success)'};">
        <div class="card-header">
          <div>
            <div class="card-title">
              <span class="mono">${item.code}</span>
              <span class="badge ${isLocked ? 'badge-danger' : 'badge-success'}">
                ${isLocked ? '🔒 KHÓA BỞI CITATION LOCK' : '✓ ĐÁP ỨNG ĐẦY ĐỦ (ĐÃ TRÍCH DẪN)'}
              </span>
            </div>
            <div class="card-subtitle">${item.requirement}</div>
          </div>
          ${isLocked
            ? `<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-03">+ Nạp Datasheet HSM &amp; Mở khóa</button>`
            : `<span class="badge badge-neutral">SmartBot Nâng cao RAG</span>`}
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:0.75rem;">
          <p style="font-size:0.875rem; color:${isLocked ? 'var(--color-danger)' : 'var(--color-text-primary)'};">${text}</p>
          <div style="display:flex; gap:0.5rem; flex-wrap:wrap; align-items:center;">
            ${citations.length > 0
              ? citations.map(c => `<button class="citation-tag" data-action="inspect-citation" data-citation="${c}">📄 ${c}</button>`).join('')
              : `<span class="missing-lock">KHÔNG TỰ BỊA THÔNG SỐ · CHỜ MINH CHỨNG CON NGƯỜI</span>`}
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
          Mọi thông số trong E-HSDT đều bắt buộc gắn thẻ nguồn trực tiếp từ Sovereign Vault — chặn 100% lỗi LLM tự bịa số liệu kỹ thuật.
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
          <span class="badge badge-teal">SmartVoice STT + GenAI</span>
        </div>
        <div class="card-body" style="display:flex; flex-direction:column; gap:1rem;">
          <div class="evidence-box">
            <div style="font-weight:700; margin-bottom:0.3rem;">${WAR_ROOM_TRANSCRIPT.meetingTitle}</div>
            <div style="font-size:0.8125rem; color:var(--color-text-secondary);">${WAR_ROOM_TRANSCRIPT.summary}</div>
          </div>

          <div style="display:flex; flex-direction:column; gap:0.6rem;">
            <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted);">
              Action Items trích xuất tự động (${WAR_ROOM_TRANSCRIPT.actionItems.length})
            </div>
            ${WAR_ROOM_TRANSCRIPT.actionItems.map(a => `
              <div style="padding:0.65rem 0.8rem; border:1px solid var(--color-border-default); border-radius:6px; font-size:0.8125rem;">
                <div style="display:flex; justify-content:space-between; margin-bottom:0.2rem;">
                  <strong>${a.owner}</strong>
                  <span class="mono" style="color:var(--color-text-muted);">Hạn: ${a.due}</span>
                </div>
                <div>${a.text}</div>
              </div>
            `).join('')}
          </div>

          <button class="btn ${state.warRoomSynced ? 'btn-success' : 'btn-primary'}" data-action="sync-warroom" ${state.warRoomSynced ? 'disabled' : ''}>
            ${state.warRoomSynced ? '✓ Đã đồng bộ 3 Action Items vào Ma trận Tuân thủ' : '⚡ Đẩy 3 Action Items vào Ma trận Tuân thủ'}
          </button>
        </div>
      </article>
    </section>
  `;
}
