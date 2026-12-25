import { AUDIT_RED_FLAGS, BATCH_OPPORTUNITIES, CLARIFICATION_LETTER_TEMPLATE, REQUIREMENTS } from './data.js';
import { renderTriage } from './views/triage.js';
import { renderOverview } from './views/overview.js';
import { renderShredder } from './views/shredder.js';
import { renderDrafting } from './views/drafting.js';
import { renderAudit } from './views/audit.js';
import { renderVault } from './views/vault.js';

const state = {
  view: 'overview',
  role: 'bid_manager',
  cloud: 'vnpt',
  shredderFilter: 'all',
  selectedReqId: REQUIREMENTS[1].id,
  voiceBriefPlaying: false,
  warRoomSynced: false,
  maskPii: true,
  redFlags: AUDIT_RED_FLAGS.map(f => ({ ...f })),
  getSurvivalScore() {
    const base = 68;
    const bonus = this.redFlags.reduce((acc, f) => acc + (f.resolved ? f.scoreDelta : 0), 0);
    return Math.min(97, base + bonus);
  }
};

const appContent = document.getElementById('appContent');
const sidebar = document.getElementById('sidebar');
const modalBackdrop = document.getElementById('modalBackdrop');
const modalTitle = document.getElementById('modalTitle');
const modalSubtitle = document.getElementById('modalSubtitle');
const modalBody = document.getElementById('modalBody');
const modalCloseBtn = document.getElementById('modalCloseBtn');
const toastEl = document.getElementById('toast');

let toastTimer;
function showToast(msg) {
  clearTimeout(toastTimer);
  toastEl.textContent = msg;
  toastEl.hidden = false;
  toastTimer = setTimeout(() => { toastEl.hidden = true; }, 3200);
}

function openModal(title, subtitle, html) {
  modalTitle.textContent = title;
  modalSubtitle.textContent = subtitle;
  modalBody.innerHTML = html;
  modalBackdrop.hidden = false;
  modalCloseBtn.focus();
}

function closeModal() {
  modalBackdrop.hidden = true;
}

function updateNavBadges() {
  const openFlags = state.redFlags.filter(f => !f.resolved).length;
  const auditBadge = document.getElementById('nav-audit-count');
  auditBadge.textContent = openFlags === 0 ? 'Sạch' : `${openFlags} Lỗi`;
  auditBadge.classList.toggle('danger', openFlags > 0);

  const draftBadge = document.getElementById('nav-draft-count');
  draftBadge.textContent = state.redFlags[2].resolved ? '22/22' : '1 Khóa';

  const sovereignEl = document.getElementById('sovereign-indicator');
  sovereignEl.innerHTML = `<span aria-hidden="true">●</span><span>${
    state.cloud === 'vnpt' ? 'VNPT Cloud · ATTT Cấp 3' : 'AWS Private VPC · GAPV'
  }</span>`;

  document.querySelectorAll('.nav-item').forEach(btn => {
    if (btn.dataset.view === state.view) btn.setAttribute('aria-current', 'page');
    else btn.removeAttribute('aria-current');
  });
}

function render() {
  updateNavBadges();
  const views = {
    triage: renderTriage,
    overview: renderOverview,
    shredder: renderShredder,
    drafting: renderDrafting,
    audit: renderAudit,
    vault: renderVault
  };
  appContent.innerHTML = views[state.view](state);
}

// Navigation & Topbar listeners
document.querySelectorAll('.nav-item').forEach(btn => {
  btn.addEventListener('click', () => {
    state.view = btn.dataset.view;
    sidebar.classList.remove('is-open');
    render();
  });
});

document.getElementById('mobileMenuBtn').addEventListener('click', () => {
  sidebar.classList.toggle('is-open');
});

document.getElementById('roleSelect').addEventListener('change', e => {
  state.role = e.target.value;
  render();
  showToast('SmartUX SDK đã điều chỉnh giao diện theo vai trò mới.');
});

document.getElementById('cloudSelect').addEventListener('change', e => {
  state.cloud = e.target.value;
  render();
  showToast(`Đã chuyển chế độ triển khai sang ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC (G-AsiaPacific)'}.`);
});

modalCloseBtn.addEventListener('click', closeModal);
modalBackdrop.addEventListener('click', e => { if (e.target === modalBackdrop) closeModal(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !modalBackdrop.hidden) closeModal(); });

// Event delegation inside main workspace
appContent.addEventListener('click', e => {
  const filterBtn = e.target.closest('[data-filter-req]');
  if (filterBtn) {
    state.shredderFilter = filterBtn.dataset.filterReq;
    render();
    return;
  }

  const reqRow = e.target.closest('[data-select-req]');
  if (reqRow) {
    state.selectedReqId = reqRow.dataset.selectReq;
    render();
    return;
  }

  const actionBtn = e.target.closest('[data-action]');
  if (!actionBtn) return;
  const action = actionBtn.dataset.action;

  if (action === 'go-audit') { state.view = 'audit'; render(); }
  else if (action === 'go-overview') { state.view = 'overview'; render(); }
  else if (action === 'go-drafting') { state.view = 'drafting'; render(); }
  else if (action === 'triage-inspect') {
    const t = BATCH_OPPORTUNITIES.find(x => x.id === actionBtn.dataset.tenderId);
    if (t) {
      openModal(
        `Phân tích Nhanh Cơ hội (${t.id})`,
        `${t.investor} · Giá gói ${t.budget} · Độ khớp Vault: ${t.fitScore}%`,
        `<div class="evidence-box"><strong>Gói thầu:</strong> ${t.name}<br/><br/><strong>Gap Analysis &amp; Khuyến nghị:</strong> ${t.gapSummary}</div>`
      );
    }
  }
  else if (action === 'toggle-voice') {
    state.voiceBriefPlaying = !state.voiceBriefPlaying;
    render();
    showToast(state.voiceBriefPlaying ? 'Đang phát Audio Briefing (VNPT SmartVoice TTS)...' : 'Đã tạm dừng Audio Briefing.');
  }
  else if (action === 'toggle-pii') {
    state.maskPii = !state.maskPii;
    render();
    showToast(state.maskPii ? 'Đã bật ẩn danh dữ liệu cá nhân theo NĐ 13/2023/NĐ-CP.' : 'Đã tạm mở CCCD theo quyền Admin (đã ghi Audit Log).');
  }
  else if (action === 'sync-warroom') {
    state.warRoomSynced = true;
    render();
    showToast('Đã đẩy 3 Action Items từ cuộc họp SmartVoice vào Ma trận Tuân thủ.');
  }
  else if (action === 'fix-flag') {
    const flag = state.redFlags.find(f => f.id === actionBtn.dataset.flagId);
    if (flag) {
      flag.resolved = true;
      render();
      showToast(`Đã khắc phục ${flag.id} · Bid Survival Score tăng lên ${state.getSurvivalScore()}%!`);
    }
  }
  else if (action === 'fix-all-flags') {
    state.redFlags.forEach(f => { f.resolved = true; });
    render();
    showToast('Đã khắc phục toàn bộ 3 lỗi Red-Flag! Bid Survival Score đạt 97%.');
  }
  else if (action === 'reset-audit') {
    state.redFlags = AUDIT_RED_FLAGS.map(f => ({ ...f }));
    render();
    showToast('Đã khôi phục kịch bản Giả lập Tổ Chấm thầu ban đầu (Survival Score 68%).');
  }
  else if (action === 'open-letter') {
    openModal(
      'Dự thảo Công văn Đề nghị Làm rõ E-HSMT (Tự động sinh từ Trap Radar)',
      'Căn cứ Luật Đấu thầu 22/2023/QH15 (Khoản 3 & 4 Điều 44), NĐ 24/2024 & Phụ lục 10 Thông tư 22/2024/TT-BKHĐT · Yêu cầu Pháp chế duyệt',
      `<div class="letter-paper">${CLARIFICATION_LETTER_TEMPLATE}</div>
       <div style="margin-top:1rem; display:flex; justify-content:flex-end; gap:0.5rem;">
         <button class="btn btn-primary btn-sm" id="copyLetterBtn">Sao chép nội dung công văn</button>
       </div>`
    );
    document.getElementById('copyLetterBtn')?.addEventListener('click', () => {
      navigator.clipboard?.writeText(CLARIFICATION_LETTER_TEMPLATE);
      showToast('Đã sao chép dự thảo Công văn làm rõ E-HSMT!');
    });
  }
  else if (action === 'inspect-citation') {
    const cit = actionBtn.dataset.citation;
    openModal(
      `Xác minh Nguồn Trích dẫn (${cit})`,
      'Cơ chế Citation Lock · 100% đối chiếu tài liệu gốc trong Sovereign Capability Vault',
      `<div class="evidence-box"><strong>Mã tài liệu nội bộ:</strong> <span class="mono">${cit}</span><br/><br/>
       Tài liệu gốc đã được VNPT SmartReader trích xuất, kiểm toàn vẹn SHA-256 và lưu trữ riêng tư trong ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC'}. Mọi cam kết kỹ thuật sinh ra đều gắn kết cứng với đoạn trích này để loại bỏ rủi ro hallucination.</div>`
    );
  }
  else if (action === 'export-ready') {
    showToast('Đã đóng gói bộ E-HSDT dự thảo & Báo cáo Kiểm toán (Bid Survival 97%) sẵn sàng ký số!');
  }
});

render();
