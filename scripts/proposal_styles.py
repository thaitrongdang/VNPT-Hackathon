"""Shared print-grade CSS and vector SVG diagrams for AegisBid OS v4.1 bilingual PDF proposals.

Unified Brand Identity (aligned 1-to-1 with prototype/logo.svg, prototype/mesh.svg & tokens.css):
  Obsidian Dark: #0E0E0E · Obsidian Ink: #15161D · Electric Indigo: #405BFF · Periwinkle: #8595FF
  Paper Surface: #FAFAFD · Hairline Border: #DEDFE7 · Emerald Accent: #059669
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOT_DIR = ROOT / "assets" / "screenshots"
PROTO_DIR = ROOT / "prototype"


def img_data_uri(filename: str) -> str:
    path = SHOT_DIR / filename
    raw = path.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"


def brand_logo_svg() -> str:
    return (PROTO_DIR / "logo.svg").read_text(encoding="utf-8").strip()


def brand_mesh_svg() -> str:
    return (PROTO_DIR / "mesh.svg").read_text(encoding="utf-8").strip()


PROPOSAL_CSS = """
@page {
  size: A4 portrait;
  margin: 15mm 14mm 15mm 14mm;
  @top-left {
    content: "AegisBid OS v4.0 · VNPT AI Hackathon 2026 (Track 1 · Topic 06)";
    font-family: "Be Vietnam Pro", "Segoe UI", Arial, sans-serif;
    font-size: 7.4pt;
    color: #565966;
  }
  @bottom-left {
    content: "Team Hustler · Sovereign Intelligence, NOW! — Dual-Sovereign VNPT Cloud & AWS Private VPC";
    font-family: "Be Vietnam Pro", "Segoe UI", Arial, sans-serif;
    font-size: 7.4pt;
    color: #565966;
  }
  @bottom-right {
    content: counter(page) " / " counter(pages);
    font-family: "JetBrains Mono", Consolas, monospace;
    font-size: 7.4pt;
    color: #405bff;
    font-weight: 700;
  }
}
@page :first {
  margin: 0;
  @top-left { content: none; }
  @bottom-left { content: none; }
  @bottom-right { content: none; }
}

* { box-sizing: border-box; }
html, body {
  margin: 0;
  padding: 0;
  font-family: "Be Vietnam Pro", "Segoe UI", Arial, sans-serif;
  color: #15161d;
  font-size: 8.7pt;
  line-height: 1.46;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

.page-break { page-break-before: always; break-before: page; }
.no-break { page-break-inside: avoid; break-inside: avoid; }

/* Cover Page — Unified Obsidian #0E0E0E + Electric Indigo #405BFF + Brand Logo & Mesh */
.cover {
  width: 210mm;
  height: 297mm;
  background: #0e0e0e;
  color: #ffffff;
  padding: 24mm 20mm 18mm 20mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
  overflow: hidden;
  page-break-after: always;
}
.cover-mesh {
  position: absolute;
  right: -24mm;
  top: 6mm;
  width: 155mm;
  height: 112mm;
  opacity: 0.48;
  z-index: 1;
  pointer-events: none;
}
.cover-mesh svg {
  width: 100%;
  height: 100%;
  display: block;
}
.cover-logo-hero {
  position: absolute;
  right: 18mm;
  top: 26mm;
  width: 44mm;
  height: 42mm;
  z-index: 2;
}
.cover-logo-hero svg {
  width: 100%;
  height: 100%;
  display: block;
}
.cover-top { position: relative; z-index: 3; }
.cover-eyebrow {
  display: inline-block;
  color: #8595ff;
  font-size: 8.6pt;
  font-weight: 700;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  margin-bottom: 10mm;
}
.cover-title {
  font-size: 36pt;
  font-weight: 800;
  letter-spacing: -0.03em;
  line-height: 1.08;
  margin: 0 0 6mm 0;
  color: #ffffff;
  max-width: 122mm;
}
.cover-subtitle {
  font-size: 13.5pt;
  font-weight: 500;
  color: #e4e6f5;
  line-height: 1.44;
  max-width: 125mm;
  margin: 0 0 9mm 0;
}
.cover-tagline {
  border-left: 2.5px solid #405bff;
  padding-left: 12px;
  font-size: 10pt;
  color: #adadb8;
  max-width: 165mm;
  line-height: 1.55;
}
.cover-tagline strong { color: #ffffff; }
.cover-kpis {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  margin-top: 15mm;
  padding-top: 7mm;
  border-top: 1px solid rgba(133, 149, 255, 0.24);
  position: relative;
  z-index: 3;
}
.cover-kpi {
  padding: 2px 0;
}
.cover-kpi-val {
  font-size: 16.5pt;
  font-weight: 800;
  color: #8595ff;
  line-height: 1.15;
  letter-spacing: -0.02em;
}
.cover-kpi-lbl {
  font-size: 7.6pt;
  color: #adadb8;
  margin-top: 5px;
  line-height: 1.38;
}
.cover-badges {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  margin-top: 11mm;
  position: relative;
  z-index: 3;
}
.cover-badge {
  font-size: 7.5pt;
  font-weight: 600;
  color: #d6d8e8;
  padding: 0;
}
.cover-meta {
  position: relative;
  z-index: 3;
  border-top: 1px solid #2a2a32;
  padding-top: 7mm;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6mm;
  font-size: 8.5pt;
  color: #adadb8;
}
.cover-meta strong { color: #ffffff; }

/* Section Headings */
h1.sec-title {
  font-size: 13.2pt;
  font-weight: 800;
  color: #15161d;
  border-bottom: 2px solid #405bff;
  padding-bottom: 4px;
  margin: 0 0 8px 0;
  letter-spacing: -0.02em;
  page-break-after: avoid;
}
h2.sub-title {
  font-size: 10pt;
  font-weight: 700;
  color: #405bff;
  margin: 9px 0 4px 0;
  page-break-after: avoid;
}
p { margin: 0 0 6px 0; text-align: justify; }
ul, ol { margin: 3px 0 7px 17px; padding: 0; }
li { margin-bottom: 3px; }

/* Callout & Cards */
.callout {
  background: #f4f5fa;
  border-left: 3px solid #405bff;
  padding: 7px 10px;
  border-radius: 0 4px 4px 0;
  margin: 6px 0 8px 0;
  font-size: 8.4pt;
  page-break-inside: avoid;
}
.callout.teal { background: #f3f5ff; border-left-color: #405bff; }
.callout.warn { background: #fffbeb; border-left-color: #d97706; }

.stat-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin: 6px 0 8px 0;
  page-break-inside: avoid;
}
.stat-card {
  border-top: 2px solid #405bff;
  border-bottom: 1px solid #dedfe7;
  padding: 6px 6px 6px 0;
  background: transparent;
}
.stat-card.teal { border-top-color: #405bff; background: transparent; }
.stat-val { font-size: 12pt; font-weight: 800; color: #15161d; line-height: 1.15; letter-spacing: -0.02em; }
.stat-card.teal .stat-val { color: #405bff; }
.stat-lbl { font-size: 7.2pt; color: #565966; margin-top: 2px; line-height: 1.3; }

.algo-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin: 6px 0 8px 0;
  page-break-inside: avoid;
}
.algo-box {
  border: 1px solid #dedfe7;
  border-radius: 5px;
  padding: 7px 9px;
  background: #fafafd;
  font-size: 8pt;
  line-height: 1.4;
}
.algo-box h3 {
  margin: 0 0 4px 0;
  font-size: 8.6pt;
  font-weight: 800;
  color: #15161d;
  border-bottom: 1px solid #dedfe7;
  padding-bottom: 3px;
}
.code-pill {
  font-family: "JetBrains Mono", Consolas, monospace;
  font-size: 6.4pt;
  background: #0e0e0e;
  color: #e4e6f5;
  padding: 5px 7px;
  border-radius: 4px;
  border-left: 2.5px solid #405bff;
  margin: 4px 0;
  line-height: 1.38;
  white-space: pre-wrap;
}

/* Tables — Editorial Hairline Rules */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 5px 0 8px 0;
  font-size: 8pt;
  line-height: 1.36;
}
th {
  background: #15161d;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 5px 6px;
  border: 1px solid #15161d;
}
td {
  padding: 4.5px 6px;
  border-top: 1px solid #dedfe7;
  border-bottom: 1px solid #dedfe7;
  border-left: 1px solid #eef0f6;
  border-right: 1px solid #eef0f6;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #fafafd; }
.td-center { text-align: center; }
.td-right { text-align: right; font-variant-numeric: tabular-nums; }
.ok { color: #059669; font-weight: 700; background: #ecfdf5 !important; }
.mid { color: #b45309; font-weight: 700; background: #fffbeb !important; }
.no { color: #b91c1c; font-weight: 600; background: #fef2f2 !important; }
.tag-p0 { display:inline-block; background:#405bff; color:#fff; font-weight:700; font-size:7pt; padding:1px 5px; border-radius:3px; }
.tag-p1 { display:inline-block; background:#15161d; color:#8595ff; font-weight:700; font-size:7pt; padding:1px 5px; border-radius:3px; }

.compact table { font-size: 7.5pt; line-height: 1.31; margin: 4px 0 6px 0; }
.compact th { padding: 4px 5px; }
.compact td { padding: 3.5px 5px; }
.compact h2.sub-title { margin: 7px 0 3px 0; font-size: 9.4pt; }
.compact p { margin: 0 0 4px 0; font-size: 8.2pt; }
.compact ol, .compact ul { margin: 2px 0 5px 16px; }
.compact li { margin-bottom: 1.5px; line-height: 1.32; }

.compact-p5 h1.sec-title { margin-bottom: 5px; font-size: 12.6pt; }
.compact-p5 h2.sub-title { margin: 5px 0 2.5px 0; font-size: 9.1pt; }
.compact-p5 p { margin: 0 0 3px 0; font-size: 7.85pt; line-height: 1.34; }
.compact-p5 table { font-size: 7.25pt; line-height: 1.25; margin: 3px 0 4.5px 0; }
.compact-p5 th { padding: 3.2px 5px; }
.compact-p5 td { padding: 2.7px 5px; }
.compact-p5 .svg-wrap { padding: 4px 6px; margin: 3px 0 4.5px 0; }
.compact-p5 .foot-note { font-size: 7.1pt; margin: 2px 0 0 0; line-height: 1.3; }

/* Screenshots & Figures */
.figure-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin: 6px 0 7px 0;
}
.figure-grid-3 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 7px;
  margin: 5px 0 7px 0;
}
.figure {
  border: 1px solid #dedfe7;
  border-radius: 5px;
  overflow: hidden;
  background: #ffffff;
  page-break-inside: avoid;
}
.figure img {
  display: block;
  width: 100%;
  height: auto;
  border-bottom: 1px solid #dedfe7;
}
.figure-cap {
  padding: 4.5px 7px;
  font-size: 7.4pt;
  color: #565966;
  background: #fafafd;
  line-height: 1.34;
}
.svg-wrap {
  border: 1px solid #dedfe7;
  border-radius: 5px;
  padding: 6px 7px;
  background: #ffffff;
  margin: 5px 0 7px 0;
  page-break-inside: avoid;
}
.svg-cap {
  font-size: 7.4pt;
  color: #565966;
  margin-top: 3px;
  line-height: 1.34;
}
.mono { font-family: "JetBrains Mono", Consolas, monospace; font-size: 7.8pt; }
.foot-note { font-size: 7.4pt; color: #565966; line-height: 1.35; margin: 3px 0 5px 0; }
"""


def _multiline(x, y, text, size=8.0, fill="#15161d", bold_first=True, step=11.5):
    lines = text.split("\n")
    out = []
    for idx, ln in enumerate(lines):
        fw = "700" if (bold_first and idx == 0) else "400"
        col = fill if idx == 0 else "#565966"
        out.append(f'<text x="{x}" y="{y + idx * step}" font-size="{size}" font-weight="{fw}" fill="{col}">{ln}</text>')
    return "\n".join(out)


def capacity_chart_svg(lang: str = "vi") -> str:
    """Horizontal stacked bar chart visually proving 0% double-counting across 2,496h baseline."""
    if lang == "vi":
        title = "SO SÁNH QUỸ GIỜ CÔNG HÀNG NĂM (NỀN 2.496 GIỜ · KHÔNG TÍNH TRÙNG GIỜ TÁI ĐẦU TƯ)"
        r1 = "Hiện tại (48 gói · 52h/gói)"
        r1_used = "2.496,0h sử dụng (100% trần · 0h dư)"
        r2 = "Thận trọng (72 gói · 26h/gói)"
        r2_used = "1.872,0h làm 72 gói (75%)"
        r2_spare = "+624,0h dư thực (280,8 Tr)"
        r3 = "Mục tiêu (96 gói · 20,8h/gói)"
        r3_used = "1.996,8h làm 96 gói (80%)"
        r3_spare = "+499,2h dư thực (224,6 Tr)"
        leg1 = "Giờ công thực dùng lập hồ sơ (đã gồm 24–48 gói tăng thêm)"
        leg2 = "Quỹ giờ công suất DƯ THỰC (0% tính trùng — phần duy nhất được quy đổi)"
        cap_lbl = "Trần 2.496h"
    else:
        title = "ANNUAL BIDDING CAPACITY PROOF (2,496H BASELINE · ZERO DOUBLE-COUNTING)"
        r1 = "Baseline (48 bids · 52h/bid)"
        r1_used = "2,496.0h used (100% cap · 0h spare)"
        r2 = "Conservative (72 bids · 26h)"
        r2_used = "1,872.0h for 72 bids (75%)"
        r2_spare = "+624.0h net spare (280.8M)"
        r3 = "Target (96 bids · 20.8h)"
        r3_used = "1,996.8h for 96 bids (80%)"
        r3_spare = "+499.2h net spare (224.6M)"
        leg1 = "Hours spent on bids (including +24 to +48 extra bids)"
        leg2 = "Net Spare Capacity (0% double-counting — sole monetized hours)"
        cap_lbl = "2,496h Cap"

    return f"""
<svg viewBox="0 0 760 124" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro, Segoe UI, Arial, sans-serif">
  <text x="10" y="13" font-size="8.2" font-weight="800" fill="#15161d">{title}</text>
  <!-- Legend -->
  <rect x="10" y="20" width="10" height="8" rx="2" fill="#405bff"/>
  <text x="25" y="27" font-size="7.2" fill="#565966">{leg1}</text>
  <rect x="365" y="20" width="10" height="8" rx="2" fill="#059669"/>
  <text x="380" y="27" font-size="7.2" fill="#059669" font-weight="600">{leg2}</text>

  <!-- Row 1: 2496h = 540px -->
  <text x="10" y="49" font-size="8.0" font-weight="700" fill="#15161d">{r1}</text>
  <rect x="195" y="36" width="540" height="19" rx="3.5" fill="#15161d"/>
  <text x="465" y="48.5" text-anchor="middle" font-size="7.6" font-weight="700" fill="#ffffff">{r1_used}</text>

  <!-- Row 2: 1872h = 405px, 624h = 135px -->
  <text x="10" y="75" font-size="8.0" font-weight="700" fill="#15161d">{r2}</text>
  <rect x="195" y="62" width="405" height="19" rx="3.5" fill="#405bff"/>
  <text x="397" y="74.5" text-anchor="middle" font-size="7.6" font-weight="700" fill="#ffffff">{r2_used}</text>
  <rect x="602" y="62" width="133" height="19" rx="3.5" fill="#059669"/>
  <text x="668" y="74.5" text-anchor="middle" font-size="7.0" font-weight="700" fill="#ffffff">{r2_spare}</text>

  <!-- Row 3: 1996.8h = 432px, 499.2h = 108px -->
  <text x="10" y="101" font-size="8.0" font-weight="700" fill="#15161d">{r3}</text>
  <rect x="195" y="88" width="432" height="19" rx="3.5" fill="#405bff"/>
  <text x="411" y="100.5" text-anchor="middle" font-size="7.6" font-weight="700" fill="#ffffff">{r3_used}</text>
  <rect x="629" y="88" width="106" height="19" rx="3.5" fill="#059669"/>
  <text x="682" y="100.5" text-anchor="middle" font-size="6.8" font-weight="700" fill="#ffffff">{r3_spare}</text>

  <!-- Cap dashed guide at 2496h -->
  <line x1="735" y1="33" x2="735" y2="112" stroke="#dc2626" stroke-width="1.2" stroke-dasharray="3 2"/>
  <text x="733" y="120" text-anchor="end" font-size="6.9" font-weight="700" fill="#dc2626">{cap_lbl}</text>
</svg>
"""


def ai_pipeline_svg(lang: str = "vi") -> str:
    """End-to-End Hybrid Neuro-Symbolic AI Pipeline SVG unified to Obsidian + Electric Indigo brand palette."""
    if lang == "vi":
        hdr = "LUỒNG XỬ LÝ AI LAI (HYBRID NEURO-SYMBOLIC PIPELINE) CHO 01 BỘ E-HSMT 186 TRANG"
        s1 = "1. Nạp & Phân loại\nPDF E-HSMT + Phụ lục\n• Text -> pdfplumber\n• Scan -> SmartReader\n• Giữ [page, bbox]"
        s2 = "2. Hai Kho RAG Cô lập\nPostgreSQL + pgvector\n• Legal KB (TT 79/2025)\n• Sovereign Vault (RLS)\n• Dense + BM25 + RRF"
        s3 = "3. 3-Agent Song song\nVNPT SmartBot+ & Tool\n• A1: Pháp lý & Biểu giá\n• A2: NL-03 & Nhân sự\n• A3: Kỹ thuật & Diff v1.1"
        s4 = "4. Khóa Nguồn & Rule\nDeterministic Python\n• Citation Verifier 3 bước\n• 4 Quy tắc số/ngày 100%\n• Tệp ngoài -> Chờ OCR"
        s5 = "5. Cổng Xuất Cứng\nHard Boolean Gate\n• ∀ Pass/Fail == ĐẠT\n• Tách rời điểm rà soát\n• Audit JSON + Công văn"
        bot = "Tách hoàn toàn LLM khỏi phép tính: Mọi mốc 36 tháng, giá trị tối thiểu, bảo lãnh, lệch Webform↔PDF & trùng lịch chạy 100% Python tất định (0đ token · 0% ảo giác)."
    else:
        hdr = "END-TO-END HYBRID NEURO-SYMBOLIC AI PIPELINE (186-PAGE MIXED TEXT + SCAN E-HSMT)"
        s1 = "1. Ingest & Triage\nPDF E-HSMT + Addenda\n• Text -> pdfplumber\n• Scan -> SmartReader\n• Retain [page, bbox]"
        s2 = "2. Dual Isolated RAG\nPostgreSQL + pgvector\n• Legal KB (Cir. 79/2025)\n• Sovereign Vault (RLS)\n• Dense + BM25 + RRF"
        s3 = "3. Parallel 3-Agent\nVNPT SmartBot+ & Tools\n• A1: Legal & Price Parity\n• A2: NL-03 & Staffing\n• A3: Tech & Diff v1.1"
        s4 = "4. Citation & Rules\nDeterministic Python\n• 3-Step Citation Check\n• 4 Formal Math/Date Rules\n• Ext. File -> Pending OCR"
        s5 = "5. Hard Export Gate\nStrict Boolean Gate\n• ∀ Pass/Fail == PASS\n• Decoupled from score\n• Audit JSON + Letter"
        bot = "Strict Neuro-Symbolic Isolation: All 36-mo lookbacks, min values, bond dates, Webform↔PDF parity & staff overlaps run in deterministic Python (zero tokens · zero hallucination)."

    boxes = [
        (10, "#f3f5ff", "#405bff", "#405bff", s1),
        (158, "#f8f9fc", "#565966", "#15161d", s2),
        (306, "#eef1ff", "#405bff", "#405bff", s3),
        (454, "#fffbeb", "#d97706", "#b45309", s4),
        (602, "#ecfdf5", "#059669", "#047857", s5),
    ]
    parts = [f'<text x="10" y="16" font-size="8.3" font-weight="800" fill="#15161d">{hdr}</text>']
    for i, (x, bg, bdr, clr, txt) in enumerate(boxes):
        parts.append(f'<rect x="{x}" y="25" width="136" height="82" rx="5" fill="{bg}" stroke="{bdr}" stroke-width="1.15"/>')
        parts.append(_multiline(x + 7, 39, txt, size=7.5, fill=clr, step=12.5))
        if i < len(boxes) - 1:
            ax = x + 136
            parts.append(f'<line x1="{ax}" y1="66" x2="{ax+10}" y2="66" stroke="#565966" stroke-width="1.4"/>')
            parts.append(f'<polygon points="{ax+6},62 {ax+12},66 {ax+6},70" fill="#565966"/>')

    parts.append('<rect x="10" y="114" width="728" height="22" rx="4" fill="#15161d"/>')
    parts.append(f'<text x="374" y="128" text-anchor="middle" font-size="7.4" font-weight="600" fill="#e4e6f5">{bot}</text>')
    return f'<svg viewBox="0 0 748 142" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro, Segoe UI, Arial, sans-serif">{"".join(parts)}</svg>'


def user_flow_svg(lang: str = "vi") -> str:
    """End-to-End 6-Screen Focus UX User Journey & Single-Source-of-Truth Wireframe."""
    if lang == "vi":
        hdr = "LUỒNG TƯƠNG TÁC 6 MÀN HÌNH FOCUS UX & ĐỒNG BỘ SINGLE SOURCE OF TRUTH (TÁCH STATE THEO MÃ GÓI)"
        steps = [
            ("1. Gói thầu (Batch)", "Xếp hạng 5 gói động\nPhân công 2 KTS độc lập\nLọc GO / Có ĐK / RISK", "#405bff", "#f3f5ff"),
            ("2. Tổng quan", "Đồng hồ phù hợp 86/100\nViệc cần xử lý 1-click\nTóm tắt Audio 90s", "#15161d", "#f8f9fc"),
            ("3. Rà soát", "Ma trận E-HSMT + OCR\nPhụ lục Diff v1.0→v1.1\nCông văn TT 79/2025", "#405bff", "#eef1ff"),
            ("4. Soạn thảo", "Thẻ nguồn Citation Lock\nTệp ngoài -> Chờ OCR\nWar-Room 3 Action", "#15161d", "#f8f9fc"),
            ("5. Kiểm tra", "0/5 → 5/5 kiểm tra\nTách bảo lãnh & giá\nCổng Xuất JSON cứng", "#059669", "#ecfdf5"),
        ]
        vault_txt = "6. KHO NĂNG LỰC (SOVEREIGN VAULT · NĐ 356/2025): Hợp đồng 36 tháng + ngưỡng giá trị NL-03 · Lịch 4 nhân sự & VNPT eKYC · RBAC chặn Pháp chế xem CCCD"
        state_txt = "state.byTender[tenderId] (Đồng Nai 48,5T ∥ Cần Thơ 22,0T cô lập 100%)  ·  Đã kiểm định tự động: 19/19 E2E · 32/32 Cổng Xuất · 9 độ rộng 320px–1440px"
    else:
        hdr = "END-TO-END 6-SCREEN FOCUS UX JOURNEY & SINGLE-SOURCE-OF-TRUTH STATE FLOW (ISOLATED PER TENDER)"
        steps = [
            ("1. Tenders (Batch)", "Dynamic 5-bid ranking\n2-GO separate architects\nGO / Cond / RISK filters", "#405bff", "#f3f5ff"),
            ("2. Overview", "86/100 Fit Dial hero\n1-click Action Worklist\n90s Audio Brief modal", "#15161d", "#f8f9fc"),
            ("3. Review", "E-HSMT Matrix + OCR\nAddendum Diff v1.0→v1.1\nCir. 79/2025 Letter", "#405bff", "#eef1ff"),
            ("4. Drafting", "Citation Lock badges\nExt. file -> Pending OCR\nWar-Room 3 Actions", "#15161d", "#f8f9fc"),
            ("5. Pre-Bid Audit", "0/5 → 5/5 checks\nSplit bond & price checks\nHard JSON Export Gate", "#059669", "#ecfdf5"),
        ]
        vault_txt = "6. SOVEREIGN CAPABILITY VAULT (LAW 91/2025 · DECREE 356/2025): 36-Mo + Min-Value Contracts (NL-03) · 4-Staff Calendar & VNPT eKYC · RBAC PII Masking"
        state_txt = "state.byTender[tenderId] (Dong Nai 48.5B ∥ Can Tho 22.0B 100% isolated)  ·  Automated QA: 19/19 E2E · 32/32 Gate · 9 viewports (320px–1440px)"

    parts = [f'<text x="10" y="15" font-size="8.1" font-weight="800" fill="#15161d">{hdr}</text>']
    for i, (t, body, clr, bg) in enumerate(steps):
        x = 10 + i * 148
        parts.append(f'<rect x="{x}" y="23" width="136" height="62" rx="5" fill="{bg}" stroke="{clr}" stroke-width="1.15"/>')
        parts.append(_multiline(x + 7, 36, f"{t}\n{body}", size=7.3, fill=clr, step=11.5))
        if i < len(steps) - 1:
            ax = x + 136
            parts.append(f'<line x1="{ax}" y1="54" x2="{ax+10}" y2="54" stroke="#565966" stroke-width="1.4"/>')
            parts.append(f'<polygon points="{ax+6},50 {ax+12},54 {ax+6},58" fill="#565966"/>')
        cx = x + 68
        parts.append(f'<line x1="{cx}" y1="85" x2="{cx}" y2="95" stroke="#405bff" stroke-width="1" stroke-dasharray="2 2"/>')

    parts.append('<rect x="10" y="95" width="728" height="22" rx="4" fill="#f3f5ff" stroke="#405bff" stroke-width="1.1"/>')
    parts.append(f'<text x="374" y="109" text-anchor="middle" font-size="7.4" font-weight="700" fill="#405bff">{vault_txt}</text>')

    parts.append('<rect x="10" y="121" width="728" height="20" rx="4" fill="#15161d"/>')
    parts.append(f'<text x="374" y="134" text-anchor="middle" font-size="7.2" font-weight="600" fill="#8595ff">{state_txt}</text>')
    return f'<svg viewBox="0 0 748 146" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro, Segoe UI, Arial, sans-serif">{"".join(parts)}</svg>'


def architecture_svg(lang: str = "vi") -> str:
    """5-Layer Dual-Sovereign Architecture SVG unified to Obsidian + Electric Indigo brand palette."""
    if lang == "vi":
        l1 = "TẦNG 1 · GIAO DIỆN FOCUS UX THÍCH ỨNG VAI TRÒ (VNPT SmartUX SDK · Web App 320px–1440px)"
        l1_boxes = [
            "Giám đốc Kinh doanh\n(Tổng quan 86/100 · Audio 90s)",
            "Bid Manager / Solutions Architect\n(Gói thầu · Rà soát Diff · Soạn thảo)",
            "Pháp chế & Kiểm toán\n(Công văn TT 79/2025 · Kiểm tra)"
        ]
        l2 = "TẦNG 2 · CỔNG BẢO MẬT, PHÂN QUYỀN & CHỦ QUYỀN PII (RBAC · Ẩn danh Luật 91/2025 & NĐ 356/2025 · SHA-256 Audit · TLS 1.3)"
        l3 = "TẦNG 3 · LÕI ĐIỀU PHỐI LAI & HÀNG ĐỢI BẤT ĐỒNG BỘ (FastAPI Sync Gateway + Async OCR/Audit Worker Queue)"
        l3_a = "Async Job Queue & Ingestion\n(Celery/Redis ↔ AWS SQS+DLQ)\n• Tách PDF text vs scan 186 trang\n• Không timeout HTTP khi tải lô\n• Lưu tọa độ crop [page, bbox]"
        l3_b = "Deterministic & 3-Agent Core\n(Python 100% + SmartBot+ RAG)\n• NL-03 36th & giá · Webform↔PDF\n• Bảo lãnh (cam kết <50Tr) & liên danh\n• Phụ lục Diff & 2-GO KTS Graph"
        l3_c = "Citation Lock & Hard Gate\n(Khóa trích dẫn <1% sai lệch)\n• Verifier 3 bước [Source#Page]\n• Tệp ngoài -> Chờ OCR duyệt\n• Boolean Gate độc lập điểm số"
        l4 = "TẦNG 4 · HỆ SINH THÁI 5 TÀI NGUYÊN VNPT AI CỐT LÕI (P0: SmartReader, SmartBot+ | P1: SmartVoice, eKYC, SmartUX)"
        l5 = "TẦNG 5 · HẠ TẦNG CÓ CHỦ QUYỀN KÉP — ZERO PUBLIC LLM EGRESS (Cô lập theo tenant_id & tender_id)"
        l5_a = "VNPT Cloud Private Region (VKE · Managed PG/pgvector)\nISO 27001/27017 · ATTT Cấp 3 · Object Storage AES-256 · BYOK HSM"
        l5_b = "AWS Private VPC – G-AsiaPacific (EKS/Fargate · RDS pgvector)\nAWS Well-Architected · S3 SSE-KMS · AWS KMS BYOK · PrivateLink"
        l5_a_foot = "Phù hợp khối Cơ quan Nhà nước · Viễn thông · BFSI nội địa"
        l5_b_foot = "Sẵn sàng đồng bán cùng hệ sinh thái AWS của G-AsiaPacific"
    else:
        l1 = "LAYER 1 · ROLE-ADAPTIVE FOCUS UX PRESENTATION (VNPT SmartUX SDK · Web App 320px–1440px)"
        l1_boxes = [
            "Executive / Bid Sponsor\n(86/100 Overview · 90s Audio)",
            "Bid Manager / Solutions Architect\n(Batch · Diff Review · Drafting)",
            "Legal & Bid Auditor\n(Cir. 79/2025 Letter · Pre-Bid Audit)"
        ]
        l2 = "LAYER 2 · SOVEREIGN SECURITY & PRIVACY GATEWAY (RBAC · Law 91/2025 & Decree 356/2025 PII Masking · SHA-256 Audit · TLS 1.3)"
        l3 = "LAYER 3 · HYBRID NEURO-SYMBOLIC ORCHESTRATION & ASYNC QUEUE (FastAPI Sync Gateway + Async OCR/Audit Workers)"
        l3_a = "Async Job Queue & Ingestion\n(Celery/Redis ↔ AWS SQS+DLQ)\n• Text vs scan split (186 pages)\n• Zero HTTP timeout on batches\n• Preserves crop [page, bbox]"
        l3_b = "Deterministic & 3-Agent Core\n(Python 100% + SmartBot+ RAG)\n• NL-03 36m+val · Webform↔PDF\n• Bid bond (pledge <50M) & JV\n• Addendum Diff & 2-GO Staff"
        l3_c = "Citation Lock & Hard Gate\n(Grounded Claims <1% err)\n• 3-step verifier [Source#Page]\n• Ext. file -> Pending OCR\n• Boolean Gate ≠ review score"
        l4 = "LAYER 4 · 5 CORE VNPT AI SERVICES (P0 Mandatory: SmartReader, SmartBot+ | P1 Enhanced: SmartVoice, eKYC, SmartUX)"
        l5 = "LAYER 5 · DUAL-SOVEREIGN INFRASTRUCTURE — ZERO PUBLIC LLM EGRESS (Row-Level Isolation by tenant_id & tender_id)"
        l5_a = "VNPT Cloud Private Region (VKE · Managed PG/pgvector)\nISO 27001/27017 · Level-3 InfoSec · S3-Compat AES-256 · BYOK HSM"
        l5_b = "AWS Private VPC – G-AsiaPacific (EKS/Fargate · RDS pgvector)\nAWS Well-Architected · S3 SSE-KMS · AWS KMS BYOK · PrivateLink"
        l5_a_foot = "Domestic Public Sector · Telco · BFSI Sovereignty"
        l5_b_foot = "G-AsiaPacific AWS Premier Partner Co-Sell Ready"

    def arrow_down(x, y1, y2, color="#405bff"):
        return f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-4}" stroke="{color}" stroke-width="1.4"/><polygon points="{x-4},{y2-5} {x},{y2} {x+4},{y2-5}" fill="{color}"/>'

    def arrow_bi(x, y1, y2, color="#405bff"):
        return f'<line x1="{x}" y1="{y1+4}" x2="{x}" y2="{y2-4}" stroke="{color}" stroke-width="1.4"/><polygon points="{x-4},{y1+5} {x},{y1} {x+4},{y1+5}" fill="{color}"/><polygon points="{x-4},{y2-5} {x},{y2} {x+4},{y2-5}" fill="{color}"/>'

    return f"""
<svg viewBox="0 0 760 434" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro, Segoe UI, Arial, sans-serif">
  <!-- Outer Private VPC Boundary -->
  <rect x="2" y="2" width="756" height="430" rx="8" fill="#ffffff" stroke="#b5b9cf" stroke-width="1" stroke-dasharray="5 3"/>

  <!-- Layer 1 -->
  <rect x="10" y="10" width="740" height="60" rx="6" fill="#f4f5fa" stroke="#405bff" stroke-width="1.15"/>
  <text x="20" y="24" font-size="8.2" font-weight="800" fill="#405bff">{l1}</text>
  <rect x="20" y="30" width="230" height="32" rx="4" fill="#ffffff" stroke="#c5cfff"/>
  {_multiline(29, 43, l1_boxes[0], 7.8)}
  <rect x="265" y="30" width="230" height="32" rx="4" fill="#ffffff" stroke="#c5cfff"/>
  {_multiline(274, 43, l1_boxes[1], 7.8)}
  <rect x="510" y="30" width="230" height="32" rx="4" fill="#ffffff" stroke="#c5cfff"/>
  {_multiline(519, 43, l1_boxes[2], 7.8)}

  {arrow_bi(185, 70, 82, "#405bff")}
  {arrow_bi(380, 70, 82, "#405bff")}
  {arrow_bi(575, 70, 82, "#405bff")}

  <!-- Layer 2 -->
  <rect x="10" y="82" width="740" height="27" rx="5" fill="#15161d"/>
  <text x="380" y="99" text-anchor="middle" font-size="8.1" font-weight="700" fill="#ffffff">{l2}</text>

  {arrow_down(135, 109, 121, "#15161d")}
  {arrow_bi(380, 109, 121, "#15161d")}
  {arrow_bi(625, 109, 121, "#15161d")}

  <!-- Layer 3 -->
  <rect x="10" y="121" width="740" height="108" rx="6" fill="#fafafd" stroke="#15161d" stroke-width="1.15"/>
  <text x="20" y="136" font-size="8.2" font-weight="800" fill="#15161d">{l3}</text>
  <rect x="20" y="143" width="224" height="78" rx="5" fill="#eef1ff" stroke="#405bff"/>
  {_multiline(28, 156, l3_a, 7.6, "#405bff", step=11.8)}
  <line x1="244" y1="182" x2="262" y2="182" stroke="#565966" stroke-width="1.4"/>
  <polygon points="258,178 264,182 258,186" fill="#565966"/>
  <rect x="266" y="143" width="228" height="78" rx="5" fill="#fef2f2" stroke="#dc2626"/>
  {_multiline(274, 156, l3_b, 7.6, "#b91c1c", step=11.8)}
  <line x1="494" y1="182" x2="512" y2="182" stroke="#565966" stroke-width="1.4"/>
  <polygon points="508,178 514,182 508,186" fill="#565966"/>
  <rect x="516" y="143" width="224" height="78" rx="5" fill="#fffbeb" stroke="#d97706"/>
  {_multiline(524, 156, l3_c, 7.6, "#b45309", step=11.8)}

  {arrow_bi(132, 229, 241, "#405bff")}
  {arrow_bi(380, 229, 241, "#405bff")}
  {arrow_bi(628, 229, 241, "#15161d")}

  <!-- Layer 4 -->
  <rect x="10" y="241" width="740" height="72" rx="6" fill="#f3f5ff" stroke="#405bff" stroke-width="1.15"/>
  <text x="20" y="256" font-size="8.2" font-weight="800" fill="#405bff">{l4}</text>
  <rect x="20" y="264" width="138" height="40" rx="4" fill="#405bff"/>
  <text x="89" y="280" text-anchor="middle" font-size="8.2" font-weight="700" fill="#fff">VNPT SmartReader</text>
  <text x="89" y="294" text-anchor="middle" font-size="7.0" fill="#e4e6f5">OCR · Extract · Summary [P0]</text>

  <rect x="166" y="264" width="142" height="40" rx="4" fill="#405bff"/>
  <text x="237" y="280" text-anchor="middle" font-size="8.2" font-weight="700" fill="#fff">VNPT SmartBot+</text>
  <text x="237" y="294" text-anchor="middle" font-size="7.0" fill="#e4e6f5">Dual Legal/Vault RAG [P0]</text>

  <rect x="316" y="264" width="138" height="40" rx="4" fill="#15161d"/>
  <text x="385" y="280" text-anchor="middle" font-size="8.2" font-weight="700" fill="#fff">VNPT SmartVoice</text>
  <text x="385" y="294" text-anchor="middle" font-size="7.0" fill="#8595ff">STT · TTS · Summary [P1]</text>

  <rect x="462" y="264" width="136" height="40" rx="4" fill="#15161d"/>
  <text x="530" y="280" text-anchor="middle" font-size="8.2" font-weight="700" fill="#fff">VNPT eKYC</text>
  <text x="530" y="294" text-anchor="middle" font-size="7.0" fill="#8595ff">OCR · Liveness · Compare [P1]</text>

  <rect x="606" y="264" width="134" height="40" rx="4" fill="#15161d"/>
  <text x="673" y="280" text-anchor="middle" font-size="8.2" font-weight="700" fill="#fff">VNPT SmartUX</text>
  <text x="673" y="294" text-anchor="middle" font-size="7.0" fill="#8595ff">Behavior + RBAC SDK [P1]</text>

  {arrow_bi(210, 313, 326, "#059669")}
  {arrow_bi(550, 313, 326, "#405bff")}

  <!-- Layer 5 -->
  <rect x="10" y="326" width="740" height="96" rx="6" fill="#fafafd" stroke="#059669" stroke-width="1.2"/>
  <text x="20" y="342" font-size="8.2" font-weight="800" fill="#059669">{l5}</text>
  <rect x="20" y="350" width="352" height="62" rx="5" fill="#ffffff" stroke="#059669" stroke-width="1.1"/>
  {_multiline(30, 367, l5_a, 7.8, "#15161d", step=14)}
  <text x="30" y="401" font-size="7.2" fill="#059669" font-weight="700">{l5_a_foot}</text>
  <rect x="388" y="350" width="352" height="62" rx="5" fill="#ffffff" stroke="#405bff" stroke-width="1.1"/>
  {_multiline(398, 367, l5_b, 7.8, "#405bff", step=14)}
  <text x="398" y="401" font-size="7.2" fill="#405bff" font-weight="700">{l5_b_foot}</text>
</svg>
"""
