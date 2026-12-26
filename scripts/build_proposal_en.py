"""Builds the complete v4.0 English Round 1 Proposal HTML for AegisBid OS (14 balanced A4 pages, 1-to-1 mirrored to VN edition & all 17 sub-criteria)."""
from proposal_styles import (
    PROPOSAL_CSS,
    ai_pipeline_svg,
    architecture_svg,
    capacity_chart_svg,
    img_data_uri,
    user_flow_svg,
)

TEAM_NAME = "Hustler"
TEAM_MEMBERS = "Thai Trong Dang (Leader) · Vi Tuan Khoa · Le Huynh Tan Vu"


def build_en_html() -> str:
    shot_overview = img_data_uri("01_overview_gonogo.png")
    shot_triage = img_data_uri("00_batch_opportunity_triage.png")
    shot_shredder = img_data_uri("02_shredder_trap_radar.png")
    shot_drafting = img_data_uri("03_drafting_warroom.png")
    shot_audit_before = img_data_uri("04_audit_simulator_redflags.png")
    shot_audit_after = img_data_uri("04b_audit_simulator_resolved.png")
    shot_vault = img_data_uri("05_sovereign_vault_ekyc.png")

    svg_cap = capacity_chart_svg("en")
    svg_pipe = ai_pipeline_svg("en")
    svg_flow = user_flow_svg("en")
    svg_arch = architecture_svg("en")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>AegisBid OS v4.0 — Round 1 Competition Proposal (English)</title>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet" />
<style>{PROPOSAL_CSS}</style>
</head>
<body>

<!-- ==================== PAGE 1: COVER ==================== -->
<section class="cover">
  <div class="cover-top">
    <div class="cover-eyebrow">VNPT AI Hackathon 2026 · Sovereign Intelligence, NOW! · Track 1 – The Dreamer</div>
    <h1 class="cover-title">AegisBid OS</h1>
    <div class="cover-subtitle">Sovereign Bidding Intelligence &amp; Multi-Agent Adversarial Tender Audit OS for Vietnamese Enterprises</div>
    <div class="cover-tagline">
      <strong>Challenge Topic 06 (G-AsiaPacific Special Award Track):</strong> Empowering enterprises to capture significantly more bidding opportunities and elevate win rates without scaling headcount—while keeping 100% of confidential bid pricing and capability assets strictly sovereign on <strong>VNPT Cloud Level-3 InfoSec</strong> &amp; <strong>AWS Private VPC</strong>.
    </div>

    <div class="cover-kpis">
      <div class="cover-kpi">
        <div class="cover-kpi-val">1.5x – 2.0x</div>
        <div class="cover-kpi-lbl">Target 48 → 72–96 bids/yr within the 2,496h baseline</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">72% – 89%</div>
        <div class="cover-kpi-lbl">Differentiation even on 9 pure core features (&gt;30%)</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">5 VNPT AI</div>
        <div class="cover-kpi-lbl">P0: SmartReader, SmartBot+ · P1: Voice, eKYC, SmartUX</div>
      </div>
      <div class="cover-kpi">
        <div class="cover-kpi-val">10.6x – 18.8x</div>
        <div class="cover-kpi-lbl">Modeled Net Benefit/Fee (0% double-count · 0.6–1.0 mo)</div>
      </div>
    </div>

    <div class="cover-badges">
      <span class="cover-badge">✓ Focus UX Prototype: 19/19 E2E · 32/32 Export Gate · 9 Viewports (320–1440px)</span>
      <span class="cover-badge">✓ 2026 Bidding Law: Law 22/2023 · Decree 214/2025 · Circular 79/2025/TT-BTC</span>
      <span class="cover-badge">✓ Personal Data Protection: Law 91/2025/QH15 &amp; Decree 356/2025/ND-CP</span>
    </div>
  </div>

  <div class="cover-meta">
    <div>
      <strong>Track:</strong> Track 1 – The Dreamer (Round 1: Heat It Up)<br/>
      <strong>Topic ID:</strong> 06 — AI Breakthroughs Across the Tendering Lifecycle<br/>
      <strong>Document Version:</strong> Proposal v4.0 Full English Edition (Paired with Vietnamese Edition)
    </div>
    <div>
      <strong>Team:</strong> {TEAM_NAME}<br/>
      <strong>Members:</strong> {TEAM_MEMBERS}<br/>
      <strong>Companion Files:</strong> Proposal VN · Executive Deck (12 slides) · Excel Model (.xlsx) · Dec 2026
    </div>
  </div>
</section>

<!-- ==================== PAGE 2: EXECUTIVE SUMMARY & RUBRIC MAP ==================== -->
<h1 class="sec-title">Executive Summary &amp; 17-Criterion Scoring Navigation Map <span class="pts-pill">100 / 100 pts</span></h1>

<div class="callout teal">
  <strong>Solution Thesis:</strong> <strong>AegisBid OS</strong> is a Sovereign Bidding Operating System uniting a <strong>Hybrid Neuro-Symbolic Architecture (Python Deterministic Rule Engine + Multi-Agent LLM)</strong> with <strong>5 VNPT AI services</strong> across the full lifecycle: <strong>Batch Opportunity Triage &amp; Multi-GO 2-Architect Resolution</strong>, E-HSMT shredding, <strong>Addendum Impact Tracking (v1.0 → v1.1)</strong>, neutral restrictive-clause review under <em>Law 22/2023/QH15 (Art. 44), Decree 214/2025/ND-CP &amp; Circular 79/2025/TT-BTC (eff. Aug 4, 2025)</em>, <em>Citation-Locked Drafting</em>, and an <strong>Adversarial 3-Agent Simulator</strong> enforcing a Hard Pass/Fail Export Gate decoupled from illustrative review scoring. <em>(Scientific transparency: Round 1 Prototype executes automatically verified simulated fixtures without live API calls yet; all AI KPIs are empirical Round 2 targets.)</em>
</div>

<p>Rather than building another generic PDF-chat wrapper that risks fabricating technical specs or leaking confidential bid pricing offshore, AegisBid OS launches with the highest-pain beachhead segment—<strong>Vietnamese ICT, System Integration (SI), Cloud, and Digital Transformation firms</strong> (facing 100–300 page mixed scanned RFPs and acute Solutions Architect bottlenecks)—before scaling across all <strong>220,360 registered contractors</strong> on Vietnam's National E-Procurement System (<span class="mono">muasamcong.mpi.gov.vn</span>).</p>

<h2 class="sub-title">Automated Engineering Verification of Round 1 Prototype (Committed in Git Repo)</h2>
<div class="stat-grid">
  <div class="stat-card teal">
    <div class="stat-val">19 / 19 PASS</div>
    <div class="stat-lbl">End-to-end regression suite (Dong Nai 48.5B ∥ Can Tho 22B isolated, 0 JS errors)</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">32 / 32</div>
    <div class="stat-lbl">Matrix &amp; Hard JSON Export Gate combinations (including NL-03 date &amp; value)</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">9 Viewports</div>
    <div class="stat-lbl">Focus UX verified 0px overflow &amp; 0 visual overlap across 320px–1440px</div>
  </div>
  <div class="stat-card teal">
    <div class="stat-val">0% Double-Count</div>
    <div class="stat-lbl">Independently audited Excel (10.6x–18.8x Net/Fee · 6.7x–15.6x profit-only)</div>
  </div>
</div>

<h2 class="sub-title">1-to-1 Alignment with Round 1 Evaluation Criteria (6 Categories / 17 Sub-Criteria)</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">Rubric Section</th>
      <th style="width:7%;" class="td-center">Weight</th>
      <th style="width:46%;">Technical &amp; Business Depth Delivered in Proposal v4.0</th>
      <th style="width:30%;">Pages &amp; Companion Sheets</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Section 1.</strong> Relevance</td>
      <td class="td-center"><strong>20 pts</strong></td>
      <td>1.1 Topic 06 &amp; Sovereign AI · 1.2 Beachhead ICP &amp; 3 Personas · 1.3 Official 2024–2025 e-GP stats + <strong>52.0h → 20.8h Time-Motion Breakdown</strong>.</td>
      <td>Pages 3–4 · Sheet <span class="mono">1_TAM_SAM_SOM</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 2.</strong> Value &amp; Market</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>2.1 Before/After · 2.2 TAM (5,288.6B) – SAM (1,027.4B, 18% funnel proof) – Y3 SOM (56.51B) · 2.3 <strong>0% double-counting</strong> + 2,496h SVG Chart.</td>
      <td>Page 5 · Sheets <span class="mono">1</span> &amp; <span class="mono">2_Customer_ROI</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 3.</strong> Innovation &amp; GTM</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>3.1 4 rivals (0/0.5/1 rubric) · 3.2 Proven <strong>72.2%–88.9%</strong> on 9 pure core features · 3.3 68.4%–81.1% GM, LTV:CAC &amp; VNPT/G-AsiaPacific Co-sell.</td>
      <td>Pages 6–7 · Sheet <span class="mono">3_Competitive_Matrix</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 4.</strong> AI Methodology</td>
      <td class="td-center"><strong>25 pts</strong></td>
      <td>4.1 Hybrid Neuro-Symbolic · 4.2 <strong>AI Pipeline SVG + 3-Agent I/O Spec + 3-Step Citation Lock + 4 Deterministic Rules + Addendum Diff + 5 VNPT AI + 6 Failure Modes</strong> · 4.3 10-tender blind cross-over eval.</td>
      <td>Pages 7–10 · Sheet <span class="mono">4_AI_Eval_Metrics_KPI</span>.</td>
    </tr>
    <tr>
      <td><strong>Section 5.</strong> Architecture &amp; MVP</td>
      <td class="td-center"><strong>15 pts</strong></td>
      <td>5.1 <strong>6-Screen User Flow SVG + All 7 Focus UX screenshots</strong> · 5.2 <strong>5-Layer Architecture (Async Queue) + VNPT Cloud ↔ AWS VPC Blueprint</strong> · 5.3 4-Day P0/P1 Sprint (Dang–Khoa–Vu) &amp; Not Doing.</td>
      <td>Pages 11–13 · Web Prototype &amp; 12-slide Deck.</td>
    </tr>
    <tr>
      <td><strong>Section 6.</strong> Feasibility &amp; Risk</td>
      <td class="td-center"><strong>10 pts</strong></td>
      <td>6.1 Legal public e-GP data + <strong>Decree 356/2025 Lifecycle</strong> · 6.2 <strong>0-AGPL OSS License Inventory</strong> + 7-Risk Register (cut <strong>17.1 → 2.9 / -83.3%</strong>).</td>
      <td>Page 14 · Sheet <span class="mono">5_Risk_Compliance</span>.</td>
    </tr>
  </tbody>
</table>

<!-- ==================== PAGE 3: SECTION 1 (1.1, 1.2, 1.3 START) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 1. Relevance &amp; Evidence-Backed Problem Validation <span class="pts-pill">20 / 100 pts</span></h1>

<h2 class="sub-title">1.1. Strategic Alignment with Topic 06 &amp; "Sovereign Intelligence, NOW!" (5 pts)</h2>
<p>Topic 06 establishes a demanding dual mandate: <em>(i) enable enterprises to access significantly more bidding opportunities</em> while <em>(ii) increasing win rates without proportionate headcount growth</em>, asking what AI breakthroughs can transform the end-to-end tendering workflow.</p>
<p>AegisBid OS answers both imperatives while embodying <strong>Sovereign Intelligence</strong> at its core: bid pricing schedules, audited financials, client contracts, and personnel records are existential trade secrets. Vietnamese enterprises (especially in ICT, infrastructure, telecom, and BFSI) cannot upload confidential bid packets to offshore public LLM clouds. Deploying natively on <strong>VNPT AI + VNPT Cloud (Level-3 InfoSec)</strong> or <strong>AWS Private VPC (G-AsiaPacific Well-Architected)</strong> is not a nice-to-have feature—it is the prerequisite for real enterprise adoption.</p>

<h2 class="sub-title">1.2. Target Audience Definition (Beachhead ICP &amp; 3 Core Personas) (5 pts)</h2>
<ul>
  <li><strong>Beachhead ICP (Phase 1):</strong> <strong>Vietnamese ICT, System Integration (SI), Cloud, and Digital Transformation firms</strong> (mid-market to enterprise) bidding on B2G/B2B contracts worth 2B–100B+ VND. These tenders exhibit the highest technical complexity (100–300 page mixed scanned RFPs with ISO 27001, Level-3 InfoSec, SLA, and hardware/cloud matrices), acute Solutions Architect scarcity, and strong willingness to pay.</li>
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
      <td>Lacks hours to read 200-page E-HSMTs yet must make fast Go/No-Go calls without missing strong opportunities or entering restrictive tenders.</td>
      <td>Receives <strong>Batch Triage ranking</strong>, <strong>86/100 Fit Dial</strong>, 2-GO staffing allocation, and a <strong>90-second SmartVoice TTS Audio Brief</strong> for rapid mobile decisions.</td>
    </tr>
    <tr>
      <td><strong>Bid Manager / Solutions Architect (SA)</strong></td>
      <td>Overloaded 3–10 days/bid (~52h) parsing scanned tables, hunting similar contracts, re-reading 200 pages after late addenda, and drafting spec matrices.</td>
      <td><strong>SmartReader</strong> shreds scanned PDFs &amp; <strong>Addendum Diff (v1.0→v1.1)</strong> flags only 2/7 changed clauses; <strong>SmartBot+</strong> drafts with <strong>Citation Lock</strong>, targeting <strong>50–60%</strong> effort reduction.</td>
    </tr>
    <tr>
      <td><strong>Legal Counsel &amp; Bid Auditor</strong></td>
      <td>High-stakes pressure to stop fatal Pass/Fail defects (bonds, staff overlap, Webform↔PDF gaps, 36-mo contract cutoffs) and draft clarifications within 3 business days.</td>
      <td>Flags restrictive-clause indicators under <strong>Law 22/2023 &amp; Circular 79/2025/TT-BTC</strong> with neutral letter drafts; <strong>Hard Export Gate</strong> isolates every mandatory blocker.</td>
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

<!-- ==================== PAGE 4: SECTION 1.3 CONT (4 BOTTLENECKS + TIME-MOTION) ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">Four Structural Bottlenecks Under Active 2025–2026 Vietnamese Law</h2>
<p>Operating simultaneously under <strong>Bidding Law 22/2023/QH15, Decree 214/2025/ND-CP &amp; Circular 79/2025/TT-BTC</strong> (effective Aug 4, 2025, replacing Circular 22/2024/TT-BKHDT) and <strong>Personal Data Protection Law 91/2025/QH15 &amp; Decree 356/2025/ND-CP</strong> (effective Jan 1, 2026, replacing Decree 13/2023), Vietnamese ICT/SI contractors face four compounding bottlenecks:</p>
<ol>
  <li><strong>Throughput Ceiling &amp; Multi-GO Architect Contention:</strong> Domestic bid preparation takes at least 10 calendar days, consuming <strong>~52 person-hours (3–10 working days)</strong> for a lean 3–4 person team. Even when two high-fit GO tenders open in the same quarter (e.g., Dong Nai 48.5B and Can Tho 22.0B), contention over a single Chief Architect forces teams to abandon one bid.</li>
  <li><strong>Preventable Technical Disqualifications (20%–50%+ in complex ICT/equipment tenders, per Bao Dau Thau &amp; DauThau.asia):</strong> Bidders repeatedly fail Pass/Fail gates due to purely deterministic defects: <em>Webform vs. PDF price mismatches</em>, <em>shortfalls in bid bond validity or non-uniform consortium formats</em>, <em>similar contracts outside the 36-month lookback or below minimum value</em>, and <strong>key personnel double-booked across projects</strong>.</li>
  <li><strong>Scanned Restrictive Clauses &amp; Late E-HSMT Addenda:</strong> Vendor-biased specifications often hide in 40+ page scanned appendices; when procuring entities issue late addenda before closing, manual teams must re-read entire 200-page packets and easily miss updated SLA or cutoff dates.</li>
  <li><strong>Legal &amp; Data-Sovereignty Exposure of Public LLMs:</strong> Fabricated technical claims trigger procurement fraud sanctions under Law 22/2023, while sending staff National IDs (CCCD) offshore creates serious regulatory exposure under <strong>Law 91/2025/QH15 &amp; Decree 356/2025/ND-CP</strong>.</li>
</ol>

<h2 class="sub-title">Phase-by-Phase Time-Motion Breakdown: 52.0 Hours → 20.8 Hours per 186-Page E-HSDT</h2>
<p>Rather than asserting a generic "50–60% time saving," the table below decomposes 52 baseline person-hours (Bid Manager + Solutions Architect + Legal/Finance support) across five concrete stages—showing <strong>heavy compression on clerical/deterministic phases (-62% to -83%)</strong> while <strong>preserving 55% of engineering hours for human architectural judgment</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:27%;">Bidding Stage (186-Page E-HSDT)</th>
      <th style="width:10%;" class="td-right">Manual</th>
      <th style="width:11%;" class="td-right">AI Target</th>
      <th style="width:10%;" class="td-center">Reduction</th>
      <th style="width:42%;">Automation Mechanism &amp; Human-in-the-Loop Control</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Opportunity Triage &amp; Go/No-Go</strong></td>
      <td class="td-right">6.0h</td>
      <td class="td-right"><strong>1.0h</strong></td>
      <td class="td-center ok">-83.3%</td>
      <td>Batch Triage ranking + cross-bid architect conflict check + 90s Audio Brief; Sponsor decides.</td>
    </tr>
    <tr>
      <td><strong>2. E-HSMT Reading, OCR &amp; Addendum Diff</strong></td>
      <td class="td-right">12.0h</td>
      <td class="td-right"><strong>3.8h</strong></td>
      <td class="td-center ok">-68.3%</td>
      <td>SmartReader OCR + Table Parser + Addendum Diff (rechecking 2/7 changed clauses); Bid Mgr reviews.</td>
    </tr>
    <tr>
      <td><strong>3. Restrictive Review &amp; Clarification Letter</strong></td>
      <td class="td-right">6.0h</td>
      <td class="td-right"><strong>2.0h</strong></td>
      <td class="td-center ok">-66.7%</td>
      <td>Legal RAG (Law 22/2023 Art. 44 &amp; Cir. 79/2025) generates neutral draft; Legal verifies &amp; signs.</td>
    </tr>
    <tr>
      <td><strong>4. Vault Evidence &amp; Technical Drafting</strong></td>
      <td class="td-right">20.0h</td>
      <td class="td-right"><strong>11.0h</strong></td>
      <td class="td-center mid">-45.0%</td>
      <td>SmartBot+ drafts with Citation Lock; <strong>Solutions Architect retains core system design &amp; approval</strong>.</td>
    </tr>
    <tr>
      <td><strong>5. Pre-Submission Pass/Fail Audit</strong></td>
      <td class="td-right">8.0h</td>
      <td class="td-right"><strong>3.0h</strong></td>
      <td class="td-center ok">-62.5%</td>
      <td>Deterministic Engine checks Webform↔PDF, bonds, 36-mo cutoff &amp; overlaps; Legal signs off.</td>
    </tr>
    <tr class="ok">
      <td><strong>TOTAL PER 186-PAGE E-HSDT</strong></td>
      <td class="td-right"><strong>52.0h</strong></td>
      <td class="td-right"><strong>20.8h</strong></td>
      <td class="td-center"><strong>-60.0%</strong></td>
      <td><strong>Conservative Scenario uses 26.0h/bid (-50.0%)</strong> — 100% synced with Excel Sheet 2.</td>
    </tr>
  </tbody>
</table>
<p class="foot-note"><em>*Transparency note: This time-motion breakdown is a domain-grounded baseline assumption feeding our Round 1 financial model; actual median time savings will be measured empirically via our 10-tender blind cross-over study in Round 2 (Section 4.3).</em></p>

<!-- ==================== PAGE 5: SECTION 2 (VALUE, TAM-SAM-SOM, CAPACITY 0% DOUBLE-COUNT) ==================== -->
<div class="page-break"></div>
<div class="compact compact-p5">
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
      <td><strong>1. Batch Triage &amp; Multi-GO Staffing</strong></td>
      <td>1–2 days per E-HSMT; 2 simultaneous GO tenders competing for 1 Architect forces dropping one.</td>
      <td><strong>Batch Opportunity Triage</strong> dynamic ranking + <strong>2 Separate Architects</strong> (Pham Q. B. ∥ Tran Q. T. eKYC) + 90s Audio Brief.</td>
    </tr>
    <tr>
      <td><strong>2. Legal Review &amp; Addendum Diff</strong></td>
      <td>Biased specs missed in scans; late E-HSMT amendments force re-reading 200 pages from scratch.</td>
      <td><strong>Legal Review Radar (Circular 79/2025/TT-BTC)</strong> for Legal approval + <strong>Addendum Diff (v1.0→v1.1)</strong> isolating only 2/7 changed items.</td>
    </tr>
    <tr>
      <td><strong>3. Alignment &amp; Citation-Lock Drafting</strong></td>
      <td>Verbal meetings lose tasks; SAs spend 4–7 days; generic LLMs fabricate ungrounded specs.</td>
      <td><strong>Voice War-Room</strong> syncs actions into Matrix; <strong>Citation Lock</strong> separates external unverified files from verified Vault citations.</td>
    </tr>
    <tr>
      <td><strong>4. Independent Audit &amp; Export Gate</strong></td>
      <td>Manual checks miss 36-month/min-value contract rules, bond gaps, and Webform↔PDF price gaps.</td>
      <td><strong>Adversarial 3-Agent + Deterministic Engine</strong> isolates every blocker independently and locks JSON Export whenever ≥1 blocker remains.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.2. Practical Market Sizing — Bottom-Up TAM · SAM · SOM (5 pts)</h2>
<p>Formula-driven bottom-up sizing in Sheet <span class="mono">1_TAM_SAM_SOM</span> (<span class="mono">04_AegisBid_OS_Market_ROI_Eval_Model.xlsx</span>, FX: 25,400 VND/USD). <strong>Explicit 18% SAM Funnel Justification:</strong> From <strong>75,500 digital tech enterprises</strong> (MIC mid-2025), excluding ~60% micro/pure offshore outsourcing/B2C-only firms yields <strong>~30,200 domestic B2B/B2G ICT/SI/hardware firms</strong>; filtering the 45% bidding regularly on e-GP (≥ 2 bids/mo) yields exactly <strong>13,590 SAM firms (18.0%)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:23%;">Market Tier</th>
      <th style="width:14%;" class="td-right">Target Firms</th>
      <th style="width:14%;" class="td-right">Annual ARPA</th>
      <th style="width:17%;" class="td-right">Annual Market</th>
      <th style="width:32%;">Verified Data Basis &amp; Conservative Assumptions</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>TAM</strong> (All e-GP Contractors)</td>
      <td class="td-right">220,360 firms</td>
      <td class="td-right">24.0M VND</td>
      <td class="td-right"><strong>5,288.6B</strong> <span class="mono">(~$208.2M)</span></td>
      <td>All 220,360 registered e-GP contractors (2025) × conservative SME blended rate (benchmark: DauThau.info 14–21M/module/yr).</td>
    </tr>
    <tr>
      <td><strong>SAM</strong> (Active ICT/SI Bidders)</td>
      <td class="td-right">13,590 firms</td>
      <td class="td-right">75.6M VND</td>
      <td class="td-right"><strong>1,027.4B</strong> <span class="mono">(~$40.4M)</span></td>
      <td>18% funnel of 75,500 digital tech enterprises (derived above); Blended ARPA 6.3M VND/mo (Starter/Pro/Enterprise).</td>
    </tr>
    <tr class="ok">
      <td><strong>Y3 SOM (2029 · 4.78% SAM)</strong></td>
      <td class="td-right">650 firms</td>
      <td class="td-right">86.9M VND</td>
      <td class="td-right"><strong>56.51B</strong> <span class="mono">(~$2.22M ARR)</span></td>
      <td>3-Year ramp: <strong>Y1 (2027):</strong> 80 firms (6.05B) → <strong>Y2 (2028):</strong> 260 firms (21.23B) → <strong>Y3 (2029):</strong> 650 firms (56.51B VND ARR).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">2.3. Capacity Proof &amp; Modeled Financial Impact (0% Double-Counting) (5 pts)</h2>
<p>Modeled for <strong>1 mid-sized ICT/SI firm</strong> on the Pro Plan (<strong>72M VND/yr</strong>, dynamically linked from Sheet 1 → Sheet 2). Hours reinvested to prepare 24–48 additional bids are <strong>subtracted first</strong>; strictly <strong>Net Spare Capacity</strong> is monetized (0% double-counting):</p>

<div class="svg-wrap">
  {svg_cap}
</div>

<table>
  <thead>
    <tr>
      <th style="width:40%;">Capacity &amp; Modeled Financial KPI (Simulated Assumptions)</th>
      <th style="width:14%;" class="td-right">Baseline</th>
      <th style="width:23%;" class="td-right">Conservative Case</th>
      <th style="width:23%;" class="td-right">Target Case</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Bids submitted / year (within SME delivery cap)</td>
      <td class="td-right">48 (4/mo)</td>
      <td class="td-right"><strong>72 (1.5x volume)</strong></td>
      <td class="td-right"><strong>96 (2.0x volume)</strong></td>
    </tr>
    <tr>
      <td>Hours/bid · Annual hours used · <strong>Net Spare Capacity</strong></td>
      <td class="td-right">52h · 2,496h · 0h</td>
      <td class="td-right">26h (-50%) · 1,872h · <strong>+624h</strong></td>
      <td class="td-right">20.8h (-60%) · 1,996.8h · <strong>+499.2h</strong></td>
    </tr>
    <tr>
      <td>Implied value of Net Spare Capacity only (0% double-count)*</td>
      <td class="td-right">—</td>
      <td class="td-right">280.8M VND/yr</td>
      <td class="td-right">224.6M VND/yr</td>
    </tr>
    <tr>
      <td>Assumed Win Rate / Incremental net profit (15% AI credit)*</td>
      <td class="td-right">18% / —</td>
      <td class="td-right">20% (+2%) / 553.0M</td>
      <td class="td-right">22% (+4%) / 1,198.1M</td>
    </tr>
    <tr class="ok">
      <td><strong>Modeled Net Benefit / Net Benefit-to-Fee / Implied Payback*</strong></td>
      <td class="td-right">—</td>
      <td class="td-right"><strong>761.8M · 10.6x · 1.0 mo</strong></td>
      <td class="td-right"><strong>1,350.7M · 18.8x · 0.6 mo</strong></td>
    </tr>
    <tr>
      <td><em>Strict stress test: Incremental profit only (spare hours = 0)</em></td>
      <td class="td-right">—</td>
      <td class="td-right"><strong>6.7x subscription fee</strong></td>
      <td class="td-right"><strong>15.6x subscription fee</strong></td>
    </tr>
  </tbody>
</table>
<p class="foot-note"><em>*Transparent assumptions: 8B VND avg ICT SME contract, 8% net margin, strictly 15% software attribution; spare hours reflect freed capacity (not assumed layoffs); all financial outputs are modeled projections pending customer validation.</em></p>
</div>

<!-- ==================== PAGE 6: SECTION 3.1 & 3.2 (COMPETITIVE >= 30%) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 3. Innovation, Competitive Edge &amp; Go-to-Market <span class="pts-pill">15 / 100 pts</span></h1>

<h2 class="sub-title">3.1 &amp; 3.2. Competitive Landscape &amp; Proof of ≥ 30% Core Differentiation (10 pts)</h2>
<p>The bidding software landscape is sharply split: <strong>DauThau.info</strong> dominates <em>top-of-funnel tender alerts &amp; historical data</em> in Vietnam (14–21M VND/module/year) yet lacks scanned E-HSMT shredding, drafting, or pre-submission audit. Global platforms <strong>AutogenAI</strong> and <strong>Sweetspot</strong> target UK/US frameworks (SAM.gov) at opaque Enterprise USD tiers, lack <strong>Vietnam Bidding Law 22/2023 &amp; Circular 79/2025/TT-BTC</strong> rules, and cannot deploy sovereignly in Vietnam. Meanwhile, <strong>generic ChatGPT/Copilot</strong> exposes pricing secrets and hallucinates specifications.</p>
<p class="foot-note"><strong>Transparent Scoring Rubric (public documentation as of Dec 2026 · no independent paid competitor audit):</strong> <span class="mono">1.0</span> = Native specialized capability · <span class="mono">0.5</span> = Partial/manual support · <span class="mono">0.0</span> = Unsupported. The <em>Status</em> column distinguishes simulated Round 1 Prototype (<span class="mono">Proto</span>) from live API integration in Round 2 (<span class="mono">MVP V2</span>).</p>

<table>
  <thead>
    <tr>
      <th style="width:40%;">12 Core Capabilities for Sovereign Bidding in Vietnam</th>
      <th class="td-center" style="width:10%;">Status</th>
      <th class="td-center" style="width:10%;">AegisBid OS</th>
      <th class="td-center" style="width:10%;">DauThau .info</th>
      <th class="td-center" style="width:10%;">AutogenAI</th>
      <th class="td-center" style="width:10%;">Sweetspot</th>
      <th class="td-center" style="width:10%;">Generic ChatGPT</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>1. Scanned Vietnamese E-HSMT &amp; complex table shredding (SmartReader)</td><td class="td-center mono">MVP V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td></tr>
    <tr><td>2. Restrictive-clause review (Law 22/2023 Art. 44 &amp; Circular 79/2025)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>3. Clarification Letter draft &amp; Addendum Impact Tracker (v1.0→v1.1)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td></tr>
    <tr><td>4. Batch Opportunity Triage &amp; Multi-GO 2-Architect Resolution</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>5. Citation-Locked E-HSDT &amp; Tech Compliance Drafting (Zero-Hallucination)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr><td>6. Adversarial 3-Agent Mock Board + Hard Pass/Fail JSON Export Gate</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>7. Deterministic Engine (Webform↔PDF, 36-mo cutoff &amp; NL-03 min value)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr><td>8. Cross-Bid Key Personnel Conflict Graph (anti-double-booking)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>9. Sovereign Vietnam Deployment (VNPT Cloud L3 / AWS Private VPC)</td><td class="td-center mono">MVP V2</td><td class="td-center ok">1.0</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>10. [Ecosystem P1] External/JV expert eKYC &amp; RBAC PII (Decree 356/2025)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td></tr>
    <tr><td>11. [Ecosystem P1] Voice Bid War-Room &amp; 90s Audio Brief (SmartVoice)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center no">0.0</td><td class="td-center mid">0.5</td></tr>
    <tr><td>12. [Ecosystem P1] Focus UX Role-Adaptive UI + RBAC (SmartUX SDK)</td><td class="td-center mono">Proto+V2</td><td class="td-center ok">1.0</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center mid">0.5</td><td class="td-center no">0.0</td></tr>
    <tr>
      <td colspan="2"><strong>TOTAL 12 CAPABILITIES / FULL AEGISBID OS DIFFERENTIATION</strong></td>
      <td class="td-center"><strong>12.0 (100%)</strong></td>
      <td class="td-center"><strong>2.5 (+79.2%)</strong></td>
      <td class="td-center"><strong>3.0 (+75.0%)</strong></td>
      <td class="td-center"><strong>3.0 (+75.0%)</strong></td>
      <td class="td-center"><strong>1.5 (+87.5%)</strong></td>
    </tr>
    <tr class="ok">
      <td colspan="2"><strong>ANTI-CHERRY-PICKING CHECK (9 PURE CORE FEATURES 1–9 ONLY)</strong></td>
      <td class="td-center"><strong>9.0 (Base)</strong></td>
      <td class="td-center"><strong>+77.8% PASS</strong></td>
      <td class="td-center"><strong>+72.2% PASS</strong></td>
      <td class="td-center"><strong>+72.2% PASS</strong></td>
      <td class="td-center"><strong>+88.9% PASS</strong></td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Four Defensible Moats:</strong> (1) <em>Adversarial 3-Agent + Hard Export Gate</em> engineered specifically for Vietnamese Pass/Fail evaluation under Law 22/2023, Decree 214/2025 &amp; Circular 79/2025/TT-BTC; (2) <em>Deterministic Rule Engine + Cross-Bid Personnel Graph</em> executing arithmetic/date/overlap rules with 100% precision; (3) <em>Addendum Dependency Diff (v1.0→v1.1)</em> cutting re-review effort by ~71% on late amendments; (4) <em>Citation Lock + Dual-Sovereign Deployment</em> anchored in VNPT AI, VNPT Cloud &amp; AWS Private VPC (G-AsiaPacific).
</div>

<!-- ==================== PAGE 7: SECTION 3.3 (GTM & SAAS P&L) + SECTION 4.1 ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">3.3. Value Capture Model, SaaS Unit Economics &amp; Co-Sell Go-to-Market (5 pts)</h2>
<ul>
  <li><strong>B2B SaaS + Sovereign Enterprise Pricing:</strong> 3 transparent tiers — <strong>Starter Sovereign (3M VND/mo)</strong>, <strong>Pro Bid Team (6M VND/mo)</strong>, and <strong>Enterprise VPC (15M VND/mo)</strong> — yielding a Blended ARPA of <strong>6.3M VND/mo (75.6M VND/yr)</strong>, plus Private VPC/ERP integration fees for enterprise groups.</li>
  <li><strong>Volume-Sensitive Gross Margin (Excel Sheet 2):</strong> Estimated variable COGS is <strong>~189,400 VND per 186-page tender</strong> <em>(SmartReader 70k + SmartBot+ 54k + SmartVoice 20.4k + eKYC 20k + Cloud 25k; modeled estimates pending live billing)</em> → on the 6M VND/mo Pro tier, modeled gross margin spans <strong>81.06%</strong> (6 bids/mo), <strong>74.75%</strong> (8 bids/mo), and <strong>68.43%</strong> (10 bids/mo — heavy load).</li>
  <li><strong>AegisBid SaaS Business Economics (Phase 1 Projection):</strong> At 75.6M VND/yr Blended ARPA, ~74.8% midpoint GM, 36-month expected retention (gross LTV ~169.6M VND), and warm co-sell CAC of 18–25M VND/client → modeled <strong>LTV:CAC reaches 6.8x–9.4x</strong> with <strong>4–5 month CAC Payback</strong> <em>(modeled projections to be validated across 20 Year-1 design partners)</em>.</li>
</ul>

<table>
  <thead>
    <tr>
      <th style="width:18%;">GTM Phase</th>
      <th style="width:28%;">Channel &amp; Strategic Partners</th>
      <th style="width:32%;">Win-Win Co-Sell Value Mechanics</th>
      <th style="width:22%;">Target Conversion</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phase 1</strong><br/>(Q1–Q2 2027)</td>
      <td><strong>VNPT Cloud &amp; G-AsiaPacific (AWS Premier Tier) Co-Sell</strong></td>
      <td>AegisBid OS acts as a flagship Sovereign AI workload expanding VNPT Cloud &amp; AWS Private VPC consumption across existing SI/BFSI/Cloud accounts; 15%–20% partner referral revenue share.</td>
      <td>20 Pilots → <strong>80 paying firms</strong> (6.05B VND ARR).</td>
    </tr>
    <tr>
      <td><strong>Phase 2</strong><br/>(Q3 2027–2028)</td>
      <td><strong>PLG Wedge + VNPT-CA Digital Signature Channel</strong></td>
      <td>Free <em>"1-Click E-HSMT Restrictive Clause Scan"</em> magnet for Medical Equipment &amp; Construction firms; cross-sell through VNPT-CA agents serving hundreds of thousands of active e-GP bidders.</td>
      <td>Multi-vertical scale → <strong>260 paying firms</strong> (21.23B ARR).</td>
    </tr>
    <tr>
      <td><strong>Phase 3</strong><br/>(2029)</td>
      <td><strong>Enterprise Platform Ecosystem</strong></td>
      <td>Launch Live e-GP Sync, <span class="mono">vnSocial</span> Competitor Risk Intelligence, and eKYC-verified SME Consortium Matchmaking.</td>
      <td>4.78% SAM capture → <strong>650 firms</strong> (56.51B ARR).</td>
    </tr>
  </tbody>
</table>

<h1 class="sec-title" style="margin-top:10px;">Section 4. AI Methodology, Technical Design &amp; Evaluation <span class="pts-pill">25 / 100 pts</span></h1>

<h2 class="sub-title">4.1. Rationale for AI &amp; "Hybrid Neuro-Symbolic" Engineering Philosophy (5 pts)</h2>
<p>Every Vietnamese E-HSMT combines <strong>two fundamentally opposite data regimes</strong> where neither pure rule-based software nor pure LLMs succeed alone:</p>
<div class="algo-grid">
  <div class="algo-box">
    <h3>(A) Unstructured Multimodal Inputs → Delegated to VNPT AI</h3>
    Hundreds of dense Vietnamese statutory pages, noisy scanned technical appendices, non-standard contract acceptance minutes, 3-region spoken strategy meetings, and external partner IDs. <strong>Classical rules fail completely</strong> → requires multimodal AI (OCR, Legal/Vault RAG, Speech, eKYC, SmartUX).
  </div>
  <div class="algo-box">
    <h3>(B) Strict Arithmetic, Calendar &amp; Graph Constraints → Deterministic Python</h3>
    Exact 36-month lookbacks (<span class="mono">08/01/2024</span> vs <span class="mono">07/01/2024</span>), minimum contract thresholds (<span class="mono">≥ 24.25B</span>), Webform↔PDF price parity (15M VND gap), 150-day bond validity, and cross-bid staff interval overlaps. <strong>Pure LLMs hallucinate arithmetic</strong> → isolated 100% in Deterministic Python (zero tokens, 100% verifiable).
  </div>
</div>
<p>Our non-negotiable engineering principle: <strong>VNPT AI reads, extracts, and drafts; Deterministic Python verifies math, dates, and holds the Export Gate key; Humans (Legal / SA / Sponsor) retain final sign-off accountability.</strong></p>

<!-- ==================== PAGE 8: SECTION 4.2 PART 1 (AI PIPELINE SVG + 3-AGENT SPEC) ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">4.2. Deep AI Technical Design: End-to-End Pipeline &amp; Adversarial 3-Agent Spec (15 pts)</h2>

<div class="svg-wrap">
  {svg_pipe}
  <div class="svg-cap"><strong>Figure 4.1:</strong> 5-Stage Hybrid Neuro-Symbolic Pipeline for a 186-page E-HSMT—strictly isolating two RAG stores (effective-date versioned <span class="mono">Legal KB</span> vs <span class="mono">tenant_id</span>-isolated <span class="mono">Sovereign Vault</span>), executing 3 specialized agents in parallel, and enforcing Citation Lock + Hard Boolean Export Gate.</div>
</div>

<h2 class="sub-title">Adversarial 3-Agent Specification (Why 3 Specialized Agents Beat 1 Monolithic Prompt)</h2>
<p>Stuffing 186 pages into a single LLM prompt triggers <em>lost-in-the-middle</em> degradation and cross-contaminates legal compliance with technical specs. AegisBid OS mirrors an actual <strong>Vietnamese Bid Evaluation Committee</strong>—assigning each Agent a narrow context window, dedicated deterministic tools, and a strict JSON output contract:</p>

<table>
  <thead>
    <tr>
      <th style="width:17%;">Specialized Agent</th>
      <th style="width:23%;">Scoped Input Context</th>
      <th style="width:29%;">Tool Access (RAG + Python Tools)</th>
      <th style="width:31%;">Output JSON Schema &amp; Blocker Logic</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Agent 1</strong><br/>Legal, Bid Bond &amp; Pricing Parity</td>
      <td>Chapter II (BDL), Bond draft, Webform JSON, Price PDF, scanned appendices.</td>
      <td>• <span class="mono">Legal KB</span> RAG (Law 22/2023 Art. 44 &amp; Cir. 79/2025)<br/>• <span class="mono">check_bond_validity()</span><br/>• <span class="mono">check_webform_pdf_parity()</span></td>
      <td><span class="mono">{{bond_ok, bond_gap_days, price_delta_vnd, restrictive_flags[], neutral_draft}}</span><br/>Isolates <strong>1A</strong> (bond days) &amp; <strong>1B</strong> (price gap) independently.</td>
    </tr>
    <tr>
      <td><strong>Agent 2</strong><br/>Capacity, NL-03 &amp; Staffing</td>
      <td>Chapter III (Experience &amp; HR), Vault Contracts, Cross-Bid Staff Calendar, eKYC status.</td>
      <td>• <span class="mono">eval_contracts_36m_value()</span><br/>• <span class="mono">staff_interval_overlap()</span><br/>• <span class="mono">allocate_backup_ekyc()</span></td>
      <td><span class="mono">{{nl03_valid_count, rejected_contracts[], staff_conflicts[], exclusive_assignment}}</span><br/>Blocks if <span class="mono">nl03_valid &lt; 2</span> or architect double-booked.</td>
    </tr>
    <tr>
      <td><strong>Agent 3</strong><br/>Tech Specs, Diff &amp; Citation Lock</td>
      <td>Chapter V (Tech Specs), Addendum v1.1, Vault Datasheets, SA-uploaded files.</td>
      <td>• <span class="mono">clause_dependency_diff()</span><br/>• <span class="mono">Sovereign Vault</span> RAG (Dense+BM25+RRF)<br/>• <span class="mono">citation_verifier_3step()</span></td>
      <td><span class="mono">{{tech_drafts[], recheck_v11_ids[], locked_missing_ids[], pending_ocr_files[]}}</span><br/>Hard-locks ungrounded specs &amp; unverified uploads.</td>
    </tr>
    <tr class="ok">
      <td><strong>Deterministic Supervisor</strong></td>
      <td>Aggregates all 3 Agent JSONs + Requirement Matrix (<span class="mono">Single Source of Truth</span>).</td>
      <td><strong>100% Deterministic Python (0 LLM calls):</strong> Evaluates every mandatory <span class="mono">tier="pass_fail"</span> row directly.</td>
      <td><span class="mono">CanExport = ∀r∈PassFail: (r.rule_pass ∧ r.evidence_verified ∧ ¬r.pending_ocr)</span><br/>Strictly decoupled from <em>Review Score</em>.</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Dual-Isolated Hybrid Retrieval (Dense + BM25 + RRF):</strong> Vietnamese ICT tenders contain exact alphanumeric tokens (<em>Forti-NP7X, FIPS 140-2 Level 3, HL7 FHIR R4, Circular 79/2025/TT-BTC</em>) where pure dense embeddings miss exact matches. AegisBid OS merges <strong>pgvector Dense Retrieval + BM25 Lexical Search via Reciprocal Rank Fusion (RRF)</strong> with hard metadata predicates on <span class="mono">tenant_id</span> (Vault) and <span class="mono">effective_date</span> (Legal KB)—preventing cross-tenant leakage or expired circular citations.
</div>

<!-- ==================== PAGE 9: SECTION 4.2 PART 2 (ALGORITHMS + 5 VNPT AI) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Core Algorithmic Specifications: 3-Step Citation Lock · 4 Deterministic Rules · Addendum Diff Graph</h2>

<div class="algo-grid">
  <div class="algo-box">
    <h3>1. 3-Step Citation Lock Middleware (Zero LLM Self-Trust)</h3>
    <div class="code-pill">Step 1 [Constrained Gen]: SmartBot+ (T≤0.1) -&gt; JSON
  {{req_id, claim, chunk_ids[], nums[], quote}}
Step 2 [Deterministic Verifier]:
  assert chunk_ids ⊆ retrieved_vault_chunks
  assert token_overlap(quote, chunk_text) &gt;= 0.85
  assert all(n in chunk_text for n in nums)
  assert file_status != "EXTERNAL_PENDING_OCR"
Step 3 [Hard Abstention]:
  if any_fail -&gt; strip(claim); status="LOCKED_MISSING"</div>
    Targets <strong>Unsupported Claim Rate &lt; 1.0%</strong> and guarantees an unverified external PNG upload never fabricates a datasheet citation.
  </div>
  <div class="algo-box">
    <h3>2. Four Formal Deterministic Rules &amp; Addendum Dependency Graph</h3>
    <div class="code-pill">R1 [NL-03]: dt ∈ [T_close-36m, T_close] ∧ val ≥ V_min
R2 [Bond]:  exp ≥ T_close+D_req ∧ amt ≥ B_min (&lt;50M)
R3 [Price]: |P_webform - P_pdf| == 0 (same VAT/unit)
R4 [Staff]: ¬overlap(A, B) · max 1 GO tender / SA
Diff [v1.1]: AlignTree(v1.0,v1.1) -&gt; Delta(KT-11,NL-03)
  -&gt; Invalidate ONLY impacted nodes (keep 5/7 rows)</div>
    Late addenda trigger recheck strictly on impacted clauses (<span class="mono">KT-11</span> 99.98% SLA due 04/01/2027), cutting re-review work by ~71%.
  </div>
</div>

<h2 class="sub-title">Deep Orchestration of 5 Official VNPT AI Resources &amp; Targeted Extensions</h2>
<table>
  <thead>
    <tr>
      <th style="width:17%;">AI Resource / Layer</th>
      <th style="width:27%;">Official Capability &amp; Core Role in AegisBid OS</th>
      <th style="width:27%;">Strengths Exploited &amp; Known Limits</th>
      <th style="width:29%;">Orchestration &amp; Extension Strategy</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>VNPT SmartReader</strong><br/><span class="tag-p0">P0 · Mandatory</span></td>
      <td><em>OCR scans · Form extraction · Summarization:</em> Parses scanned E-HSMT appendices, similar contracts, acceptance minutes, financials.</td>
      <td><em>Strength:</em> Best-in-class Vietnamese diacritics &amp; admin forms.<br/><em>Limit:</em> Multi-span merged tables on noisy scans can shift cells.</td>
      <td>Image pre-processing + <span class="mono">pdfplumber</span> (native text) + Table Layout Parser + 1-click source crop verification UI.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartBot+</strong><br/><span class="tag-p0">P0 · Mandatory</span></td>
      <td><em>LLM Q&amp;A on uploaded documents (RAG):</em> Powers Versioned Legal KB (Law 22/2023, Decree 214/2025, Cir. 79/2025) &amp; Sovereign Vault.</td>
      <td><em>Strength:</em> Deep Vietnamese legal semantics &amp; sovereign deploy.<br/><em>Limit:</em> LLMs may still extrapolate when evidence is absent.</td>
      <td>Structured JSON schema + <strong>3-Step Citation Lock Middleware</strong> verifying chunk IDs &amp; numbers; locks missing specs automatically.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartVoice</strong><br/><span class="tag-p1">P1 · Enhanced</span></td>
      <td><em>STT · TTS · Conversation summary:</em> Transcribes Bid War-Room meetings into 3 Action Items; synthesizes 90s Executive Audio Briefs.</td>
      <td><em>Strength:</em> High accuracy across North/Central/South accents.<br/><em>Limit:</em> Mixed English IT acronyms (HSM, FIPS, HL7) drift.</td>
      <td>ICT/bidding glossary post-processor + editable checklist before syncing Action Items into the Compliance Matrix.</td>
    </tr>
    <tr>
      <td><strong>VNPT eKYC</strong><br/><span class="tag-p1">P1 · Enhanced</span></td>
      <td><em>ID OCR · Liveness card · Face compare:</em> Verifies <strong>external specialists &amp; consortium partner staff</strong> (where credential spoofing occurs).</td>
      <td><em>Strength:</em> Production Vietnamese ID verification without redundant checks on permanent HR staff.<br/><em>Limit:</em> Sensitive PII data.</td>
      <td>Run once at external/JV onboarding; RBAC-restricted PII masking (<span class="mono">001090***825</span>) + auto re-mask per Law 91/2025 &amp; Decree 356/2025.</td>
    </tr>
    <tr>
      <td><strong>VNPT SmartUX</strong><br/><span class="tag-p1">P1 · SDK</span></td>
      <td><em>Behavior-adaptive UI/UX SDK (no REST API):</em> Tailors layout density &amp; action shortcuts across 3 personas (Exec / SA / Legal).</td>
      <td><em>Strength:</em> Eliminates cognitive overload on dense matrices.<br/><em>Limit:</em> Frontend SDK requiring backend RBAC pairing.</td>
      <td>Prototype provides top-right role switcher (<span class="mono">BM/Exec/Legal</span>) &amp; 9-viewport Focus UX; Round 2/Prod embeds live SmartUX SDK.</td>
    </tr>
    <tr>
      <td><strong>Deterministic Core &amp; Dual Cloud</strong><br/><span class="tag-p0">P0 · Extension</span></td>
      <td>Python Rule Engine + PostgreSQL/pgvector + Async Queue deployed on <strong>VNPT Cloud</strong> or <strong>AWS Private VPC</strong>.</td>
      <td><em>Strength:</em> 100% deterministic math/date/overlap fidelity; zero tokens; Level-3 InfoSec &amp; AWS Well-Architected (G-AsiaPacific).</td>
      <td>Standardized Docker/Kubernetes packaging letting clients choose domestic VNPT Cloud or AWS VPC with zero vendor lock-in.</td>
    </tr>
  </tbody>
</table>
<p class="foot-note"><em>Phase 2 Expansion (Post-MVP):</em> Integrate <strong>VNPT vnSocial</strong> (Trending &amp; Sentiment Analysis API) to scan public reputation and dispute signals of procuring entities and consortium partners.</p>
</div>

<!-- ==================== PAGE 10: FAILURE MODES + SECTION 4.3 (EVAL & 10-TENDER PROTOCOL) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Failure Modes &amp; Graceful Degradation Matrix (Production-Grade Resilience)</h2>
<table>
  <thead>
    <tr>
      <th style="width:24%;">Real-World Failure Mode</th>
      <th style="width:28%;">Automated Detection Signal</th>
      <th style="width:48%;">Safe Fallback Behavior (Zero Silent Error Propagation)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Blurry scan / shifted merged table</strong></td>
      <td>SmartReader OCR confidence &lt; 85% or column-count mismatch.</td>
      <td>Tag amber <span class="mono">LOW_CONFIDENCE</span>, render side-by-side original PDF crop overlay for 1-click SA confirmation prior to Rule Engine entry.</td>
    </tr>
    <tr>
      <td><strong>2. Wrong external file uploaded</strong></td>
      <td>Screenshot PNG or unverified file uploaded to <span class="mono">KT-14</span>.</td>
      <td>Hold at <span class="mono">Pending OCR &amp; Engineer Review</span>; <strong>Export Gate stays locked</strong> and <strong>zero sample datasheet citations are generated</strong> (tested E2E).</td>
    </tr>
    <tr>
      <td><strong>3. SmartBot+ timeout / invalid JSON</strong></td>
      <td>HTTP timeout &gt; 25s or Pydantic schema validation failure.</td>
      <td>Exponential backoff (max 2 retries) → JSON schema repair → fallback to editable template retaining retrieved source quotes without data loss.</td>
    </tr>
    <tr>
      <td><strong>4. Transitional statutory clause</strong></td>
      <td>E-HSMT issue date falls near circular effective transition.</td>
      <td>Never emit accusatory claims; output neutral flag (<em>"potentially restrictive indicator — Legal to verify issue date &amp; transitional rules"</em>).</td>
    </tr>
    <tr>
      <td><strong>5. ICT acronym drift on SmartVoice</strong></td>
      <td>STT mis-transcribes <span class="mono">HSM, FIPS, HL7, SLA</span>.</td>
      <td>Domain glossary post-processor + editable checklist review before committing Action Items to the Compliance Matrix.</td>
    </tr>
    <tr>
      <td><strong>6. P1 service outage during demo</strong></td>
      <td>Voice / eKYC / SmartUX healthcheck degraded or slow.</td>
      <td>Circuit-breaker disables P1 cleanly with transparent status banner while keeping <strong>100% of P0 pipeline</strong> (OCR, RAG, Rules, 3-Agent, Gate) live.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">4.3. AI Evaluation Plan &amp; 10-Tender Anonymized Blind Cross-Over Protocol (5 pts)</h2>
<p>In Round 1, all metrics below represent <strong>target empirical benchmarks for Round 2 MVP validation</strong> (not yet measured on live APIs). To prevent biased evaluation in Round 2, we designed a <strong>10-tender anonymized blind cross-over study</strong> using real public ICT E-HSMTs (covering complete, deficient, and boundary-date cases around <span class="mono">07/08/09-01-2024</span>, including ≥ 5 scan-heavy tenders with 150+ scanned pages). Domain experts pre-label ground truth; reviewers split <strong>5+5 cross-over</strong> across manual vs. AegisBid OS review (eliminating recall bias) to measure four primary KPIs—<em>median time-to-decision, missed mandatory criteria, false-positive rate (FPR), and exact source-page citation accuracy</em>—publishing all 10/10 cases transparently <strong>without prematurely extrapolating win rates</strong>:</p>

<table>
  <thead>
    <tr>
      <th style="width:23%;">AI Subsystem</th>
      <th style="width:24%;">Primary Evaluation Metric</th>
      <th style="width:18%;">Round 2 MVP Goal</th>
      <th style="width:35%;">Test Dataset &amp; Cross-Over Validation Method</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SmartReader OCR &amp; Shredder</strong> <span class="tag-p0">P0</span></td>
      <td>CER, Table Cell F1 &amp; exact page-link accuracy</td>
      <td class="ok">CER ≤ 3% · F1 ≥ 90%</td>
      <td>Ground-truth diff on the ≥ 5/10 scan-heavy tenders (150+ scanned pages) inside the 10-tender anonymized suite.</td>
    </tr>
    <tr>
      <td><strong>Legal Review Radar</strong> <span class="tag-p0">P0</span></td>
      <td>Restrictive-clause Recall &amp; False-Positive Rate</td>
      <td class="ok">Recall ≥ 85% · FPR ≤ 20%</td>
      <td>30 curated restrictive-clause scenarios benchmarked against Law 22/2023 (Art. 44) &amp; Circular 79/2025/TT-BTC by legal experts.</td>
    </tr>
    <tr>
      <td><strong>Citation-Locked Drafting</strong> <span class="tag-p0">P0</span></td>
      <td>Unsupported Claim Rate &amp; Safe Abstention</td>
      <td class="ok">&lt; 1.0% · Abstain ≥ 95%</td>
      <td>100 ICT/Cloud technical queries (70 grounded in Vault, 30 intentionally ungrounded + mismatched external uploads).</td>
    </tr>
    <tr>
      <td><strong>Deterministic Rule Engine</strong> <span class="tag-p0">P0</span></td>
      <td>Boundary Precision &amp; Recall (date/value/staff)</td>
      <td class="ok">100% / 100%</td>
      <td>50 Pytest unit &amp; property-based tests (1-day 36-mo edges, 24.24 vs 24.25B, bond gaps, Webform↔PDF delta).</td>
    </tr>
    <tr>
      <td><strong>10-Tender Cross-Over Study</strong> <span class="tag-p0">P0</span></td>
      <td>Median time-to-decision &amp; Missed blockers</td>
      <td class="ok">≥ 50% faster · 0 missed</td>
      <td>5+5 blind cross-over across 10 anonymized E-HSMTs (manual vs. tool); publish individual results for all 10 cases.</td>
    </tr>
    <tr>
      <td><strong>SmartVoice, eKYC &amp; Latency</strong> <span class="tag-p1">P1</span></td>
      <td>Vietnamese WER, Action Recall &amp; 186p latency</td>
      <td class="ok">WER ≤ 10% · P95 ≤ 90s</td>
      <td>10 simulated ICT Go/No-Go audio sessions (JiWER) + synthetic eKYC + Locust 10-upload concurrency test via Async Queue.</td>
    </tr>
  </tbody>
</table>
</div>

<!-- ==================== PAGE 11: SECTION 5.1 PART 1 (USER FLOW SVG + FIRST 4 FOCUS UX SCREENS) ==================== -->
<div class="page-break"></div>
<h1 class="sec-title">Section 5. UX Design, Architecture &amp; Round 2 MVP Scope <span class="pts-pill">15 / 100 pts</span></h1>

<h2 class="sub-title">5.1. Core Functional Design, 6-Screen Focus UX Journey &amp; Live Prototype Evidence (5 pts)</h2>
<p>Our team has built a WCAG 2.1 AA-compliant <strong>Interactive Web Prototype v3.1 (Focus UX)</strong> bundling local <span class="mono">Inter Vietnamese</span> typography, isolating per-tender state (<span class="mono">Dong Nai 48.5B ∥ Can Tho 22.0B</span>), and passing automated verification: <strong>19/19 E2E · 32/32 Export Gate · 0px horizontal overflow across 9 viewports (320px–1440px)</strong>:</p>

<div class="svg-wrap">
  {svg_flow}
</div>

<div class="figure-grid">
  <div class="figure">
    <img src="{shot_overview}" alt="Focus UX Overview screen with 86/100 radial Fit Dial and Action Worklist" />
    <div class="figure-cap"><strong>Figure 5.1 — Overview (Focus UX):</strong> Radial <strong>86/100 Fit Dial</strong>, <em>90s Audio Summary</em> trigger, and 1-click <strong>4-item Action Worklist</strong> (<span class="mono">Add Contract 09/2024</span>, <span class="mono">Cross-Check</span>, <span class="mono">Assign</span>, <span class="mono">Open Draft</span>).</div>
  </div>
  <div class="figure">
    <img src="{shot_triage}" alt="Batch Triage screen ranking 5 tenders and resolving Can Tho backup architect" />
    <div class="figure-cap"><strong>Figure 5.2 — Tenders (Batch Triage):</strong> Dynamic 5-bid ranking, auto-summed GO value (<strong>70.5B VND</strong>), separated Legal-review &amp; No-Go bids, and exclusive <strong>Tran Q. T.</strong> allocation bar for Can Tho.</div>
  </div>
  <div class="figure">
    <img src="{shot_shredder}" alt="Clause Review screen with Addendum Diff v1.0 to v1.1 expanded" />
    <div class="figure-cap"><strong>Figure 5.3 — Review &amp; Addendum Diff (v1.0 → v1.1):</strong> Isolates <strong>2/7 changed clauses</strong> (<span class="mono">KT-11</span> 99.98% SLA due 04/01/2027 &amp; <span class="mono">NL-03</span>), preserves 5 unchanged rows, and opens neutral Cir. 79/2025 letter drafts.</div>
  </div>
  <div class="figure">
    <img src="{shot_drafting}" alt="Citation-Locked Drafting workspace with War-Room action checklist" />
    <div class="figure-cap"><strong>Figure 5.4 — Drafting &amp; War-Room:</strong> Verifiable <span class="mono">[File · Page]</span> tags, <span class="mono">KT-11</span> SLA recheck action, <span class="mono">KT-14</span> separating unverified uploads from sample citations, and right-hand 3-action War-Room sync panel.</div>
  </div>
</div>

<!-- ==================== PAGE 12: SECTION 5.1 PART 2 (3 SCREENS) + SECTION 5.2 ARCHITECTURE SVG ==================== -->
<div class="page-break"></div>
<h2 class="sub-title" style="margin-top:0;">Pre-Submission Hard Export Gate (68% → 97%) &amp; Sovereign Capability Vault (Decree 356/2025)</h2>

<div class="figure-grid-3">
  <div class="figure">
    <img src="{shot_audit_before}" alt="Pre-submission Audit showing 0/5 checks passed and Export locked at 68%" />
    <div class="figure-cap"><strong>Figure 5.5 — Pre-Bid Audit (Locked · 68%):</strong> Shows <strong>0/5 checks passed</strong>; isolates <em>Bond Validity (138 &lt; 150d)</em>, <em>15M Price Gap</em>, <em>NL-03 Contracts</em> &amp; <em>Lead Architect</em>—keeping JSON Export hard-locked.</div>
  </div>
  <div class="figure">
    <img src="{shot_audit_after}" alt="Pre-submission Audit showing 5/5 checks passed and JSON Export unlocked at 97%" />
    <div class="figure-cap"><strong>Figure 5.6 — Pre-Bid Audit (Unlocked · 97%):</strong> Only after passing all <strong>5/5 mandatory checks</strong> (incl. NL-03 date &amp; value) does <strong>Export JSON Report</strong> unlock and synchronize back across all screens.</div>
  </div>
  <div class="figure">
    <img src="{shot_vault}" alt="Sovereign Vault displaying 4 staff with eKYC badges, RBAC mask, and similar contracts" />
    <div class="figure-cap"><strong>Figure 5.7 — Capability Vault &amp; eKYC:</strong> Clear 4-staff schedule (<strong>Pham Q. B.</strong> → Dong Nai, <strong>Tran Q. T.</strong> eKYC → Can Tho), blocking Legal role from unmasked CCCDs per Law 91/2025 &amp; Decree 356/2025.</div>
  </div>
</div>

<h2 class="sub-title">5.2. 5-Layer Dual-Sovereign Architecture &amp; Asynchronous OCR Pipeline (5 pts)</h2>
<div class="svg-wrap">
  {svg_arch}
  <div class="svg-cap"><strong>Figure 5.8:</strong> 5-Layer AegisBid OS Architecture confined within a Private VPC boundary (<em>Zero Public LLM Egress</em>)—decoupling synchronous REST traffic from the <strong>Async OCR/Audit Worker Queue</strong> so 186-page batches never timeout HTTP, deployable identically on <strong>VNPT Cloud Level-3 InfoSec</strong> or <strong>AWS Private VPC (G-AsiaPacific)</strong>.</div>
</div>

<!-- ==================== PAGE 13: DUAL-SOVEREIGN BLUEPRINT + SECTION 5.3 MVP 4-DAY SPRINT ==================== -->
<div class="page-break"></div>
<div class="compact">
<h2 class="sub-title" style="margin-top:0;">Dual-Sovereign Infrastructure Blueprint (VNPT Cloud ↔ AWS Private VPC – G-AsiaPacific)</h2>
<p>Containerized Docker/Kubernetes packaging guarantees 100% domestic sovereignty with zero vendor lock-in—creating a turnkey enterprise AI workload for both <strong>VNPT Cloud</strong> and <strong>G-AsiaPacific Vietnam's</strong> AWS enterprise client base:</p>
<table>
  <thead>
    <tr>
      <th style="width:20%;">Infrastructure Tier</th>
      <th style="width:38%;">VNPT Cloud Private Region (Public · Telco)</th>
      <th style="width:42%;">AWS Private VPC – G-AsiaPacific (ICT/SI · BFSI · Enterprise)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Compute &amp; Scaling</strong></td>
      <td>VNPT Cloud Kubernetes Engine (VKE) · Auto-scaling pods</td>
      <td><strong>Amazon EKS / ECS Fargate</strong> in Private Subnets (auto-scaling OCR workers)</td>
    </tr>
    <tr>
      <td><strong>Database &amp; Vectors</strong></td>
      <td>Managed PostgreSQL + <span class="mono">pgvector</span> (Row-Level Security by <span class="mono">tenant_id</span>)</td>
      <td><strong>Amazon RDS for PostgreSQL (<span class="mono">pgvector</span>)</strong> Multi-AZ · encrypted at rest</td>
    </tr>
    <tr>
      <td><strong>Document Vault</strong></td>
      <td>VNPT Object Storage (S3-compatible · AES-256)</td>
      <td><strong>Amazon S3</strong> (SSE-KMS + immutable Object Lock for Audit Trails)</td>
    </tr>
    <tr>
      <td><strong>Async Job Queue</strong></td>
      <td>Redis Streams / Celery Worker Pool (186-page OCR batches)</td>
      <td><strong>Amazon SQS + Dead-Letter Queue (DLQ)</strong> isolating per-page scan retries</td>
    </tr>
    <tr>
      <td><strong>Security, KMS &amp; Net</strong></td>
      <td>VNPT IAM · BYOK HSM · ISO 27001/27017 &amp; Level-3 InfoSec</td>
      <td><strong>AWS KMS (Customer-Managed BYOK) + AWS PrivateLink / VPC Endpoints</strong> · zero public egress</td>
    </tr>
    <tr>
      <td><strong>Observability &amp; Audit</strong></td>
      <td>Centralized SIEM + SHA-256 immutable PII/export audit log</td>
      <td><strong>Amazon CloudWatch + AWS CloudTrail</strong> · P95 latency &amp; RBAC anomaly alerts</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">5.3. Round 2 MVP Scope &amp; 4-Day Sprint Plan (Dec 29, 2026 – Jan 2, 2027) (5 pts)</h2>
<p>To guarantee a <strong>100% live End-to-End MVP</strong> within the 4-day holiday sprint, our Focus UX frontend is already built and verified in Round 1; API integration is strictly stratified into <strong><span class="tag-p0">P0</span> (Mandatory 100% live: SmartReader + SmartBot+ + Deterministic Engine + 3-Agent + Batch Triage)</strong> and <strong><span class="tag-p1">P1</span> (Enhanced with safe fallback: SmartVoice, VNPT eKYC, SmartUX SDK)</strong> with clear ownership across all 3 <strong>Team Hustler</strong> members:</p>

<table>
  <thead>
    <tr>
      <th style="width:11%;">Sprint Day</th>
      <th style="width:14%;">Tier / Owners</th>
      <th style="width:43%;">Concrete Engineering Deliverables (In-Scope MVP)</th>
      <th style="width:32%;">Verifiable Exit Criteria</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Day 1</strong><br/>(Dec 29)</td>
      <td><span class="tag-p0">P0</span><br/><strong>Dang</strong> (Backend)<br/><strong>Vu</strong> (Data/Legal)</td>
      <td>Stand up FastAPI + Async Queue + PostgreSQL/pgvector; connect live <strong>VNPT SmartReader</strong> (OCR + Table Parser); index Versioned Legal KB (Law 22/2023, Decree 214/2025, Cir. 79/2025) &amp; Vault.</td>
      <td>Upload real public e-GP PDF and emit structured Compliance Matrix JSON with <span class="mono">[page, bbox]</span> in &lt; 60s.</td>
    </tr>
    <tr>
      <td><strong>Day 2</strong><br/>(Dec 30)</td>
      <td><span class="tag-p0">P0</span> <span class="tag-p1">P1</span><br/><strong>Dang</strong> (RAG)<br/><strong>Khoa</strong> (UI/Voice)</td>
      <td><strong>[P0]</strong> Wire live <strong>VNPT SmartBot+</strong> (Art. 44 review + 3-Step Citation Lock + Addendum Diff v1.0→v1.1 + <span class="mono">.docx</span> Letter).<br/><strong>[P1]</strong> Wire <strong>VNPT SmartVoice</strong> (War-Room STT/Summary + Audio Brief) with cache fallback.</td>
      <td>100% hard-lock on missing specs &amp; unverified uploads; verified letter export &amp; meeting action sync.</td>
    </tr>
    <tr>
      <td><strong>Day 3</strong><br/>(Dec 31)</td>
      <td><span class="tag-p0">P0</span> <span class="tag-p1">P1</span><br/><strong>Vu</strong> (Rule/Audit)<br/><strong>Khoa</strong> (SDK/UI)</td>
      <td><strong>[P0]</strong> Complete Python <strong>Deterministic Rule Engine</strong> + <strong>3-Agent Hard Export Gate</strong> isolated per tender ID.<br/><strong>[P1]</strong> Integrate <strong>VNPT eKYC</strong> (partner experts, Decree 356/2025 RBAC) + embed <strong>VNPT SmartUX SDK</strong>.</td>
      <td>50/50 Pytest boundary tests passing; 32/32 live export gate states verified; Focus UX end-to-end on live APIs.</td>
    </tr>
    <tr>
      <td><strong>Day 4</strong><br/>(Jan 1–2)</td>
      <td><span class="tag-p0">P0</span><br/><strong>Full Team</strong><br/>(Dang·Khoa·Vu)</td>
      <td>Docker deploy on Cloud (VNPT Cloud / AWS VPC); run <strong>10-tender blind cross-over study</strong> &amp; 6-subsystem KPI benchmark; record live End-to-End Demo Video &amp; finalize bilingual MVP dossier (VN + EN).</td>
      <td>Stable public MVP URL, 0 console errors, transparent 10/10 case report submitted before Jan 2 deadline.</td>
    </tr>
  </tbody>
</table>

<div class="callout warn">
  <strong>Explicit "Not Doing" List in Round 2 MVP (Protecting the 4-Day Sprint):</strong> (1) <em>No live continuous web crawler</em> against <span class="mono">muasamcong.mpi.gov.vn</span> (use lawfully downloaded real ICT E-HSMTs + direct PDF upload; live sync deferred to Phase 2); (2) <em>No game-theoretic ML bid-price predictor</em> in MVP (avoids noise from scarce historical BOQ labels; focus on deterministic Webform↔PDF checks); (3) <em>No automated e-GP digital signing/submission</em> (preserves statutory Human-in-the-loop accountability); (4) <em>No multi-firm consortium marketplace</em> in MVP (deferred to Phase 3).
</div>
</div>

<!-- ==================== PAGE 14: SECTION 6 (DATA, DECREE 356/2025, 0-AGPL OSS, RISK & REFS) ==================== -->
<div class="page-break"></div>
<div class="compact">
<h1 class="sec-title">Section 6. Data Feasibility, Risk Governance &amp; Compliance <span class="pts-pill">10 / 100 pts</span></h1>

<h2 class="sub-title">6.1. Legal Data Sources, Decree 356/2025 Lifecycle &amp; Commercial-Safe Open Source (5 pts)</h2>
<table>
  <thead>
    <tr>
      <th style="width:23%;">Dataset / Asset</th>
      <th style="width:27%;">Source &amp; Legal Usage Rights</th>
      <th style="width:50%;">Processing, Data Lifecycle &amp; Privacy Controls</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1. Real Public ICT E-HSMTs</strong> (10 anonymized)</td>
      <td>Lawfully downloaded public procurement documents from <span class="mono">muasamcong.mpi.gov.vn</span>.</td>
      <td>Native text vs. scan routing; SmartReader OCR retaining <span class="mono">[page, bbox]</span> coordinates; configurable Auto-Purge of temporary files post-closing.</td>
    </tr>
    <tr>
      <td><strong>2. Bidding Legal Knowledge Base</strong></td>
      <td>Official statutes: Law 22/2023/QH15, Decree 214/2025/ND-CP &amp; Circular 79/2025/TT-BTC (Aug 4, 2025).</td>
      <td>Chapter–Article–Clause hierarchical chunking tagged with <span class="mono">effective_from/to</span> (Rule Versioning); hybrid dense + BM25 indexing in pgvector.</td>
    </tr>
    <tr>
      <td><strong>3. Synthetic Sovereign Vault (Demo)</strong></td>
      <td>Strictly synthetic ICT/SI company archive (contracts, financials, datasheets, 4 mock staff).</td>
      <td><strong>Aligned with Law 91/2025/QH15 &amp; Decree 356/2025/ND-CP (eff. Jan 1, 2026):</strong> <span class="mono">tenant_id</span> isolation, RBAC blocks Legal role from viewing CCCDs, auto re-mask on role switch, workflows designed for subject response/edit/deletion rights <em>(subject to full legal review before launch)</em>.</td>
    </tr>
    <tr>
      <td><strong>4. Eval Suite &amp; 0-AGPL Open Source</strong></td>
      <td>Team-labeled suite (10 E-HSMTs + 30 restrictive + 100 citation + 50 boundary tests) · <strong>0 AGPL</strong>.</td>
      <td>Strictly commercial-safe OSS licenses: <span class="mono">FastAPI</span> (MIT), <span class="mono">PostgreSQL/pgvector</span> (PostgreSQL), <span class="mono">pdfplumber</span> (MIT), <span class="mono">pypdf</span> (BSD-3), <span class="mono">Playwright</span> (Apache 2.0), <span class="mono">Inter Font</span> (SIL OFL 1.1) — audited via <span class="mono">pip-licenses</span>.</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">6.2. Risk Governance, Security &amp; Statutory Compliance Matrix (5 pts)</h2>
<p>Seven material risks are actively governed (Sheet <span class="mono">5_Risk_Compliance_Register</span>), cutting mean risk severity from <strong>17.1/25 down to 2.9/25 (83.3% risk reduction)</strong>:</p>
<table>
  <thead>
    <tr>
      <th style="width:22%;">Material Risk</th>
      <th style="width:9%;" class="td-center">Pre → Post</th>
      <th style="width:69%;">Concrete Technical &amp; Legal Mitigation Controls</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>R-01. AI Hallucination &amp; Export Gate</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td><strong>3-Step Citation Lock Middleware</strong>; Hard Export Gate (0 blockers) separated from review score; unverified external uploads cannot unlock export; 100% deterministic Python for dates/math.</td>
    </tr>
    <tr>
      <td><strong>R-02. Outdated Statutory Citations</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>Effective-date Rule Versioning in Legal KB (<strong>Circular 79/2025/TT-BTC</strong> replacing Circular 22/2024 from Aug 4, 2025); direct E-HSMT clause citation + mandatory legal sign-off.</td>
    </tr>
    <tr>
      <td><strong>R-03. Confidential Bid &amp; Pricing Leak</strong></td>
      <td class="td-center"><strong>20 → 3</strong></td>
      <td>100% domestic deployment on <strong>VNPT Cloud (ISO 27001, Level-3 InfoSec)</strong> or <strong>AWS Private VPC</strong> (PrivateLink, zero public LLM egress); AES-256 &amp; BYOK encryption.</td>
    </tr>
    <tr>
      <td><strong>R-04. Personal Data (Decree 356/2025)</strong></td>
      <td class="td-center"><strong>16 → 2</strong></td>
      <td>Blocks Legal role from viewing CCCDs via RBAC; masked by default (<span class="mono">001090***825</span>) &amp; <strong>auto re-masked on role switch</strong>; synthetic demo data; Legal to audit full <strong>Law 91/2025 &amp; Decree 356/2025</strong> pre-launch.</td>
    </tr>
    <tr>
      <td><strong>R-05. Blurry Scans &amp; Late Addenda</strong></td>
      <td class="td-center"><strong>16 → 4</strong></td>
      <td><span class="mono">OCR &lt; 85%</span> warning with side-by-side PDF crop 1-click verify + <strong>Addendum Diff (v1.0→v1.1)</strong> flagging only modified clauses for recheck while preserving unchanged rows.</td>
    </tr>
    <tr>
      <td><strong>R-06. Clarification Letter Liability</strong></td>
      <td class="td-center"><strong>12 → 2</strong></td>
      <td>Neutral statutory phrasing (<em>"potentially restrictive indicator — Legal Counsel to verify &amp; approve draft"</em>); per-tender letter isolation + mandatory Human-in-the-loop sign-off.</td>
    </tr>
    <tr>
      <td><strong>R-07. 4-Day Sprint &amp; OSS License Risk</strong></td>
      <td class="td-center"><strong>16 → 3</strong></td>
      <td>P0/P1 stratification with circuit-breaker fallbacks, clear Dang–Khoa–Vu ownership, strict Not Doing list, and 100% permissive commercial-safe OSS (MIT/Apache 2.0/BSD-3, zero AGPL).</td>
    </tr>
  </tbody>
</table>

<h2 class="sub-title">Official References &amp; Verified Data Sources</h2>
<ol style="font-size:7.35pt; color:#334155;">
  <li><strong>National Assembly of Vietnam (2023):</strong> <em>Law on Bidding No. 22/2023/QH15</em> (Art. 44), <strong>Government of Vietnam (2025):</strong> <em>Decree No. 214/2025/ND-CP</em> &amp; <strong>Ministry of Finance (2025):</strong> <em>Circular No. 79/2025/TT-BTC</em> (effective Aug 4, 2025, replacing Circular 22/2024/TT-BKHDT; governing e-GP templates &amp; sub-50M VND Webform bid-security commitment rules).</li>
  <li><strong>National Assembly (2025) &amp; Government of Vietnam (2025):</strong> <em>Personal Data Protection Law No. 91/2025/QH15</em> &amp; <em>Decree No. 356/2025/ND-CP</em> (effective Jan 1, 2026, replacing Decree 13/2023/ND-CP; governing personal data processing in AI, Big Data, Cloud, and data-subject execution timelines).</li>
  <li><strong>Bao Dau Thau / Dan Tri / Thanh Nien / Cong Ly (2025):</strong> Official 2024–2025 Vietnam National E-Procurement (e-GP) statistics (99.99% online tendering, 106,113 e-tenders / 124,304 published tenders, 1,200T–1,435T VND volume, 220,360 contractors, 96,290 procuring entities, 2.78 bidders/tender, 7.29% savings rate).</li>
  <li><strong>Ministry of Information and Communications (MIC) / Bao Dau Thau / HTV (2024–2025):</strong> Vietnam Digital Technology Enterprise statistics (73,788 firms at end-2024; 75,000–76,000 firms by mid-2025; ~$158B revenue).</li>
  <li><strong>Ministry of Finance &amp; DauThau.asia (2024–2025):</strong> E-HSDT submission fee schedule, statutory 3-business-day clarification window, common disqualification causes, and public DauThau.info pricing benchmarks (14–21M VND/module/year).</li>
</ol>
</div>

</body>
</html>
"""
