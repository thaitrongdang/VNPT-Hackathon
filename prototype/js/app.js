import {
  BASE_REQUIREMENTS,
  BATCH_OPPORTUNITIES,
  CLARIFICATION_LETTER_TEMPLATE,
  INITIAL_CONTRACTS,
  STANDBY_VALID_CONTRACT,
  TENDER_PROFILES
} from './data.js';
import { renderTriage } from './views/triage.js';
import { renderOverview } from './views/overview.js';
import { renderShredder } from './views/shredder.js';
import { renderDrafting } from './views/drafting.js';
import { renderAudit } from './views/audit.js';
import { renderVault } from './views/vault.js';

function parseVnDate(str) {
  const [d, m, y] = str.split('/').map(Number);
  return new Date(y, m - 1, d);
}

function makeInitialFlags() {
  return {
    'RED-01':  { id: 'RED-01',  resolved: false, delta: 6 },  // Bond validity 138 < 150
    'RED-01B': { id: 'RED-01B', resolved: false, delta: 6 },  // Webform 48.12B vs PDF 48.135B
    'RED-02':  { id: 'RED-02',  resolved: false, delta: 10 }, // Staff conflict -> Tran Q. T.
    'RED-03':  { id: 'RED-03',  resolved: false, delta: 7 }   // KT-14 HSM datasheet lock
  };
}

const state = {
  view: 'overview',
  activeTenderId: 'IB2500489210-00',
  role: 'bid_manager',
  cloud: 'vnpt',
  shredderFilter: 'all',
  selectedReqId: BASE_REQUIREMENTS[1].id,
  showAddendumDiff: false,
  sharedArchitectResolved: false,
  voiceBriefPlaying: false,
  voiceElapsedSec: 0,
  warRoomSynced: false,
  maskPii: true,
  standbyContractAdded: false,
  kt14FileName: 'DS-Thales-HSM-v7.4.pdf',
  flags: makeInitialFlags(),

  getActiveTender() {
    return TENDER_PROFILES[this.activeTenderId] || TENDER_PROFILES['IB2500489210-00'];
  },

  getEvaluatedContracts() {
    const tender = this.getActiveTender();
    const closing = parseVnDate(tender.closingDate);
    const earliest = new Date(closing.getFullYear() - 3, closing.getMonth(), closing.getDate());
    const list = this.standbyContractAdded
      ? [INITIAL_CONTRACTS[0], STANDBY_VALID_CONTRACT, INITIAL_CONTRACTS[1], INITIAL_CONTRACTS[2]]
      : INITIAL_CONTRACTS;

    return list.map(c => {
      const dt = parseVnDate(c.completedDate);
      const isValid = dt >= earliest && dt <= closing;
      return {
        ...c,
        isValid,
        validityLabel: isValid
          ? `Hợp lệ (Trong khung 36 tháng: ≥ ${tender.cutoff36m} · Đủ nghiệm thu)`
          : `Ngoài hạn 36 tháng (Trước mốc ${tender.cutoff36m} · Rule Engine tự loại)`
      };
    });
  },

  getValidContractsForTender() {
    return this.getEvaluatedContracts().filter(c => c.isValid);
  },

  getRequirements() {
    const nl03Valid = this.getValidContractsForTender().length >= 2;
    return BASE_REQUIREMENTS.map(r => {
      let resolved = false;
      if (r.isTrap) {
        resolved = false; // Traps stay pending Legal review
      } else if (r.id === 'NL-03') {
        resolved = nl03Valid;
      } else if (r.linkedFlags.length === 0) {
        resolved = true;
      } else {
        resolved = r.linkedFlags.every(fid => this.flags[fid]?.resolved);
      }
      return { ...r, resolved };
    });
  },

  getOpenBlockerCount() {
    const f = this.flags;
    const agent1Open = !(f['RED-01'].resolved && f['RED-01B'].resolved) ? 1 : 0;
    const agent2Open = !f['RED-02'].resolved ? 1 : 0;
    const agent3Open = !f['RED-03'].resolved ? 1 : 0;
    return agent1Open + agent2Open + agent3Open;
  },

  getReviewScore() {
    const base = 68;
    const bonus = Object.values(this.flags).reduce((acc, fl) => acc + (fl.resolved ? fl.delta : 0), 0);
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
let voiceInterval;

function showToast(msg) {
  clearTimeout(toastTimer);
  toastEl.textContent = msg;
  toastEl.hidden = false;
  toastTimer = setTimeout(() => { toastEl.hidden = true; }, 3000);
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

function updateTopbarAndNav() {
  const tender = state.getActiveTender();
  const codeRow = document.querySelector('.tender-code-row');
  if (codeRow) {
    codeRow.innerHTML = `
      <span class="badge badge-primary mono">TBMT: ${tender.id}</span>
      <span class="badge badge-teal">Giá gói: ${tender.budgetShort}</span>
      <span class="badge badge-warning">Đóng thầu: ${tender.closingDate}</span>
      <span class="badge badge-neutral">Prototype · Dữ liệu mô phỏng</span>
    `;
  }
  const nameEl = document.querySelector('.tender-name');
  if (nameEl) {
    nameEl.textContent = tender.shortName;
    nameEl.title = tender.name;
  }

  const openBlockers = state.getOpenBlockerCount();
  const auditBadge = document.getElementById('nav-audit-count');
  auditBadge.textContent = openBlockers === 0 ? 'Sạch' : `${openBlockers} Lỗi`;
  auditBadge.classList.toggle('danger', openBlockers > 0);

  const draftBadge = document.getElementById('nav-draft-count');
  draftBadge.textContent = state.flags['RED-03'].resolved ? '22/22' : '1 Khóa';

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
  updateTopbarAndNav();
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

function openClarificationLetter() {
  openModal(
    'Dự thảo Công văn Đề nghị Làm rõ E-HSMT (Mô phỏng)',
    'Căn cứ Luật 22/2023/QH15 (Điều 44), NĐ 214/2025/NĐ-CP & Thông tư 79/2025/TT-BTC · Bắt buộc Pháp chế đối chiếu & ký số',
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

function openKt14VerifyModal() {
  openModal(
    'Xác minh & Chọn Tệp Datasheet HSM (KT-14)',
    'Cơ chế Citation Lock yêu cầu chọn tệp minh chứng hoặc xác nhận tài liệu gốc trước khi mở khóa mục KT-14',
    `<div style="display:flex; flex-direction:column; gap:1rem;">
       <div class="evidence-box">Chọn tệp datasheet PDF/ảnh của thiết bị HSM FIPS 140-2 Level 3 từ máy để kiểm toàn vẹn SHA-256 trước khi gắn nguồn.</div>
       <input type="file" id="kt14FileChooser" accept=".pdf,.png,.jpg" aria-label="Chọn tệp datasheet HSM" />
       <div style="display:flex; justify-content:flex-end; gap:0.5rem;">
         <button class="btn btn-primary btn-sm" id="confirmKt14Btn">Xác nhận nạp &amp; Mở khóa KT-14</button>
       </div>
     </div>`
  );
  const input = document.getElementById('kt14FileChooser');
  document.getElementById('confirmKt14Btn')?.addEventListener('click', () => {
    const picked = input?.files?.[0]?.name || 'DS-Thales-HSM-v7.4.pdf';
    state.kt14FileName = picked;
    state.flags['RED-03'].resolved = true;
    closeModal();
    render();
    showToast(`Đã xác minh tệp ${picked} & mở khóa Citation Lock mục KT-14!`);
  });
}

function downloadAuditPackage() {
  const tender = state.getActiveTender();
  const payload = {
    product: 'AegisBid OS v3.0 (Prototype · Dữ liệu mô phỏng)',
    team: 'Hustler (Thái Trọng Đăng, Vi Tuấn Khoa, Lê Huỳnh Tấn Vũ)',
    tenderId: tender.id,
    closingDate: tender.closingDate,
    openBlockers: state.getOpenBlockerCount(),
    reviewReadinessScorePct: state.getReviewScore(),
    legalFramework: 'Luật 22/2023/QH15 · NĐ 214/2025/NĐ-CP · Thông tư 79/2025/TT-BTC',
    requirements: state.getRequirements().map(r => ({ id: r.id, resolved: r.resolved, citation: r.citation })),
    generatedAt: new Date().toISOString()
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `AegisBid_Audit_Package_${tender.id}.json`;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  showToast(`Đã tải xuống gói báo cáo kiểm toán AegisBid_Audit_Package_${tender.id}.json!`);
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
  state.maskPii = true; // Always re-mask PII on any role switch (Decree 13/2023)
  render();
  showToast('SmartUX mô phỏng đã chuyển vai trò & tự động ẩn danh lại dữ liệu PII.');
});

document.getElementById('cloudSelect').addEventListener('change', e => {
  state.cloud = e.target.value;
  render();
  showToast(`Đã chuyển hạ tầng mục tiêu sang ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC (G-AsiaPacific)'}.`);
});

modalCloseBtn.addEventListener('click', closeModal);
modalBackdrop.addEventListener('click', e => { if (e.target === modalBackdrop) closeModal(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && !modalBackdrop.hidden) closeModal(); });

// Keyboard support for selecting Shredder requirement rows
appContent.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  const reqRow = e.target.closest('[data-select-req]');
  if (reqRow) {
    e.preventDefault();
    state.selectedReqId = reqRow.dataset.selectReq;
    render();
  }
});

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
  else if (action === 'go-triage') { state.view = 'triage'; render(); }
  else if (action === 'go-shredder') { state.view = 'shredder'; render(); }
  else if (action === 'go-drafting') { state.view = 'drafting'; render(); }
  else if (action === 'go-overview') {
    if (actionBtn.dataset.tenderId && TENDER_PROFILES[actionBtn.dataset.tenderId]) {
      state.activeTenderId = actionBtn.dataset.tenderId;
    }
    state.view = 'overview';
    render();
  }
  else if (action === 'toggle-addendum') {
    state.showAddendumDiff = !state.showAddendumDiff;
    render();
  }
  else if (action === 'toggle-shared-architect') {
    state.sharedArchitectResolved = !state.sharedArchitectResolved;
    render();
    showToast(state.sharedArchitectResolved
      ? 'Đã bố trí chuyên gia dự phòng Trần Q. T. (eKYC) — cả 2 gói GO sẵn sàng song song!'
      : 'Đã hoàn tác mô phỏng phân bổ chuyên gia.');
  }
  else if (action === 'add-valid-contract') {
    state.standbyContractAdded = true;
    render();
    showToast('Đã nạp HĐ 09/2024/HĐKT (15/05/2024 · 26,5 tỷ) — NL-03 cập nhật từ 1/2 lên 2/2 hợp lệ!');
  }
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
    clearInterval(voiceInterval);
    if (state.voiceBriefPlaying) {
      if (state.voiceElapsedSec >= 90) state.voiceElapsedSec = 0;
      voiceInterval = setInterval(() => {
        state.voiceElapsedSec = (state.voiceElapsedSec + 1) % 91;
        const timerEl = document.getElementById('voiceTimer');
        if (timerEl) {
          const m = String(Math.floor(state.voiceElapsedSec / 60)).padStart(2, '0');
          const s = String(state.voiceElapsedSec % 60).padStart(2, '0');
          timerEl.textContent = `${m}:${s} / 01:30`;
        }
      }, 1000);
      showToast('Đang phát mô phỏng Audio Briefing (VNPT SmartVoice TTS)...');
    } else {
      showToast('Đã tạm dừng Audio Briefing.');
    }
    render();
  }
  else if (action === 'toggle-pii') {
    if (state.role !== 'admin') {
      state.maskPii = true;
      showToast('RBAC (NĐ 13/2023): Vai trò hiện tại không có quyền Admin để hiển thị CCCD gốc.');
      return;
    }
    state.maskPii = !state.maskPii;
    render();
  }
  else if (action === 'sync-warroom') {
    state.warRoomSynced = true;
    render();
    showToast('Đã đồng bộ 3 Action Items từ War-Room sang Ma trận Tuân thủ (tab Shredder)!');
  }
  else if (action === 'fix-flag') {
    const fid = actionBtn.dataset.flagId;
    if (fid === 'RED-03' && state.view === 'drafting') {
      const fileInput = document.getElementById('kt14FileInput');
      if (fileInput) {
        fileInput.onchange = () => {
          const picked = fileInput.files?.[0]?.name;
          if (!picked) return;
          state.kt14FileName = picked;
          state.flags['RED-03'].resolved = true;
          render();
          showToast(`Đã xác minh tệp ${picked} & mở khóa Citation Lock mục KT-14!`);
        };
        fileInput.click();
      }
      return;
    }
    if (state.flags[fid]) {
      state.flags[fid].resolved = true;
      render();
      showToast(`Đã xác minh ${fid} · Còn ${state.getOpenBlockerCount()} điều kiện chặn.`);
    }
  }
  else if (action === 'confirm-kt14-sample') {
    state.kt14FileName = 'DS-Thales-HSM-v7.4.pdf';
    state.flags['RED-03'].resolved = true;
    render();
    showToast('Đã mô phỏng nạp tệp mẫu DS-Thales-HSM-v7.4.pdf & mở khóa KT-14!');
  }
  else if (action === 'fix-all-flags') {
    Object.values(state.flags).forEach(fl => { fl.resolved = true; });
    state.standbyContractAdded = true;
    render();
    showToast('Đã mô phỏng xác minh toàn bộ điều kiện chặn! Cổng xuất hồ sơ đã mở.');
  }
  else if (action === 'reset-audit') {
    state.flags = makeInitialFlags();
    render();
    showToast('Đã khôi phục trạng thái kiểm toán ban đầu (3 tác nhân đang báo lỗi).');
  }
  else if (action === 'open-letter') {
    openClarificationLetter();
  }
  else if (action === 'inspect-citation') {
    const cit = actionBtn.dataset.citation;
    openModal(
      `Xác minh Nguồn Trích dẫn (${cit})`,
      'Cơ chế Citation Lock · Đối chiếu tài liệu gốc trong Sovereign Capability Vault',
      `<div class="evidence-box"><strong>Mã tài liệu nội bộ:</strong> <span class="mono">${cit}</span><br/><br/>
       Tài liệu gốc đã được trích xuất, kiểm toàn vẹn SHA-256 và lưu trữ riêng tư trong ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC'}. Mọi cam kết kỹ thuật sinh ra đều gắn kết cứng với đoạn trích này để loại bỏ rủi ro hallucination.</div>`
    );
  }
  else if (action === 'export-ready') {
    downloadAuditPackage();
  }
});

render();
