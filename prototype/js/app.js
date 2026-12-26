import { icon, place } from './ui.js';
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
    warRoomSynced: false,
    customDrafts: {},
    checkedActions: {}
  };
}

const state = {
  view: 'overview',
  activeTenderId: 'IB2500489210-00',
  role: 'bid_manager',
  cloud: 'vnpt',
  sharedArchitectResolved: false,
  overviewFilter: 'todo',
  voiceBriefPlaying: false,
  maskPii: true,
  triageSearch: '',
  triageRecFilter: 'all',
  shredderSearch: '',
  vaultSearch: '',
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
        validityLabel = `Hợp lệ (Trong khung 36 tháng: từ ${tender.cutoff36m}, đạt ≥ ${fmtBillion(minValue)} tỷ)`;
      } else if (!inPeriod) {
        validityLabel = `Ngoài hạn 36 tháng (${tender.cutoff36m} – ${tender.closingDate})`;
      } else {
        validityLabel = `Dưới ngưỡng giá trị tối thiểu ≥ ${fmtBillion(minValue)} tỷ của NL-03`;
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
const nav = document.getElementById('navigation');
const mobileButton = document.getElementById('mobileMenuBtn');
const shade = document.getElementById('mobileShade');
const modalBackdrop = document.getElementById('modalBackdrop');
const modalTitle = document.getElementById('modalTitle');
const modalSubtitle = document.getElementById('modalSubtitle');
const modalBody = document.getElementById('modalBody');
const modalCloseBtn = document.getElementById('modalCloseBtn');
const toastEl = document.getElementById('toast');
const views = {
  triage: renderTriage, overview: renderOverview, shredder: renderShredder,
  drafting: renderDrafting, audit: renderAudit, vault: renderVault
};

let toastTimer;
let voiceInterval;
let lastScreen;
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
  modalBackdrop.showModal();
  modalBody.scrollTop = 0;
  modalCloseBtn.focus();
}

function mobileMenu(open) {
  mobileButton.setAttribute('aria-expanded', String(open));
  mobileButton.setAttribute('aria-label', open ? 'Đóng điều hướng' : 'Mở điều hướng');
  mobileButton.innerHTML = icon(open ? 'close' : 'menu', 22);
  nav.classList.toggle('is-open', open);
  shade.hidden = !open;
  if (open) nav.querySelector('[aria-current]').focus();
}

function tenderContext() {
  const t = state.getActiveTender();
  return `<div class="context">
    <label class="switcher" title="Đổi gói thầu">
      ${icon('folder', 17)} ${place(t)} ${icon('down', 15)}
      <select id="activeTenderSelect" aria-label="Chọn hồ sơ đang mở">
        ${Object.values(TENDER_PROFILES).map(item =>
          `<option value="${item.id}" ${t.id === item.id ? 'selected' : ''}>${place(item)} · ${item.budgetShort}</option>`).join('')}
      </select>
    </label>
    <span class="code-id">${t.id}</span>
    ${state.view === 'overview' ? '' : `<small>Đóng thầu ${t.closingDate}</small>`}
  </div>`;
}

function updateNavigation() {
  const profile = document.getElementById('roleSelect');
  document.getElementById('avatar').textContent = { bid_manager: 'BM', executive: 'GĐ', legal: 'PC' }[state.role];
  profile.parentElement.title = 'Vai trò · ' + profile.selectedOptions[0].textContent;
  const cloudName = state.cloud === 'vnpt' ? 'VNPT Cloud · ATTT Cấp 3' : 'AWS Private VPC · GAPV';
  document.getElementById('cloudSelect').parentElement.title = 'Hạ tầng · ' + cloudName;
  document.getElementById('sovereign-indicator').textContent = cloudName;
  document.getElementById('nav-audit-count').textContent = state.getOpenBlockerCount() || '✓';
  nav.querySelectorAll('button').forEach(btn => {
    if (btn.dataset.view === state.view) {
      btn.setAttribute('aria-current','page');
      document.title = 'AegisBid · ' + btn.dataset.label;
    } else btn.removeAttribute('aria-current');
  });
}

function render() {
  const screen = state.view + state.activeTenderId;
  const changed = lastScreen !== screen;
  if (changed) {
    clearInterval(voiceInterval);
    state.voiceBriefPlaying = false;
    state.overviewFilter = 'todo';
    toastEl.hidden = true;
  }
  lastScreen = screen;
  const el = document.activeElement;
  const refocus = !changed && appContent.contains(el) && el !== appContent;
  const opened = refocus ? [...appContent.querySelectorAll('details[open][id]')].map(d => d.id) : [];
  const key = refocus && [...el.attributes].filter(attr => attr.name.startsWith('data-'))
    .map(a => `[${a.name}="${CSS.escape(a.value)}"]`).join('');
  updateNavigation();
  const context = state.view === 'triage' ? '' : tenderContext();
  appContent.dataset.screen = state.view;
  appContent.innerHTML = context + views[state.view](state);

  if (changed) {
    window.scrollTo(0, 0);
    if (el.closest('main,nav')) appContent.focus({preventScroll:true});
  } else {
    opened.forEach(id => { const box = document.getElementById(id); if (box) box.open = true; });
    if (!key) return;
    const next = appContent.querySelector(key);
    next?.focus({preventScroll:true});
    if (next && typeof el.selectionStart === 'number') next.setSelectionRange(el.selectionStart, el.selectionEnd);
  }
}

function chooseRequirement(id) {
  state.getTenderState().selectedReqId = id;
  render();
  if (matchMedia('(max-width:780px)').matches) {
    document.getElementById('requirementDetail')?.scrollIntoView({block:'start'});
  }
}

function formatAdministrativeLetterHtml(tender) {
  return `
    <div class="letter-paper">
      <div class="cv-header">
        <div class="cv-org">
          <div style="font-weight:700; text-transform:uppercase;">NHÀ THẦU DỰ THẦU</div>
          <div class="cv-rule" style="width:72px;"></div>
          <div>Số: 128/2026/CV-ĐLR</div>
          <div style="font-size:0.78rem; margin-top:3px;">V/v đề nghị làm rõ E-HSMT gói thầu ${tender.id}</div>
        </div>
        <div class="cv-motto">
          <div style="font-weight:700; text-transform:uppercase;">CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM</div>
          <div style="font-weight:700;">Độc lập – Tự do – Hạnh phúc</div>
          <div class="cv-rule"></div>
          <div style="font-style:italic;">TP. Hồ Chí Minh, ngày 26 tháng 12 năm 2026</div>
        </div>
      </div>

      <div class="cv-recipient">Kính gửi: ${tender.investor} (Bên mời thầu)</div>

      <p class="cv-para">
        Căn cứ Luật Đấu thầu số 22/2023/QH15 (và các văn bản sửa đổi, bổ sung), Nghị định số 214/2025/NĐ-CP và Thông tư số 79/2025/TT-BTC của Bộ Tài chính (hiệu lực từ ngày 04/08/2025, thay thế Thông tư 22/2024/TT-BKHĐT);
      </p>
      <p class="cv-para">
        Căn cứ Hồ sơ mời thầu (E-HSMT) gói thầu <em>“${tender.name}”</em> (Mã TBMT: ${tender.id});
      </p>
      <p class="cv-para">
        Nhằm bảo đảm cạnh tranh công bằng, minh bạch và lập E-HSDT đáp ứng đầy đủ yêu cầu của Chủ đầu tư, Nhà thầu kính đề nghị Bên mời thầu xem xét làm rõ 02 nội dung sau:
      </p>

      <div class="cv-clause">
        <div class="cv-clause-title">1. Về thông số thiết bị tường lửa lõi tại Phụ lục 03 (Trang 142 E-HSMT — Mục KT-07)</div>
        <p class="cv-bullet">– E-HSMT hiện nêu yêu cầu <em>“chip ASIC chuyên dụng dòng Forti-NP7X”</em> và xuất xứ G7.</p>
        <p class="cv-bullet">– Tiêu chí trên có dấu hiệu chỉ định kiến trúc phần cứng riêng của một hãng theo Khoản 3 Điều 44 Luật Đấu thầu số 22/2023/QH15 và hướng dẫn mẫu E-HSMT tại Thông tư 79/2025/TT-BTC. Kính đề nghị Bên mời thầu xác nhận chấp thuận các thiết bị tường lửa đáp ứng đầy đủ thông số thông lượng (Throughput ≥ 40 Gbps), tính năng bảo mật và tiêu chuẩn kỹ thuật tương đương.</p>
      </div>

      <div class="cv-clause">
        <div class="cv-clause-title">2. Về điều kiện nhân sự chủ chốt tại Chương III (Trang 51 E-HSMT — Mục NS-06)</div>
        <p class="cv-bullet">– E-HSMT yêu cầu nhân sự có sổ BHXH đóng tại doanh nghiệp tối thiểu 12 tháng liên tục và chứng chỉ hãng cấp trong vòng 06 tháng gần nhất.</p>
        <p class="cv-bullet">– Kính đề nghị Bên mời thầu làm rõ cơ sở kỹ thuật và xác nhận chấp thuận nhân sự huy động hợp pháp (bao gồm chuyên gia thuộc thỏa thuận liên danh/hợp tác) cùng các chứng chỉ chuyên môn tương đương còn hiệu lực pháp lý.</p>
      </div>

      <p class="cv-para" style="margin-top:14px;">Trân trọng cảm ơn sự phối hợp của Quý Cơ quan.</p>

      <div class="cv-footer">
        <div class="cv-sign">
          <div style="font-weight:700; text-transform:uppercase;">ĐẠI DIỆN HỢP PHÁP CỦA NHÀ THẦU</div>
          <div style="font-style:italic; color:#4b5563; font-size:0.78rem; margin-top:4px;">(Bản dự thảo — Pháp chế đối chiếu điều khoản &amp; ký số trên Hệ thống mạng đấu thầu quốc gia)</div>
        </div>
      </div>
    </div>
  `;
}

function openClarificationLetter() {
  const tender = state.getActiveTender();
  const letterText = buildClarificationLetter(tender);
  if (!letterText) {
    showToast(`Gói ${tender.id} (${tender.investor}) không có điều khoản hạn chế cạnh tranh cần làm rõ.`);
    return;
  }
  openModal(
    `Dự thảo Công văn Đề nghị Làm rõ E-HSMT (${tender.id})`,
    'Căn cứ Điều 44 Luật 22/2023/QH15, NĐ 214/2025/NĐ-CP và Thông tư 79/2025/TT-BTC · Chờ Pháp chế ký số',
    `${formatAdministrativeLetterHtml(tender)}
     <div style="margin-top:14px; display:flex; justify-content:flex-end; gap:8px;">
       <button class="btn btn-primary btn-sm" id="copyLetterBtn" type="button">Sao chép văn bản</button>
     </div>`
  );
  document.getElementById('copyLetterBtn')?.addEventListener('click', () => {
    navigator.clipboard?.writeText(letterText).then(() => {
      document.getElementById('copyLetterBtn').textContent = 'Đã sao chép';
    }).catch(() => { document.getElementById('copyLetterBtn').textContent = 'Vui lòng chọn và sao chép thủ công'; });
  });
}

function downloadAuditPackage() {
  const openBlockers = state.getOpenBlockerCount();
  if (openBlockers > 0) {
    showToast(`Chưa đủ điều kiện xuất (${openBlockers} mục bắt buộc chưa đạt). Vui lòng xử lý hết trước khi xuất.`);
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
  showToast(`Đã xuất tệp báo cáo kiểm toán AegisBid_Audit_Package_${tender.id}.json.`);
}

document.querySelectorAll('[data-icon]').forEach(node => {
  if (node.dataset.view) node.dataset.label = node.textContent.trim();
  node.insertAdjacentHTML('afterbegin', icon(node.dataset.icon, 19));
});
nav.addEventListener('click', event => {
  const btn = event.target.closest('[data-view]');
  if (!btn) return;
  state.view = btn.dataset.view;
  mobileMenu(false);
  render();
  window.scrollTo(0, 0);
});
document.getElementById('homeBtn').addEventListener('click', () => {
  state.view = 'overview';
  mobileMenu(false);
  render();
  window.scrollTo(0, 0);
});
mobileButton.addEventListener('click', () => mobileMenu(shade.hidden));
shade.addEventListener('click', () => mobileMenu(false));
matchMedia('(max-width:1050px)').addEventListener('change', () => mobileMenu(false));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && !shade.hidden) {
    mobileMenu(false);
    mobileButton.focus();
  }
});
document.addEventListener('focusin', e => {
  if (!shade.hidden && !e.target.closest('.mast')) mobileMenu(false);
});

appContent.addEventListener('change', e => {
  if (e.target.id === 'activeTenderSelect' && TENDER_PROFILES[e.target.value]) {
    state.activeTenderId = e.target.value;
    state.shredderSearch = '';
    render();
    document.getElementById('activeTenderSelect')?.focus({preventScroll: true});
  }
});

document.getElementById('roleSelect').addEventListener('change', e => {
  state.role = e.target.value;
  state.maskPii = true;
  render();
  showToast('Đã chuyển góc nhìn SmartUX và khóa ẩn danh dữ liệu CCCD.');
});

document.getElementById('cloudSelect').addEventListener('change', e => {
  state.cloud = e.target.value;
  render();
  showToast(`Đã chuyển môi trường lưu trữ sang ${state.cloud === 'vnpt' ? 'VNPT Cloud (ATTT Cấp 3)' : 'AWS Private VPC (GAPV)'}.`);
});

modalCloseBtn.addEventListener('click', () => modalBackdrop.close());
modalBackdrop.addEventListener('click', e => { if (e.target === modalBackdrop) modalBackdrop.close(); });

appContent.addEventListener('input', e => {
  const searchType = e.target.dataset?.search;
  if (searchType === 'triage') {
    state.triageSearch = e.target.value;
    render();
    return;
  }
  if (searchType === 'shredder') {
    state.shredderSearch = e.target.value;
    render();
    return;
  }
  if (searchType === 'vault') {
    state.vaultSearch = e.target.value;
    render();
    return;
  }

  const draftCode = e.target.dataset?.draftEdit;
  if (draftCode && !e.target.readOnly) {
    state.getTenderState().customDrafts[draftCode] = e.target.value;
  }
});

appContent.addEventListener('change', e => {
  const actId = e.target.dataset?.toggleActionItem;
  if (actId) {
    const tState = state.getTenderState();
    tState.checkedActions[actId] = e.target.checked;
    render();
  }
});

appContent.addEventListener('keydown', e => {
  if (e.key !== 'Enter' && e.key !== ' ') return;
  const reqRow = e.target.closest('[data-select-req]');
  if (reqRow) {
    e.preventDefault();
    chooseRequirement(reqRow.dataset.selectReq);
  }
});

appContent.addEventListener('click', e => {
  const tState = state.getTenderState();

  const triageFilterBtn = e.target.closest('[data-triage-filter]');
  if (triageFilterBtn) {
    state.triageRecFilter = triageFilterBtn.dataset.triageFilter;
    render();
    return;
  }

  const filterBtn = e.target.closest('[data-filter-req]');
  if (filterBtn) {
    tState.shredderFilter = filterBtn.dataset.filterReq;
    render();
    return;
  }

  const reqRow = e.target.closest('[data-select-req]');
  if (reqRow && !e.target.closest('button')) {
    chooseRequirement(reqRow.dataset.selectReq);
    return;
  }

  const actionBtn = e.target.closest('[data-action]');
  if (!actionBtn) return;
  const action = actionBtn.dataset.action;

  if (action === 'overview-filter') {
    state.overviewFilter = actionBtn.dataset.filter;
    render();
  }
  else if (action === 'go-audit') {
    state.view = 'audit';
    render();
    if (actionBtn.dataset.check) {
      const row = document.getElementById(actionBtn.dataset.check);
      row?.scrollIntoView({block:'center'});
      row?.querySelector(':scope > button')?.focus({preventScroll:true});
    }
  }
  else if (action === 'go-triage') { state.view = 'triage'; render(); }
  else if (action === 'go-shredder') {
    if (actionBtn.dataset.reqId) {
      tState.selectedReqId = actionBtn.dataset.reqId;
      tState.shredderFilter = 'all';
      state.shredderSearch = '';
    }
    state.view = 'shredder';
    if (actionBtn.dataset.reqId) chooseRequirement(actionBtn.dataset.reqId);
    else render();
  }
  else if (action === 'go-drafting') {
    state.view = 'drafting';
    render();
    if (actionBtn.dataset.check) {
      const section = document.getElementById('draft-' + actionBtn.dataset.check);
      section?.scrollIntoView({block:'center'});
      section?.focus({preventScroll:true});
    }
  }
  else if (action === 'go-vault') { state.view = 'vault'; render(); }
  else if (action === 'go-overview') {
    if (actionBtn.dataset.tenderId && TENDER_PROFILES[actionBtn.dataset.tenderId]) {
      state.activeTenderId = actionBtn.dataset.tenderId;
    }
    state.view = 'overview';
    state.shredderSearch = '';
    render();
  }
  else if (action === 'open-summary') {
    const tender = state.getActiveTender();
    const count = state.getOpenBlockerCount();
    openModal('Tóm tắt hồ sơ', tender.investor,
      `<div class="brief">
        <p>Gói thầu trị giá <b>${tender.budgetShort}</b>, đóng lúc ${tender.deadline}. Điểm phù hợp với năng lực doanh nghiệp là ${tender.goNoGoScore}/100.</p>
        <p>${count ? `Còn ${count} điều kiện bắt buộc cần xử lý.` : 'Đã đạt đủ điều kiện xuất báo cáo.'} Có ${state.getValidContractsForTender().length}/2 hợp đồng hợp lệ và ${tender.trapCount} điều khoản cần làm rõ.</p>
        <div class="voice"><button class="btn btn-secondary btn-sm" id="voicePlay">Phát mô phỏng</button>
        <progress value="0" max="90" aria-label="Tiến độ bản tin"></progress>
        <span id="voiceTimer" class="code-id">00:00 / 01:30</span></div>
        <small>SmartVoice · Mô phỏng thời lượng, chưa có âm thanh.</small>
      </div>`);
    const play = document.getElementById('voicePlay');
    const timer = document.getElementById('voiceTimer');
    const bar = modalBody.querySelector('progress');
    const stop = () => {
      clearInterval(voiceInterval);
      state.voiceBriefPlaying = false;
      play.textContent = bar.value >= 90 ? 'Phát lại' : 'Phát mô phỏng';
    };
    play.onclick = () => {
      if (state.voiceBriefPlaying) return stop();
      if (bar.value >= 90) bar.value = 0;
      state.voiceBriefPlaying = true;
      play.textContent = 'Tạm dừng';
      voiceInterval = setInterval(() => {
        bar.value++;
        timer.textContent = new Date(bar.value * 1000).toISOString().slice(14,19) + ' / 01:30';
        if (bar.value >= 90) stop();
      }, 1000);
    };
    modalBackdrop.addEventListener('close', stop, {once:true});
  }
  else if (action === 'reset-draft-text') {
    const code = actionBtn.dataset.code;
    if (code) {
      delete tState.customDrafts[code];
      render();
      showToast(`Đã khôi phục văn bản gợi ý chuẩn cho mục ${code}.`);
    }
  }
  else if (action === 'toggle-addendum') {
    tState.showAddendumDiff = !tState.showAddendumDiff;
    render();
  }
  else if (action === 'verify-kt11-addendum') {
    tState.kt11AddendumVerified = true;
    delete tState.customDrafts['KT-11'];
    render();
    showToast('Đã xác nhận đáp ứng SLA 99,98% và RPO ≤ 15 phút cho mục KT-11 (Phụ lục v1.1).');
  }
  else if (action === 'toggle-shared-architect') {
    state.sharedArchitectResolved = !state.sharedArchitectResolved;
    state.getTenderState('IB2500491044-00').flags['RED-02'].resolved = state.sharedArchitectResolved;
    render();
    showToast(state.sharedArchitectResolved
      ? 'Đã gán chuyên gia dự phòng Trần Q. T. (eKYC) cho gói Cần Thơ.'
      : 'Đã hoàn tác phân bổ chuyên gia dự phòng cho gói Cần Thơ.');
  }
  else if (action === 'add-valid-contract') {
    tState.standbyContractAdded = true;
    delete tState.customDrafts['NL-03'];
    render();
    const validCount = state.getValidContractsForTender().length;
    showToast(`Đã bổ sung hợp đồng 09/2024/HĐKT. Mục NL-03 hiện đạt ${validCount}/2 hợp đồng hợp lệ.`);
  }
  else if (action === 'triage-inspect') {
    const t = BATCH_OPPORTUNITIES.find(x => x.id === actionBtn.dataset.tenderId);
    if (t) {
      openModal(
        `Nhận định sơ bộ gói thầu (${t.id})`,
        `${t.investor} · Giá gói ${t.budget} · Đóng thầu ${t.deadline} · Độ phù hợp ${t.fitScore}%`,
        `<div class="doc-section">
           <div class="doc-label"><span>Tên gói thầu</span></div>
           <div class="row-title" style="margin-bottom:12px;">${t.name}</div>
           <div class="doc-label"><span>Phân tích thiếu hụt &amp; Khuyến nghị</span></div>
           <div class="prose-measure" style="color:#ccccd7;">${t.gapSummary}</div>
         </div>`
      );
    }
  }
  else if (action === 'toggle-pii') {
    if (state.role !== 'admin') {
      state.maskPii = true;
      showToast(`Phân quyền RBAC (${PRIVACY_LEGAL_NOTE}): Tài khoản hiện tại không có quyền Admin để mở khóa CCCD gốc.`);
      return;
    }
    state.maskPii = !state.maskPii;
    render();
  }
  else if (action === 'sync-warroom') {
    tState.warRoomSynced = true;
    render();
    showToast('Đã gắn 3 đầu việc cuộc họp vào các điều khoản tương ứng trong Rà soát E-HSMT.');
  }
  else if (action === 'fix-flag') {
    const fid = actionBtn.dataset.flagId;
    if (fid === 'RED-03' && state.view === 'drafting') {
      const fileInput = document.getElementById('kt14FileInput');
      if (fileInput) {
        fileInput.onchange = () => {
          const picked = fileInput.files?.[0]?.name;
          if (!picked) return;
          tState.kt14FileName = picked;
          tState.kt14Status = 'pending_review';
          tState.flags['RED-03'].resolved = false;
          render();
          showToast(`Đã tải lên "${picked}" — Trạng thái Chờ OCR và kỹ sư đối chiếu.`);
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
      showToast(`Đã xác nhận khắc phục mục ${fid} · Còn ${state.getOpenBlockerCount()} điều kiện chặn.`);
    }
  }
  else if (action === 'confirm-kt14-sample') {
    const sample = state.getActiveTender().auditSpec.techSampleFile;
    const techCode = state.activeTenderId === 'IB2500491044-00' ? 'YT-09' : 'KT-14';
    tState.kt14FileName = sample;
    tState.kt14Status = 'verified_sample';
    tState.flags['RED-03'].resolved = true;
    delete tState.customDrafts[techCode];
    render();
    showToast(`Đã đính kèm và xác minh tài liệu chuẩn ${sample}.`);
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
      ? `Vẫn còn ${remaining} mục chưa thỏa điều kiện (kiểm tra lại ngày hoặc giá trị hợp đồng NL-03).`
      : 'Tất cả điều kiện bắt buộc đã đạt. Bạn có thể xuất báo cáo kiểm toán.');
  }
  else if (action === 'reset-audit') {
    tState.flags = makeInitialFlags();
    tState.standbyContractAdded = false;
    tState.kt14Status = 'missing';
    tState.kt14FileName = null;
    tState.customDrafts = {};
    if (state.activeTenderId === 'IB2500491044-00') {
      state.sharedArchitectResolved = false;
    }
    render();
    showToast(`Đã đặt lại trạng thái kiểm tra ban đầu cho gói ${state.activeTenderId}.`);
  }
  else if (action === 'open-letter') {
    openClarificationLetter();
  }
  else if (action === 'inspect-citation') {
    const cit = actionBtn.dataset.citation;
    openModal(
      `Tài liệu tham chiếu (${cit})`,
      'Đối chiếu trích dẫn gốc trong Kho năng lực (Sovereign Capability Vault)',
      `<div class="doc-section">
         <div class="doc-label"><span>Định danh nguồn lưu trữ</span></div>
         <div class="code-id" style="color:#b8c2ff; margin-bottom:10px;">${cit}</div>
         <div class="prose-measure" style="color:#ccccd7;">
           Tài liệu được lưu trữ và kiểm soát truy cập trên môi trường <strong>${state.cloud === 'vnpt' ? 'VNPT Cloud (ATTT Cấp 3)' : 'AWS Private VPC (GAPV)'}</strong>. Mọi câu trả lời kỹ thuật đều bắt buộc trỏ về đúng số trang của hồ sơ gốc trước khi cho phép xuất E-HSDT.
         </div>
       </div>`
    );
  }
  else if (action === 'export-ready') {
    downloadAuditPackage();
  }
});

render();
