import { ICON_DOWNLOAD, ICON_FILE } from '../icons.js?v=7.0';

function cleanStatusTitle(str) {
  return String(str || '').replace(/^\[ĐÃ ĐÓNG\]\s*/i, '');
}

export function renderAudit(state) {
  const tender = state.getActiveTender();
  const tState = state.getTenderState();
  const spec = tender.auditSpec;
  const reviewScore = state.getReviewScore();
  const openBlockers = state.getOpenBlockerCount();
  const canExport = openBlockers === 0;

  const f1a = tState.flags['RED-01'];
  const f1b = tState.flags['RED-01B'];
  const f2 = tState.flags['RED-02'];
  const f3 = tState.flags['RED-03'];
  const agent1Pass = f1a.resolved && f1b.resolved;

  const nl03Req = state.getRequirements().find(r => r.id === 'NL-03');
  const nl03Pass = Boolean(nl03Req?.resolved);
  const validContractCount = state.getValidContractsForTender().length;
  const minValLabel = String(tender.nl03MinBillion).replace('.', ',');

  const totalGates = 5;
  const passedGates = [f1a.resolved, f1b.resolved, nl03Pass, f2.resolved, f3.resolved].filter(Boolean).length;
  const barTone = canExport ? 'success' : passedGates >= 3 ? 'warning' : 'danger';

  return `
    <div class="page-bar">
      <div>
        <h1 class="page-title">Kiểm tra điều kiện trước khi nộp</h1>
        <div class="page-meta">
          <span class="meta-item">Hồ sơ <span class="code-id" style="color:var(--text-primary);">${tender.id}</span> (${tender.budgetShort})</span>
          <span class="meta-item">Khóa xuất tự động nếu còn bất kỳ điều kiện loại trực tiếp nào</span>
        </div>
      </div>
      <div class="page-actions">
        <button class="btn btn-secondary" type="button" data-action="reset-audit">Đặt lại mặc định</button>
        ${!canExport
          ? `<button class="btn btn-primary" type="button" data-action="fix-all-flags">Khắc phục nhanh tất cả (${openBlockers} mục)</button>`
          : `<button class="btn btn-primary" type="button" data-action="export-ready">${ICON_DOWNLOAD}<span>Xuất báo cáo kiểm toán (.json)</span></button>`}
      </div>
    </div>

    <section class="panel-dark" aria-label="Tiến độ kiểm tra điều kiện nộp thầu">
      <div class="panel-body" style="display:flex; flex-direction:column; gap:12px;">
        <div style="display:flex; justify-content:space-between; align-items:baseline; gap:12px; flex-wrap:wrap;">
          <div style="display:flex; align-items:baseline; gap:14px; flex-wrap:wrap;">
            <span class="kpi-value" style="color:${canExport ? 'var(--ld-lime)' : '#ffffff'};">${reviewScore}%</span>
            <span class="status-inline">
              <span class="status-dot ${canExport ? 'dot-ok' : 'dot-err'}"></span>
              <span class="${canExport ? 'text-ok' : 'text-err'}">
                ${canExport
                  ? `Đạt toàn bộ ${totalGates}/${totalGates} kiểm tra bắt buộc — Cổng xuất hồ sơ đã mở`
                  : `Đạt ${passedGates}/${totalGates} kiểm tra bắt buộc — Còn ${totalGates - passedGates} hạng mục cần xử lý (${openBlockers} điều khoản chặn)`}
              </span>
            </span>
          </div>
          <span class="num" style="font-size:var(--fs-xs); color:#9ca3af;">Hạn đóng thầu ${tender.deadline}</span>
        </div>
        <div class="progress-track" style="height:6px;">
          <div class="progress-fill ${barTone}" style="width:${reviewScore}%"></div>
        </div>
      </div>
    </section>

    ${!nl03Pass ? `
      <section class="alert alert-warning" role="region" aria-label="Thiếu hợp đồng tương tự NL-03">
        <div class="prose-measure" style="flex:1; min-width:240px; max-width:78ch;">
          <strong>Chưa đủ hợp đồng tương tự (NL-03):</strong>
          <span style="color:var(--text-secondary);"> Yêu cầu tối thiểu 2 hợp đồng ≥ ${minValLabel} tỷ VNĐ nghiệm thu từ ${tender.cutoff36m} đến ${tender.closingDate}. Hiện mới có <strong class="num">${validContractCount}/2</strong> hợp đồng hợp lệ.</span>
        </div>
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
          <button class="btn btn-secondary btn-sm" type="button" data-action="add-valid-contract">Đính kèm HĐ 09/2024 (15/05/2024)</button>
          <button class="btn btn-ghost btn-sm" type="button" data-action="go-vault">Mở Kho năng lực</button>
        </div>
      </section>
    ` : ''}

    <div style="display:flex; flex-direction:column; gap:var(--s-4);">
      <!-- Suite 1 -->
      <article class="agent-card">
        <div class="check-group-header">
          <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
            <span class="ld-index-chip ld-chip-lime">01</span>
            <span>Pháp lý, Bảo lãnh dự thầu &amp; Khớp giá Webform</span>
            <span style="font-family:var(--font-sans); font-weight:400; color:var(--text-muted); font-size:var(--fs-xs);">Luật 22/2023 &amp; TT 79/2025/TT-BTC</span>
          </div>
          <span class="status-inline">
            <span class="status-dot ${agent1Pass ? 'dot-ok' : 'dot-err'}"></span>
            <span class="${agent1Pass ? 'text-ok' : 'text-err'}">${agent1Pass ? 'Đạt 2/2 kiểm tra' : `Còn ${(f1a.resolved ? 0 : 1) + (f1b.resolved ? 0 : 1)} lỗi`}</span>
          </span>
        </div>

        <div class="check-row">
          <div style="flex:1; min-width:240px;">
            <div style="display:flex; align-items:center; gap:8px;">
              <span class="status-dot ${f1a.resolved ? 'dot-ok' : 'dot-err'}"></span>
              <span class="check-title num">
                ${f1a.resolved
                  ? `1A. Thời hạn bảo lãnh dự thầu hợp lệ: ${spec.bondFixedDays} ngày (yêu cầu ≥ ${spec.bondReqDays} ngày)`
                  : `1A. Bảo lãnh dự thầu thiếu ${spec.bondReqDays - spec.bondReadDays} ngày hiệu lực (${spec.bondReadDays} ngày so với yêu cầu ≥ ${spec.bondReqDays} ngày)`}
              </span>
            </div>
            <div class="check-detail num" style="padding-left:14px;">
              Giá trị bảo lãnh ${spec.bondAmount} · Yêu cầu hiệu lực đến ${spec.bondReqUntil} · Bản đọc OCR hiện tại ${spec.bondReadDays} ngày (${spec.bondReadUntil}) · Nguồn <span class="code-id">${spec.bondSource}</span>
            </div>
          </div>
          <div>
            ${f1a.resolved
              ? '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đã khắc phục</span></span>'
              : `<button class="btn btn-secondary btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-01">Cập nhật bảo lãnh ${spec.bondFixedDays} ngày</button>`}
          </div>
        </div>

        <div class="check-row">
          <div style="flex:1; min-width:240px;">
            <div style="display:flex; align-items:center; gap:8px;">
              <span class="status-dot ${f1b.resolved ? 'dot-ok' : 'dot-err'}"></span>
              <span class="check-title num">
                ${f1b.resolved
                  ? `1B. Giá dự thầu trên Webform khớp 100% biểu giá PDF (${spec.webformPrice})`
                  : `1B. Lệch giá dự thầu giữa Webform và biểu giá PDF (${spec.priceGap})`}
              </span>
            </div>
            <div class="check-detail num" style="padding-left:14px;">
              Webform e-GP: ${spec.webformPrice} · Biểu giá PDF đính kèm: ${spec.pdfPrice} · Nguồn <span class="code-id">${spec.priceSource}</span>
            </div>
          </div>
          <div>
            ${f1b.resolved
              ? '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đã đồng bộ giá</span></span>'
              : '<button class="btn btn-secondary btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-01B">Đồng bộ giá theo Webform</button>'}
          </div>
        </div>
      </article>

      <!-- Suite 2 -->
      <article class="agent-card">
        <div class="check-group-header">
          <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
            <span class="ld-index-chip ld-chip-violet">02</span>
            <span>Nhân sự chủ chốt &amp; Lịch huy động đa gói thầu</span>
            <span style="font-family:var(--font-sans); font-weight:400; color:var(--text-muted); font-size:var(--fs-xs);">Cross-Bid Graph &amp; VNPT eKYC</span>
          </div>
          <span class="status-inline">
            <span class="status-dot ${f2.resolved ? 'dot-ok' : 'dot-err'}"></span>
            <span class="${f2.resolved ? 'text-ok' : 'text-err'}">${f2.resolved ? 'Đạt kiểm tra' : 'LỖI TRÙNG LỊCH'}</span>
          </span>
        </div>

        <div class="check-row">
          <div style="flex:1; min-width:240px;">
            <div style="display:flex; align-items:center; gap:8px;">
              <span class="status-dot ${f2.resolved ? 'dot-ok' : 'dot-err'}"></span>
              <span class="check-title">${f2.resolved ? cleanStatusTitle(spec.staffResolvedTitle) : spec.staffConflictTitle}</span>
            </div>
            <div class="check-detail" style="padding-left:14px;">
              ${spec.staffConflictDetail}
            </div>
          </div>
          <div>
            ${f2.resolved
              ? '<span class="status-inline"><span class="status-dot dot-ok"></span><span class="text-ok">Đã xác nhận nhân sự</span></span>'
              : `<button class="btn btn-secondary btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-02">${spec.staffFixBtn}</button>`}
          </div>
        </div>
      </article>

      <!-- Suite 3 -->
      <article class="agent-card">
        <div class="check-group-header">
          <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
            <span class="ld-index-chip ld-chip-coral">03</span>
            <span>Tài liệu chứng minh kỹ thuật (Citation Lock)</span>
            <span style="font-family:var(--font-sans); font-weight:400; color:var(--text-muted); font-size:var(--fs-xs);">Đối chiếu trích dẫn trang nguồn</span>
          </div>
          <span class="status-inline">
            <span class="status-dot ${f3.resolved ? 'dot-ok' : (tState.kt14Status === 'pending_review' ? 'dot-warn' : 'dot-err')}"></span>
            <span class="${f3.resolved ? 'text-ok' : (tState.kt14Status === 'pending_review' ? 'text-warn' : 'text-err')}">
              ${f3.resolved ? 'Đạt kiểm tra' : (tState.kt14Status === 'pending_review' ? 'Chờ đối chiếu OCR' : 'Thiếu minh chứng')}
            </span>
          </span>
        </div>

        <div class="check-row">
          <div style="flex:1; min-width:240px;">
            <div style="display:flex; align-items:center; gap:8px;">
              <span class="status-dot ${f3.resolved ? 'dot-ok' : 'dot-err'}"></span>
              <span class="check-title">
                ${f3.resolved
                  ? `Đã đính kèm và xác minh tài liệu gốc: ${tState.kt14FileName || spec.techSampleFile}`
                  : (tState.kt14Status === 'pending_review'
                    ? `Tệp tải ngoài "${tState.kt14FileName}" đang chờ kỹ sư đối chiếu OCR`
                    : spec.techMissingTitle)}
              </span>
            </div>
            <div class="check-detail" style="padding-left:14px;">
              ${spec.techMissingDetail}
            </div>
          </div>
          <div>
            ${f3.resolved
              ? `<button class="citation-tag" type="button" data-action="inspect-citation" data-citation="${spec.techSampleCitation}">${ICON_FILE}<span>${spec.techSampleCitation}</span></button>`
              : `<button class="btn btn-secondary btn-sm" type="button" data-action="fix-flag" data-flag-id="RED-03">${spec.techFixBtn}</button>`}
          </div>
        </div>
      </article>
    </div>
  `;
}
