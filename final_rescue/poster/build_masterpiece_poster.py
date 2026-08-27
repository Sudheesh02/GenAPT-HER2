#!/usr/bin/env python3
"""Render a publication-grade, beautifully filled scientific poster for NGIDD 2026."""
import os
import base64
from pathlib import Path
import cairosvg

POSTER_DIR = Path("/home/sudheesh02/bioe3/final_rescue/poster")
PACK_DIR = POSTER_DIR / "illustrator_pack"
ASSETS_DIR = POSTER_DIR / "assets"

PACK_DIR.mkdir(parents=True, exist_ok=True)

# Load embedded SVG / PNG asset
occ_png_path = ASSETS_DIR / "occupancy_two_productions.png"
occ_png_b64 = ""
if occ_png_path.exists():
    occ_png_b64 = base64.b64encode(occ_png_path.read_bytes()).decode("utf-8")

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 3600 4800" width="36in" height="48in">
  <defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap');

      * {{ font-family: 'Plus Jakarta Sans', 'DejaVu Sans', 'Liberation Sans', sans-serif; }}
      .mono {{ font-family: 'JetBrains Mono', monospace; }}

      .poster-title {{ font-weight: 800; fill: #FFFFFF; letter-spacing: -0.5px; }}
      .kicker {{ font-weight: 700; fill: #E5C378; letter-spacing: 2.5px; text-transform: uppercase; }}
      .header-meta {{ fill: #D1D9E0; font-weight: 500; }}
      
      .sec-title {{ font-weight: 800; font-size: 34px; fill: #0B1F33; letter-spacing: -0.4px; }}
      .sec-num {{ font-weight: 800; font-size: 34px; fill: #0F5C56; }}
      .sec-sub {{ font-size: 18.5px; fill: #64748B; font-weight: 600; }}
      
      .body-p {{ font-size: 21.5px; fill: #1E293B; line-height: 1.5; font-weight: 400; }}
      .body-bold {{ font-weight: 700; fill: #0F172A; }}
      .mute {{ font-size: 17.5px; fill: #64748B; font-weight: 500; }}
      .caption {{ font-size: 16px; font-style: italic; fill: #64748B; font-weight: 400; }}
      
      .card-shadow {{ filter: drop-shadow(0px 10px 28px rgba(15, 23, 42, 0.08)); }}
      .card-bg {{ fill: #FFFFFF; stroke: #CBD5E1; stroke-width: 2px; rx: 24px; }}
      .inner-card {{ fill: #F8FAFC; stroke: #E2E8F0; stroke-width: 1.5px; rx: 16px; }}
      
      .pill-pass {{ fill: #E6F4EA; stroke: #0F5C56; stroke-width: 2px; rx: 8px; }}
      .pill-fail {{ fill: #FCE8E6; stroke: #9F2A2A; stroke-width: 2px; rx: 8px; }}
      .text-pass {{ font-weight: 700; fill: #0F5C56; font-size: 17px; }}
      .text-fail {{ font-weight: 700; fill: #9F2A2A; font-size: 17px; }}
      
      .tbl-header {{ fill: #0B1F33; rx: 10px; }}
      .tbl-head-txt {{ font-weight: 700; font-size: 18.5px; fill: #FFFFFF; }}
      .tbl-row-alt {{ fill: #F8FAFC; }}
      .tbl-txt {{ font-size: 18.5px; fill: #334155; }}
      .tbl-txt-bold {{ font-weight: 700; font-size: 18.5px; fill: #0F172A; }}
    </style>

    <!-- Gradients -->
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050E17" />
      <stop offset="50%" stop-color="#0B1F33" />
      <stop offset="100%" stop-color="#102B47" />
    </linearGradient>

    <linearGradient id="rejectBadgeGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#B91C1C" />
      <stop offset="50%" stop-color="#9F2A2A" />
      <stop offset="100%" stop-color="#7F1D1D" />
    </linearGradient>

    <linearGradient id="tealBoxGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E6F6F4" />
      <stop offset="100%" stop-color="#CCEBE5" />
    </linearGradient>

    <linearGradient id="proteinGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#EFF3F8" />
      <stop offset="100%" stop-color="#D7E1EB" />
    </linearGradient>

    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#FAFAFA" />
    </linearGradient>

    <!-- Filters -->
    <filter id="badgeShadow" x="-10%" y="-10%" width="125%" height="125%">
      <feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#7F1D1D" flood-opacity="0.4" />
    </filter>
    
    <filter id="panelShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="8" stdDeviation="14" flood-color="#0F172A" flood-opacity="0.06" />
    </filter>
  </defs>

  <!-- ================= CANVAS BACKGROUND ================= -->
  <rect x="0" y="0" width="3600" height="4800" fill="#F4EFE6" />

  <!-- ================= HEADER SECTION (y: 55 to 540) ================= -->
  <g class="card-shadow">
    <rect x="55" y="55" width="3490" height="485" rx="24" fill="url(#headerGrad)" stroke="#1E3A5F" stroke-width="1.5" />
    <rect x="55" y="536" width="3490" height="4" fill="#C4A35A" />
  </g>

  <!-- Header Left Content -->
  <g transform="translate(100, 95)">
    <rect x="0" y="0" width="780" height="38" rx="8" fill="#162E48" />
    <text x="20" y="26" class="kicker" font-size="16.5">NGIDD 2026  ·  NIT Raipur  ·  Next-Gen Drug Discovery</text>

    <text x="0" y="105" class="poster-title" font-size="72">Early Stability Filtering for Computational RNA</text>
    <text x="0" y="185" class="poster-title" font-size="72">Aptamer Design Against HER2 Domain IV</text>

    <g transform="translate(0, 240)">
      <rect x="0" y="0" width="1260" height="42" rx="8" fill="#0E233A" />
      <circle cx="20" cy="21" r="6" fill="#38BDF8" />
      <text x="36" y="27" class="header-meta" font-size="17.5">Lead Model: <tspan font-weight="700" fill="#FFFFFF">resc_chimera_kissing_seq20 (46-nt RNA)</tspan>  ·  Receptor: <tspan font-weight="700" fill="#FFFFFF">HER2 Extracellular Domain IV (PDB 1N8Z)</tspan></text>
      
      <text x="0" y="78" class="header-meta" font-size="19">Simulations: <tspan fill="#F1F5F9" font-weight="600">CHARMM36m / TIP3P Explicit Solvent / 150 mM NaCl / RTX 5060 GPU</tspan></text>
      <text x="0" y="112" font-size="21" font-weight="700" fill="#FFFFFF">Sudheesh and Team <tspan font-size="17" font-weight="400" fill="#94A3B8">· National Institute of Technology (NIT) Raipur</tspan></text>
    </g>
  </g>

  <!-- Header Right REJECT Badge -->
  <g transform="translate(2820, 100)" filter="url(#badgeShadow)">
    <rect width="680" height="380" rx="20" fill="url(#rejectBadgeGrad)" stroke="#F87171" stroke-width="2" />
    <rect x="25" y="25" width="630" height="330" rx="14" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="8,6" opacity="0.4" />
    
    <text x="340" y="75" font-weight="800" font-size="18" fill="#FEE2E2" text-anchor="middle" letter-spacing="2px">ESF-2 GATING VERDICT</text>
    <text x="340" y="205" font-weight="900" font-size="96" fill="#FFFFFF" text-anchor="middle" letter-spacing="3px">REJECT</text>
    
    <rect x="70" y="245" width="540" height="42" rx="8" fill="#7F1D1D" opacity="0.9" />
    <text x="340" y="272" font-weight="700" font-size="16.5" fill="#FEE2E2" text-anchor="middle">NEGATIVE FILTER VALIDATION</text>
    <text x="340" y="325" font-size="15" fill="#FECACA" text-anchor="middle">Unanimous Rejection Across Both Production Runs</text>
  </g>


  <!-- ================= COLUMN 1 (Left: x 55, width 1115) ================= -->

  <!-- CARD 01: The Target Challenge (y: 565, h: 1980) -->
  <g transform="translate(55, 565)" filter="url(#panelShadow)">
    <rect width="1115" height="1980" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">01</text>
      <text x="75" y="30" class="sec-title">The Target Challenge</text>
      <text x="75" y="62" class="sec-sub">HER2 Domain IV Bipartite Trastuzumab Epitope</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Monoclonal antibody <tspan class="body-bold">Trastuzumab (Herceptin)</tspan> binds a complex bipartite</text>
      <text x="0" y="60" class="body-p">surface cleft on HER2 Extracellular Domain IV (PDB <tspan class="body-bold">1N8Z</tspan>). To copy this</text>
      <text x="0" y="95" class="body-p">binding interface, an artificial RNA aptamer must simultaneously engage</text>
      <text x="0" y="130" class="body-p">both <tspan class="body-bold" fill="#0F4C81">Pro557 / Glu558</tspan> (polar) and <tspan class="body-bold" fill="#C2410C">Phe573</tspan> (aromatic) in liquid water.</text>

      <!-- Geometry Table Card -->
      <g transform="translate(0, 165)">
        <rect width="1045" height="48" class="tbl-header" />
        <text x="25" y="32" class="tbl-head-txt">PDB 1N8Z Crystal Reference</text>
        <text x="540" y="32" class="tbl-head-txt">Exact Distance</text>
        <text x="780" y="32" class="tbl-head-txt">Structural Role</text>

        <!-- Row 1 -->
        <rect y="52" width="1045" height="54" fill="#F8FAFC" />
        <circle cx="35" cy="79" r="9" fill="#0F4C81" />
        <text x="55" y="85" class="tbl-txt-bold">Pro557 Cα ─── Phe573 Cα</text>
        <text x="540" y="85" font-weight="800" font-size="21px" fill="#0F5C56">11.75 Å</text>
        <text x="780" y="85" class="tbl-txt">Primary Bipartite Span</text>

        <!-- Row 2 -->
        <rect y="108" width="1045" height="54" fill="#FFFFFF" />
        <circle cx="35" cy="135" r="9" fill="#0F4C81" />
        <text x="55" y="141" class="tbl-txt-bold">Glu558 Cα ─── Phe573 Cα</text>
        <text x="540" y="141" font-weight="800" font-size="21px" fill="#0F5C56">8.16 Å</text>
        <text x="780" y="141" class="tbl-txt">Polar-to-Aromatic Core</text>

        <!-- Row 3 -->
        <rect y="164" width="1045" height="54" fill="#F8FAFC" />
        <circle cx="35" cy="191" r="9" fill="#64748B" />
        <text x="55" y="197" class="tbl-txt-bold">Pro557 Cα ─── Ala576 Cα</text>
        <text x="540" y="197" font-weight="700" font-size="20px" fill="#64748B">15.86 Å</text>
        <text x="780" y="197" class="tbl-txt">Full Flanking Loop Face</text>
      </g>

      <text x="0" y="415" class="caption">Note: The historical "15.6 Å gap" corresponds to the full Pro557–Ala576 loop face, not Pro557–Phe573.</text>

      <g transform="translate(0, 450)">
        <text x="0" y="25" class="body-p">Standard 28-nt single hairpins repeatedly failed by slipping off <tspan class="body-bold" fill="#C2410C">Phe573</tspan>.</text>
        <text x="0" y="60" class="body-p">We engineered a <tspan class="body-bold">46-nt multi-arm kissing-dimer chimera</tspan> using 3D inverse</text>
        <text x="0" y="95" class="body-p">folding (gRNAde) and rigid docking (HDOCKlite) to bridge both sites.</text>
      </g>

      <!-- Key Claim Card -->
      <g transform="translate(0, 580)">
        <rect width="1045" height="190" rx="16" fill="url(#tealBoxGrad)" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="22" width="190" height="32" rx="6" fill="#0F5C56" />
        <text x="120" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">CORE CONTRIBUTION</text>
        
        <text x="25" y="95" font-size="22" font-weight="700" fill="#064E3B">A 2–5 ns explicit-solvent filter (ESF-2) rejects rigid-docking</text>
        <text x="25" y="130" font-size="22" font-weight="700" fill="#064E3B">false positives before costly simulations or wet-lab assays.</text>
        <text x="25" y="165" font-size="20" font-weight="800" fill="#9F2A2A">The physical gating filter is the deliverable — not a binder.</text>
      </g>

      <!-- Figure 1: High-Impact Cleft Illustration -->
      <g transform="translate(0, 800)">
        <rect width="1045" height="960" class="inner-card" />
        <text x="30" y="45" class="tbl-txt-bold" font-size="21">Figure 1  ·  HER2 Domain IV Bipartite Cleft Architecture (PDB 1N8Z)</text>
        <text x="30" y="75" class="sec-sub">Spatial separation of polar anchor from hydrophobic aromatic target</text>

        <!-- Graphic Container -->
        <g transform="translate(30, 110)">
          <path d="M 40,600 C 140,400 220,550 380,450 C 520,350 640,540 800,420 C 890,350 940,470 980,600 L 980,680 L 40,680 Z" fill="url(#proteinGrad)" stroke="#94A3B8" stroke-width="3" />
          
          <path d="M 80,620 Q 200,510 320,580" fill="none" stroke="#CBD5E1" stroke-width="12" stroke-linecap="round" />
          <path d="M 420,540 Q 560,460 700,530" fill="none" stroke="#CBD5E1" stroke-width="12" stroke-linecap="round" />
          <text x="80" y="660" font-size="17" font-weight="600" fill="#64748B">HER2 Domain IV Backbone Surface (PDB 1N8Z)</text>

          <!-- Hotspot 1: Polar Anchor (Pro557 & Glu558) -->
          <g transform="translate(240, 410)">
            <circle cx="0" cy="0" r="64" fill="#DBEAFE" stroke="#3B82F6" stroke-width="3" opacity="0.7" />
            <circle cx="-22" cy="8" r="38" fill="#0F4C81" stroke="#FFFFFF" stroke-width="3.5" />
            <text x="-22" y="16" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">P557</text>
            
            <circle cx="42" cy="-16" r="34" fill="#1D4ED8" stroke="#FFFFFF" stroke-width="3.5" />
            <text x="42" y="-7" font-weight="800" font-size="18" fill="#FFFFFF" text-anchor="middle">E558</text>

            <rect x="-110" y="-105" width="220" height="42" rx="10" fill="#0F4C81" />
            <text x="0" y="-77" font-weight="700" font-size="18" fill="#FFFFFF" text-anchor="middle">Polar Anchor Site</text>
            <text x="0" y="98" class="mute" font-size="16.5" text-anchor="middle">H-Bond / Polar Network</text>
          </g>

          <!-- Hotspot 2: Aromatic Pocket (Phe573 & Ala576) -->
          <g transform="translate(740, 380)">
            <circle cx="0" cy="0" r="70" fill="#FFEDD5" stroke="#FB923C" stroke-width="3" opacity="0.7" />
            <polygon points="0,-42 38,-21 38,21 0,42 -38,21 -38,-21" fill="#C2410C" stroke="#FFFFFF" stroke-width="4" />
            <circle cx="0" cy="0" r="18" fill="none" stroke="#FFFFFF" stroke-width="2.5" />
            <text x="0" y="8" font-weight="800" font-size="19" fill="#FFFFFF" text-anchor="middle">F573</text>

            <circle cx="75" cy="28" r="28" fill="#94A3B8" stroke="#FFFFFF" stroke-width="3" />
            <text x="75" y="35" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">A576</text>

            <rect x="-110" y="-110" width="220" height="42" rx="10" fill="#C2410C" />
            <text x="0" y="-82" font-weight="700" font-size="18" fill="#FFFFFF" text-anchor="middle">Aromatic Pocket</text>
            <text x="0" y="105" class="mute" font-size="16.5" text-anchor="middle">Hydrophobic Patch</text>
          </g>

          <!-- Primary Dimension Span: 11.75 A -->
          <g transform="translate(0, 140)">
            <line x1="218" y1="60" x2="740" y2="60" stroke="#0B1F33" stroke-width="4.5" />
            <line x1="218" y1="40" x2="218" y2="340" stroke="#0B1F33" stroke-width="3" stroke-dasharray="6,4" />
            <line x1="740" y1="40" x2="740" y2="310" stroke="#0B1F33" stroke-width="3" stroke-dasharray="6,4" />
            
            <rect x="405" y="28" width="170" height="64" rx="14" fill="#0B1F33" />
            <text x="490" y="70" font-weight="800" font-size="26" fill="#FFFFFF" text-anchor="middle">11.75 Å</text>
            <text x="490" y="122" font-weight="700" font-size="18" fill="#0F5C56" text-anchor="middle">Bipartite Epitope Span</text>
          </g>

          <!-- Flanking Loop Dimension: 15.86 A -->
          <g transform="translate(0, 30)">
            <line x1="218" y1="40" x2="815" y2="40" stroke="#94A3B8" stroke-width="3" stroke-dasharray="6,4" />
            <line x1="815" y1="25" x2="815" y2="400" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="4,4" />
            <rect x="430" y="15" width="220" height="46" rx="10" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="2" />
            <text x="540" y="44" font-weight="700" font-size="17.5" fill="#475569" text-anchor="middle">15.86 Å (Loop 573–576)</text>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 02: Generative Funnel & ESF-2 Filter (y: 2575, h: 2045) -->
  <g transform="translate(55, 2575)" filter="url(#panelShadow)">
    <rect width="1115" height="2045" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">02</text>
      <text x="75" y="30" class="sec-title">Generative Funnel &amp; ESF-2</text>
      <text x="75" y="62" class="sec-sub">From 3D Inverse Folding to Explicit-Solvent Gating</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Generative computational workflow conditioned strictly on genuine 3D coordinates:</text>

      <!-- 6-Stage Modern Workflow Cards -->
      <g transform="translate(0, 50)">
        <!-- Step 1 -->
        <g transform="translate(0, 0)">
          <rect width="505" height="115" class="inner-card" />
          <circle cx="50" cy="57" r="28" fill="#0F5C56" />
          <text x="50" y="66" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">1</text>
          <text x="95" y="46" class="tbl-txt-bold" font-size="20">gRNAde 3D Inverse Folding</text>
          <text x="95" y="78" class="mute">Genuine 3D coords (PDB 1BAU)</text>
        </g>

        <!-- Step 2 -->
        <g transform="translate(535, 0)">
          <rect width="510" height="115" class="inner-card" />
          <circle cx="50" cy="57" r="28" fill="#0F5C56" />
          <text x="50" y="66" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">2</text>
          <text x="95" y="46" class="tbl-txt-bold" font-size="20">ViennaRNA 2D Gating</text>
          <text x="95" y="78" class="mute">MFE &lt; −10 kcal/mol, ED ≤ 0.18</text>
        </g>

        <!-- Step 3 -->
        <g transform="translate(0, 135)">
          <rect width="505" height="115" rx="16" fill="#FFFBEB" stroke="#FDE68A" stroke-width="2" />
          <circle cx="50" cy="57" r="28" fill="#D97706" />
          <text x="50" y="66" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">3</text>
          <text x="95" y="46" class="tbl-txt-bold" font-size="20" fill="#92400E">RhoFold 3D Prediction</text>
          <text x="95" y="78" font-size="17" fill="#B45309" font-weight="600">Lead pLDDT 0.38 / RMSD 18.7 Å</text>
        </g>

        <!-- Step 4 -->
        <g transform="translate(535, 135)">
          <rect width="510" height="115" class="inner-card" />
          <circle cx="50" cy="57" r="28" fill="#0F5C56" />
          <text x="50" y="66" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">4</text>
          <text x="95" y="46" class="tbl-txt-bold" font-size="20">HDOCKlite Rigid Docking</text>
          <text x="95" y="78" class="mute">Score −364.66 (Model 9, Rest &gt; Core)</text>
        </g>

        <!-- Step 5 -->
        <g transform="translate(0, 270)">
          <rect width="505" height="120" class="inner-card" />
          <circle cx="50" cy="60" r="28" fill="#0F4C81" />
          <text x="50" y="69" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">5</text>
          <text x="95" y="48" class="tbl-txt-bold" font-size="20">Explicit-Solvent MD (GPU)</text>
          <text x="95" y="82" class="mute">2.0 ns &amp; 5.0 ns runs in 150 mM NaCl</text>
        </g>

        <!-- Step 6 (REJECT) -->
        <g transform="translate(535, 270)">
          <rect width="510" height="120" rx="16" fill="#FEE2E2" stroke="#EF4444" stroke-width="2.5" />
          <circle cx="50" cy="60" r="28" fill="#9F2A2A" />
          <text x="50" y="69" font-weight="800" font-size="21" fill="#FFFFFF" text-anchor="middle">6</text>
          <text x="95" y="48" font-weight="800" font-size="20" fill="#9F2A2A">ESF-2 Physical Filter</text>
          <text x="95" y="82" font-weight="700" font-size="17" fill="#7F1D1D">UNANIMOUS REJECT (Rules 2, 4, 5)</text>
        </g>
      </g>

      <!-- Rules Definition Table -->
      <g transform="translate(0, 480)">
        <text x="0" y="30" class="sec-title" font-size="26">Early Stability Filter (ESF-2) 5-Rule Physical Gate</text>
        <text x="0" y="62" class="sec-sub">A candidate is immediately REJECTED if any single physical rule is triggered:</text>

        <g transform="translate(0, 80)">
          <rect width="1045" height="52" class="tbl-header" />
          <text x="20" y="34" class="tbl-head-txt">Rule #</text>
          <text x="110" y="34" class="tbl-head-txt">Physical Gating Metric</text>
          <text x="540" y="34" class="tbl-head-txt">Rejection Threshold</text>
          <text x="820" y="34" class="tbl-head-txt">Observed Failure Mode</text>

          <!-- Rule 1 -->
          <rect y="58" width="1045" height="58" fill="#F8FAFC" />
          <text x="20" y="93" class="tbl-txt-bold">Rule 1</text>
          <text x="110" y="93" class="tbl-txt">Phe573 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="540" y="93" class="text-fail">&lt; 50.0% of frames</text>
          <text x="820" y="93" class="tbl-txt">Arm 2 Peeling</text>

          <!-- Rule 2 -->
          <rect y="120" width="1045" height="58" fill="#FFFFFF" />
          <text x="20" y="155" class="tbl-txt-bold">Rule 2</text>
          <text x="110" y="155" class="tbl-txt">Pro557 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="540" y="155" class="text-fail">&lt; 50.0% of frames</text>
          <text x="820" y="155" class="tbl-txt">Arm 1 Slipping</text>

          <!-- Rule 3 -->
          <rect y="182" width="1045" height="58" fill="#F8FAFC" />
          <text x="20" y="217" class="tbl-txt-bold">Rule 3</text>
          <text x="110" y="217" class="tbl-txt">Core Epitope Specificity Share</text>
          <text x="540" y="217" class="text-fail">&lt; 40.0% core contacts</text>
          <text x="820" y="217" class="tbl-txt">Off-Target Sliding</text>

          <!-- Rule 4 -->
          <rect y="244" width="1045" height="58" fill="#FFFFFF" />
          <text x="20" y="279" class="tbl-txt-bold">Rule 4</text>
          <text x="110" y="279" class="tbl-txt">Center-of-Mass Drift (ΔCOM)</text>
          <text x="540" y="279" class="text-fail">&gt; 0.50 nm from t0</text>
          <text x="820" y="279" class="tbl-txt">Centroid Migration</text>

          <!-- Rule 5 -->
          <rect y="306" width="1045" height="58" fill="#F8FAFC" />
          <text x="20" y="341" class="tbl-txt-bold">Rule 5</text>
          <text x="110" y="341" class="tbl-txt">Loop 573–576 Pocket Collapse</text>
          <text x="540" y="341" class="text-fail">TRUE (Collapse)</text>
          <text x="820" y="341" class="tbl-txt">Aromatic Delamination</text>
        </g>
      </g>

      <!-- Explanatory Caveat Card -->
      <g transform="translate(0, 960)">
        <rect width="1045" height="320" class="inner-card" fill="#F8FAFC" />
        <text x="30" y="44" font-weight="700" font-size="20" fill="#0B1F33">Methodological &amp; Physical Clarifications:</text>
        <text x="30" y="85" class="body-p" font-size="19">• <tspan class="body-bold">Contact Definition:</tspan> Frames exhibiting ≥1 heavy-atom contact at <tspan font-weight="700" fill="#0B1F33">4.5 Å</tspan> (inclusive of H).</text>
        <text x="30" y="125" class="body-p" font-size="19">• <tspan class="body-bold">Production Independence:</tspan> 2.0 ns and 5.0 ns runs are two separate productions from NPT state</text>
        <text x="30" y="160" class="body-p" font-size="19">  with distinct parameterizations (rvdw 0.9 vs 1.0 nm). They are not one continuous movie.</text>
        <text x="30" y="200" class="body-p" font-size="19">• <tspan class="body-bold">Chemical Space:</tspan> MD simulated standard canonical unmodified RNA (A, C, G, U).</text>
        <text x="30" y="235" class="body-p" font-size="19">  NUPACK 4.0 was not executed; multi-model ViennaRNA 2.7.2 was evaluated.</text>
        <text x="30" y="275" class="body-p" font-size="19">• <tspan class="body-bold">Simulation Efficiency:</tspan> 2–5 ns explicit-MD runtime requires &lt;1 hour on a single workstation GPU.</text>
      </g>
    </g>
  </g>


  <!-- ================= COLUMN 2 (Center: x 1205, width 1200) ================= -->

  <!-- CARD 03: Two Productions, One Verdict (y: 565, h: 2540) -->
  <g transform="translate(1205, 565)" filter="url(#panelShadow)">
    <rect width="1200" height="2540" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">03</text>
      <text x="75" y="30" class="sec-title">Two Productions, One Verdict</text>
      <text x="75" y="62" class="sec-sub">Explicit-Solvent Molecular Dynamics &amp; Anti-Correlated Peeling</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Production 1 anchors to <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> and peels from <tspan class="body-bold" fill="#C2410C">Phe573</tspan> after ~1.1 ns. Production 2 engages</text>
      <text x="0" y="60" class="body-p"><tspan class="body-bold" fill="#C2410C">Phe573</tspan> but uncouples from <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> after ~2.5 ns. Center-of-mass drift exceeds the 0.50 nm gate in both.</text>

      <!-- Central Money Plot Container -->
      <g transform="translate(0, 85)">
        <rect width="1130" height="1350" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
        <image href="data:image/png;base64,{occ_png_b64}" x="15" y="15" width="1100" height="1320" preserveAspectRatio="xMidYMid meet" />
      </g>

      <!-- Plot Caption Card -->
      <g transform="translate(0, 1465)">
        <rect width="1130" height="115" class="inner-card" fill="#F1F5F9" />
        <text x="25" y="35" class="caption" font-size="16">Rolling contact occupancy (0.20 ns window, 4.5 Å cutoff) and complex center-of-mass drift (ΔCOM).</text>
        <text x="25" y="64" class="caption" font-size="16">Source JSONs: <tspan font-family="monospace">final_rescue/esf2/..._esf2.json</tspan> (2 ns) and <tspan font-family="monospace">esf2_5ns/..._5ns_esf2.json</tspan> (5 ns).</text>
        <text x="25" y="93" class="caption" font-size="16">Orthogonal MDTraj analysis: Initial interface SASA <tspan font-weight="700">2,059.7 Å² → 0.0 Å²</tspan> (complete delamination at 2.0 ns).</text>
      </g>

      <!-- Figure 2: See-Saw Hinge Rocking Mechanism -->
      <g transform="translate(0, 1610)">
        <rect width="1130" height="375" class="inner-card" />
        <text x="30" y="40" class="tbl-txt-bold" font-size="19">Figure 2  ·  Anti-Correlated See-Saw Hinge Rocking Mechanism (n = 2)</text>
        <text x="30" y="68" class="sec-sub">Unmodified canonical RNA lacks torsional rigidity to sustain simultaneous bipartite locking</text>

        <!-- Two Panels -->
        <g transform="translate(30, 85)">
          <!-- Left Panel: Run 1 -->
          <g transform="translate(0, 0)">
            <rect width="515" height="260" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="20" y="16" width="220" height="30" rx="6" fill="#0B1F33" />
            <text x="130" y="36" font-weight="700" font-size="14.5" fill="#FFFFFF" text-anchor="middle">Production 1 (2.0 ns)</text>

            <!-- Arm 1 Lock -->
            <g transform="translate(90, 130)">
              <circle cx="0" cy="0" r="30" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="7" font-weight="800" font-size="15" fill="#FFFFFF" text-anchor="middle">P557</text>
              <rect x="-70" y="40" width="140" height="28" class="pill-pass" />
              <text x="0" y="59" class="text-pass" text-anchor="middle">Arm 1: 100% Lock</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="257,160 272,130 242,130" fill="#64748B" />
            <line x1="90" y1="130" x2="425" y2="80" stroke="#0B1F33" stroke-width="6" stroke-linecap="round" />

            <!-- Arm 2 Peel -->
            <g transform="translate(425, 80)">
              <polygon points="0,-24 20,-12 20,12 0,24 -20,12 -20,-12" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
              <text x="0" y="6" font-weight="800" font-size="13" fill="#FFFFFF" text-anchor="middle">F573</text>
              <path d="M 0,-32 Q 30,-70 60,-50" fill="none" stroke="#9F2A2A" stroke-width="3.5" stroke-linecap="round" />
              <polygon points="65,-45 60,-60 48,-47" fill="#9F2A2A" />
              <rect x="-70" y="85" width="140" height="28" class="pill-fail" />
              <text x="0" y="104" class="text-fail" text-anchor="middle">Arm 2: Peels (1.1 ns)</text>
            </g>
          </g>

          <!-- Right Panel: Run 2 -->
          <g transform="translate(555, 0)">
            <rect width="515" height="260" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="20" y="16" width="220" height="30" rx="6" fill="#0B1F33" />
            <text x="130" y="36" font-weight="700" font-size="14.5" fill="#FFFFFF" text-anchor="middle">Production 2 (5.0 ns)</text>

            <!-- Arm 1 Slip -->
            <g transform="translate(95, 80)">
              <circle cx="0" cy="0" r="30" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="7" font-weight="800" font-size="15" fill="#FFFFFF" text-anchor="middle">P557</text>
              <path d="M 0,-32 Q -30,-70 -60,-50" fill="none" stroke="#9F2A2A" stroke-width="3.5" stroke-linecap="round" />
              <polygon points="-65,-45 -60,-60 -48,-47" fill="#9F2A2A" />
              <rect x="-70" y="85" width="140" height="28" class="pill-fail" />
              <text x="0" y="104" class="text-fail" text-anchor="middle">Arm 1: Slips (49.1%)</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="260,160 275,130 245,130" fill="#64748B" />
            <line x1="95" y1="80" x2="430" y2="130" stroke="#0B1F33" stroke-width="6" stroke-linecap="round" />

            <!-- Arm 2 Engage -->
            <g transform="translate(430, 130)">
              <polygon points="0,-24 20,-12 20,12 0,24 -20,12 -20,-12" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
              <text x="0" y="6" font-weight="800" font-size="13" fill="#FFFFFF" text-anchor="middle">F573</text>
              <rect x="-70" y="40" width="140" height="28" class="pill-pass" />
              <text x="0" y="59" class="text-pass" text-anchor="middle">Arm 2: 100% Lock</text>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 04: Authoritative ESF-2 Scorecard (y: 2575, h: 2045) -->
  <g transform="translate(1205, 2575)" filter="url(#panelShadow)">
    <rect width="1200" height="2045" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">04</text>
      <text x="75" y="30" class="sec-title">Authoritative ESF-2 Scorecard</text>
      <text x="75" y="62" class="sec-sub">Direct Machine Data from Live JSON Trajectory Records</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Gating results across both explicit-solvent production trajectories:</text>

      <!-- Scorecard Table Card -->
      <g transform="translate(0, 50)">
        <rect width="1130" height="56" class="tbl-header" />
        <text x="20" y="36" class="tbl-head-txt">Physical Gating Metric</text>
        <text x="290" y="36" class="tbl-head-txt">Production 1 (2.0 ns)</text>
        <text x="560" y="36" class="tbl-head-txt">Production 2 (5.0 ns)</text>
        <text x="820" y="36" class="tbl-head-txt">ESF-2 Cutoff</text>
        <text x="960" y="36" class="tbl-head-txt">Evaluation</text>

        <!-- Row 1: Phe573 -->
        <rect y="62" width="1130" height="62" fill="#F8FAFC" />
        <text x="20" y="99" class="tbl-txt-bold">Phe573 Contact Occupancy</text>
        <text x="290" y="99" class="tbl-txt">55.2% (100% early → 0% late)</text>
        <text x="560" y="99" class="tbl-txt-bold">100.0%</text>
        <text x="820" y="99" class="tbl-txt">≥ 50.0%</text>
        <text x="960" y="99" class="text-pass">Pass / Pass</text>

        <!-- Row 2: Pro557 -->
        <rect y="128" width="1130" height="62" fill="#FFFFFF" />
        <text x="20" y="165" class="tbl-txt-bold">Pro557 Contact Occupancy</text>
        <text x="290" y="165" class="tbl-txt-bold">100.0%</text>
        <text x="560" y="165" class="text-fail">49.1% (Slips at ~2.5 ns)</text>
        <text x="820" y="165" class="tbl-txt">≥ 50.0%</text>
        <text x="960" y="165" class="text-fail">FAIL (5 ns)</text>

        <!-- Row 3: Glu558 -->
        <rect y="194" width="1130" height="62" fill="#F8FAFC" />
        <text x="20" y="231" class="tbl-txt-bold">Glu558 Contact Occupancy</text>
        <text x="290" y="231" class="tbl-txt">100.0%</text>
        <text x="560" y="231" class="tbl-txt">95.6%</text>
        <text x="820" y="231" class="tbl-txt">Informational</text>
        <text x="960" y="231" class="tbl-txt">Cooperative</text>

        <!-- Row 4: Core Share -->
        <rect y="260" width="1130" height="62" fill="#FFFFFF" />
        <text x="20" y="297" class="tbl-txt-bold">Core Epitope Specificity Share</text>
        <text x="290" y="297" class="tbl-txt">47.4% (Rest D4 = 52.6%)</text>
        <text x="560" y="297" class="tbl-txt">73.0% (Rest D4 = 27.0%)</text>
        <text x="820" y="297" class="tbl-txt">≥ 40.0%</text>
        <text x="960" y="297" class="text-pass">Pass</text>

        <!-- Row 5: Delta COM -->
        <rect y="326" width="1130" height="68" fill="#FEE2E2" />
        <text x="20" y="367" font-weight="800" font-size="19px" fill="#9F2A2A">Center-of-Mass Drift (ΔCOM)</text>
        <text x="290" y="367" font-weight="800" font-size="19px" fill="#9F2A2A">1.441 nm (2.9× cutoff)</text>
        <text x="560" y="367" font-weight="800" font-size="19px" fill="#9F2A2A">1.256 nm (2.5× cutoff)</text>
        <text x="820" y="367" class="tbl-txt">≤ 0.50 nm</text>
        <text x="960" y="367" font-weight="800" font-size="19px" fill="#9F2A2A">FAIL BOTH</text>

        <!-- Row 6: Loop Collapse -->
        <rect y="398" width="1130" height="62" fill="#FFFFFF" />
        <text x="20" y="435" class="tbl-txt-bold">Loop 573–576 Pocket Collapse</text>
        <text x="290" y="435" class="text-fail">TRUE (Collapse)</text>
        <text x="560" y="435" class="tbl-txt">FALSE</text>
        <text x="820" y="435" class="tbl-txt">Must be FALSE</text>
        <text x="960" y="435" class="text-fail">FAIL (2 ns)</text>

        <!-- Row 7: Overall Verdict Banner -->
        <rect y="466" width="1130" height="74" rx="14" fill="#9F2A2A" />
        <text x="20" y="511" font-weight="800" font-size="19.5" fill="#FFFFFF">OVERALL ESF-2 VERDICT</text>
        <text x="290" y="511" font-weight="800" font-size="19" fill="#FEE2E2">REJECT (Rules 4, 5)</text>
        <text x="560" y="511" font-weight="800" font-size="19" fill="#FEE2E2">REJECT (Rules 2, 4)</text>
        <text x="820" y="511" font-weight="700" font-size="17" fill="#FFFFFF">All 5 Must Pass</text>
        <text x="960" y="511" font-weight="900" font-size="18" fill="#FFFFFF">UNANIMOUS REJECT</text>
      </g>

      <!-- Rich Biophysical Mechanism Panel -->
      <g transform="translate(0, 620)">
        <rect width="1130" height="420" class="inner-card" fill="#F8FAFC" />
        <text x="30" y="45" class="body-bold" font-size="22" fill="#0B1F33">Biophysical Failure Mechanism &amp; Diagnostic:</text>
        
        <g transform="translate(30, 75)">
          <rect width="1070" height="90" rx="12" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5" />
          <text x="20" y="32" font-weight="700" font-size="18" fill="#1E40AF">1. Polar Anchor Persistence (Arm 1 · Pro557/Glu558):</text>
          <text x="20" y="64" class="body-p" font-size="17">Forms robust electrostatic &amp; hydrogen bonding networks with basic residues (Lys569, His542, Arg577).</text>
        </g>

        <g transform="translate(30, 185)">
          <rect width="1070" height="90" rx="12" fill="#FFF7ED" stroke="#FED7AA" stroke-width="1.5" />
          <text x="20" y="32" font-weight="700" font-size="18" fill="#9A3412">2. Hydrophobic Delamination (Arm 2 · Phe573):</text>
          <text x="20" y="64" class="body-p" font-size="17">Unmodified canonical RNA lacks non-polar aromatic groups, causing rapid water penetration and peeling.</text>
        </g>

        <g transform="translate(30, 295)">
          <rect width="1070" height="95" rx="12" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5" />
          <text x="20" y="34" font-weight="700" font-size="18" fill="#991B1B">3. Center-of-Mass Migration &amp; Early Gating:</text>
          <text x="20" y="66" class="body-p" font-size="17">Centroid drift (&gt;1.2 nm) triggers ESF-2 Rule 4, preventing false-positive advancement to costly wet-lab assays.</text>
        </g>
      </g>
    </g>
  </g>


  <!-- ================= COLUMN 3 (Right: x 2440, width 1105) ================= -->

  <!-- CARD 05: Solvation Energetics (y: 565, h: 1250) -->
  <g transform="translate(2440, 565)" filter="url(#panelShadow)">
    <rect width="1105" height="1250" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">05</text>
      <text x="75" y="30" class="sec-title">Solvation Energetics</text>
      <text x="75" y="62" class="sec-sub">End-State Free Energy Analysis (gmx_MMPBSA)</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Evaluated across trajectory frames 101–201 of the 2.0 ns run (the uncoupled window). Single trajectory without conformational entropy:</text>

      <!-- Stat Box 1: MM-GBSA -->
      <g transform="translate(0, 65)">
        <rect width="1035" height="165" rx="16" fill="#E6F6F4" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="22" width="170" height="32" rx="6" fill="#0F5C56" />
        <text x="110" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">MM-GBSA (igb = 8)</text>
        
        <text x="25" y="102" font-weight="900" font-size="40" fill="#0B1F33">−0.15 ± 1.15 <tspan font-size="24" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="142" font-size="16.5" font-weight="600" fill="#0F5C56">Near-neutral energetic baseline  ·  Confidence interval spans zero</text>
      </g>

      <!-- Stat Box 2: MM-PBSA -->
      <g transform="translate(0, 255)">
        <rect width="1035" height="165" rx="16" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="22" width="170" height="32" rx="6" fill="#9F2A2A" />
        <text x="110" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">MM-PBSA (PB)</text>
        
        <text x="25" y="102" font-weight="900" font-size="40" fill="#9F2A2A">+11.98 ± 3.02 <tspan font-size="24" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="142" font-size="16.5" font-weight="600" fill="#9F2A2A">Thermodynamically unfavorable in finite-difference continuum solvent</text>
      </g>

      <g transform="translate(0, 455)">
        <text x="0" y="25" class="body-p">Per-residue decomposition confirms that unmodified nucleobases</text>
        <text x="0" y="60" class="body-p">provide near-zero binding energy at Phe573 (<tspan class="body-bold">−0.004 ± 5.0 kcal/mol</tspan>).</text>
        <text x="0" y="95" class="body-p">Nanomolar binding requires ~−12 kcal/mol. <tspan font-weight="800" fill="#9F2A2A">We do not have that.</tspan></text>
      </g>
    </g>
  </g>


  <!-- CARD 06: What We Will Say (y: 1845, h: 1400) -->
  <g transform="translate(2440, 1845)" filter="url(#panelShadow)">
    <rect width="1105" height="1400" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">06</text>
      <text x="75" y="30" class="sec-title">What We Will Say</text>
      <text x="75" y="62" class="sec-sub">Rigorous &amp; Defensible Conference Talking Points</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- 5 Bullet Cards -->
      <g transform="translate(0, 10)">
        <!-- Bullet 1 -->
        <g transform="translate(0, 0)">
          <rect width="1035" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Static docking scores (−364.66) can be highly misleading false positives.</text>
        </g>

        <!-- Bullet 2 -->
        <g transform="translate(0, 82)">
          <rect width="1035" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">ESF-2 successfully rejected this candidate twice (ΔCOM &gt; 1.2 nm both runs).</text>
        </g>

        <!-- Bullet 3 -->
        <g transform="translate(0, 164)">
          <rect width="1035" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Unmodified canonical RNA cannot concurrently stabilize both epitope patches.</text>
        </g>

        <!-- Bullet 4 -->
        <g transform="translate(0, 246)">
          <rect width="1035" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">5-NapdU SOMAmers are a rational future design hypothesis, not simulated data.</text>
        </g>

        <!-- Bullet 5 -->
        <g transform="translate(0, 328)">
          <rect width="1035" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Zero experimental overreach: No SPR, no BLI, no Fab competition claimed.</text>
        </g>
      </g>

      <!-- Navy One-Sentence Summary Card -->
      <g transform="translate(0, 430)">
        <rect width="1035" height="250" rx="18" fill="#0B1F33" stroke="#1E3A5F" stroke-width="2.5" />
        <rect x="30" y="25" width="170" height="32" rx="6" fill="#C4A35A" />
        <text x="115" y="47" font-weight="800" font-size="15" fill="#0B1F33" text-anchor="middle">ONE-SENTENCE PITCH</text>

        <text x="30" y="105" font-size="25" font-weight="700" fill="#FFFFFF">"A 46-nt unmodified RNA aimed at the</text>
        <text x="30" y="145" font-size="25" font-weight="700" fill="#FFFFFF">Trastuzumab cleft was rejected by ESF-2 in</text>
        <text x="30" y="185" font-size="25" font-weight="700" fill="#FFFFFF">two explicit MD runs;</text>
        <text x="30" y="225" font-size="26" font-weight="800" fill="#38BDF8">the physical filter is the deliverable."</text>
      </g>
    </g>
  </g>


  <!-- CARD 07: Methodological Caveats & Prior Art (y: 3275, h: 1345) -->
  <g transform="translate(2440, 3275)" filter="url(#panelShadow)">
    <rect width="1105" height="1345" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="38" rx="4" fill="#0F5C56" />
      <text x="22" y="30" class="sec-num">07</text>
      <text x="75" y="30" class="sec-title">Caveats &amp; Prior Art</text>
      <text x="75" y="62" class="sec-sub">Scientific Transparency for Referees &amp; Judges</text>
    </g>

    <g transform="translate(35, 130)">
      <g transform="translate(0, 10)">
        <text x="0" y="25" class="body-p">• <tspan class="body-bold">Sampling Scale:</tspan> n = 2 independent runs from same NPT equilibration.</text>
        <text x="0" y="62" class="body-p">• <tspan class="body-bold">Generous Cutoff:</tspan> 4.5 Å binary contact threshold includes hydrogen atoms.</text>
        <text x="0" y="99" class="body-p">• <tspan class="body-bold">MM-PBSA Window:</tspan> Calculated over frames 101–201 (uncoupled phase).</text>
        <text x="0" y="136" class="body-p">• <tspan class="body-bold">Literature Audit:</tspan> HB5 targeted a Domain IV peptide (residues 606–625),</text>
        <text x="0" y="168" class="body-p">  not the Pro557/Phe573 cleft. Katsuba et al. (2025) previously ran ~600 ns MD.</text>
      </g>

      <!-- Forbidden Slogans Warning Card -->
      <g transform="translate(0, 220)">
        <rect width="1035" height="200" rx="16" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="22" width="240" height="32" rx="6" fill="#9F2A2A" />
        <text x="145" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">STRICT EDITORIAL DISCIPLINE</text>
        
        <text x="25" y="95" font-weight="800" font-size="18.5px" fill="#9F2A2A">Do not claim: "First epitope aptamer" · "Nanomolar lead"</text>
        <text x="25" y="130" font-weight="800" font-size="18.5px" fill="#9F2A2A">· "Trastuzumab blockade" · "100% dual-hotspot lock" · "NUPACK 4.0".</text>
        <text x="25" y="168" font-size="16.5px" font-weight="600" fill="#7F1D1D">The scientific value lies in honest negative gating and mechanistic failure diagnosis.</text>
      </g>
    </g>
  </g>


  <!-- ================= FOOTER SECTION (y: 4650 to 4750) ================= -->
  <g class="card-shadow">
    <rect x="55" y="4650" width="3490" height="95" rx="16" fill="#0B1F33" stroke="#1E3A5F" stroke-width="1.5" />
    <text x="100" y="4708" font-size="17" font-weight="600" fill="#FFFFFF">Direct Machine Data from Live ESF-2 JSONs  ·  Contact Cutoff: 4.5 Å  ·  HDOCK Score: −364.66 (Model 9)  ·  Dual MM-GBSA / PB Reporting</text>
    <text x="3500" y="4708" font-size="17" font-weight="700" fill="#E5C378" text-anchor="end">36 × 48 in Portrait  ·  NGIDD 2026 Poster Presentation  ·  NIT Raipur</text>
  </g>

</svg>
"""

out_svg = PACK_DIR / "NGIDD_2026_ESF2_POSTER.svg"
out_svg.write_text(svg)
print(f"Rendered SVG: {out_svg} ({out_svg.stat().st_size / 1024:.1f} KB)")

out_pdf = PACK_DIR / "NGIDD_2026_ESF2_POSTER.pdf"
out_png = PACK_DIR / "NGIDD_2026_ESF2_POSTER.png"

print("Exporting PNG Preview at 72 DPI...")
cairosvg.svg2png(url=str(out_svg), write_to=str(out_png), dpi=72)
print(f"Exported PNG: {out_png}")

print("Exporting Print-Ready PDF...")
cairosvg.svg2pdf(url=str(out_svg), write_to=str(out_pdf))
print(f"Exported PDF: {out_pdf}")
print("SUCCESS!")
