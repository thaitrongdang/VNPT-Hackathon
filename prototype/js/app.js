import {
  BASE_REQUIREMENTS,
  BATCH_OPPORTUNITIES,
  CAN_THO_REQUIREMENTS,
  INITIAL_CONTRACTS,
  PRIVACY_LEGAL_NOTE,
  STANDBY_VALID_CONTRACT,
  TENDER_PROFILES,
  buildClarificationLetter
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

function fmtBillion(val) {
  return Number(val).toFixed(2).replace(/\.?0+$/, '').replace('.', ',');
}

function makeInitialFlags() {
  return {
    'RED-01':  { id: 'RED-01',  resolved: false, delta: 6 },
    'RED-01B': { id: 'RED-01B', resolved: false, delta: 6 },
    'RED-02':  { id: 'RED-02',  resolved: false, delta: 10 },
    'RED-03':  { id: 'RED-03',  resolved: false, delta: 7 }
  };
}

function makeTenderState(tenderId) {
  const isDongNai = tenderId === 'IB2500489210-00';
  return {
    flags: makeInitialFlags(),
    standbyContractAdded: false,
    kt14Status: 'missing', // 'missing' | 'pending_review' | 'verified_sample'
    kt14FileName: null,
    kt11AddendumVerified: false,
    shredderFilter: 'all',
    selectedReqId: isDongNai ? BASE_REQUIREMENTS[1].id : CAN_THO_REQUIREMENTS[0].id,
    showAddendumDiff: false,
    warRoomSynced: false
  };
}

const state = {
  view: 'overview',
  activeTenderId: 'IB2500489210-00',
  role: 'bid_manager',
  cloud: 'vnpt',
  sharedArchitectResolved: false,
  voiceBriefPlaying: false,
  voiceElapsedSec: 0,
  maskPii: true,
  byTender: {
    'IB2500489210-00': makeTenderState('IB2500489210-00'),
    'IB2500491044-00': makeTenderState('IB2500491044-00')
  },

  getTenderState(tenderId = this.activeTenderId) {
    if (!this.byTender[tenderId]) {
      this.byTender[tenderId] = makeTenderState(tenderId);
    }
    return this.byTender[tenderId];
  },

  getActiveTender(tenderId = this.activeTenderId) {
    return TENDER_PROFILES[tenderId] || TENDER_PROFILES['IB2500489210-00'];
  },

  getBaseRequirementsForTender(tenderId = this.activeTenderId) {
    return tenderId === 'IB2500491044-00' ? CAN_THO_REQUIREMENTS : BASE_REQUIREMENTS;
  },

  getEvaluatedContracts(tenderId = this.activeTenderId) {
    const tender = this.getActiveTender(tenderId);
    const tState = this.getTenderState(tenderId);
    const closing = parseVnDate(tender.closingDate);
    const earliest = new Date(closing.getFullYear() - 3, closing.getMonth(), closing.getDate());
    const reqList = this.getBaseRequirementsForTender(tenderId);
    const minValue = reqList.find(r => r.id === 'NL-03')?.minValueBillion ?? tender.nl03MinBillion;

    const list = tState.standbyContractAdded
      ? [INITIAL_CONTRACTS[0], STANDBY_VALID_CONTRACT, INITIAL_CONTRACTS[1], INITIAL_CONTRACTS[2]]
      : INITIAL_CONTRACTS;

    return list.map(c => {
      const dt = parseVnDate(c.completedDate);
      const inPeriod = dt >= earliest && dt <= closing;
      const meetsValue = Number.isFinite(c.valueBillion) && Number.isFinite(minValue) && c.valueBillion >= minValue;
      const isValid = inPeriod && meetsValue;
      let validityLabel;
      if (isValid) {
        validityLabel = `Hợp lệ (Trong khung 36 tháng: ≥ ${tender.cutoff36m} · Đạt ≥ ${fmtBillion(minValue)} Tỷ · Đủ nghiệm thu)`;
      } else if (!inPeriod) {
        validityLabel = `Ngoài hạn 36 tháng (${tender.cutoff36m} – ${tender.closingDate})`;
      } else {
        validityLabel = `Chưa đạt giá trị tối thiểu ≥ ${fmtBillion(minValue)} Tỷ của NL-03`;
      }
      return { ...c, inPeriod, meetsValue, isValid, validityLabel };
    });
  },

  getValidContractsForTender(tenderId = this.activeTenderId) {
    return this.getEvaluatedContracts(tenderId).filter(c => c.isValid);
  },

  getRequirements(tenderId = this.activeTenderId) {
    const tState = this.getTenderState(tenderId);
    const nl03Valid = this.getValidContractsForTender(tenderId).length >= 2;
    return this.getBaseRequirementsForTender(tenderId).map(r => {
      let resolved = false;
      if (r.isTrap) {
        resolved = false;
      } else if (r.id === 'NL-03') {
        resolved = nl03Valid;
      } else if (r.linkedFlags.length === 0) {
        resolved = true;
      } else {
        resolved = r.linkedFlags.every(fid => tState.flags[fid]?.resolved);
      }
      const needsAddendumRecheck = Boolean(r.affectedByAddendum && r.id === 'KT-11' && !tState.kt11AddendumVerified);
      return { ...r, resolved, needsAddendumRecheck };
    });
  },

  getOpenBlockerCount(tenderId = this.activeTenderId) {
    return this.getRequirements(tenderId).filter(r => r.tier === 'pass_fail' && !r.resolved).length;
  },

  getReviewScore(tenderId = this.activeTenderId) {
    const tState = this.getTenderState(tenderId);
    const base = 68;
    const bonus = Object.values(tState.flags).reduce((acc, fl) => acc + (fl.resolved ? fl.delta : 0), 0);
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
  const tState = state.getTenderState();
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

  const fitBadge = document.getElementById('nav-fit-score');
  if (fitBadge) fitBadge.textContent = `${tender.goNoGoScore}đ`;

  const trapBadge = document.getElementById('nav-trap-count');
  if (trapBadge) {
    trapBadge.textContent = tender.trapCount > 0 ? `${tender.trapCount} Rà soát` : '0 Bẫy';
    trapBadge.classList.toggle('danger', tender.trapCount > 0);
  }

  const openBlockers = state.getOpenBlockerCount();
  const auditBadge = document.getElementById('nav-audit-count');
  auditBadge.textContent = openBlockers === 0 ? 'Sạch' : `${openBlockers} Lỗi`;
  auditBadge.classList.toggle('danger', openBlockers > 0);

  const draftBadge = document.getElementById('nav-draft-count');
  draftBadge.textContent = tState.flags['RED-03'].resolved
    ? `${tender.totalTechItems}/${tender.totalTechItems}`
    : (tState.kt14Status === 'pending_review' ? 'Chờ duyệt' : '1 Khóa');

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
  const tender = state.getActiveTender();
  const letterText = buildClarificationLetter(tender);
  if (!letterText) {
    showToast(`Gói ${tender.id} (${tender.investor}) không ghi nhận tiêu chí hạn chế cạnh tranh cần lập công văn làm rõ.`);
    return;
  }
  openModal(
    `Dự thảo Công văn Đề nghị Làm rõ E-HSMT (${tender.id})`,
    'Căn cứ Luật 22/2023/QH15 (Điều 44), NĐ 214/2025/NĐ-CP & Thông tư 79/2025/TT-BTC · Bắt buộc Pháp chế đối chiếu & ký số',
    `<div class="letter-paper">${letterText}</div>
     <div style="margin-top:1rem; display:flex; justify-content:flex-end; gap:0.5rem;">
       <button class="btn btn-primary btn-sm" id="copyLetterBtn">Sao chép nội dung công văn</button>
     </div>`
  );
  document.getElementById('copyLetterBtn')?.addEventListener('click', () => {
    navigator.clipboard?.writeText(letterText);
    showToast('Đã sao chép dự thảo Công văn làm rõ E-HSMT!');
  });
}

function downloadAuditPackage() {
  const openBlockers = state.getOpenBlockerCount();
  if (openBlockers > 0) {
    showToast(`Chưa đủ điều kiện xuất (${openBlockers} mục bắt buộc chưa xác minh). Hãy kiểm tra lại ma trận.`);
    return;
  }
  const tender = state.getActiveTender();
  const payload = {
    product: 'AegisBid OS v3.1 (Prototype · Dữ liệu mô phỏng)',
    team: 'Hustler (Thái Trọng Đăng, Vi Tuấn Khoa, Lê Huỳnh Tấn Vũ)',
    tenderId: tender.id,
    investor: tender.investor,
    budget: tender.budgetShort,
    closingDate: tender.closingDate,
    openBlockers,
    reviewReadinessScorePct: state.getReviewScore(),
    legalFramework: 'Luật 22/2023/QH15 · NĐ 214/2025/NĐ-CP · Thông tư 79/2025/TT-BTC · Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP',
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
  state.maskPii = true; // Always re-mask PII on any role switch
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
    state.getTenderState().selectedReqId = reqRow.dataset.selectReq;
    render();
  }
});

// Event delegation inside main workspace
appContent.addEventListener('click', e => {
  const tState = state.getTenderState();

  const filterBtn = e.target.closest('[data-filter-req]');
  if (filterBtn) {
    tState.shredderFilter = filterBtn.dataset.filterReq;
    render();
    return;
  }

  const reqRow = e.target.closest('[data-select-req]');
  if (reqRow) {
    tState.selectedReqId = reqRow.dataset.selectReq;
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
    tState.showAddendumDiff = !tState.showAddendumDiff;
    render();
  }
  else if (action === 'verify-kt11-addendum') {
    tState.kt11AddendumVerified = true;
    render();
    showToast('Đã xác nhận lại SLA 99,98% & RPO ≤ 15 phút cho KT-11 theo Phụ lục v1.1.');
  }
  else if (action === 'toggle-shared-architect') {
    state.sharedArchitectResolved = !state.sharedArchitectResolved;
    // Sync strictly to Can Tho's Agent 2 (RED-02), since Tran Q. T. is assigned exclusively to Can Tho
    state.getTenderState('IB2500491044-00').flags['RED-02'].resolved = state.sharedArchitectResolved;
    render();
    showToast(state.sharedArchitectResolved
      ? 'Đã bố trí độc quyền chuyên gia dự phòng Trần Q. T. (eKYC) cho gói Cần Thơ — 2 gói GO dùng 2 KTS khác nhau!'
      : 'Đã hoàn tác mô phỏng phân bổ chuyên gia cho gói Cần Thơ.');
  }
  else if (action === 'add-valid-contract') {
    tState.standbyContractAdded = true;
    render();
    const validCount = state.getValidContractsForTender().length;
    showToast(`Đã nạp hợp đồng mẫu. NL-03 hiện có ${validCount}/2 hợp đồng đạt cả mốc 36 tháng và ngưỡng giá trị.`);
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
      showToast(`RBAC (${PRIVACY_LEGAL_NOTE}): Vai trò hiện tại không có quyền Admin để hiển thị CCCD gốc.`);
      return;
    }
    state.maskPii = !state.maskPii;
    render();
  }
  else if (action === 'sync-warroom') {
    tState.warRoomSynced = true;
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
          // External file upload MUST NOT auto-verify or fabricate Thales citation!
          tState.kt14FileName = picked;
          tState.kt14Status = 'pending_review';
          tState.flags['RED-03'].resolved = false;
          render();
          showToast(`Đã nhận tệp "${picked}" (trạng thái Chờ OCR & kỹ sư đối chiếu — chưa tự mở khóa Citation Lock).`);
        };
        fileInput.click();
      }
      return;
    }
    if (tState.flags[fid]) {
      tState.flags[fid].resolved = true;
      if (fid === 'RED-03') {
        tState.kt14Status = 'verified_sample';
        tState.kt14FileName = state.getActiveTender().auditSpec.techSampleFile;
      }
      if (fid === 'RED-02' && state.activeTenderId === 'IB2500491044-00') {
        state.sharedArchitectResolved = true;
      }
      render();
      showToast(`Đã mô phỏng xác minh ${fid} · Còn ${state.getOpenBlockerCount()} mục bắt buộc chưa xác minh.`);
    }
  }
  else if (action === 'confirm-kt14-sample') {
    const sample = state.getActiveTender().auditSpec.techSampleFile;
    tState.kt14FileName = sample;
    tState.kt14Status = 'verified_sample';
    tState.flags['RED-03'].resolved = true;
    render();
    showToast(`Đã mô phỏng đối chiếu tài liệu mẫu ${sample} & mở khóa Citation Lock!`);
  }
  else if (action === 'fix-all-flags') {
    Object.values(tState.flags).forEach(fl => { fl.resolved = true; });
    tState.kt14Status = 'verified_sample';
    tState.kt14FileName = state.getActiveTender().auditSpec.techSampleFile;
    tState.standbyContractAdded = true;
    if (state.activeTenderId === 'IB2500491044-00') {
      state.sharedArchitectResolved = true;
    }
    render();
    const remaining = state.getOpenBlockerCount();
    showToast(remaining > 0
      ? `Còn ${remaining} mục bắt buộc chưa đạt điều kiện (kiểm tra lại ngày/giá trị hợp đồng NL-03). Chưa thể xuất.`
      : 'Đã mô phỏng xác minh toàn bộ điều kiện chặn của gói hiện tại! Cổng xuất bản nháp đã mở.');
  }
  else if (action === 'reset-audit') {
    tState.flags = makeInitialFlags();
    tState.standbyContractAdded = false;
    tState.kt14Status = 'missing';
    tState.kt14FileName = null;
    if (state.activeTenderId === 'IB2500491044-00') {
      state.sharedArchitectResolved = false;
    }
    render();
    showToast(`Đã khôi phục trạng thái kiểm toán ban đầu cho gói ${state.activeTenderId}.`);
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
       Tài liệu gốc được gắn nguồn [Source#Page] trong kho mô phỏng triển khai trên ${state.cloud === 'vnpt' ? 'VNPT Cloud ATTT Cấp 3' : 'AWS Private VPC'}. Ở bản Vòng 2 có OCR thật, hệ thống mở trực tiếp vùng ảnh trang gốc để kỹ sư đối chiếu trước khi xác nhận.</div>`
    );
  }
  else if (action === 'export-ready') {
    downloadAuditPackage();
  }
});

render();
