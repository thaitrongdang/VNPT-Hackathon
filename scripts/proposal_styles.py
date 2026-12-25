"""Shared print-grade CSS, embedded SVG architecture diagram, and image utilities for AegisBid OS Proposals."""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOT_DIR = ROOT / "assets" / "screenshots"


def img_data_uri(filename: str) -> str:
    path = SHOT_DIR / filename
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


PROPOSAL_CSS = """
@page {
  size: A4;
  margin: 14mm 14mm 15mm 14mm;
  @top-left {
    content: "AegisBid OS · VNPT AI Hackathon 2026 (Track 1 · Topic 06)";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.5pt;
    color: #64748b;
  }
  @bottom-left {
    content: "Sovereign Intelligence, NOW! — Dual-Sovereign VNPT Cloud & AWS VPC";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.5pt;
    color: #64748b;
  }
  @bottom-right {
    content: counter(page) " / " counter(pages);
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.5pt;
    font-weight: 600;
    color: #475569;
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
  font-size: 9.4pt;
  line-height: 1.52;
  color: #0f172a;
  background: #ffffff;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

/* Cover Page */
.cover {
  width: 210mm;
  height: 297mm;
  background: linear-gradient(155deg, #07192f 0%, #0a2540 55%, #003d99 100%);
  color: #ffffff;
  padding: 24mm 20mm 20mm 20mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  page-break-after: always;
  position: relative;
  overflow: hidden;
}
.cover::after {
  content: "";
  position: absolute;
  right: -45mm;
  top: -35mm;
  width: 140mm;
  height: 140mm;
  border-radius: 50%;
  border: 24mm solid rgba(56, 189, 248, 0.08);
}
.cover-top { position: relative; z-index: 2; }
.cover-eyebrow {
  display: inline-block;
  padding: 5px 12px;
  border-radius: 4px;
  background: rgba(13, 148, 136, 0.25);
  border: 1px solid rgba(94, 234, 212, 0.45);
  color: #99f6e4;
  font-size: 8.5pt;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  margin-bottom: 14mm;
}
.cover-title {
  font-size: 32pt;
  font-weight: 800;
  letter-spacing: -0.025em;
  line-height: 1.12;
  margin: 0 0 6mm 0;
  color: #ffffff;
}
.cover-subtitle {
  font-size: 13.5pt;
  font-weight: 500;
  color: #bae6fd;
  line-height: 1.45;
  max-width: 162mm;
  margin: 0 0 10mm 0;
}
.cover-tagline {
  border-left: 3px solid #38bdf8;
  padding-left: 12px;
  font-size: 10.5pt;
  color: #e2e8f0;
  max-width: 158mm;
}
.cover-kpis {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin-top: 12mm;
  position: relative;
  z-index: 2;
}
.cover-kpi {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.16);
  border-radius: 6px;
  padding: 10px 10px;
}
.cover-kpi-val {
  font-size: 14pt;
  font-weight: 800;
  color: #38bdf8;
  line-height: 1.15;
}
.cover-kpi-lbl {
  font-size: 7.5pt;
  color: #cbd5e1;
  margin-top: 4px;
}
.cover-meta {
  position: relative;
  z-index: 2;
  border-top: 1px solid rgba(255, 255, 255, 0.2);
  padding-top: 8mm;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6mm;
  font-size: 8.8pt;
  color: #cbd5e1;
}
.cover-meta strong { color: #ffffff; }

/* Section Headings */
h1.sec-title {
  font-size: 13.8pt;
  font-weight: 800;
  color: #0a2540;
  border-bottom: 2px solid #0052cc;
  padding-bottom: 4px;
  margin: 14px 0 8px 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  page-break-after: avoid;
}
.pts-pill {
  font-size: 8pt;
  font-weight: 700;
  background: #e8f1ff;
  color: #0052cc;
  border: 1px solid #bfdbfe;
  padding: 2px 8px;
  border-radius: 4px;
  white-space: nowrap;
  flex-shrink: 0;
}
h2.sub-title {
  font-size: 10.6pt;
  font-weight: 700;
  color: #0052cc;
  margin: 12px 0 5px 0;
  page-break-after: avoid;
}
h3.mini-title {
  font-size: 9.5pt;
  font-weight: 700;
  color: #0f172a;
  margin: 8px 0 4px 0;
  page-break-after: avoid;
}
p { margin: 0 0 6px 0; text-align: justify; }
ul, ol { margin: 4px 0 8px 0; padding-left: 18px; }
li { margin-bottom: 3.5px; }

.page-break { page-break-before: always; }
.avoid-break { page-break-inside: avoid; break-inside: avoid; }

/* Callout Boxes */
.callout {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-left: 3.5px solid #0052cc;
  border-radius: 5px;
  padding: 8px 11px;
  margin: 8px 0 10px 0;
}
.callout.teal { border-left-color: #0d7a6f; background: #f0fdfa; border-color: #ccfbf1; }
.callout.warn { border-left-color: #b45309; background: #fffbeb; border-color: #fde68a; }
.callout.danger { border-left-color: #b91c1c; background: #fef2f2; border-color: #fecaca; }

/* Stat Grid */
.stat-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin: 8px 0 10px 0;
}
.stat-card {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-top: 3px solid #0052cc;
  border-radius: 5px;
  padding: 8px 9px;
}
.stat-val { font-size: 13pt; font-weight: 800; color: #0a2540; line-height: 1.15; }
.stat-lbl { font-size: 7.5pt; color: #475569; margin-top: 3px; }

/* Tables */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 7px 0 11px 0;
  font-size: 8.3pt;
  line-height: 1.4;
}
th {
  background: #0a2540;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 6px 7px;
  border: 1px solid #0a2540;
}
td {
  padding: 5.5px 7px;
  border: 1px solid #cbd5e1;
  vertical-align: top;
}
tbody tr:nth-child(even) { background: #f8fafc; }
.td-center { text-align: center; }
.td-right { text-align: right; font-variant-numeric: tabular-nums; }
.ok { color: #047857; font-weight: 700; background: #ecfdf5 !important; }
.mid { color: #b45309; font-weight: 700; background: #fffbeb !important; }
.no { color: #b91c1c; font-weight: 600; background: #fef2f2 !important; }

/* Screenshots & Figures */
.figure-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin: 8px 0 10px 0;
}
.figure {
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  overflow: hidden;
  background: #ffffff;
  page-break-inside: avoid;
}
.figure img {
  display: block;
  width: 100%;
  height: auto;
  border-bottom: 1px solid #e2e8f0;
}
.figure-cap {
  padding: 5px 8px;
  font-size: 7.8pt;
  color: #334155;
  background: #f8fafc;
}
.svg-wrap {
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 8px;
  background: #ffffff;
  margin: 8px 0 10px 0;
  page-break-inside: avoid;
}
.mono { font-family: "JetBrains Mono", Consolas, monospace; font-size: 8.2pt; }
.compact-s6 h1.sec-title { margin-top: 0; margin-bottom: 6px; padding-bottom: 4px; }
.compact-s6 h2.sub-title { margin: 7px 0 4px 0; font-size: 9.8pt; }
.compact-s6 table { margin: 4px 0 7px 0; font-size: 7.55pt; line-height: 1.32; }
.compact-s6 th { padding: 4px 6px; }
.compact-s6 td { padding: 3.5px 6px; }
.compact-s6 ol { margin: 3px 0 0 16px; }
.compact-s6 li { margin: 1.5px 0; line-height: 1.32; }
"""


def architecture_svg(lang: str = "vi") -> str:
    if lang == "vi":
        l1 = "LỚP GIAO DIỆN THÍCH ỨNG VAI TRÒ (VNPT SmartUX SDK · Next.js / React)"
        l1_boxes = ["Giám đốc Kinh doanh\n(Go/No-Go · Audio Brief)", "Bid Manager / SA\n(Matrix · Citation Drafting)", "Pháp chế & Kiểm toán\n(Trap Radar · Audit Log)"]
        l2 = "LỚP CỔNG BẢO MẬT & CHỦ QUYỀN DỮ LIỆU (RBAC · Ẩn danh PII Luật 91/2025 & NĐ 356/2025 · SHA-256 Audit)"
        l3 = "LỚP ĐIỀU PHỐI LAI (HYBRID NEURO-SYMBOLIC ORCHESTRATION ENGINE)"
        l3_a = "Deterministic Rule Engine\n(Python — Kiểm chứng 100%)\n• Webform↔PDF · Mốc 36 tháng\n• Bảo lãnh (<50Tr mẫu) & liên danh\n• Trùng nhân sự đa gói & Phụ lục diff"
        l3_b = "Adversarial 3-Agent Panel\n(Tách Cổng Đủ Điều Kiện Xuất)\n• Agent 1: Luật 22/2023 & TT 79/2025\n• Agent 2: Năng lực & eKYC Liên danh\n• Agent 3: Kỹ thuật & Citation Lock"
        l3_c = "Citation-Lock Guardrail\n(Chống bịa thông số <1%)\n• Bắt buộc [Source#Page]\n• Khóa [MISSING EVIDENCE]\n• Human-in-the-loop duyệt"
        l4 = "HỆ SINH THÁI 5 API/SDK CỐT LÕI VNPT AI (+ vnSocial Phase 2)"
        l5 = "HẠ TẦNG CÓ CHỦ QUYỀN KÉP (DUAL-SOVEREIGN DEPLOYMENT)"
        l5_a = "VNPT Cloud Private Region\n(ISO 27001/27017 · ATTT Cấp 3 · Chính phủ/Viễn thông)"
        l5_b = "AWS Private VPC (G-AsiaPacific)\n(AWS Well-Architected · BYOK KMS · DN CNTT/SI/BFSI)"
    else:
        l1 = "ROLE-ADAPTIVE PRESENTATION LAYER (VNPT SmartUX SDK · Next.js / React)"
        l1_boxes = ["Executive / Bid Sponsor\n(Go/No-Go · Audio Brief)", "Bid Manager / Solutions Architect\n(Matrix · Citation Drafting)", "Legal & Bid Auditor\n(Trap Radar · Audit Log)"]
        l2 = "SOVEREIGN SECURITY & PRIVACY GATEWAY (RBAC · Law 91/2025 & Decree 356/2025 PII Masking · SHA-256 Audit)"
        l3 = "HYBRID NEURO-SYMBOLIC ORCHESTRATION ENGINE (FastAPI)"
        l3_a = "Deterministic Rule Engine\n(Python — 100% Verifiable)\n• Webform↔PDF · 36-mo cutoff\n• Bid bond (<50M rule) & JV format\n• Cross-bid staff & Addendum Diff"
        l3_b = "Adversarial 3-Agent Panel\n(Hard Pass/Fail Export Gate)\n• Agent 1: Law 22/2023 & Cir. 79/2025\n• Agent 2: Capacity & Partner eKYC\n• Agent 3: Tech & Citation Lock"
        l3_c = "Citation-Lock Guardrail\n(Zero-Hallucination <1%)\n• Mandatory [Source#Page]\n• Lock [MISSING EVIDENCE]\n• Human-in-the-loop Gate"
        l4 = "5 CORE VNPT AI PLATFORM SERVICES (+ vnSocial in Phase 2)"
        l5 = "DUAL-SOVEREIGN DATA & INFRASTRUCTURE LAYER (PostgreSQL + pgvector + Encrypted Object Store)"
        l5_a = "VNPT Cloud Private Region\n(ISO 27001/27017 · Level-3 InfoSec · Public/Telco)"
        l5_b = "AWS Private VPC (G-AsiaPacific)\n(AWS Well-Architected · BYOK KMS · Tech/SI/BFSI)"

    def multiline(x, y, text, size=8.5, fill="#0f172a", bold_first=True):
        lines = text.split("\n")
        out = []
        for idx, ln in enumerate(lines):
            fw = "700" if (bold_first and idx == 0) else "400"
            col = fill if idx == 0 else "#334155"
            out.append(f'<text x="{x}" y="{y + idx*12}" font-size="{size}" font-weight="{fw}" fill="{col}">{ln}</text>')
        return "\n".join(out)

    return f"""
<svg viewBox="0 0 760 405" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Be Vietnam Pro, Segoe UI, Arial, sans-serif">
  <!-- Layer 1 -->
  <rect x="8" y="8" width="744" height="62" rx="6" fill="#f0f9ff" stroke="#0052cc" stroke-width="1.2"/>
  <text x="18" y="23" font-size="8.5" font-weight="800" fill="#0052cc">{l1}</text>
  <rect x="18" y="30" width="232" height="32" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  {multiline(28, 43, l1_boxes[0], 8.2)}
  <rect x="264" y="30" width="232" height="32" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  {multiline(274, 43, l1_boxes[1], 8.2)}
  <rect x="510" y="30" width="232" height="32" rx="4" fill="#ffffff" stroke="#93c5fd"/>
  {multiline(520, 43, l1_boxes[2], 8.2)}

  <!-- Layer 2 -->
  <rect x="8" y="80" width="744" height="28" rx="5" fill="#0a2540"/>
  <text x="380" y="98" text-anchor="middle" font-size="8.6" font-weight="700" fill="#ffffff">{l2}</text>

  <!-- Layer 3 -->
  <rect x="8" y="118" width="744" height="106" rx="6" fill="#f8fafc" stroke="#0a2540" stroke-width="1.2"/>
  <text x="18" y="134" font-size="8.5" font-weight="800" fill="#0a2540">{l3}</text>
  <rect x="18" y="142" width="232" height="74" rx="5" fill="#ecfdf5" stroke="#059669"/>
  {multiline(26, 156, l3_a, 8.1, "#047857")}
  <rect x="264" y="142" width="232" height="74" rx="5" fill="#fef2f2" stroke="#dc2626"/>
  {multiline(272, 156, l3_b, 8.1, "#b91c1c")}
  <rect x="510" y="142" width="232" height="74" rx="5" fill="#fffbeb" stroke="#d97706"/>
  {multiline(518, 156, l3_c, 8.1, "#b45309")}

  <!-- Layer 4 -->
  <rect x="8" y="234" width="744" height="72" rx="6" fill="#e8f1ff" stroke="#0052cc" stroke-width="1.2"/>
  <text x="18" y="250" font-size="8.5" font-weight="800" fill="#0052cc">{l4}</text>
  <rect x="18" y="258" width="138" height="38" rx="4" fill="#0052cc"/>
  <text x="87" y="274" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">VNPT SmartReader</text>
  <text x="87" y="287" text-anchor="middle" font-size="7.3" fill="#dbeafe">OCR Scan &amp; Tables</text>

  <rect x="165" y="258" width="142" height="38" rx="4" fill="#0052cc"/>
  <text x="236" y="274" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">VNPT SmartBot+</text>
  <text x="236" y="287" text-anchor="middle" font-size="7.3" fill="#dbeafe">Legal &amp; Vault RAG</text>

  <rect x="316" y="258" width="138" height="38" rx="4" fill="#0052cc"/>
  <text x="385" y="274" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">VNPT SmartVoice</text>
  <text x="385" y="287" text-anchor="middle" font-size="7.3" fill="#dbeafe">War-Room STT &amp; TTS</text>

  <rect x="463" y="258" width="135" height="38" rx="4" fill="#0d7a6f"/>
  <text x="530" y="274" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">VNPT eKYC</text>
  <text x="530" y="287" text-anchor="middle" font-size="7.3" fill="#ccfbf1">Staff ID Verification</text>

  <rect x="607" y="258" width="135" height="38" rx="4" fill="#0d7a6f"/>
  <text x="674" y="274" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">VNPT SmartUX</text>
  <text x="674" y="287" text-anchor="middle" font-size="7.3" fill="#ccfbf1">Role-Adaptive SDK</text>

  <!-- Layer 5 -->
  <rect x="8" y="316" width="744" height="80" rx="6" fill="#f0fdfa" stroke="#0d7a6f" stroke-width="1.3"/>
  <text x="18" y="332" font-size="8.5" font-weight="800" fill="#0d7a6f">{l5}</text>
  <rect x="18" y="340" width="354" height="46" rx="5" fill="#ffffff" stroke="#0d7a6f"/>
  {multiline(28, 357, l5_a, 8.4, "#0a2540")}
  <rect x="388" y="340" width="354" height="46" rx="5" fill="#ffffff" stroke="#0052cc"/>
  {multiline(398, 357, l5_b, 8.4, "#0052cc")}
</svg>
"""
