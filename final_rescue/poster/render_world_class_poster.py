#!/usr/bin/env python3
"""Render a stunning, world-class scientific poster for NGIDD 2026."""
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

svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 3600 4800" width="36in" height="48in">
  <defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap');

      * {{ font-family: 'Plus Jakarta Sans', 'DejaVu Sans', 'Liberation Sans', sans-serif; }}
      .mono {{ font-family: 'JetBrains Mono', monospace; }}

      .poster-title {{ font-weight: 800; fill: #FFFFFF; letter-spacing: -0.5px; }}
      .kicker {{ font-weight: 700; fill: #E5C378; letter-spacing: 2px; text-transform: uppercase; }}
      .header-meta {{ fill: #D1D9E0; font-weight: 500; }}
      
      .sec-title {{ font-weight: 800; font-size: 32px; fill: #0B1F33; letter-spacing: -0.3px; }}
      .sec-num {{ font-weight: 800; font-size: 32px; fill: #0F5C56; }}
      
      .body-p {{ font-size: 19px; fill: #1E293B; line-height: 1.45; font-weight: 400; }}
      .body-bold {{ font-weight: 700; fill: #0F172A; }}
      .mute {{ font-size: 15.5px; fill: #64748B; font-weight: 500; }}
      .caption {{ font-size: 14.5px; font-style: italic; fill: #64748B; font-weight: 400; }}
      
      .card-shadow {{ filter: drop-shadow(0px 8px 24px rgba(15, 23, 42, 0.06)); }}
      .card-bg {{ fill: #FFFFFF; stroke: #E2E8F0; stroke-width: 2px; rx: 20px; }}
      .inner-card {{ fill: #F8FAFC; stroke: #E2E8F0; stroke-width: 1.5px; rx: 14px; }}
      
      .pill-pass {{ fill: #E6F4EA; stroke: #0F5C56; stroke-width: 1.5px; rx: 8px; }}
      .pill-fail {{ fill: #FCE8E6; stroke: #9F2A2A; stroke-width: 1.5px; rx: 8px; }}
      .text-pass {{ font-weight: 700; fill: #0F5C56; font-size: 15px; }}
      .text-fail {{ font-weight: 700; fill: #9F2A2A; font-size: 15px; }}
      
      .tbl-header {{ fill: #0B1F33; rx: 8px; }}
      .tbl-head-txt {{ font-weight: 700; font-size: 16px; fill: #FFFFFF; }}
      .tbl-row-alt {{ fill: #F8FAFC; }}
      .tbl-txt {{ font-size: 16px; fill: #334155; }}
      .tbl-txt-bold {{ font-weight: 700; font-size: 16px; fill: #0F172A; }}
    </style>

    <!-- Linear Gradients -->
    <linearGradient id="headerGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#071320" />
      <stop offset="60%" stop-color="#0B1F33" />
      <stop offset="100%" stop-color="#112D4A" />
    </linearGradient>

    <linearGradient id="rejectBadgeGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#B91C1C" />
      <stop offset="50%" stop-color="#9F2A2A" />
      <stop offset="100%" stop-color="#7F1D1D" />
    </linearGradient>

    <linearGradient id="tealBoxGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#E6F6F4" />
      <stop offset="100%" stop-color="#D0EBE7" />
    </linearGradient>

    <linearGradient id="proteinGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#EEF2F6" />
      <stop offset="100%" stop-color="#DCE4EC" />
    </linearGradient>

    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FFFFFF" />
      <stop offset="100%" stop-color="#FAFAFA" />
    </linearGradient>

    <!-- Filters -->
    <filter id="badgeShadow" x="-10%" y="-10%" width="125%" height="125%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#7F1D1D" flood-opacity="0.35" />
    </filter>
    
    <filter id="panelShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#0F172A" flood-opacity="0.04" />
    </filter>
  </defs>

  <!-- ================= CANVAS BACKGROUND ================= -->
  <rect x="0" y="0" width="3600" height="4800" fill="#F4EFE6" />

  <!-- ================= HEADER SECTION (y: 50 to 540) ================= -->
  <g class="card-shadow">
    <rect x="55" y="55" width="3490" height="485" rx="24" fill="url(#headerGrad)" stroke="#1E3A5F" stroke-width="1.5" />
    <!-- Gold Accent Line -->
    <rect x="55" y="536" width="3490" height="4" fill="#C4A35A" />
  </g>

  <!-- Header Left Content -->
  <g transform="translate(100, 95)">
    <!-- Kicker Badge -->
    <rect x="0" y="0" width="760" height="36" rx="8" fill="#162E48" />
    <text x="18" y="24" class="kicker" font-size="16">NGIDD 2026  ·  NIT Raipur  ·  Next-Gen Drug Discovery</text>

    <!-- Main Poster Title -->
    <text x="0" y="105" class="poster-title" font-size="74">Early Stability Filtering for Computational RNA</text>
    <text x="0" y="185" class="poster-title" font-size="74">Aptamer Design Against HER2 Domain IV</text>

    <!-- Subtitle & Meta -->
    <g transform="translate(0, 240)">
      <rect x="0" y="0" width="1180" height="42" rx="8" fill="#0E233A" />
      <circle cx="20" cy="21" r="6" fill="#38BDF8" />
      <text x="36" y="27" class="header-meta" font-size="17">Lead Model: <tspan font-weight="700" fill="#FFFFFF">resc_chimera_kissing_seq20 (46-nt RNA)</tspan>  ·  Receptor: <tspan font-weight="700" fill="#FFFFFF">HER2 Extracellular Domain IV (PDB 1N8Z)</tspan></text>
      
      <text x="0" y="78" class="header-meta" font-size="18.5">Simulations: <tspan fill="#F1F5F9" font-weight="600">CHARMM36m / TIP3P Explicit Solvent / 150 mM NaCl / RTX 5060 GPU</tspan></text>
      <text x="0" y="112" font-size="20" font-weight="700" fill="#FFFFFF">Sudheesh and Team <tspan font-size="16" font-weight="400" fill="#94A3B8">· National Institute of Technology (NIT) Raipur</tspan></text>
    </g>
  </g>

  <!-- Header Right REJECT Badge -->
  <g transform="translate(2820, 100)" filter="url(#badgeShadow)">
    <rect width="680" height="380" rx="20" fill="url(#rejectBadgeGrad)" stroke="#F87171" stroke-width="2" />
    <rect x="25" y="25" width="630" height="330" rx="14" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="8,6" opacity="0.4" />
    
    <text x="340" y="75" font-weight="800" font-size="18" fill="#FEE2E2" text-anchor="middle" letter-spacing="2px">ESF-2 GATING VERDICT</text>
    <text x="340" y="205" font-weight="900" font-size="94" fill="#FFFFFF" text-anchor="middle" letter-spacing="3px">REJECT</text>
    
    <rect x="70" y="245" width="540" height="42" rx="8" fill="#7F1D1D" opacity="0.9" />
    <text x="340" y="272" font-weight="700" font-size="16.5" fill="#FEE2E2" text-anchor="middle">NEGATIVE FILTER VALIDATION</text>
    <text x="340" y="325" font-size="15" fill="#FECACA" text-anchor="middle">Unanimous Rejection Across Both Production Runs</text>
  </g>


  <!-- ================= COLUMN 1 (Left: x 55, width 1115) ================= -->

  <!-- CARD 1A: 1 · The Biophysical Challenge (y: 565, h: 1960) -->
  <g transform="translate(55, 565)" filter="url(#panelShadow)">
    <rect width="1115" height="1960" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">01</text>
      <text x="75" y="28" class="sec-title">The Target Challenge</text>
      <text x="75" y="58" class="mute">HER2 Domain IV Bipartite Trastuzumab Epitope</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- Paragraph 1 -->
      <text x="0" y="25" class="body-p">Monoclonal antibody <tspan class="body-bold">Trastuzumab (Herceptin)</tspan> binds a complex bipartite</text>
      <text x="0" y="55" class="body-p">surface cleft on HER2 Extracellular Domain IV (PDB <tspan class="body-bold">1N8Z</tspan>). To copy this</text>
      <text x="0" y="85" class="body-p">binding interface, an artificial RNA aptamer must simultaneously engage</text>
      <text x="0" y="115" class="body-p">both <tspan class="body-bold" fill="#0F4C81">Pro557 / Glu558</tspan> (polar) and <tspan class="body-bold" fill="#C2410C">Phe573</tspan> (aromatic) in liquid water.</text>

      <!-- Geometry Table Card -->
      <g transform="translate(0, 150)">
        <rect width="1045" height="42" class="tbl-header" />
        <text x="25" y="27" class="tbl-head-txt">PDB 1N8Z Crystal Reference</text>
        <text x="560" y="27" class="tbl-head-txt">Distance</text>
        <text x="780" y="27" class="tbl-head-txt">Structural Role</text>

        <!-- Row 1 -->
        <rect y="46" width="1045" height="44" fill="#F8FAFC" />
        <circle cx="35" cy="68" r="8" fill="#0F4C81" />
        <text x="55" y="73" class="tbl-txt-bold">Pro557 Cα ─── Phe573 Cα</text>
        <text x="560" y="73" font-weight="800" font-size="18px" fill="#0F5C56">11.75 Å</text>
        <text x="780" y="73" class="tbl-txt">Primary Bipartite Span</text>

        <!-- Row 2 -->
        <rect y="92" width="1045" height="44" fill="#FFFFFF" />
        <circle cx="35" cy="114" r="8" fill="#0F4C81" />
        <text x="55" y="119" class="tbl-txt-bold">Glu558 Cα ─── Phe573 Cα</text>
        <text x="560" y="119" font-weight="800" font-size="18px" fill="#0F5C56">8.16 Å</text>
        <text x="780" y="119" class="tbl-txt">Polar-to-Aromatic Core</text>

        <!-- Row 3 -->
        <rect y="138" width="1045" height="44" fill="#F8FAFC" />
        <circle cx="35" cy="160" r="8" fill="#64748B" />
        <text x="55" y="165" class="tbl-txt-bold">Pro557 Cα ─── Ala576 Cα</text>
        <text x="560" y="165" font-weight="700" font-size="17px" fill="#64748B">15.86 Å</text>
        <text x="780" y="165" class="tbl-txt">Full Flanking Loop Face</text>
      </g>

      <text x="0" y="375" class="caption">Note: The historical "15.6 Å gap" represents the full Pro557–Ala576 loop face, not Pro557–Phe573.</text>

      <!-- Paragraph 2 -->
      <g transform="translate(0, 405)">
        <text x="0" y="25" class="body-p">Standard 28-nt single hairpins repeatedly failed by slipping off <tspan class="body-bold" fill="#C2410C">Phe573</tspan>.</text>
        <text x="0" y="55" class="body-p">We engineered a <tspan class="body-bold">46-nt multi-arm kissing-dimer chimera</tspan> using 3D inverse</text>
        <text x="0" y="85" class="body-p">folding (gRNAde) and rigid docking (HDOCKlite) to bridge both sites.</text>
      </g>

      <!-- Key Claim Card -->
      <g transform="translate(0, 525)">
        <rect width="1045" height="175" rx="14" fill="url(#tealBoxGrad)" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="20" width="170" height="30" rx="6" fill="#0F5C56" />
        <text x="110" y="41" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">CORE CONTRIBUTION</text>
        
        <text x="25" y="85" font-size="20" font-weight="700" fill="#064E3B">A 2–5 ns explicit-solvent filter (ESF-2) rejects rigid-docking</text>
        <text x="25" y="115" font-size="20" font-weight="700" fill="#064E3B">false positives before costly simulations or wet-lab assays.</text>
        <text x="25" y="148" font-size="18.5" font-weight="800" fill="#9F2A2A">The physical gating filter is the deliverable — not a binder.</text>
      </g>

      <!-- Figure A: High-Impact Cleft Illustration -->
      <g transform="translate(0, 725)">
        <rect width="1045" height="710" class="inner-card" />
        <text x="30" y="40" class="tbl-txt-bold" font-size="18">Figure 1  ·  HER2 Domain IV Bipartite Cleft Architecture (PDB 1N8Z)</text>
        <text x="30" y="65" class="mute">Spatial separation of polar anchor from hydrophobic aromatic target</text>

        <!-- Graphic Container -->
        <g transform="translate(30, 85)">
          <!-- Protein Surface Mesh Contour -->
          <path d="M 40,460 C 140,320 220,440 380,360 C 520,290 640,430 800,340 C 890,290 940,380 980,470 L 980,530 L 40,530 Z" fill="url(#proteinGrad)" stroke="#94A3B8" stroke-width="2.5" />
          
          <!-- Secondary Structure Contours (Ribbon Hints) -->
          <path d="M 80,480 Q 200,400 320,450" fill="none" stroke="#CBD5E1" stroke-width="8" stroke-linecap="round" />
          <path d="M 420,430 Q 560,370 700,420" fill="none" stroke="#CBD5E1" stroke-width="8" stroke-linecap="round" />
          <text x="80" y="515" font-size="15" font-weight="600" fill="#64748B">HER2 Domain IV Backbone Surface (PDB 1N8Z)</text>

          <!-- Hotspot 1: Polar Anchor (Pro557 & Glu558) -->
          <g transform="translate(240, 310)">
            <circle cx="0" cy="0" r="48" fill="#DBEAFE" stroke="#3B82F6" stroke-width="2" opacity="0.6" />
            <circle cx="-15" cy="5" r="28" fill="#0F4C81" stroke="#FFFFFF" stroke-width="3" />
            <text x="-15" y="11" font-weight="800" font-size="15" fill="#FFFFFF" text-anchor="middle">P557</text>
            
            <circle cx="32" cy="-12" r="24" fill="#1D4ED8" stroke="#FFFFFF" stroke-width="3" />
            <text x="32" y="-6" font-weight="800" font-size="13" fill="#FFFFFF" text-anchor="middle">E558</text>

            <rect x="-85" y="-75" width="170" height="34" rx="8" fill="#0F4C81" />
            <text x="0" y="-53" font-weight="700" font-size="14.5" fill="#FFFFFF" text-anchor="middle">Polar Anchor Site</text>
            <text x="0" y="70" class="mute" font-size="13.5" text-anchor="middle">H-Bond / Polar Network</text>
          </g>

          <!-- Hotspot 2: Aromatic Pocket (Phe573 & Ala576) -->
          <g transform="translate(740, 290)">
            <circle cx="0" cy="0" r="54" fill="#FFEDD5" stroke="#FB923C" stroke-width="2" opacity="0.6" />
            <!-- Benzene / Aromatic Ring Glyph -->
            <polygon points="0,-32 28,-16 28,16 0,32 -28,16 -28,-16" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
            <circle cx="0" cy="0" r="14" fill="none" stroke="#FFFFFF" stroke-width="2" />
            <text x="0" y="6" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">F573</text>

            <circle cx="58" cy="22" r="20" fill="#94A3B8" stroke="#FFFFFF" stroke-width="2.5" />
            <text x="58" y="27" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle">A576</text>

            <rect x="-85" y="-80" width="170" height="34" rx="8" fill="#C2410C" />
            <text x="0" y="-58" font-weight="700" font-size="14.5" fill="#FFFFFF" text-anchor="middle">Aromatic Pocket</text>
            <text x="0" y="75" class="mute" font-size="13.5" text-anchor="middle">Hydrophobic Patch</text>
          </g>

          <!-- Primary Dimension Span: 11.75 A -->
          <g transform="translate(0, 110)">
            <line x1="225" y1="50" x2="740" y2="50" stroke="#0B1F33" stroke-width="3.5" />
            <!-- Vertical End Ticks -->
            <line x1="225" y1="35" x2="225" y2="245" stroke="#0B1F33" stroke-width="2" stroke-dasharray="5,4" />
            <line x1="740" y1="35" x2="740" y2="235" stroke="#0B1F33" stroke-width="2" stroke-dasharray="5,4" />
            
            <rect x="420" y="25" width="135" height="48" rx="10" fill="#0B1F33" />
            <text x="487" y="56" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">11.75 Å</text>
            <text x="487" y="95" font-weight="700" font-size="14" fill="#0F5C56" text-anchor="middle">Bipartite Epitope Span</text>
          </g>

          <!-- Flanking Loop Dimension: 15.86 A -->
          <g transform="translate(0, 20)">
            <line x1="225" y1="30" x2="798" y2="30" stroke="#94A3B8" stroke-width="2" stroke-dasharray="6,4" />
            <line x1="798" y1="20" x2="798" y2="290" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4,4" />
            <rect x="450" y="10" width="170" height="34" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
            <text x="535" y="33" font-weight="700" font-size="14" fill="#475569" text-anchor="middle">15.86 Å (Loop 573–576)</text>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 1B: 2 · Generative Funnel & ESF-2 Filter (y: 2555, h: 2060) -->
  <g transform="translate(55, 2555)" filter="url(#panelShadow)">
    <rect width="1115" height="2060" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">02</text>
      <text x="75" y="28" class="sec-title">Generative Funnel &amp; ESF-2</text>
      <text x="75" y="58" class="mute">From 3D Inverse Folding to Explicit-Solvent Gating</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- Funnel Overview -->
      <text x="0" y="25" class="body-p">Pipeline conditioned strictly on atomic coordinates and physical screening:</text>

      <!-- 6-Stage Modern Workflow Cards -->
      <g transform="translate(0, 50)">
        <!-- Step 1 -->
        <g transform="translate(0, 0)">
          <rect width="505" height="85" class="inner-card" />
          <circle cx="45" cy="42" r="22" fill="#0F5C56" />
          <text x="45" y="49" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">1</text>
          <text x="85" y="36" class="tbl-txt-bold">gRNAde 3D Inverse Folding</text>
          <text x="85" y="62" class="mute">Genuine 3D backbone coords (PDB 1BAU)</text>
        </g>

        <!-- Step 2 -->
        <g transform="translate(535, 0)">
          <rect width="510" height="85" class="inner-card" />
          <circle cx="45" cy="42" r="22" fill="#0F5C56" />
          <text x="45" y="49" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">2</text>
          <text x="85" y="36" class="tbl-txt-bold">ViennaRNA 2D Thermodynamic Gate</text>
          <text x="85" y="62" class="mute">MFE &lt; −10 kcal/mol, Ensemble Defect ≤ 0.18</text>
        </g>

        <!-- Step 3 -->
        <g transform="translate(0, 100)">
          <rect width="505" height="85" rx="14" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5" />
          <circle cx="45" cy="42" r="22" fill="#D97706" />
          <text x="45" y="49" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">3</text>
          <text x="85" y="36" class="tbl-txt-bold" fill="#92400E">RhoFold 3D Prediction</text>
          <text x="85" y="62" font-size="14.5" fill="#B45309" font-weight="600">Lead pLDDT 0.38 / RMSD 18.7 Å (Bypassed)</text>
        </g>

        <!-- Step 4 -->
        <g transform="translate(535, 100)">
          <rect width="510" height="85" class="inner-card" />
          <circle cx="45" cy="42" r="22" fill="#0F5C56" />
          <text x="45" y="49" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">4</text>
          <text x="85" y="36" class="tbl-txt-bold">HDOCKlite Rigid Docking</text>
          <text x="85" y="62" class="mute">Score −364.66 (Model 9, Rest 40 &gt; Core 29)</text>
        </g>

        <!-- Step 5 -->
        <g transform="translate(0, 200)">
          <rect width="505" height="90" class="inner-card" />
          <circle cx="45" cy="45" r="22" fill="#0F4C81" />
          <text x="45" y="52" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">5</text>
          <text x="85" y="38" class="tbl-txt-bold">Explicit-Solvent MD (GPU)</text>
          <text x="85" y="65" class="mute">2.0 ns &amp; 5.0 ns runs in 150 mM NaCl</text>
        </g>

        <!-- Step 6 (REJECT) -->
        <g transform="translate(535, 200)">
          <rect width="510" height="90" rx="14" fill="#FEE2E2" stroke="#EF4444" stroke-width="2" />
          <circle cx="45" cy="45" r="22" fill="#9F2A2A" />
          <text x="45" y="52" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">6</text>
          <text x="85" y="38" font-weight="800" font-size="17" fill="#9F2A2A">ESF-2 Physical Filter</text>
          <text x="85" y="65" font-weight="700" font-size="15" fill="#7F1D1D">UNANIMOUS REJECT (Rules 2, 4, 5)</text>
        </g>
      </g>

      <!-- Rules Definition Table -->
      <g transform="translate(0, 375)">
        <text x="0" y="25" class="sec-title" font-size="22">Early Stability Filter (ESF-2) 5-Rule Gate</text>
        <text x="0" y="52" class="mute">A candidate is immediately REJECTED if any single physical rule is triggered:</text>

        <g transform="translate(0, 70)">
          <rect width="1045" height="42" class="tbl-header" />
          <text x="25" y="27" class="tbl-head-txt">Rule #</text>
          <text x="140" y="27" class="tbl-head-txt">Physical Gating Metric</text>
          <text x="680" y="27" class="tbl-head-txt">Rejection Threshold</text>
          <text x="880" y="27" class="tbl-head-txt">Failure Mode</text>

          <!-- Rule 1 -->
          <rect y="46" width="1045" height="44" fill="#F8FAFC" />
          <text x="25" y="73" class="tbl-txt-bold">Rule 1</text>
          <text x="140" y="73" class="tbl-txt">Phe573 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="680" y="73" class="text-fail">&lt; 50.0% of frames</text>
          <text x="880" y="73" class="tbl-txt">Arm 2 Peeling</text>

          <!-- Rule 2 -->
          <rect y="92" width="1045" height="44" fill="#FFFFFF" />
          <text x="25" y="119" class="tbl-txt-bold">Rule 2</text>
          <text x="140" y="119" class="tbl-txt">Pro557 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="680" y="119" class="text-fail">&lt; 50.0% of frames</text>
          <text x="880" y="119" class="tbl-txt">Arm 1 Slipping</text>

          <!-- Rule 3 -->
          <rect y="138" width="1045" height="44" fill="#F8FAFC" />
          <text x="25" y="165" class="tbl-txt-bold">Rule 3</text>
          <text x="140" y="165" class="tbl-txt">Core Epitope Specificity Share</text>
          <text x="680" y="165" class="text-fail">&lt; 40.0% of total contacts</text>
          <text x="880" y="165" class="tbl-txt">Off-Target Slide</text>

          <!-- Rule 4 -->
          <rect y="184" width="1045" height="44" fill="#FFFFFF" />
          <text x="25" y="211" class="tbl-txt-bold">Rule 4</text>
          <text x="140" y="211" class="tbl-txt">Center-of-Mass Drift (ΔCOM)</text>
          <text x="680" y="211" class="text-fail">&gt; 0.50 nm from t0</text>
          <text x="880" y="211" class="tbl-txt">Centroid Migration</text>

          <!-- Rule 5 -->
          <rect y="230" width="1045" height="44" fill="#F8FAFC" />
          <text x="25" y="257" class="tbl-txt-bold">Rule 5</text>
          <text x="140" y="257" class="tbl-txt">Loop 573–576 Pocket Collapse</text>
          <text x="680" y="257" class="text-fail">TRUE (Collapse)</text>
          <text x="880" y="257" class="tbl-txt">Aromatic Delamination</text>
        </g>
      </g>

      <!-- Explanatory Caveat Card -->
      <g transform="translate(0, 770)">
        <rect width="1045" height="170" class="inner-card" fill="#F8FAFC" />
        <text x="25" y="34" class="mute" font-size="15.5">Occupancy Definition: Frames exhibiting ≥1 heavy-atom contact at <tspan font-weight="700" fill="#0B1F33">4.5 Å</tspan> (inclusive of H).</text>
        <text x="25" y="65" class="mute" font-size="15.5">The 2.0 ns and 5.0 ns simulations are <tspan font-weight="700" fill="#0B1F33">two separate production runs</tspan> launched from the same NPT state</text>
        <text x="25" y="96" class="mute" font-size="15.5">with distinct non-bonded parameterizations (rvdw 0.9 vs 1.0 nm). They are not one continuous movie.</text>
        <text x="25" y="127" class="mute" font-size="15.5">MD simulated standard canonical unmodified RNA (A, C, G, U). NUPACK 4.0 was not executed.</text>
      </g>
    </g>
  </g>


  <!-- ================= COLUMN 2 (Center: x 1205, width 1200) ================= -->

  <!-- CARD 2A: 3 · Two Productions, One Verdict (y: 565, h: 2600) -->
  <g transform="translate(1205, 565)" filter="url(#panelShadow)">
    <rect width="1200" height="2600" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">03</text>
      <text x="75" y="28" class="sec-title">Two Productions, One Verdict</text>
      <text x="75" y="58" class="mute">Explicit-Solvent Molecular Dynamics &amp; Anti-Correlated Peeling</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- Narrative -->
      <text x="0" y="25" class="body-p">Production 1 anchors to <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> and peels from <tspan class="body-bold" fill="#C2410C">Phe573</tspan> after ~1.1 ns. Production 2 engages</text>
      <text x="0" y="55" class="body-p"><tspan class="body-bold" fill="#C2410C">Phe573</tspan> but uncouples from <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> after ~2.5 ns. Center-of-mass drift exceeds the 0.50 nm gate in both.</text>

      <!-- Central Money Plot Container (High-Impact Hero) -->
      <g transform="translate(0, 85)">
        <rect width="1130" height="1350" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
        <image href="data:image/png;base64,{occ_png_b64}" x="15" y="15" width="1100" height="1320" preserveAspectRatio="xMidYMid meet" />
      </g>

      <!-- Plot Caption Card -->
      <g transform="translate(0, 1465)">
        <rect width="1130" height="110" class="inner-card" fill="#F1F5F9" />
        <text x="25" y="32" class="caption" font-size="15">Rolling contact occupancy (0.20 ns window, 4.5 Å cutoff) and complex center-of-mass drift (ΔCOM).</text>
        <text x="25" y="58" class="caption" font-size="15">Source JSONs: <tspan font-family="monospace">final_rescue/esf2/..._esf2.json</tspan> (2 ns) and <tspan font-family="monospace">esf2_5ns/..._5ns_esf2.json</tspan> (5 ns).</text>
        <text x="25" y="84" class="caption" font-size="15">Orthogonal MDTraj analysis: Initial interface SASA <tspan font-weight="700">2,059.7 Å² → 0.0 Å²</tspan> (complete delamination at 2.0 ns).</text>
      </g>

      <!-- Figure 3: See-Saw Hinge Rocking Mechanism -->
      <g transform="translate(0, 1605)">
        <rect width="1130" height="420" class="inner-card" />
        <text x="30" y="40" class="tbl-txt-bold" font-size="18">Figure 2  ·  Anti-Correlated See-Saw Hinge Rocking Mechanism (n = 2)</text>
        <text x="30" y="65" class="mute">Unmodified canonical RNA lacks torsional rigidity to sustain simultaneous bipartite locking</text>

        <!-- Two Panels -->
        <g transform="translate(30, 85)">
          <!-- Left Panel: Run 1 -->
          <g transform="translate(0, 0)">
            <rect width="515" height="295" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="20" y="18" width="220" height="28" rx="6" fill="#0B1F33" />
            <text x="130" y="37" font-weight="700" font-size="13.5" fill="#FFFFFF" text-anchor="middle">Production 1 (2.0 ns)</text>

            <!-- Arm 1 Lock -->
            <g transform="translate(90, 145)">
              <circle cx="0" cy="0" r="28" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="6" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">P557</text>
              <rect x="-65" y="40" width="130" height="26" class="pill-pass" />
              <text x="0" y="58" class="text-pass" text-anchor="middle">Arm 1: 100% Lock</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="257,175 272,145 242,145" fill="#64748B" />
            <line x1="90" y1="145" x2="425" y2="95" stroke="#0B1F33" stroke-width="6" stroke-linecap="round" />

            <!-- Arm 2 Peel -->
            <g transform="translate(425, 95)">
              <polygon points="0,-22 18,-11 18,11 0,22 -18,11 -18,-11" fill="#C2410C" stroke="#FFFFFF" stroke-width="2.5" />
              <text x="0" y="5" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle">F573</text>
              <!-- Uncoupling Arrow -->
              <path d="M 0,-30 Q 30,-65 60,-45" fill="none" stroke="#9F2A2A" stroke-width="3.5" stroke-linecap="round" />
              <polygon points="65,-40 60,-55 48,-42" fill="#9F2A2A" />
              <rect x="-65" y="90" width="130" height="26" class="pill-fail" />
              <text x="0" y="108" class="text-fail" text-anchor="middle">Arm 2: Peels (1.1 ns)</text>
            </g>
          </g>

          <!-- Right Panel: Run 2 -->
          <g transform="translate(550, 0)">
            <rect width="520" height="295" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="20" y="18" width="220" height="28" rx="6" fill="#0B1F33" />
            <text x="130" y="37" font-weight="700" font-size="13.5" fill="#FFFFFF" text-anchor="middle">Production 2 (5.0 ns)</text>

            <!-- Arm 1 Slip -->
            <g transform="translate(95, 95)">
              <circle cx="0" cy="0" r="28" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="6" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">P557</text>
              <!-- Slip Arrow -->
              <path d="M 0,-30 Q -30,-65 -60,-45" fill="none" stroke="#9F2A2A" stroke-width="3.5" stroke-linecap="round" />
              <polygon points="-65,-40 -60,-55 -48,-42" fill="#9F2A2A" />
              <rect x="-65" y="90" width="130" height="26" class="pill-fail" />
              <text x="0" y="108" class="text-fail" text-anchor="middle">Arm 1: Slips (49.1%)</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="260,175 275,145 245,145" fill="#64748B" />
            <line x1="95" y1="95" x2="430" y2="145" stroke="#0B1F33" stroke-width="6" stroke-linecap="round" />

            <!-- Arm 2 Engage -->
            <g transform="translate(430, 145)">
              <polygon points="0,-22 18,-11 18,11 0,22 -18,11 -18,-11" fill="#C2410C" stroke="#FFFFFF" stroke-width="2.5" />
              <text x="0" y="5" font-weight="800" font-size="12" fill="#FFFFFF" text-anchor="middle">F573</text>
              <rect x="-65" y="40" width="130" height="26" class="pill-pass" />
              <text x="0" y="58" class="text-pass" text-anchor="middle">Arm 2: 100% Lock</text>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 2B: 4 · Authoritative ESF-2 Scorecard (y: 3195, h: 1420) -->
  <g transform="translate(1205, 3195)" filter="url(#panelShadow)">
    <rect width="1200" height="1420" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">04</text>
      <text x="75" y="28" class="sec-title">Authoritative ESF-2 Scorecard</text>
      <text x="75" y="58" class="mute">Direct Machine Data from Live JSON Trajectory Records</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- Scorecard Table Card -->
      <g transform="translate(0, 20)">
        <rect width="1130" height="46" class="tbl-header" />
        <text x="25" y="30" class="tbl-head-txt">Physical Gating Metric</text>
        <text x="320" y="30" class="tbl-head-txt">Production 1 (2.0 ns)</text>
        <text x="590" y="30" class="tbl-head-txt">Production 2 (5.0 ns)</text>
        <text x="850" y="30" class="tbl-head-txt">ESF-2 Cutoff</text>
        <text x="1000" y="30" class="tbl-head-txt">Evaluation</text>

        <!-- Row 1: Phe573 -->
        <rect y="52" width="1130" height="48" fill="#F8FAFC" />
        <text x="25" y="82" class="tbl-txt-bold">Phe573 Contact Occupancy</text>
        <text x="320" y="82" class="tbl-txt">55.2% (100% early → 0% late)</text>
        <text x="590" y="82" class="tbl-txt-bold">100.0%</text>
        <text x="850" y="82" class="tbl-txt">≥ 50.0%</text>
        <text x="1000" y="82" class="text-pass">Pass / Pass</text>

        <!-- Row 2: Pro557 -->
        <rect y="104" width="1130" height="48" fill="#FFFFFF" />
        <text x="25" y="134" class="tbl-txt-bold">Pro557 Contact Occupancy</text>
        <text x="320" y="134" class="tbl-txt-bold">100.0%</text>
        <text x="590" y="134" class="text-fail">49.1% (Slips at ~2.5 ns)</text>
        <text x="850" y="134" class="tbl-txt">≥ 50.0%</text>
        <text x="1000" y="134" class="text-fail">FAIL (5 ns)</text>

        <!-- Row 3: Glu558 -->
        <rect y="156" width="1130" height="48" fill="#F8FAFC" />
        <text x="25" y="186" class="tbl-txt-bold">Glu558 Contact Occupancy</text>
        <text x="320" y="186" class="tbl-txt">100.0%</text>
        <text x="590" y="186" class="tbl-txt">95.6%</text>
        <text x="850" y="186" class="tbl-txt">Informational</text>
        <text x="1000" y="186" class="tbl-txt">Cooperative</text>

        <!-- Row 4: Core Share -->
        <rect y="208" width="1130" height="48" fill="#FFFFFF" />
        <text x="25" y="238" class="tbl-txt-bold">Core Epitope Specificity Share</text>
        <text x="320" y="238" class="tbl-txt">47.4% (Rest D4 = 52.6%)</text>
        <text x="590" y="238" class="tbl-txt">73.0% (Rest D4 = 27.0%)</text>
        <text x="850" y="238" class="tbl-txt">≥ 40.0%</text>
        <text x="1000" y="238" class="text-pass">Pass</text>

        <!-- Row 5: Delta COM -->
        <rect y="260" width="1130" height="52" fill="#FEE2E2" />
        <text x="25" y="293" font-weight="800" font-size="16.5" fill="#9F2A2A">Center-of-Mass Drift (ΔCOM)</text>
        <text x="320" y="293" font-weight="800" font-size="16.5" fill="#9F2A2A">1.441 nm (2.9× cutoff)</text>
        <text x="590" y="293" font-weight="800" font-size="16.5" fill="#9F2A2A">1.256 nm (2.5× cutoff)</text>
        <text x="850" y="293" class="tbl-txt">≤ 0.50 nm</text>
        <text x="1000" y="293" font-weight="800" font-size="16.5" fill="#9F2A2A">FAIL BOTH</text>

        <!-- Row 6: Loop Collapse -->
        <rect y="316" width="1130" height="48" fill="#FFFFFF" />
        <text x="25" y="346" class="tbl-txt-bold">Loop 573–576 Pocket Collapse</text>
        <text x="320" y="346" class="text-fail">TRUE (Collapse)</text>
        <text x="590" y="346" class="tbl-txt">FALSE</text>
        <text x="850" y="346" class="tbl-txt">Must be FALSE</text>
        <text x="1000" y="346" class="text-fail">FAIL (2 ns)</text>

        <!-- Row 7: Overall Verdict Banner -->
        <rect y="370" width="1130" height="58" rx="10" fill="#9F2A2A" />
        <text x="25" y="406" font-weight="800" font-size="17" fill="#FFFFFF">OVERALL ESF-2 VERDICT</text>
        <text x="320" y="406" font-weight="800" font-size="16.5" fill="#FEE2E2">REJECT (Rules 4, 5)</text>
        <text x="590" y="406" font-weight="800" font-size="16.5" fill="#FEE2E2">REJECT (Rules 2, 4)</text>
        <text x="850" y="406" font-weight="700" font-size="15" fill="#FFFFFF">All 5 Must Pass</text>
        <text x="1000" y="406" font-weight="900" font-size="17" fill="#FFFFFF">UNANIMOUS REJECT</text>
      </g>

      <!-- Synthesis Note -->
      <g transform="translate(0, 520)">
        <rect width="1130" height="120" class="inner-card" fill="#F8FAFC" />
        <text x="25" y="35" class="body-bold" font-size="17">Biophysical Conclusion from Trajectory Data:</text>
        <text x="25" y="65" class="mute" font-size="15.5">Two independent productions from the same NPT state show complementary single-arm persistence rather than</text>
        <text x="25" y="92" class="mute" font-size="15.5">a stable dual-hotspot lock. In both runs, significant COM migration (&gt;1.2 nm) triggers definitive filter rejection.</text>
      </g>
    </g>
  </g>


  <!-- ================= COLUMN 3 (Right: x 2440, width 1105) ================= -->

  <!-- CARD 3A: 5 · Solvation Energetics (y: 565, h: 1240) -->
  <g transform="translate(2440, 565)" filter="url(#panelShadow)">
    <rect width="1105" height="1240" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">05</text>
      <text x="75" y="28" class="sec-title">Solvation Energetics</text>
      <text x="75" y="58" class="mute">End-State Free Energy Analysis (gmx_MMPBSA)</text>
    </g>

    <g transform="translate(35, 130)">
      <text x="0" y="25" class="body-p">Evaluated across trajectory frames 101–201 of the 2.0 ns run (the uncoupled window). Single trajectory without conformational entropy:</text>

      <!-- Stat Box 1: MM-GBSA -->
      <g transform="translate(0, 60)">
        <rect width="1035" height="155" rx="14" fill="#E6F6F4" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="20" width="140" height="28" rx="6" fill="#0F5C56" />
        <text x="95" y="39" font-weight="800" font-size="13.5" fill="#FFFFFF" text-anchor="middle">MM-GBSA (igb = 8)</text>
        
        <text x="25" y="92" font-weight="900" font-size="36" fill="#0B1F33">−0.15 ± 1.15 <tspan font-size="22" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="128" font-size="15" font-weight="600" fill="#0F5C56">Near-neutral energetic baseline  ·  Confidence interval spans zero</text>
      </g>

      <!-- Stat Box 2: MM-PBSA -->
      <g transform="translate(0, 235)">
        <rect width="1035" height="155" rx="14" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="20" width="140" height="28" rx="6" fill="#9F2A2A" />
        <text x="95" y="39" font-weight="800" font-size="13.5" fill="#FFFFFF" text-anchor="middle">MM-PBSA (PB)</text>
        
        <text x="25" y="92" font-weight="900" font-size="36" fill="#9F2A2A">+11.98 ± 3.02 <tspan font-size="22" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="128" font-size="15" font-weight="600" fill="#9F2A2A">Thermodynamically unfavorable in finite-difference continuum solvent</text>
      </g>

      <g transform="translate(0, 415)">
        <text x="0" y="25" class="body-p">Per-residue decomposition confirms that unmodified nucleobases</text>
        <text x="0" y="55" class="body-p">provide near-zero binding energy at Phe573 (<tspan class="body-bold">−0.004 ± 5.0 kcal/mol</tspan>).</text>
        <text x="0" y="85" class="body-p">Nanomolar binding requires ~−12 kcal/mol. <tspan font-weight="800" fill="#9F2A2A">We do not have that.</tspan></text>
      </g>
    </g>
  </g>


  <!-- CARD 3B: 6 · What We Will Say (y: 1845, h: 1450) -->
  <g transform="translate(2440, 1845)" filter="url(#panelShadow)">
    <rect width="1105" height="1450" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">06</text>
      <text x="75" y="28" class="sec-title">What We Will Say</text>
      <text x="75" y="58" class="mute">Rigorous &amp; Defensible Conference Talking Points</text>
    </g>

    <g transform="translate(35, 130)">
      <!-- 5 Bullet Cards -->
      <g transform="translate(0, 10)">
        <!-- Bullet 1 -->
        <g transform="translate(0, 0)">
          <rect width="1035" height="60" class="inner-card" />
          <circle cx="35" cy="30" r="10" fill="#0F5C56" />
          <text x="65" y="36" class="tbl-txt-bold">Static docking scores (−364.66) can be highly misleading false positives.</text>
        </g>

        <!-- Bullet 2 -->
        <g transform="translate(0, 75)">
          <rect width="1035" height="60" class="inner-card" />
          <circle cx="35" cy="30" r="10" fill="#0F5C56" />
          <text x="65" y="36" class="tbl-txt-bold">ESF-2 successfully rejected this candidate twice (ΔCOM &gt; 1.2 nm both runs).</text>
        </g>

        <!-- Bullet 3 -->
        <g transform="translate(0, 150)">
          <rect width="1035" height="60" class="inner-card" />
          <circle cx="35" cy="30" r="10" fill="#0F5C56" />
          <text x="65" y="36" class="tbl-txt-bold">Unmodified canonical RNA cannot concurrently stabilize both epitope patches.</text>
        </g>

        <!-- Bullet 4 -->
        <g transform="translate(0, 225)">
          <rect width="1035" height="60" class="inner-card" />
          <circle cx="35" cy="30" r="10" fill="#0F5C56" />
          <text x="65" y="36" class="tbl-txt-bold">5-NapdU SOMAmers are a rational future design hypothesis, not simulated data.</text>
        </g>

        <!-- Bullet 5 -->
        <g transform="translate(0, 300)">
          <rect width="1035" height="60" class="inner-card" />
          <circle cx="35" cy="30" r="10" fill="#0F5C56" />
          <text x="65" y="36" class="tbl-txt-bold">Zero experimental overreach: No SPR, no BLI, no Fab competition claimed.</text>
        </g>
      </g>

      <!-- Navy One-Sentence Summary Card (High Contrast) -->
      <g transform="translate(0, 410)">
        <rect width="1035" height="240" rx="16" fill="#0B1F33" stroke="#1E3A5F" stroke-width="2" />
        <rect x="30" y="25" width="150" height="28" rx="6" fill="#C4A35A" />
        <text x="105" y="44" font-weight="800" font-size="13.5" fill="#0B1F33" text-anchor="middle">ONE-SENTENCE PITCH</text>

        <text x="30" y="95" font-size="23" font-weight="700" fill="#FFFFFF">"A 46-nt unmodified RNA aimed at the</text>
        <text x="30" y="130" font-size="23" font-weight="700" fill="#FFFFFF">Trastuzumab cleft was rejected by ESF-2 in</text>
        <text x="30" y="165" font-size="23" font-weight="700" fill="#FFFFFF">two explicit MD runs;</text>
        <text x="30" y="200" font-size="24" font-weight="800" fill="#38BDF8">the physical filter is the deliverable."</text>
      </g>
    </g>
  </g>


  <!-- CARD 3C: 7 · Methodological Caveats (y: 3335, h: 1280) -->
  <g transform="translate(2440, 3335)" filter="url(#panelShadow)">
    <rect width="1105" height="1280" class="card-bg" fill="url(#cardGrad)" />
    
    <!-- Section Header -->
    <g transform="translate(35, 45)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">07</text>
      <text x="75" y="28" class="sec-title">Methodological Caveats</text>
      <text x="75" y="58" class="mute">Scientific Transparency for Referees &amp; Judges</text>
    </g>

    <g transform="translate(35, 130)">
      <g transform="translate(0, 10)">
        <text x="0" y="25" class="body-p">• <tspan class="body-bold">Sampling Scale:</tspan> n = 2 independent runs from same NPT equilibration.</text>
        <text x="0" y="58" class="body-p">• <tspan class="body-bold">Generous Cutoff:</tspan> 4.5 Å binary contact threshold includes hydrogen atoms.</text>
        <text x="0" y="91" class="body-p">• <tspan class="body-bold">MM-PBSA Window:</tspan> Calculated over frames 101–201 (uncoupled phase).</text>
        <text x="0" y="124" class="body-p">• <tspan class="body-bold">Literature Audit:</tspan> HB5 targeted a Domain IV peptide (residues 606–625),</text>
        <text x="0" y="154" class="body-p">  not the Pro557/Phe573 cleft. Katsuba et al. (2025) previously ran ~600 ns MD.</text>
      </g>

      <!-- Forbidden Slogans Warning Card -->
      <g transform="translate(0, 210)">
        <rect width="1035" height="155" rx="14" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="20" width="220" height="28" rx="6" fill="#9F2A2A" />
        <text x="135" y="39" font-weight="800" font-size="13.5" fill="#FFFFFF" text-anchor="middle">STRICT EDITORIAL DISCIPLINE</text>
        
        <text x="25" y="82" font-weight="800" font-size="16.5" fill="#9F2A2A">Do not claim: "First epitope aptamer" · "Nanomolar lead"</text>
        <text x="25" y="112" font-weight="800" font-size="16.5" fill="#9F2A2A">· "Trastuzumab blockade" · "100% dual-hotspot lock" · "NUPACK 4.0".</text>
        <text x="25" y="138" font-size="14.5" font-weight="600" fill="#7F1D1D">The scientific value lies in honest negative gating and mechanistic failure diagnosis.</text>
      </g>
    </g>
  </g>


  <!-- ================= FOOTER SECTION (y: 4650 to 4750) ================= -->
  <g class="card-shadow">
    <rect x="55" y="4650" width="3490" height="95" rx="16" fill="#0B1F33" stroke="#1E3A5F" stroke-width="1.5" />
    <text x="100" y="4708" font-size="16" font-weight="600" fill="#FFFFFF">Direct Machine Data from Live ESF-2 JSONs  ·  Contact Cutoff: 4.5 Å  ·  HDOCK Score: −364.66 (Model 9)  ·  Dual MM-GBSA / PB Reporting</text>
    <text x="3500" y="4708" font-size="16" font-weight="700" fill="#E5C378" text-anchor="end">36 × 48 in Portrait  ·  NGIDD 2026 Poster Presentation  ·  NIT Raipur</text>
  </g>

</svg>
"""

out_svg = PACK_DIR / "NGIDD_2026_ESF2_POSTER.svg"
out_svg.write_text(svg_content)
print(f"Rendered World-Class SVG: {out_svg} ({out_svg.stat().st_size / 1024:.1f} KB)")

out_pdf = PACK_DIR / "NGIDD_2026_ESF2_POSTER.pdf"
out_png = PACK_DIR / "NGIDD_2026_ESF2_POSTER.png"

print("Exporting Print-Ready PDF...")
cairosvg.svg2pdf(url=str(out_svg), write_to=str(out_pdf))
print(f"Exported PDF: {out_pdf} ({out_pdf.stat().st_size / (1024*1024):.2f} MB)")

print("Exporting 150 DPI PNG Preview...")
cairosvg.svg2png(url=str(out_svg), write_to=str(out_png), dpi=150)
print(f"Exported PNG: {out_png} ({out_png.stat().st_size / (1024*1024):.2f} MB)")
print("ALL DELIVERABLES SUCCESSFULLY CREATED!")
