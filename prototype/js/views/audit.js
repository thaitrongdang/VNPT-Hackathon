export function renderAudit(state) {
  const reviewScore = state.getReviewScore();
  const openBlockers = state.getOpenBlockerCount();
  const canExport = openBlockers === 0;
  const tone = canExport ? 'success' : openBlockers <= 2 ? 'warning' : 'danger';

  const f1a = state.flags['RED-01'];
  const f1b = state.flags['RED-01B'];
  const f2 = state.flags['RED-02'];
  const f3 = state.flags['RED-03'];
  const agent1Pass = f1a.resolved && f1b.resolved;

  return `
    <div style="display:flex; justify-content:space-between; align-items:flex-end; gap:1rem; flex-wrap:wrap;">
      <div>
        <h1 style="font-size:1.375rem; font-weight:800;">Hội đồng Giả lập Tổ Chuyên gia Chấm thầu (3 Adversarial Agents)</h1>
        <p style="font-size:0.875rem; color:var(--color-text-secondary); margin-top:0.25rem;">
          Mỗi lỗi độc lập phải được xác minh bằng chứng riêng biệt. Cổng xuất hồ sơ chỉ mở khi còn 0 lỗi chặn. (Điểm hiển thị là điểm rà soát minh họa, không phải xác suất thắng).
        </p>
      </div>
      <div style="display:flex; gap:0.5rem; flex-wrap:wrap;">
        <button class="btn btn-secondary" data-action="reset-audit">↺ Khôi phục trạng thái đầu</button>
        ${!canExport
          ? `<button class="btn btn-primary" data-action="fix-all-flags">⚡ Mô phỏng khắc phục toàn bộ (${openBlockers} mục)</button>`
          : `<button class="btn btn-success" data-action="export-ready">⬇ Xuất Báo cáo Kiểm toán &amp; E-HSDT (.json)</button>`}
      </div>
    </div>

    <section class="card">
      <div class="card-body" style="display:flex; align-items:center; justify-content:space-between; gap:1.5rem; flex-wrap:wrap;">
        <div style="min-width:260px;">
          <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; color:var(--color-text-muted);">
            Điểm Rà Soát Minh Họa (Tách rời Cổng Đủ Điều Kiện Nộp)
          </div>
          <div style="display:flex; align-items:baseline; gap:0.75rem; margin-top:0.25rem; flex-wrap:wrap;">
            <span class="mono" style="font-size:2.25rem; font-weight:800; color:var(--color-${tone});">${reviewScore}%</span>
            <span class="badge badge-${tone}">
              ${canExport ? 'ĐỦ ĐIỀU KIỆN XUẤT BẢN NHÁP (0 LỖI CHẶN)' : `CHƯA THỂ NỘP · CÒN ${openBlockers} ĐIỀU KIỆN CHẶN`}
            </span>
          </div>
        </div>
        <div style="flex:1; min-width:240px;">
          <div class="progress-track" style="height:12px;">
            <div class="progress-fill ${tone}" style="width:${reviewScore}%"></div>
          </div>
          <div style="display:flex; justify-content:space-between; font-size:0.75rem; color:var(--color-text-muted); margin-top:0.4rem;">
            <span>Còn lỗi chặn = Khóa xuất</span>
            <span>Yêu cầu bắt buộc: 0 lỗi chặn</span>
            <span>100%</span>
          </div>
        </div>
      </div>
    </section>

    <section class="grid-3" aria-label="Kết quả kiểm toán của 3 tác nhân phản biện">
      <!-- Agent 1: TWO independent checks (RED-01 Bond Date + RED-01B Webform/PDF Price) -->
      <article class="agent-card ${agent1Pass ? 'status-pass' : 'status-fail'}">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; flex-wrap:wrap;">
          <span style="font-weight:700; font-size:0.875rem;">Agent 1 · Pháp lý, Bảo lãnh &amp; Webform↔PDF</span>
          <span class="badge ${agent1Pass ? 'badge-success' : 'badge-danger'}">
            ${agent1Pass ? '✓ ĐẠT KIỂM TOÁN' : `✕ CÒN ${(f1a.resolved ? 0 : 1) + (f1b.resolved ? 0 : 1)} LỖI`}
          </span>
        </div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);" class="mono">Deterministic Date/Value Cross-Check · Luật 22/2023 &amp; TT 79/2025</div>

        <!-- Check 1A -->
        <div class="evidence-box" style="padding:0.65rem; border-left-color:${f1a.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
          <div style="font-weight:700; font-size:0.8125rem; color:${f1a.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
            ${f1a.resolved ? '✓ [ĐÃ ĐÓNG] 1A. Hạn bảo lãnh dự thầu: 155 ngày (≥ 150)' : '✕ 1A. Bảo lãnh thiếu 12 ngày hiệu lực (138 < 150)'}
          </div>
          <div style="font-size:0.75rem; color:var(--color-text-secondary); margin:0.25rem 0;">
            Yêu cầu E-HSMT: ≥ 150 ngày (đến 07/06/2027) · Đọc được: 138 ngày (26/05/2027) · Nguồn: <span class="mono">Vault:BL-Draft#p.1</span> · Phụ trách: Tài chính.
          </div>
          ${f1a.resolved
            ? '<span class="badge badge-success">Đạt mốc ngày</span>'
            : '<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-01">Mô phỏng nạp bảo lãnh 155 ngày</button>'}
        </div>

        <!-- Check 1B -->
        <div class="evidence-box" style="padding:0.65rem; border-left-color:${f1b.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
          <div style="font-weight:700; font-size:0.8125rem; color:${f1b.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
            ${f1b.resolved ? '✓ [ĐÃ ĐÓNG] 1B. Webform khớp 100% PDF (48.120.000.000 VNĐ)' : '✕ 1B. Chênh Webform ↔ PDF 15.000.000 VNĐ'}
          </div>
          <div style="font-size:0.75rem; color:var(--color-text-secondary); margin:0.25rem 0;">
            Webform e-GP: <strong class="mono">48.120.000.000 VNĐ</strong> · Biểu giá PDF: <strong class="mono">48.135.000.000 VNĐ</strong> (cùng VAT) · Nguồn: <span class="mono">E-HSDT:Price#p.3</span> · Phụ trách: Bid Mgr.
          </div>
          ${f1b.resolved
            ? '<span class="badge badge-success">Đã khớp giá</span>'
            : '<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-01B">Mô phỏng đồng bộ giá Webform↔PDF</button>'}
        </div>

        <div style="display:flex; justify-content:space-between; align-items:center; padding-top:0.4rem; border-top:1px solid var(--color-border-default); font-size:0.75rem;">
          <span class="mono" style="color:var(--color-text-muted);">Kiểm tra độc lập 2/2</span>
          ${agent1Pass ? '<span class="badge badge-success">Đã xác minh</span>' : '<span class="badge badge-danger">Chờ đóng đủ 2 lỗi</span>'}
        </div>
      </article>

      <!-- Agent 2 -->
      <article class="agent-card ${f2.resolved ? 'status-pass' : 'status-fail'}">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; flex-wrap:wrap;">
          <span style="font-weight:700; font-size:0.875rem;">Agent 2 · Năng lực &amp; Xung đột Nhân sự</span>
          <span class="badge ${f2.resolved ? 'badge-success' : 'badge-danger'}">
            ${f2.resolved ? '✓ ĐẠT KIỂM TOÁN' : '✕ LỖI TRÙNG LỊCH'}
          </span>
        </div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);" class="mono">Cross-Bid Graph + VNPT eKYC (Chuyên gia / Liên danh)</div>
        <div style="font-weight:700; font-size:0.9375rem; color:${f2.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
          ${f2.resolved ? '[ĐÃ ĐÓNG] Đã bố trí chuyên gia Trần Q. T. (eKYC Verified)' : 'Xung đột lịch huy động Kiến trúc sư trưởng (Nguyễn M. H.)'}
        </div>
        <p style="font-size:0.8125rem; color:var(--color-text-secondary); flex:1;">
          Kỹ sư nội bộ Nguyễn M. H. đang cam kết 100% thời gian tại gói IB2500411802 đến 06/2027. Đề xuất thay bằng chuyên gia hợp tác/liên danh Trần Q. T. (CCCD 001090***825 — đã xác thực VNPT eKYC, ẩn danh NĐ 13/2023, lịch trống 100%).
        </p>
        <div style="display:flex; justify-content:space-between; align-items:center; padding-top:0.5rem; border-top:1px solid var(--color-border-default);">
          <span class="mono" style="font-size:0.75rem; font-weight:700; color:var(--color-brand-primary);">Phụ trách: HR / Bid Mgr</span>
          ${f2.resolved
            ? '<span class="badge badge-success">Đã xác minh</span>'
            : '<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-02">Mô phỏng hoán đổi Trần Q. T.</button>'}
        </div>
      </article>

      <!-- Agent 3 -->
      <article class="agent-card ${f3.resolved ? 'status-pass' : 'status-fail'}">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:0.5rem; flex-wrap:wrap;">
          <span style="font-weight:700; font-size:0.875rem;">Agent 3 · Kỹ thuật &amp; Citation Lock</span>
          <span class="badge ${f3.resolved ? 'badge-success' : 'badge-danger'}">
            ${f3.resolved ? '✓ ĐẠT KIỂM TOÁN' : '✕ CHẶN XUẤT HỒ SƠ'}
          </span>
        </div>
        <div style="font-size:0.75rem; color:var(--color-text-muted);" class="mono">SmartBot RAG + Citation Lock Guardrail</div>
        <div style="font-weight:700; font-size:0.9375rem; color:${f3.resolved ? 'var(--color-success)' : 'var(--color-danger)'};">
          ${f3.resolved ? `[ĐÃ ĐÓNG] Đã nạp ${state.kt14FileName} mở khóa KT-14` : 'Mục KT-14 (HSM FIPS 140-2 Level 3) chưa có datasheet gốc'}
        </div>
        <p style="font-size:0.8125rem; color:var(--color-text-secondary); flex:1;">
          Hệ thống phát hiện 1/22 hạng mục kỹ thuật chưa có trích dẫn tài liệu nguồn [Source#Page]. Bắt buộc đính kèm hoặc xác minh datasheet Thales Luna HSM v7.4 để mở khóa xuất hồ sơ.
        </p>
        <div style="display:flex; justify-content:space-between; align-items:center; padding-top:0.5rem; border-top:1px solid var(--color-border-default);">
          <span class="mono" style="font-size:0.75rem; font-weight:700; color:var(--color-brand-primary);">Phụ trách: SA</span>
          ${f3.resolved
            ? '<span class="badge badge-success">Đã xác minh</span>'
            : '<button class="btn btn-primary btn-sm" data-action="fix-flag" data-flag-id="RED-03">Mô phỏng nạp Datasheet HSM</button>'}
        </div>
      </article>
    </section>
  `;
}
