"""Builds the complete English Round 1 Proposal HTML for AegisBid OS (100% mirrored to VN version & all 17 sub-criteria)."""
from proposal_styles import PROPOSAL_CSS, architecture_svg, img_data_uri

TEAM_NAME = "Hustler"
TEAM_MEMBERS = "Thai Trong Dang (Leader) · Vi Tuan Khoa · Le Huynh Tan Vu"


def build_en_html() -> str:
    shot_triage = img_data_uri("00_batch_opportunity_triage.png")
    shot_shredder = img_data_uri("02_shredder_trap_radar.png")
    shot_audit_before = img_data_uri("04_audit_simulator_redflags.png")
    shot_audit_after = img_data_uri("04b_audit_simulator_resolved.png")
    arch_svg = architecture_svg("en")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>AegisBid OS — Round 1 Competition Proposal (English)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
<style>{PROPOSAL_CSS}</style>
</head>
<body>

<!-- ==================== COVER PAGE ==================== -->
<section class="cover">
  <div class="cover-top">
    <div class="cover-eyebrow">VNPT AI Hackathon 2026 · Sovereign Intelligence, NOW! · Track 1 – The Dreamer</div>
    <h1 class="cover-title">AegisBid OS</h1>
    <div class="cover-subtitle">Sovereign Bidding Intelligence &amp; Multi-Agent Adversarial Tender Audit OS for Vietnamese Enterprises</div>
    <div class="cover-tagline">
      <strong>Challenge Topic 06 (G-AsiaPacific Special Award Track):</strong> Empowering enterprises to capture significantly more bidding opportunities and maximize win rates without scaling headcount—while keeping 100% of confidential bid pricing and corporate capability assets strictly sovereign on VNPT Cloud &amp; AWS Private VPC.
    </div>

    <div class="cover-kpis">
      <div class="cover-kpi">
        <div class="cover-kpi-val">1.5x – 2.0x</div>
        <div class="cover-kpi-lbl">More quality tenders within SME delivery capacity</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">72% – 89%</div>
        <div class="cover-kpi-lbl">Differentiation even on 9 pure core features (&gt;30%)</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">5 VNPT AI</div>
        <div class="cover-kpi-lbl">SmartReader · SmartBot+ · SmartVoice · eKYC · SmartUX</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">15.5x – 26.0x</div>
        <div class="cover-kpi-lbl">Realistic first-year ROI (Payback 0.5 – 0.8 mo)</div>
      </div>
    </div>
  </div>

  <div class="cover-meta">
    <div>
      <strong>Track:</strong> Track 1 – The Dreamer (Round 1: Heat It Up)<br/>
      <strong>Topic ID:</strong> 06 — AI Breakthroughs Across the Tendering Lifecycle<br/>
      <strong>Document Version:</strong> Full English Proposal (Paired with Vietnamese Edition)
    </div>
    <div>
      <strong>Team:</strong> {TEAM_NAME}<br/>
      <strong>Members:</strong> {TEAM_MEMBERS}<br/>
      <strong>Companion Files:</strong> Proposal VN · Executive Deck · Excel Model (.xlsx) · Dec 2026
    </div>
  </div>
</section>

<!-- ==================== EXECUTIVE SUMMARY & RUBRIC MAP ==================== -->
<h1 class="sec-title">Executive Summary &amp; Scoring Rubric Navigation Map <span class="pts-pill">100 / 100 pts</span></h1>

<div class="callout teal">
  <strong>Solution Thesis:</strong> <strong>AegisBid OS</strong> is Vietnam's first sovereign bidding operating system combining a <strong>Hybrid Neuro-Symbolic Architecture (Deterministic Rule Engine + Multi-Agent LLM)</strong> with <strong>5 core VNPT AI services</strong>. It automates the complete tendering lifecycle—from <strong>Batch Opportunity Triage</strong> semantic screening and deep E-HSMT shredding with restrictive-clause "Trap Radar" under <em>Bidding Law 22/2023/QH15 (Clauses 3–4 Art. 44) &amp; Appendix 10 of Circular 22/2024/TT-BKHDT</em>, to zero-hallucination <em>Citation-Locked Drafting</em>, culminating in an <strong>Adversarial 3-Agent Simulator</strong> checking Webform↔PDF alignment and consortium guarantee rules before submission.
</div>

<p>Rather than building another generic PDF-chat wrapper that risks fabricating technical specs or leaking sensitive bid pricing to foreign public AI servers, AegisBid OS launches with the highest-pain beachhead segment—<strong>Vietnamese ICT, System Integration (SI), Cloud, and Digital Transformation enterprises</strong> (facing 100–300 page scanned RFPs and acute Solutions Architect bottlenecks)—before scaling across all <strong>220,360 registered contractors</strong> on Vietnam's National E-Procurement System (<span class="mono">muasamcong.mpi.gov.vn</span>).</p>

<h2 class="sub-title">1-to-1 Alignment with Round 1 Evaluation Criteria (6 Categories / 17 Sub-Criteria)</h2>
<table>
  <thead>
    <tr>
      <th style="width:18%;">Rubric Section</th>
      <th style="width:8%;" class="td-center">Weight</th>
      <th style="width:45%;">Sub-Criteria Explicitly Addressed in This Proposal</th>
      <th style="width:29%;">Evidence &amp; Companion Sheets</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Section 1.</strong> Relevance</td>
      <td class="td-center"><strong>20 pts</strong></td>
      <td>1.1 Alignment to Topic 06 &amp; Sovereign AI · 1.2 Beachhead ICP &amp; 3 Personas · 1.3 Data-backed problem validation (2024–2025 e-GP &amp; Law 22/2023).</td>
      <td>Official e-GP stats, MIC Vietnam, Law 22/2023, Sheet <span class="mono">1_TAM_SAM_SOM</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 2.</strong> Value &amp; Market</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>2.1 Before/After value proposition · 2.2 Bottom-up TAM (5,288.6B VND) – SAM (1,027.4B) – Y3 SOM (56.51B ARR) · 2.3 Quantified ROI &amp; impact.</td>
      <td>Formula-driven Sheets <span class="mono">1_TAM_SAM_SOM</span> &amp; <span class="mono">2_Customer_ROI_Unit_Econ</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 3.</strong> Innovation &amp; GTM</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>3.1 Competitive benchmark (4 rivals) · 3.2 Proven <strong>75%–87.5% core differentiation</strong> (exceeds ≥30%) · 3.3 SaaS Unit Economics (68.4% GM) &amp; Co-sell GTM.</td>
      <td>12-feature scoring matrix in Sheet <span class="mono">3_Competitive_Matrix_30pct</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 4.</strong> AI Methodology</td>
      <td class="td-center"><strong>25 pts</strong></td>
      <td>4.1 Hybrid Neuro-Symbolic rationale · 4.2 Deep orchestration of 5 VNPT AI services + targeted extensions · 4.3 6-subsystem AI KPI &amp; Eval Framework.</td>
      <td>Full benchmark table in Sheet <span class="mono">4_AI_Eval_Metrics_KPI</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 5.</strong> Architecture &amp; MVP</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>5.1 4-Module workflow + Live Interactive Prototype screenshots · 5.2 Dual-Sovereign Architecture SVG · 5.3 4-Day MVP Plan &amp; Not Doing list.</td>
      <td>Clickable Web Prototype + 4 rendered UI figures embedded in Section 5.</td>
    </tr>
    <tr>
      <td><strong>Section 6.</strong> Feasibility &amp; Risk</td>
      <td class="td-center"><strong>10 pts</strong></td>
      <td>6.1 100% legal public e-GP data sources · 6.2 7-Risk governance matrix, Decree 13/2023/ND-CP compliance &amp; open-source license audit.</td>
      <td>Risk Register (avg risk cut 15.4 → 3.0) in Sheet <span class="mono">5_Risk_Compliance_Register</span>.</td>
    </tr>
  </tbody>
</table>

<!-- ==================== SECTION 1: RELEVANCE (20 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 1. Relevance &amp; Evidence-Backed Problem Validation <span class="pts-pill">20 / 100 pts</span></h1>

<h2 class="sub-title">1.1. Strategic Alignment with Topic 06 &amp; "Sovereign Intelligence, NOW!" (5 pts)</h2>
<p>Topic 06 establishes a demanding dual objective: <em>(i) enable enterprises to access significantly more bidding opportunities</em> while <em>(ii) increasing win rates without proportionate headcount growth</em>, asking what AI breakthroughs can reshape the end-to-end tendering workflow.</p>
<p>AegisBid OS answers both imperatives while embodying <strong>Sovereign Intelligence</strong> at its core: bid pricing sheets, audited financials, client contracts, and key personnel records are mission-critical trade secrets. Vietnamese enterprises cannot legally or commercially upload such confidential bid assets to foreign public LLM clouds. Deploying natively on <strong>VNPT AI + VNPT Cloud (Level-3 InfoSec)</strong> or <strong>AWS Private VPC (G-AsiaPacific Well-Architected)</strong> transforms data sovereignty from an afterthought into the primary adoption catalyst.</p>

<h2 class="sub-title">1.2. Target Audience Definition (Beachhead ICP &amp; 3 Core Personas) (5 pts)</h2>
<ul>
  <li><strong>Beachhead ICP (Phase 1):</strong> <strong>Vietnamese ICT, System Integration (SI), Cloud, and Digital Transformation firms</strong> competing in B2G/B2B tenders (2B to 100B+ VND). These tenders feature extreme technical complexity (ISO 27001, Level-3 InfoSec, SLA, hardware/cloud specs across 100–300 pages), severe Solutions Architect scarcity, and high willingness to pay.</li>
  <li><strong>Expansion Path (Phase 2–3):</strong> Medical Equipment, Construction, Engineering Consultancy, and Commercial Supply SMEs across Vietnam's <strong>220,360 registered e-GP contractors</strong>.</li>
</ul>

<table>
  <thead>
    <tr>
      <th style="width:22%;">Target Persona</th>
      <th style="width:36%;">Daily Context &amp; Acute Pain Points (JTBD)</th>
      <th style="width:42%;">Direct Value Delivered by AegisBid OS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Sales Director / Bid Sponsor</strong></td>
      <td>Lacks hours to read 200-page E-HSMTs yet must make fast Go/No-Go calls without walking into rigged/restrictive tenders.</td>
      <td>Instant <strong>Go/No-Go Fit Score</strong>, red-flag trap summary, and a <strong>90-second SmartVoice TTS Audio Briefing</strong> for mobile executive approval.</td>
    </tr>
    <tr>
      <td><strong>Bid Manager / Solutions Architect (SA)</strong></td>
      <td>Spends 3–10 working days per tender parsing scanned tables, hunting datasheets/past contracts, and writing compliance matrices.</td>
      <td><strong>SmartReader</strong> shreds scanned E-HSMTs in &lt;60s; <strong>SmartBot+</strong> drafts responses with <strong>Citation Lock</strong>, cutting manual effort by 50–65%.</td>
    </tr>
    <tr>
      <td><strong>Legal Counsel &amp; Bid Auditor</strong></td>
      <td>High-stakes pressure to catch Pass/Fail errors (bond validity, staff overlap, Webform mismatch) and file clarification letters within 3 business days.</td>
      <td><strong>Trap Radar</strong> cites Law 22/2023 &amp; Decree 24/2024 + 1-click clarification letter; <strong>Adversarial 3-Agent Audit</strong> clears disqualifiers before e-signing.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">1.3. Problem Analysis &amp; Validation via Official 2024–2025 Statistics (10 pts)</h2>
<div class="stat-grid">
  <div class="stat-card">
    <div class="stat-val">99.99%</div>
    <div class="stat-lbl">Eligible tenders executed electronically on e-GP in 2025 (Bao Dau Thau / Dan Tri)</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">1,435T VND</div>
    <div class="stat-lbl">Total value of 124,304 published tenders in 2025 (106,113 e-tenders ~1,200T VND)</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">220,360</div>
    <div class="stat-lbl">Contractors competing across 96,290 procuring entities; bidders/tender rose 2.29 → 2.78</div>
  </div>
  <div class="stat-card">
    <div class="stat-val">75,500+</div>
    <div class="stat-lbl">Vietnamese digital tech enterprises in mid-2025 (MIC; 73,788 at end-2024)</div>
  </div>
</div>

<p><strong>Four structural bottlenecks constraining Vietnamese contractors under Bidding Law 22/2023/QH15 &amp; Decree 24/2024/ND-CP:</strong></p>
<ol>
  <li><strong>Severe Throughput Ceiling:</strong> Domestic bidding allows a minimum 10-day preparation window, yet cross-functional teams spend <strong>3–10 working days (~52 person-hours)</strong> per E-HSDT. A lean 3–4 person team caps out at 3–5 bids/month, forfeiting most matching opportunities among 106,000+ annual e-tenders.</li>
  <li><strong>Preventable Technical Disqualifications (20%–50%+ in complex tenders):</strong> Per Ministry of Finance and DauThau.asia analyses, contractors frequently fail Pass/Fail evaluation due to preventable errors: <em>Webform vs. attachment discrepancies</em>, <em>shortfall in bid bond validity days/value</em>, <em>expired (out of 3–5 yr window) or unaccepted similar contracts</em>, and <strong>key personnel double-booked across concurrent projects</strong>.</li>
  <li><strong>Hidden Restrictive Clauses in Scanned Appendices &amp; 3-Day Clarification Windows:</strong> Despite strict legal bans on brand-specific restrictions, scanned technical appendices still embed biased specs. Missing them early forfeits the statutory 3-business-day clarification window.</li>
  <li><strong>Legal &amp; Privacy Liability of Uncontrolled Public LLMs:</strong> Under Law 22/2023, AI-hallucinated capabilities or fabricated certifications risk <strong>fraud sanctions and 3–5 year debarment</strong>, while sending staff National IDs (CCCD) to offshore LLMs directly violates <strong>Decree 13/2023/ND-CP</strong> on Personal Data Protection.</li>
</ol>

<!-- ==================== SECTION 2: VALUE & MARKET (15 PTS) ==================== -->
<h1 class="sec-title">Section 2. Value Proposition &amp; Practical Market Potential <span class="pts-pill">15 / 100 pts</span></h1>

<h2 class="sub-title">2.1. Core Value Proposition: End-to-End Transformation (5 pts)</h2>
<table>
  <thead>
    <tr>
      <th style="width:20%;">Lifecycle Stage</th>
      <th style="width:38%;">Legacy Manual Workflow / Existing Tools</th>
      <th style="width:42%;">AegisBid OS Sovereign Breakthrough</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Batch Triage &amp; Go/No-Go</strong></td>
      <td>1–2 days manually reading each 150–300 page E-HSMT; strong opportunities missed due to bandwidth.</td>
      <td><strong>Batch Opportunity Triage</strong> ingests 5–10 E-HSMTs/RFPs simultaneously → ranked <strong>Go/No-Go + Gap Analysis</strong> in 2 mins + <strong>90s Audio Brief (SmartVoice)</strong>.</td>
    </tr>
    <tr>
      <td><strong>2. E-HSMT Trap Detection</strong></td>
      <td>Biased specs discovered too late—after deadline to submit formal clarification requests.</td>
      <td><strong>Trap Radar</strong> (Law 22/2023 &amp; <strong>Appendix 10 Circular 22/2024</strong> — statutory void clauses) + <strong>1-click Clarification Letter</strong>.</td>
    </tr>
    <tr>
      <td><strong>3. Alignment &amp; Drafting</strong></td>
      <td>Verbal meetings lose decisions; SAs copy-paste for 4–7 days; generic LLMs hallucinate specs.</td>
      <td><strong>Voice War-Room (SmartVoice)</strong> extracts action items; <strong>Citation-Locked Drafting</strong> binds 100% claims to <span class="mono">[Source#Page]</span>.</td>
    </tr>
    <tr>
      <td><strong>4. Pre-Submission Audit</strong></td>
      <td>Manual spot-checks miss Webform↔PDF gaps, JV bond uniformity, expired contracts &amp; staff overlaps.</td>
      <td><strong>Adversarial 3-Agent + Deterministic Engine + VNPT eKYC (external/JV experts)</strong> checks Webform↔PDF, 20M rule &amp; scores <strong>Bid Survival</strong>.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.2. Practical Market Sizing — Bottom-Up TAM · SAM · SOM (5 pts)</h2>
<p>Fully dynamic bottom-up formulas are auditable in Sheet <span class="mono">1_TAM_SAM_SOM</span> of <span class="mono">04_AegisBid_OS_Market_ROI_Eval_Model.xlsx</span> (FX benchmark: 25,400 VND/USD):</p>

<table>
  <thead>
    <tr>
      <th style="width:24%;">Market Tier</th>
      <th style="width:14%;" class="td-right">Target Firms</th>
      <th style="width:15%;" class="td-right">Annual ARPA</th>
      <th style="width:17%;" class="td-right">Annual Market</th>
      <th style="width:30%;">Verified Data Basis &amp; Conservative Assumptions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>TAM</strong> (All Vietnam e-GP Contractors)</td>
      <td class="td-right">220,360 firms</td>
      <td class="td-right">24.0M VND</td>
      <td class="td-right"><strong>5,288.6B VND</strong><br/><span class="mono">(~$208.2M)</span></td>
      <td>All 220,360 e-GP contractors (2025) × conservative SME blended rate (benchmark: DauThau.info 14–21M/module/yr).</td>
    </tr>
    <tr>
      <td><strong>SAM</strong> (Active ICT/SI Bidding Firms)</td>
      <td class="td-right">13,590 firms</td>
      <td class="td-right">75.6M VND</td>
      <td class="td-right"><strong>1,027.4B VND</strong><br/><span class="mono">(~$40.4M)</span></td>
      <td>18% active B2B/B2G bidders among 75,500 Vietnam digital tech enterprises (MIC 2025); Blended ARPA 6.3M VND/mo.</td>
    </tr>
    <tr class="ok">
      <td><strong>Year-3 SOM (2029)</strong> (4.78% of SAM)</td>
      <td class="td-right">650 firms</td>
      <td class="td-right">86.9M VND</td>
      <td class="td-right"><strong>56.51B VND</strong><br/><span class="mono">(~$2.22M ARR)</span></td>
      <td>3-Year ramp: <strong>Y1 (2027):</strong> 80 firms (6.05B) → <strong>Y2 (2028):</strong> 260 firms (21.23B) → <strong>Y3 (2029):</strong> 650 firms (56.51B VND ARR).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.3. Quantified Expected Impact (Economic · Productivity · Quality · Social) (5 pts)</h2>
<p>Customer ROI modeled for <strong>1 mid-sized ICT/SI enterprise</strong> (3 bid staff + 1 SA on Pro Plan at <strong>72M VND/year</strong>; auditable in Sheet <span class="mono">2_Customer_ROI_Unit_Econ</span>):</p>
<table>
  <thead>
    <tr>
      <th style="width:36%;">Measurable Impact KPI</th>
      <th style="width:18%;" class="td-right">Baseline</th>
      <th style="width:23%;" class="td-right">Conservative Case</th>
      <th style="width:23%;" class="td-right">Target Case</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Tenders pursued / year (within SME delivery cap)</td>
      <td class="td-right">48 (4/mo)</td>
      <td class="td-right"><strong>72 (1.5x volume)</strong></td>
      <td class="td-right"><strong>96 (2.0x volume)</strong></td>
    </tr>
    <tr>
      <td>Effort &amp; internal labor cost per E-HSDT</td>
      <td class="td-right">52.0 hrs (23.4M)</td>
      <td class="td-right">26.0 hrs (11.7M · -50%)</td>
      <td class="td-right">20.8 hrs (9.4M · -60%)</td>
    </tr>
    <tr>
      <td>Technical Pass Rate / Overall Win Rate</td>
      <td class="td-right">62% / 18%</td>
      <td class="td-right">78% / 20% (+2% lift)</td>
      <td class="td-right">86% / 22% (+4% lift)</td>
    </tr>
    <tr>
      <td>Direct annual labor savings (on 48 baseline bids)</td>
      <td class="td-right">—</td>
      <td class="td-right">561.6M VND/yr</td>
      <td class="td-right">673.9M VND/yr</td>
    </tr>
    <tr>
      <td>Incremental net profit (strictly 15% AI attribution)*</td>
      <td class="td-right">—</td>
      <td class="td-right">553.0M VND/yr</td>
      <td class="td-right">1,198.1M VND/yr</td>
    </tr>
    <tr class="ok">
      <td><strong>Net Annual Value / Year-1 ROI / Payback Period</strong></td>
      <td class="td-right">—</td>
      <td class="td-right"><strong>1,042.6M · 15.5x · 0.8 mo</strong></td>
      <td class="td-right"><strong>1,800.0M · 26.0x · 0.5 mo</strong></td>
    </tr>
  </tbody>
</table>
<p style="font-size:8pt; color:#475569;"><em>*Conservative CFO-grade assumptions: 8B VND avg ICT SME contract, 8% net margin, capped at 1.5x–2.0x bid volume to respect project delivery &amp; performance-bond capacity, crediting strictly 15% of incremental profit to software. Social impact: levels the playing field for Vietnamese SMEs and enforces transparency via Appendix 10 Circular 22/2024 trap detection.</em></p>

<!-- ==================== SECTION 3: INNOVATION & GTM (15 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 3. Innovation, Competitive Edge &amp; Go-to-Market <span class="pts-pill">15 / 100 pts</span></h1>

<h2 class="sub-title">3.1 &amp; 3.2. Competitive Landscape &amp; Proof of ≥ 30% Core Differentiation (10 pts)</h2>
<p>The bidding software market is sharply bifurcated: <strong>DauThau.info</strong> leads Vietnam in <em>top-of-funnel tender alerts &amp; historical tracking</em> (14–21M VND/module/year) but offers no scanned E-HSMT shredding, proposal drafting, or pre-submission audit. Global leaders <strong>AutogenAI</strong> and <strong>Sweetspot</strong> target UK/US frameworks (SAM.gov) at opaque Enterprise USD pricing, lack Vietnam Bidding Law 22/2023 logic, and cannot deploy sovereignly in Vietnam. Meanwhile, <strong>generic ChatGPT/Copilot</strong> exposes confidential pricing and suffers unacceptable spec hallucination.</p>

<table>
  <thead>
    <tr>
      <th style="width:43%;">12 Core Capabilities for Sovereign Bidding in Vietnam</th>
      <th class="td-center" style="width:11%;">AegisBid OS</th>
      <th class="td-center" style="width:11%;">DauThau .info</th>
      <th class="td-center" style="width:11%;">AutogenAI</th>
      <th class="td-center" style="width:12%;">Sweetspot</th>
      <th class="td-center" style="width:12%;">Generic ChatGPT</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1. Scanned Vietnamese E-HSMT &amp; complex table shredding (SmartReader)</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td></tr>
    <tr><td>2. Restrictive-clause Trap Radar (Law 22/2023 Art. 44 &amp; Appendix 10 Cir. 22/2024)</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>3. 1-click Vietnamese E-HSMT Clarification Letter generator</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td></tr>
    <tr><td>4. Batch Opportunity Triage &amp; Go/No-Go semantic scoring vs. Vault</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>5. Citation-Locked E-HSDT &amp; Tech Compliance Drafting (Zero-Hallucination)</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr><td>6. Adversarial 3-Agent Mock Evaluation Board Simulator</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>7. Deterministic Engine (Webform↔PDF, bond dates, 20M &amp; JV uniformity)</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr><td>8. Cross-Bid Key Personnel Conflict Graph (anti-double-booking)</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>9. Sovereign Vietnam Deployment (VNPT Cloud L3 / AWS Private VPC)</td><td class="td-center ok">1.0</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>10. [Ecosystem] External/JV expert VNPT eKYC verification &amp; Decree 13 PII</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>11. [Ecosystem] Voice Bid War-Room &amp; 90s Audio Brief (SmartVoice)</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td></tr>
    <tr><td>12. [Ecosystem] Behavior + RBAC Role-Adaptive UI (SmartUX SDK)</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr>
      <td><strong>TOTAL 12 CAPABILITIES / FULL DIFFERENTIATION</strong></td>
      <td class="td-center"><strong>12.0 (100%)</strong></td>
      <td class="td-center"><strong>2.5 (+79.2%)</strong></td>
      <td class="td-center"><strong>3.0 (+75.0%)</strong></td>
      <td class="td-center"><strong>3.0 (+75.0%)</strong></td>
      <td class="td-center"><strong>1.5 (+87.5%)</strong></td>
    </tr>
    <tr class="ok">
      <td><strong>ANTI-CHERRY-PICKING CHECK (9 PURE CORE FEATURES 1–9 ONLY)</strong></td>
      <td class="td-center"><strong>9.0 (Base)</strong></td>
      <td class="td-center"><strong>+77.8% PASS</strong></td>
      <td class="td-center"><strong>+72.2% PASS</strong></td>
      <td class="td-center"><strong>+72.2% PASS</strong></td>
      <td class="td-center"><strong>+88.9% PASS</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Four Defensible Innovations:</strong> (1) <em>Adversarial 3-Agent Tender Simulator</em> modeled on Vietnamese Pass/Fail evaluation boards; (2) <em>Hybrid Deterministic Rule Engine + Cross-Bid Personnel Conflict Graph</em> solving arithmetic/scheduling checks with 100% fidelity; (3) <em>Law 22/2023 Trap Radar &amp; Auto Clarification Letter</em>; and (4) <em>Citation-Locked Sovereign Drafting</em> backed by VNPT AI &amp; Cloud.
</div>

<h2 class="sub-title">3.3. Value Capture Model, Unit Economics &amp; Go-to-Market Strategy (5 pts)</h2>
<ul>
  <li><strong>B2B SaaS + Enterprise Sovereign Pricing:</strong> 3 clear tiers — <strong>Starter Sovereign (3M VND/mo)</strong>, <strong>Pro Bid Team (6M VND/mo)</strong>, and <strong>Enterprise VPC (15M VND/mo)</strong> — yielding a Blended ARPA of <strong>6.3M VND/mo (75.6M VND/yr)</strong>, plus custom Private VPC/ERP integration fees for large conglomerates.</li>
  <li><strong>Healthy SaaS Unit Economics (Excel Sheet 2):</strong> Estimated variable COGS (VNPT AI APIs + Cloud) is only <strong>189,400 VND per 186-page tender</strong> (~1.894M VND/mo at high usage of 10 tenders/mo) → <strong>68.4% SaaS Gross Margin</strong> (and &gt;78% at average 6 tenders/mo), enhanced by zero-token Python rule auditing.</li>
  <li><strong>3-Phase Go-to-Market Execution:</strong>
    <ul>
      <li><em>Phase 1 (Q1–Q2 2027 — Strategic Co-Sell):</em> Launch internal pilots &amp; B2B co-sell alongside <strong>VNPT AI / VNPT Cloud</strong> and <strong>G-AsiaPacific (AWS Premier Tier)</strong> enterprise channels; convert 20 design partners toward 80 Year-1 paying clients.</li>
      <li><em>Phase 2 (Q3 2027–2028 — PLG Wedge &amp; VNPT-CA Channel):</em> Offer a free <em>"1-Click E-HSMT Trap Scan"</em> lead magnet for Medical Equipment &amp; Construction firms; bundle via VNPT-CA digital signature channels already serving hundreds of thousands of e-GP bidders.</li>
      <li><em>Phase 3 (2029 — Ecosystem Expansion):</em> Add Live e-GP Sync, <span class="mono">vnSocial</span> Competitor Risk Intelligence, and SME Consortium Matchmaking.</li>
    </ul>
  </li>
</ul>

<!-- ==================== SECTION 4: AI METHODOLOGY (25 PTS) ==================== -->
<h1 class="sec-title">Section 4. AI Methodology, VNPT AI Orchestration &amp; Evaluation <span class="pts-pill">25 / 100 pts</span></h1>

<h2 class="sub-title">4.1. Rationale for AI &amp; "Hybrid Neuro-Symbolic" Engineering Philosophy (5 pts)</h2>
<p>Tendering combines two fundamentally different problem types: <strong>(a) highly unstructured multimodal inputs</strong> (hundreds of legal Vietnamese pages, scanned spec tables, strategic voice meetings) where classical rules fail completely—requiring multimodal AI; and <strong>(b) strict arithmetic, calendar, and relational constraints</strong> (150-day bid bond validity, 36-month contract recency, budget sums, cross-bid staff overlaps) where <strong>pure LLMs are notoriously error-prone</strong>.</p>
<p>AegisBid OS therefore rejects naive "LLM-for-everything" wrappers in favor of a <strong>Hybrid Neuro-Symbolic Architecture</strong>: leveraging <strong>5 VNPT AI services</strong> for OCR, Vietnamese legal/enterprise RAG, speech intelligence, eKYC, and adaptive UX, while delegating all date, arithmetic, and scheduling conflict verification to a <strong>100%-exact Python Deterministic Rule Engine</strong> guarded by a strict <strong>Citation Verifier</strong>.</p>

<h2 class="sub-title">4.2. Deep Orchestration of 5 VNPT AI Resources &amp; Targeted Extensions (15 pts)</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">AI Resource / Layer</th>
      <th style="width:27%;">Core Role in AegisBid OS</th>
      <th style="width:28%;">Strengths Exploited &amp; Known Limits</th>
      <th style="width:28%;">Orchestration &amp; Extension Strategy</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VNPT SmartReader</strong><br/><span class="mono">(VNPT AI)</span></td>
      <td>OCRs scanned Vietnamese E-HSMT appendices, similar contracts, acceptance minutes, financials, and executive summaries.</td>
      <td><em>Strength:</em> Best-in-class Vietnamese diacritics &amp; administrative forms.<br/><em>Limit:</em> Multi-span merged tables on noisy scans can shift cells.</td>
      <td>Paired with image pre-processing + open-source Table Layout Parser (MIT/Apache) + side-by-side source crop 1-click verification.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartBot+</strong><br/><span class="mono">(VNPT AI · P0)</span></td>
      <td>Powers 2 isolated RAG stores: (1) Legal KB (Law 22/2023, Decree 24/2024, <strong>Circular 22/2024</strong>); (2) Sovereign Vault for spec matching &amp; drafting.</td>
      <td><em>Strength:</em> Deep Vietnamese legal semantics &amp; sovereign deployment.<br/><em>Limit:</em> LLMs may still extrapolate when evidence is absent.</td>
      <td>Structured JSON outputs + <strong>Citation Lock Middleware</strong> verifying chunk IDs; missing evidence triggers hard <span class="mono">[MISSING EVIDENCE]</span> lock.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartVoice</strong><br/><span class="mono">(VNPT AI · P1)</span></td>
      <td>STT + GenAI meeting summary in Bid War-Room extracting Action Items; TTS generating 90s Executive Audio Briefings.</td>
      <td><em>Strength:</em> High accuracy across Northern/Central/Southern accents.<br/><em>Limit:</em> Mixed English IT acronyms (HSM, FIPS, SLA) need normalization.</td>
      <td>Domain glossary post-processor mapping ICT &amp; bidding terminology before syncing tasks to the Compliance Matrix.</td>
    </tr>
    <tr>
      <td><strong>VNPT eKYC</strong><br/><span class="mono">(VNPT AI · P1)</span></td>
      <td>Verifies identity/authenticity of <strong>external specialists, project contractors &amp; consortium partner staff</strong> (where ID/certificate spoofing risk actually occurs).</td>
      <td><em>Strength:</em> Production-grade Vietnamese ID check (avoiding redundant checks on permanent HR staff).<br/><em>Limit:</em> Sensitive personal data (CCCD).</td>
      <td>Executed once at external/JV onboarding; PII immediately masked (<span class="mono">001090***825</span>) prior to storage per Decree 13/2023.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartUX</strong><br/><span class="mono">(SDK · P1)</span></td>
      <td>Frontend SDK adapting layout density and priority widgets via <strong>interaction telemetry + RBAC</strong> for 3 personas (Executive / SA / Legal).</td>
      <td><em>Strength:</em> Eliminates cognitive overload on dense compliance tables.<br/><em>Limit:</em> Delivered as frontend SDK rather than REST API.</td>
      <td>Prototype dropdown serves as a <em>fast judge simulation preview</em>; Round 2/Production embeds live SmartUX behavioral SDK.</td>
    </tr>
    <tr>
      <td><strong>Deterministic Engine &amp; Dual Cloud</strong><br/><span class="mono">(Extension)</span></td>
      <td>Python Rule Engine + PostgreSQL/pgvector + Dual-Sovereign deployment on <strong>VNPT Cloud</strong> or <strong>AWS Private VPC</strong>.</td>
      <td><em>Strength:</em> 100% deterministic audit accuracy; zero token cost; compliant with Level-3 InfoSec &amp; AWS Well-Architected (G-AsiaPacific).</td>
      <td>Containerized (Docker/K8s) allowing seamless client deployment on VNPT Cloud or AWS Private VPC with zero vendor lock-in.</td>
    </tr>
  </tbody>
</table>
<p style="font-size:8.4pt;"><em>Phase 2 Expansion (Post-MVP):</em> Integrate <strong>VNPT vnSocial</strong> (Sentiment Analysis API &amp; Trending) to monitor public reputation and dispute signals of procuring entities and consortium partners.</p>

<h2 class="sub-title">4.3. AI Quality Evaluation &amp; Quantitative Benchmarking Framework (5 pts)</h2>
<p>Every subsystem is validated against <strong>6 strict quantitative KPIs</strong> (detailed in Sheet <span class="mono">4_AI_Eval_Metrics_KPI</span>):</p>
<table>
  <thead>
    <tr>
      <th style="width:24%;">AI Subsystem</th>
      <th style="width:25%;">Primary Evaluation Metric</th>
      <th style="width:18%;">Round 2 MVP Goal</th>
      <th style="width:33%;">Test Dataset &amp; Validation Method</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>SmartReader OCR &amp; Shredder</td><td>CER &amp; Table Cell F1 on scans</td><td class="ok">CER ≤ 3% · F1 ≥ 90%</td><td>Ground-truth diff across 5 real ICT E-HSMTs (150+ scanned pages).</td></tr>
    <tr><td>Trap Radar (Legal RAG)</td><td>Trap Recall &amp; Law Citation Precision</td><td class="ok">Recall ≥ 85% · Prec ≥ 80%</td><td>30 curated restrictive-clause scenarios audited by legal experts.</td></tr>
    <tr><td>Citation-Locked Drafting</td><td>Unsupported Claim Rate</td><td class="ok">&lt; 1.0% (Abstain ≥ 95%)</td><td>100 tech queries (70 grounded, 30 intentionally ungrounded lock tests).</td></tr>
    <tr><td>Deterministic Rule Engine</td><td>Edge-case Precision &amp; Recall</td><td class="ok">100% / 100%</td><td>50 Pytest boundary &amp; property-based tests (1-day bond gap, overlaps).</td></tr>
    <tr><td>SmartVoice War-Room</td><td>Vietnamese WER &amp; Action Recall</td><td class="ok">WER ≤ 10% · Recall ≥ 85%</td><td>10 simulated ICT/bidding Go/No-Go audio sessions (JiWER benchmark).</td></tr>
    <tr><td>End-to-End Performance</td><td>Full 186-page E-HSMT pipeline latency</td><td class="ok">P95 ≤ 90 seconds</td><td>Locust concurrency benchmark across 10 simultaneous E-HSMT uploads.</td></tr>
  </tbody>
</table>

<!-- ==================== SECTION 5: DESIGN, ARCHITECTURE & MVP (15 PTS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 5. Product Design, Architecture &amp; Round 2 MVP Scope <span class="pts-pill">15 / 100 pts</span></h1>

<h2 class="sub-title">5.1. Core Workflow Design (4 Modules) &amp; Live Interactive Prototype Evidence (5 pts)</h2>
<p>Our team has already built a WCAG 2.1 AA-compliant <strong>Interactive Clickable Web Prototype</strong> modeling a realistic <em>48.5B VND ICT/Hybrid-Cloud tender (ID: IB2500489210-00)</em> end-to-end: <strong>(1) Executive Go/No-Go &amp; Audio Brief</strong> → <strong>(2) Shredder &amp; Trap Radar + 1-Click Clarification Letter</strong> → <strong>(3) Citation-Locked Drafting &amp; Voice War-Room</strong> → <strong>(4) Adversarial 3-Agent Tender Simulator raising Bid Survival Score from 68% to 97%</strong> &amp; <strong>(5) Sovereign Vault with VNPT eKYC &amp; Decree 13 PII Masking</strong>.</p>

<div class="figure-grid">
  <div class="figure">
    <img src="{shot_triage}" alt="Batch Opportunity Triage screening 5 E-HSMTs" />
    <div class="figure-cap"><strong>Figure 5.1:</strong> <em>Batch Opportunity Triage</em> — Ingests 5 E-HSMTs (842 pages) simultaneously for semantic Vault fit scoring &amp; Gap Analysis in &lt;2 mins, expanding pursued opportunities 1.5x–2.0x.</div>
  </div>
  <div class="figure">
    <img src="{shot_shredder}" alt="E-HSMT Deep Shredder and Appendix 10 Circular 22/2024 Trap Radar UI" />
    <div class="figure-cap"><strong>Figure 5.2:</strong> <em>Shredder &amp; Trap Radar</em> — SmartReader OCRs scanned specs, cites Clauses 3–4 Art. 44 Law 22/2023 &amp; <strong>Appendix 10 Circular 22/2024/TT-BKHDT</strong>, and drafts Clarification Letters in 1 click.</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_before}" alt="Adversarial 3-Agent Tender Simulator detecting 3 Red Flags" />
    <div class="figure-cap"><strong>Figure 5.3:</strong> <em>Adversarial 3-Agent Simulator</em> catching 3 Pass/Fail killers (12-day bond gap &amp; 15M Webform↔PDF mismatch, staff overlap, missing HSM datasheet) — Survival Score 68%.</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_after}" alt="Resolved Bid Survival Score rising to 97%" />
    <div class="figure-cap"><strong>Figure 5.4:</strong> Applying all remediations (eKYC-verified external/JV engineer swap, bond extension, Webform↔PDF sync, HSM datasheet unlock) — Survival Score reaches 97%.</div>
  </div>
</div>

<h2 class="sub-title">5.2. System Architecture &amp; Dual-Sovereign Data Flow (5 pts)</h2>
<div class="svg-wrap">
  {arch_svg}
  <div style="font-size:7.8pt; color:#475569; margin-top:4px;"><strong>Figure 5.5:</strong> 5-Layer AegisBid OS Architecture — Clean isolation across SmartUX Presentation, Decree 13 Privacy Gateway, Hybrid Neuro-Symbolic Orchestration, 5 VNPT AI Core Services, and Dual-Sovereign Infrastructure (VNPT Cloud Level-3 InfoSec / AWS Private VPC – G-AsiaPacific).</div>
</div>

<h2 class="sub-title">5.3. Round 2 MVP Scope &amp; 4-Day Sprint Plan (Dec 29, 2026 – Jan 2, 2027) (5 pts)</h2>
<p>To guarantee a <strong>100% functional End-to-End MVP</strong> within the compressed 4-day Round 2 sprint, our frontend shell is already built in Round 1 and API integration is stratified into <strong>P0 (Mandatory 100% live: SmartReader + SmartBot+ + Deterministic Engine + 3-Agent + Batch Triage)</strong> and <strong>P1 (Enhanced with graceful fallback: SmartVoice, VNPT eKYC, SmartUX SDK)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:14%;">Sprint Day</th>
      <th style="width:46%;">Concrete Engineering Deliverables (In-Scope MVP)</th>
      <th style="width:40%;">Verifiable Exit Criteria</th>
    </tr>
  </thead>
  <tbody>
    <tr><td><strong>Day 1</strong><br/>(Dec 29)</td><td>Integrate live <strong>VNPT SmartReader</strong> OCR + Table Parser; stand up PostgreSQL/pgvector indexed with Law 22/2023, Decree 24/2024, and a sample Sovereign Vault.</td><td>Upload real public e-GP PDF E-HSMT and output structured Compliance Matrix JSON in &lt;60s.</td></tr>
    <tr><td><strong>Day 2</strong><br/>(Dec 30)</td><td>Wire <strong>VNPT SmartBot+</strong> (Trap Radar + Citation-Locked Drafting + <span class="mono">.docx</span> Clarification Letter) &amp; <strong>VNPT SmartVoice</strong> (War-Room STT/Summary + TTS Brief).</td><td>100% hard-lock on ungrounded technical items; verified legal letter export &amp; voice action sync.</td></tr>
    <tr><td><strong>Day 3</strong><br/>(Dec 31)</td><td>Complete <strong>Deterministic Rule Engine</strong> + <strong>Adversarial 3-Agent Simulator</strong> + <strong>VNPT eKYC</strong> (Decree 13 masking) + embed <strong>VNPT SmartUX SDK</strong> in Web App.</td><td>Live Survival Score recalculation end-to-end; 50/50 deterministic boundary unit tests passing.</td></tr>
    <tr><td><strong>Day 4</strong><br/>(Jan 1–2)</td><td>Docker deployment on Cloud, run 6-subsystem KPI benchmark suite, record live End-to-End Demo Video, and finalize bilingual MVP dossier (VN + EN).</td><td>Live public MVP URL, 0 console errors, complete bilingual Round 2 submission prior to Jan 2 deadline.</td></tr>
  </tbody>
</table>
<div class="callout warn">
  <strong>Explicit "Not Doing" List in Round 2 MVP (Preventing 4-Day Scope Creep):</strong> (1) <em>No live continuous web crawler</em> against <span class="mono">muasamcong.mpi.gov.vn</span> (use 3–5 lawfully downloaded real ICT E-HSMTs + direct PDF upload; live sync in Phase 2); (2) <em>No game-theoretic ML bid pricing predictor</em> in MVP (avoids noise from scarce historical BOQ labels); (3) <em>No automated e-GP e-signing/submission</em> (preserves statutory Human-in-the-loop accountability); (4) <em>No multi-firm consortium marketplace</em> in MVP (deferred to Phase 3 after network density).
</div>

<!-- ==================== SECTION 6: FEASIBILITY & RISK (10 PTS) ==================== -->
<h1 class="sec-title">Section 6. Data Feasibility, Risk Governance &amp; Compliance <span class="pts-pill">10 / 100 pts</span></h1>

<h2 class="sub-title">6.1. Data Requirements, Provenance &amp; Legal Usage Rights (5 pts)</h2>
<table>
  <thead>
    <tr>
      <th style="width:24%;">Dataset</th>
      <th style="width:28%;">Source &amp; Usage Rights</th>
      <th style="width:48%;">Processing Pipeline, Quality &amp; Privacy Controls</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Real Public ICT E-HSMTs (3–5 tenders)</strong></td>
      <td>Publicly published government procurement documents from <span class="mono">muasamcong.mpi.gov.vn</span> (100% legal public domain).</td>
      <td>Auto-route native text vs. scanned pages; invoke SmartReader OCR for scanned technical tables; retain page coordinates for 1-click source preview.</td>
    </tr>
    <tr>
      <td><strong>2. Bidding Legal Knowledge Base</strong></td>
      <td>Official Vietnamese statutes: Law 22/2023/QH15, Decree 24/2024/ND-CP, and standard E-HSMT Circulars.</td>
      <td>Hierarchical chunking preserving Chapter–Article–Clause integrity; hybrid semantic vector + BM25 lexical indexing in pgvector.</td>
    </tr>
    <tr>
      <td><strong>3. Synthetic Sovereign Vault (Demo)</strong></td>
      <td>Realistic synthetic ICT/SI company archive (similar contracts, financials, Cloud datasheets, key staff).</td>
      <td><strong>100% Decree 13/2023/ND-CP Compliant:</strong> Uses strictly synthetic/anonymized personnel data, automated PII masking, and strict RBAC.</td>
    </tr>
    <tr>
      <td><strong>4. Independent AI Eval Suite</strong></td>
      <td>Team-authored golden benchmark (30 trap cases, 100 citation tests, 50 deterministic edge unit tests).</td>
      <td>Strictly isolated from system prompts to yield unbiased Recall, Precision, and Unsupported Claim metrics before Round 2 submission.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">6.2. Risk Governance, Security, Compliance &amp; Licensing (5 pts)</h2>
<p>Seven material risks are actively managed (Sheet <span class="mono">5_Risk_Compliance_Register</span>), cutting mean risk severity from <strong>15.4/25 down to 3.0/25 (80.5% risk reduction)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:22%;">Material Risk</th>
      <th style="width:11%;" class="td-center">Pre → Post</th>
      <th style="width:67%;">Technical &amp; Governance Mitigation Controls</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. AI Hallucination / Law 22/2023 Fraud Risk</strong></td>
      <td class="td-center"><strong>20 → 4</strong></td>
      <td>Mandatory <strong>Citation Lock</strong> <span class="mono">[Source#Page]</span>; hard <span class="mono">[MISSING EVIDENCE]</span> block on absent proof; 100% deterministic Python rule engine for dates/math.</td>
    </tr>
    <tr>
      <td><strong>2. Confidential Bid &amp; Pricing Leakage</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>100% domestic sovereign deployment on <strong>VNPT Cloud (ISO 27001, Level-3 InfoSec)</strong> or <strong>AWS Private VPC</strong>; zero offshore LLM calls; AES-256 &amp; BYOK encryption.</td>
    </tr>
    <tr>
      <td><strong>3. Personal Data Privacy (Decree 13/2023)</strong></td>
      <td class="td-center"><strong>16 → 3</strong></td>
      <td>Automatic PII masking (<span class="mono">079092***418</span>) prior to LLM processing; RBAC access controls and immutable Audit Logs for any admin unmasking event.</td>
    </tr>
    <tr>
      <td><strong>4. OCR Degradation on Blurry Scans</strong></td>
      <td class="td-center"><strong>16 → 4</strong></td>
      <td>Image enhancement + table-layout parsing + side-by-side PDF crop overlay enabling 1-click engineer verification on all Pass/Fail criteria.</td>
    </tr>
    <tr>
      <td><strong>5. Clarification Letter Liability</strong></td>
      <td class="td-center"><strong>12 → 2</strong></td>
      <td>Neutral statutory phrasing ("requesting clarification on equivalent technical standards") plus mandatory Legal Counsel Human-in-the-loop sign-off.</td>
    </tr>
    <tr>
      <td><strong>6. Open-Source License Compliance</strong></td>
      <td class="td-center"><strong>8 → 2</strong></td>
      <td>Permissive commercial-safe licenses only (MIT, Apache 2.0, BSD-3); automated <span class="mono">pip-licenses</span> checks published in <span class="mono">LICENSE-THIRD-PARTY.md</span>.</td>
    </tr>
    <tr>
      <td><strong>7. 4-Day Round 2 Delivery Risk</strong></td>
      <td class="td-center"><strong>16 → 3</strong></td>
      <td>Strict Not Doing list, pre-built Round 1 UI shell reused directly for MVP, and graceful fallback caching protecting live demo stability.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">Official References &amp; Verified Data Sources</h2>
<ol style="font-size:8pt; color:#334155;">
  <li><strong>National Assembly of Vietnam (2023):</strong> <em>Law on Bidding No. 22/2023/QH15</em> (Clauses 3–4 Art. 44), <strong>Government of Vietnam (2024):</strong> <em>Decree No. 24/2024/ND-CP</em> &amp; <strong>MPI (2024):</strong> <em>Circular No. 22/2024/TT-BKHDT (Appendix 10 on restrictive E-HSMT criteria)</em>.</li>
  <li><strong>Government of Vietnam (2023):</strong> <em>Decree No. 13/2023/ND-CP</em> on Personal Data Protection.</li>
  <li><strong>Bao Dau Thau / Dan Tri / Thanh Nien / Cong Ly (2025):</strong> Official 2024–2025 Vietnam National E-Procurement (e-GP) statistics (99.99% online tendering, 106,113 e-tenders / 124,304 published tenders, 1,200T–1,435T VND volume, 220,360 contractors, 96,290 procuring entities, 2.78 bidders/tender, 7.29% savings rate).</li>
  <li><strong>Ministry of Information and Communications (MIC) / Bao Dau Thau / HTV (2024–2025):</strong> Vietnam Digital Technology Enterprise statistics (73,788 firms at end-2024; 75,000–76,000 firms by mid-2025; ~$158B revenue).</li>
  <li><strong>Ministry of Finance &amp; DauThau.asia (2024–2025):</strong> E-HSDT submission fee schedule, statutory 3-business-day clarification window, common disqualification causes, and public DauThau.info pricing benchmarks (14–21M VND/module/year).</li>
</ol>

</body>
</html>
"""
