#!/usr/bin/env python3
"""Master renderer for the NGIDD 2026 conference poster."""
import os
import base64
from pathlib import Path
import cairosvg

POSTER_DIR = Path("/home/sudheesh02/bioe3/final_rescue/poster")
PACK_DIR = POSTER_DIR / "illustrator_pack"
ASSETS_DIR = POSTER_DIR / "assets"

PACK_DIR.mkdir(parents=True, exist_ok=True)

# Load embedded occupancy plot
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
      .kicker {{ font-weight: 700; fill: #E5C378; letter-spacing: 2.5px; text-transform: uppercase; }}
      .header-meta {{ fill: #D1D9E0; font-weight: 500; }}
      
      .sec-title {{ font-weight: 800; font-size: 32px; fill: #0B1F33; letter-spacing: -0.3px; }}
      .sec-num {{ font-weight: 800; font-size: 32px; fill: #0F5C56; }}
      .sec-sub {{ font-size: 17.5px; fill: #64748B; font-weight: 600; }}
      
      .body-p {{ font-size: 19.5px; fill: #1E293B; line-height: 1.48; font-weight: 400; }}
      .body-bold {{ font-weight: 700; fill: #0F172A; }}
      .mute {{ font-size: 16px; fill: #64748B; font-weight: 500; }}
      .caption {{ font-size: 15px; font-style: italic; fill: #64748B; font-weight: 400; }}
      
      .card-shadow {{ filter: drop-shadow(0px 10px 28px rgba(15, 23, 42, 0.08)); }}
      .card-bg {{ fill: #FFFFFF; stroke: #CBD5E1; stroke-width: 2px; rx: 24px; }}
      .inner-card {{ fill: #F8FAFC; stroke: #E2E8F0; stroke-width: 1.5px; rx: 16px; }}
      
      .pill-pass {{ fill: #E6F4EA; stroke: #0F5C56; stroke-width: 2px; rx: 8px; }}
      .pill-fail {{ fill: #FCE8E6; stroke: #9F2A2A; stroke-width: 2px; rx: 8px; }}
      .text-pass {{ font-weight: 700; fill: #0F5C56; font-size: 16px; }}
      .text-fail {{ font-weight: 700; fill: #9F2A2A; font-size: 16px; }}
      
      .tbl-header {{ fill: #0B1F33; rx: 8px; }}
      .tbl-head-txt {{ font-weight: 700; font-size: 16.5px; fill: #FFFFFF; }}
      .tbl-row-alt {{ fill: #F8FAFC; }}
      .tbl-txt {{ font-size: 16.5px; fill: #334155; }}
      .tbl-txt-bold {{ font-weight: 700; font-size: 16.5px; fill: #0F172A; }}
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

  <!-- ================= HEADER SECTION (y: 55 to 535) ================= -->
  <g class="card-shadow">
    <rect x="65" y="55" width="3470" height="480" rx="24" fill="url(#headerGrad)" stroke="#1E3A5F" stroke-width="1.5" />
    <rect x="65" y="531" width="3470" height="4" fill="#C4A35A" />
  </g>

  <!-- Header Left Content -->
  <g transform="translate(115, 95)">
    <rect x="0" y="0" width="760" height="36" rx="8" fill="#162E48" />
    <text x="18" y="24" class="kicker" font-size="16">NGIDD 2026  ·  NIT Raipur  ·  Next-Gen Drug Discovery</text>

    <text x="0" y="100" class="poster-title" font-size="70">Early Stability Filtering for Computational RNA</text>
    <text x="0" y="178" class="poster-title" font-size="70">Aptamer Design Against HER2 Domain IV</text>

    <g transform="translate(0, 235)">
      <rect x="0" y="0" width="1280" height="40" rx="8" fill="#0E233A" />
      <circle cx="20" cy="20" r="6" fill="#38BDF8" />
      <text x="36" y="26" class="header-meta" font-size="17">Lead Model: <tspan font-weight="700" fill="#FFFFFF">resc_chimera_kissing_seq20 (46-nt RNA)</tspan>  ·  Receptor: <tspan font-weight="700" fill="#FFFFFF">HER2 Extracellular Domain IV (PDB 1N8Z)</tspan></text>
      
      <text x="0" y="74" class="header-meta" font-size="18">Simulations: <tspan fill="#F1F5F9" font-weight="600">CHARMM36m / TIP3P Explicit Solvent / 150 mM NaCl / RTX 5060 GPU</tspan></text>
      <text x="0" y="106" font-size="20" font-weight="700" fill="#FFFFFF">Sudheesh and Team <tspan font-size="16.5" font-weight="400" fill="#94A3B8">· National Institute of Technology (NIT) Raipur</tspan></text>
    </g>
  </g>

  <!-- Header Right REJECT Badge -->
  <g transform="translate(2810, 95)" filter="url(#badgeShadow)">
    <rect width="670" height="380" rx="20" fill="url(#rejectBadgeGrad)" stroke="#F87171" stroke-width="2" />
    <rect x="22" y="22" width="626" height="336" rx="14" fill="none" stroke="#FFFFFF" stroke-width="1.5" stroke-dasharray="8,6" opacity="0.4" />
    
    <text x="335" y="75" font-weight="800" font-size="17" fill="#FEE2E2" text-anchor="middle" letter-spacing="2px">ESF-2 GATING VERDICT</text>
    <text x="335" y="200" font-weight="900" font-size="94" fill="#FFFFFF" text-anchor="middle" letter-spacing="3px">REJECT</text>
    
    <rect x="65" y="240" width="540" height="42" rx="8" fill="#7F1D1D" opacity="0.9" />
    <text x="335" y="267" font-weight="700" font-size="16" fill="#FEE2E2" text-anchor="middle">NEGATIVE FILTER VALIDATION</text>
    <text x="335" y="320" font-size="14.5" fill="#FECACA" text-anchor="middle">Unanimous Rejection Across Both Production Runs</text>
  </g>


  <!-- ================= COLUMN 1 (Left: x 65, width 1110) ================= -->

  <!-- CARD 01: The Target Challenge (y: 565, h: 1950) -->
  <g transform="translate(65, 565)" filter="url(#panelShadow)">
    <rect width="1110" height="1950" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">01</text>
      <text x="75" y="28" class="sec-title">The Target Challenge</text>
      <text x="75" y="58" class="sec-sub">HER2 Domain IV Bipartite Trastuzumab Epitope</text>
    </g>

    <g transform="translate(35, 125)">
      <text x="0" y="25" class="body-p">Monoclonal antibody <tspan class="body-bold">Trastuzumab (Herceptin)</tspan> binds a complex bipartite</text>
      <text x="0" y="58" class="body-p">surface cleft on HER2 Extracellular Domain IV (PDB <tspan class="body-bold">1N8Z</tspan>). To copy this</text>
      <text x="0" y="91" class="body-p">binding interface, an artificial RNA aptamer must simultaneously engage</text>
      <text x="0" y="124" class="body-p">both <tspan class="body-bold" fill="#0F4C81">Pro557 / Glu558</tspan> (polar) and <tspan class="body-bold" fill="#C2410C">Phe573</tspan> (aromatic) in liquid water.</text>

      <!-- Geometry Table Card -->
      <g transform="translate(0, 155)">
        <rect width="1040" height="44" class="tbl-header" />
        <text x="20" y="28" class="tbl-head-txt">PDB 1N8Z Crystal Reference</text>
        <text x="520" y="28" class="tbl-head-txt">Exact Distance</text>
        <text x="760" y="28" class="tbl-head-txt">Structural Role</text>

        <!-- Row 1 -->
        <rect y="48" width="1040" height="48" fill="#F8FAFC" />
        <circle cx="32" cy="72" r="8" fill="#0F4C81" />
        <text x="50" y="78" class="tbl-txt-bold">Pro557 Cα ─── Phe573 Cα</text>
        <text x="520" y="78" font-weight="800" font-size="19px" fill="#0F5C56">11.75 Å</text>
        <text x="760" y="78" class="tbl-txt">Primary Bipartite Span</text>

        <!-- Row 2 -->
        <rect y="98" width="1040" height="48" fill="#FFFFFF" />
        <circle cx="32" cy="122" r="8" fill="#0F4C81" />
        <text x="50" y="128" class="tbl-txt-bold">Glu558 Cα ─── Phe573 Cα</text>
        <text x="520" y="128" font-weight="800" font-size="19px" fill="#0F5C56">8.16 Å</text>
        <text x="760" y="128" class="tbl-txt">Polar-to-Aromatic Core</text>

        <!-- Row 3 -->
        <rect y="148" width="1040" height="48" fill="#F8FAFC" />
        <circle cx="32" cy="172" r="8" fill="#64748B" />
        <text x="50" y="178" class="tbl-txt-bold">Pro557 Cα ─── Ala576 Cα</text>
        <text x="520" y="178" font-weight="700" font-size="18px" fill="#64748B">15.86 Å</text>
        <text x="760" y="178" class="tbl-txt">Full Flanking Loop Face</text>
      </g>

      <text x="0" y="380" class="caption">Note: The historical "15.6 Å gap" corresponds to the full Pro557–Ala576 loop face, not Pro557–Phe573.</text>

      <g transform="translate(0, 410)">
        <text x="0" y="25" class="body-p">Standard 28-nt single hairpins repeatedly failed by slipping off <tspan class="body-bold" fill="#C2410C">Phe573</tspan>.</text>
        <text x="0" y="58" class="body-p">We engineered a <tspan class="body-bold">46-nt multi-arm kissing-dimer chimera</tspan> using 3D inverse</text>
        <text x="0" y="91" class="body-p">folding (gRNAde) and rigid docking (HDOCKlite) to bridge both sites.</text>
      </g>

      <!-- Key Claim Card -->
      <g transform="translate(0, 535)">
        <rect width="1040" height="175" rx="16" fill="url(#tealBoxGrad)" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="20" width="180" height="30" rx="6" fill="#0F5C56" />
        <text x="115" y="41" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">CORE CONTRIBUTION</text>
        
        <text x="25" y="88" font-size="21" font-weight="700" fill="#064E3B">A 2–5 ns explicit-solvent filter (ESF-2) rejects rigid-docking</text>
        <text x="25" y="120" font-size="21" font-weight="700" fill="#064E3B">false positives before costly simulations or wet-lab assays.</text>
        <text x="25" y="152" font-size="19" font-weight="800" fill="#9F2A2A">The physical gating filter is the deliverable — not a binder.</text>
      </g>

      <!-- Figure 1: High-Impact Cleft Illustration -->
      <g transform="translate(0, 740)">
        <rect width="1040" height="980" class="inner-card" />
        <text x="30" y="42" class="tbl-txt-bold" font-size="20">Figure 1  ·  HER2 Domain IV Bipartite Cleft Architecture (PDB 1N8Z)</text>
        <text x="30" y="70" class="sec-sub">Spatial separation of polar anchor from hydrophobic aromatic target</text>

        <!-- Graphic Container -->
        <g transform="translate(25, 100)">
          <path d="M 40,620 C 140,420 220,570 380,470 C 520,370 640,560 800,440 C 890,370 940,490 980,620 L 980,700 L 40,700 Z" fill="url(#proteinGrad)" stroke="#94A3B8" stroke-width="3" />
          
          <path d="M 80,640 Q 200,530 320,600" fill="none" stroke="#CBD5E1" stroke-width="12" stroke-linecap="round" />
          <path d="M 420,560 Q 560,480 700,550" fill="none" stroke="#CBD5E1" stroke-width="12" stroke-linecap="round" />
          <text x="80" y="680" font-size="17" font-weight="600" fill="#64748B">HER2 Domain IV Backbone Surface (PDB 1N8Z)</text>

          <!-- Hotspot 1: Polar Anchor (Pro557 & Glu558) -->
          <g transform="translate(240, 430)">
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
          <g transform="translate(740, 400)">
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
          <g transform="translate(0, 145)">
            <line x1="218" y1="60" x2="740" y2="60" stroke="#0B1F33" stroke-width="4.5" />
            <line x1="218" y1="40" x2="218" y2="355" stroke="#0B1F33" stroke-width="3" stroke-dasharray="6,4" />
            <line x1="740" y1="40" x2="740" y2="325" stroke="#0B1F33" stroke-width="3" stroke-dasharray="6,4" />
            
            <rect x="405" y="28" width="170" height="64" rx="14" fill="#0B1F33" />
            <text x="490" y="70" font-weight="800" font-size="26" fill="#FFFFFF" text-anchor="middle">11.75 Å</text>
            <text x="490" y="122" font-weight="700" font-size="18" fill="#0F5C56" text-anchor="middle">Bipartite Epitope Span</text>
          </g>

          <!-- Flanking Loop Dimension: 15.86 A -->
          <g transform="translate(0, 30)">
            <line x1="218" y1="40" x2="815" y2="40" stroke="#94A3B8" stroke-width="3" stroke-dasharray="6,4" />
            <line x1="815" y1="25" x2="815" y2="420" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="4,4" />
            <rect x="430" y="15" width="220" height="46" rx="10" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="2" />
            <text x="540" y="44" font-weight="700" font-size="17.5" fill="#475569" text-anchor="middle">15.86 Å (Loop 573–576)</text>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 02: Generative Funnel & ESF-2 Filter (y: 2545, h: 2095) -->
  <g transform="translate(65, 2545)" filter="url(#panelShadow)">
    <rect width="1110" height="2095" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">02</text>
      <text x="75" y="28" class="sec-title">Generative Funnel &amp; ESF-2</text>
      <text x="75" y="58" class="sec-sub">From 3D Inverse Folding to Explicit-Solvent Gating</text>
    </g>

    <g transform="translate(35, 125)">
      <text x="0" y="25" class="body-p">Generative computational workflow conditioned strictly on genuine 3D coordinates:</text>

      <!-- 6-Stage Modern Workflow Cards -->
      <g transform="translate(0, 50)">
        <!-- Step 1 -->
        <g transform="translate(0, 0)">
          <rect width="500" height="115" class="inner-card" />
          <circle cx="48" cy="57" r="26" fill="#0F5C56" />
          <text x="48" y="65" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">1</text>
          <text x="90" y="45" class="tbl-txt-bold" font-size="19">gRNAde 3D Inverse Folding</text>
          <text x="90" y="78" class="mute">Genuine 3D coords (PDB 1BAU)</text>
        </g>

        <!-- Step 2 -->
        <g transform="translate(540, 0)">
          <rect width="500" height="115" class="inner-card" />
          <circle cx="48" cy="57" r="26" fill="#0F5C56" />
          <text x="48" y="65" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">2</text>
          <text x="90" y="45" class="tbl-txt-bold" font-size="19">ViennaRNA 2D Gating</text>
          <text x="90" y="78" class="mute">MFE &lt; −10 kcal/mol, ED ≤ 0.18</text>
        </g>

        <!-- Step 3 -->
        <g transform="translate(0, 135)">
          <rect width="500" height="115" rx="16" fill="#FFFBEB" stroke="#FDE68A" stroke-width="2" />
          <circle cx="48" cy="57" r="26" fill="#D97706" />
          <text x="48" y="65" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">3</text>
          <text x="90" y="45" class="tbl-txt-bold" font-size="19" fill="#92400E">RhoFold 3D Prediction</text>
          <text x="90" y="78" font-size="16.5" fill="#B45309" font-weight="600">Lead pLDDT 0.38 / RMSD 18.7 Å</text>
        </g>

        <!-- Step 4 -->
        <g transform="translate(540, 135)">
          <rect width="500" height="115" class="inner-card" />
          <circle cx="48" cy="57" r="26" fill="#0F5C56" />
          <text x="48" y="65" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">4</text>
          <text x="90" y="45" class="tbl-txt-bold" font-size="19">HDOCKlite Rigid Docking</text>
          <text x="90" y="78" class="mute">Score −364.66 (Model 9, Rest &gt; Core)</text>
        </g>

        <!-- Step 5 -->
        <g transform="translate(0, 270)">
          <rect width="500" height="120" class="inner-card" />
          <circle cx="48" cy="60" r="26" fill="#0F4C81" />
          <text x="48" y="68" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">5</text>
          <text x="90" y="47" class="tbl-txt-bold" font-size="19">Explicit-Solvent MD (GPU)</text>
          <text x="90" y="80" class="mute">2.0 ns &amp; 5.0 ns runs in 150 mM NaCl</text>
        </g>

        <!-- Step 6 (REJECT) -->
        <g transform="translate(540, 270)">
          <rect width="500" height="120" rx="16" fill="#FEE2E2" stroke="#EF4444" stroke-width="2.5" />
          <circle cx="48" cy="60" r="26" fill="#9F2A2A" />
          <text x="48" y="68" font-weight="800" font-size="20" fill="#FFFFFF" text-anchor="middle">6</text>
          <text x="90" y="47" font-weight="800" font-size="19" fill="#9F2A2A">ESF-2 Physical Filter</text>
          <text x="90" y="80" font-weight="700" font-size="16" fill="#7F1D1D">UNANIMOUS REJECT (Rules 2, 4, 5)</text>
        </g>
      </g>

      <!-- Rules Definition Table -->
      <g transform="translate(0, 480)">
        <text x="0" y="30" class="sec-title" font-size="25">Early Stability Filter (ESF-2) 5-Rule Physical Gate</text>
        <text x="0" y="60" class="sec-sub">A candidate is immediately REJECTED if any single physical rule is triggered:</text>

        <g transform="translate(0, 80)">
          <rect width="1040" height="52" class="tbl-header" />
          <text x="20" y="34" class="tbl-head-txt">Rule #</text>
          <text x="120" y="34" class="tbl-head-txt">Physical Gating Metric</text>
          <text x="540" y="34" class="tbl-head-txt">Rejection Threshold</text>
          <text x="800" y="34" class="tbl-head-txt">Observed Failure Mode</text>

          <!-- Rule 1 -->
          <rect y="58" width="1040" height="58" fill="#F8FAFC" />
          <text x="20" y="94" class="tbl-txt-bold">Rule 1</text>
          <text x="120" y="94" class="tbl-txt">Phe573 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="540" y="94" class="text-fail">&lt; 50.0% of frames</text>
          <text x="800" y="94" class="tbl-txt">Arm 2 Peeling</text>

          <!-- Rule 2 -->
          <rect y="120" width="1040" height="58" fill="#FFFFFF" />
          <text x="20" y="156" class="tbl-txt-bold">Rule 2</text>
          <text x="120" y="156" class="tbl-txt">Pro557 Contact Occupancy (&lt; 4.5 Å)</text>
          <text x="540" y="156" class="text-fail">&lt; 50.0% of frames</text>
          <text x="800" y="156" class="tbl-txt">Arm 1 Slipping</text>

          <!-- Rule 3 -->
          <rect y="182" width="1040" height="58" fill="#F8FAFC" />
          <text x="20" y="218" class="tbl-txt-bold">Rule 3</text>
          <text x="120" y="218" class="tbl-txt">Core Epitope Specificity Share</text>
          <text x="540" y="218" class="text-fail">&lt; 40.0% core contacts</text>
          <text x="800" y="218" class="tbl-txt">Off-Target Sliding</text>

          <!-- Rule 4 -->
          <rect y="244" width="1040" height="58" fill="#FFFFFF" />
          <text x="20" y="280" class="tbl-txt-bold">Rule 4</text>
          <text x="120" y="280" class="tbl-txt">Center-of-Mass Drift (ΔCOM)</text>
          <text x="540" y="280" class="text-fail">&gt; 0.50 nm from t0</text>
          <text x="800" y="280" class="tbl-txt">Centroid Migration</text>

          <!-- Rule 5 -->
          <rect y="306" width="1040" height="58" fill="#F8FAFC" />
          <text x="20" y="342" class="tbl-txt-bold">Rule 5</text>
          <text x="120" y="342" class="tbl-txt">Loop 573–576 Pocket Collapse</text>
          <text x="540" y="342" class="text-fail">TRUE (Collapse)</text>
          <text x="800" y="342" class="tbl-txt">Aromatic Delamination</text>
        </g>
      </g>

      <!-- Explanatory Caveat Card -->
      <g transform="translate(0, 960)">
        <rect width="1040" height="340" class="inner-card" fill="#F8FAFC" />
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


  <!-- ================= COLUMN 2 (Center: x 1245, width 1110) ================= -->

  <!-- CARD 03: Two Productions, One Verdict (y: 565, h: 2460) -->
  <g transform="translate(1245, 565)" filter="url(#panelShadow)">
    <rect width="1110" height="2460" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">03</text>
      <text x="75" y="28" class="sec-title">Two Productions, One Verdict</text>
      <text x="75" y="58" class="sec-sub">Explicit-Solvent Molecular Dynamics &amp; Anti-Correlated Peeling</text>
    </g>

    <g transform="translate(35, 125)">
      <text x="0" y="25" class="body-p">Production 1 anchors to <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> and peels from <tspan class="body-bold" fill="#C2410C">Phe573</tspan> after ~1.1 ns. Production 2 engages</text>
      <text x="0" y="58" class="body-p"><tspan class="body-bold" fill="#C2410C">Phe573</tspan> but uncouples from <tspan class="body-bold" fill="#0F4C81">Pro557</tspan> after ~2.5 ns. Center-of-mass drift exceeds 0.50 nm in both.</text>

      <!-- Central Money Plot Container -->
      <g transform="translate(0, 80)">
        <rect width="1040" height="1520" rx="16" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
        <image href="data:image/png;base64,{occ_png_b64}" x="15" y="15" width="1010" height="1490" preserveAspectRatio="xMidYMid meet" />
      </g>

      <!-- Plot Caption Card -->
      <g transform="translate(0, 1620)">
        <rect width="1040" height="120" class="inner-card" fill="#F1F5F9" />
        <text x="25" y="34" class="caption" font-size="16">Rolling contact occupancy (0.20 ns window, 4.5 Å cutoff) and complex center-of-mass drift (ΔCOM).</text>
        <text x="25" y="62" class="caption" font-size="16">Source JSONs: <tspan font-family="monospace">final_rescue/esf2/..._esf2.json</tspan> (2 ns) and <tspan font-family="monospace">esf2_5ns/..._5ns_esf2.json</tspan> (5 ns).</text>
        <text x="25" y="90" class="caption" font-size="16">Orthogonal MDTraj analysis: Initial interface SASA <tspan font-weight="700">2,059.7 Å² → 0.0 Å²</tspan> (complete delamination at 2.0 ns).</text>
      </g>

      <!-- Figure 2: See-Saw Hinge Rocking Mechanism -->
      <g transform="translate(0, 1765)">
        <rect width="1040" height="510" class="inner-card" />
        <text x="30" y="42" class="tbl-txt-bold" font-size="20">Figure 2  ·  Anti-Correlated See-Saw Hinge Rocking Mechanism (n = 2)</text>
        <text x="30" y="70" class="sec-sub">Unmodified canonical RNA lacks torsional rigidity to sustain simultaneous bipartite locking</text>

        <!-- Two Panels -->
        <g transform="translate(25, 95)">
          <!-- Left Panel: Run 1 -->
          <g transform="translate(0, 0)">
            <rect width="475" height="360" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="25" y="20" width="220" height="34" rx="6" fill="#0B1F33" />
            <text x="135" y="43" font-weight="700" font-size="15" fill="#FFFFFF" text-anchor="middle">Production 1 (2.0 ns)</text>

            <!-- Arm 1 Lock -->
            <g transform="translate(85, 180)">
              <circle cx="0" cy="0" r="32" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="8" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">P557</text>
              <rect x="-70" y="48" width="140" height="30" class="pill-pass" />
              <text x="0" y="69" class="text-pass" text-anchor="middle">Arm 1: 100% Lock</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="237,220 255,180 220,180" fill="#64748B" />
            <line x1="85" y1="180" x2="390" y2="120" stroke="#0B1F33" stroke-width="7" stroke-linecap="round" />

            <!-- Arm 2 Peel -->
            <g transform="translate(390, 120)">
              <polygon points="0,-28 24,-14 24,14 0,28 -24,14 -24,-14" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
              <text x="0" y="7" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">F573</text>
              <path d="M 0,-36 Q 35,-80 70,-60" fill="none" stroke="#9F2A2A" stroke-width="4" stroke-linecap="round" />
              <polygon points="75,-55 70,-72 56,-58" fill="#9F2A2A" />
              <rect x="-70" y="100" width="140" height="30" class="pill-fail" />
              <text x="0" y="121" class="text-fail" text-anchor="middle">Arm 2: Peels (1.1 ns)</text>
            </g>
          </g>

          <!-- Right Panel: Run 2 -->
          <g transform="translate(515, 0)">
            <rect width="475" height="360" rx="14" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />
            <rect x="25" y="20" width="220" height="34" rx="6" fill="#0B1F33" />
            <text x="135" y="43" font-weight="700" font-size="15" fill="#FFFFFF" text-anchor="middle">Production 2 (5.0 ns)</text>

            <!-- Arm 1 Slip -->
            <g transform="translate(85, 120)">
              <circle cx="0" cy="0" r="32" fill="#0F4C81" stroke="#3B82F6" stroke-width="3" />
              <text x="0" y="8" font-weight="800" font-size="16" fill="#FFFFFF" text-anchor="middle">P557</text>
              <path d="M 0,-36 Q -35,-80 -70,-60" fill="none" stroke="#9F2A2A" stroke-width="4" stroke-linecap="round" />
              <polygon points="-75,-55 -70,-72 -56,-58" fill="#9F2A2A" />
              <rect x="-70" y="100" width="140" height="30" class="pill-fail" />
              <text x="0" y="121" class="text-fail" text-anchor="middle">Arm 1: Slips (49.1%)</text>
            </g>

            <!-- Fulcrum -->
            <polygon points="237,220 255,180 220,180" fill="#64748B" />
            <line x1="85" y1="120" x2="390" y2="180" stroke="#0B1F33" stroke-width="7" stroke-linecap="round" />

            <!-- Arm 2 Engage -->
            <g transform="translate(390, 180)">
              <polygon points="0,-28 24,-14 24,14 0,28 -24,14 -24,-14" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
              <text x="0" y="7" font-weight="800" font-size="14" fill="#FFFFFF" text-anchor="middle">F573</text>
              <rect x="-70" y="48" width="140" height="30" class="pill-pass" />
              <text x="0" y="69" class="text-pass" text-anchor="middle">Arm 2: 100% Lock</text>
            </g>
          </g>
        </g>
      </g>
    </g>
  </g>


  <!-- CARD 04: Authoritative ESF-2 Scorecard (y: 3055, h: 1585) -->
  <g transform="translate(1245, 3055)" filter="url(#panelShadow)">
    <rect width="1110" height="1585" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">04</text>
      <text x="75" y="28" class="sec-title">Authoritative ESF-2 Scorecard</text>
      <text x="75" y="58" class="sec-sub">Direct Machine Data from Live JSON Trajectory Records</text>
    </g>

    <g transform="translate(35, 125)">
      <text x="0" y="25" class="body-p">Gating results across both explicit-solvent production trajectories:</text>

      <!-- Scorecard Table Card -->
      <g transform="translate(0, 45)">
        <rect width="1040" height="54" class="tbl-header" />
        <text x="20" y="35" class="tbl-head-txt">Physical Gating Metric</text>
        <text x="310" y="35" class="tbl-head-txt">Production 1 (2.0 ns)</text>
        <text x="560" y="35" class="tbl-head-txt">Production 2 (5.0 ns)</text>
        <text x="780" y="35" class="tbl-head-txt">Cutoff</text>
        <text x="910" y="35" class="tbl-head-txt">Evaluation</text>

        <!-- Row 1: Phe573 -->
        <rect y="60" width="1040" height="58" fill="#F8FAFC" />
        <text x="20" y="96" class="tbl-txt-bold">Phe573 Contact Occupancy</text>
        <text x="310" y="96" class="tbl-txt">55.2% (100% early → 0%)</text>
        <text x="560" y="96" class="tbl-txt-bold">100.0%</text>
        <text x="780" y="96" class="tbl-txt">≥ 50.0%</text>
        <text x="910" y="96" class="text-pass">Pass / Pass</text>

        <!-- Row 2: Pro557 -->
        <rect y="122" width="1040" height="58" fill="#FFFFFF" />
        <text x="20" y="158" class="tbl-txt-bold">Pro557 Contact Occupancy</text>
        <text x="310" y="158" class="tbl-txt-bold">100.0%</text>
        <text x="560" y="158" class="text-fail">49.1% (Slips at ~2.5 ns)</text>
        <text x="780" y="158" class="tbl-txt">≥ 50.0%</text>
        <text x="910" y="158" class="text-fail">FAIL (5 ns)</text>

        <!-- Row 3: Glu558 -->
        <rect y="184" width="1040" height="58" fill="#F8FAFC" />
        <text x="20" y="220" class="tbl-txt-bold">Glu558 Contact Occupancy</text>
        <text x="310" y="220" class="tbl-txt">100.0%</text>
        <text x="560" y="220" class="tbl-txt">95.6%</text>
        <text x="780" y="220" class="tbl-txt">Info</text>
        <text x="910" y="220" class="tbl-txt">Cooperative</text>

        <!-- Row 4: Core Share -->
        <rect y="246" width="1040" height="58" fill="#FFFFFF" />
        <text x="20" y="282" class="tbl-txt-bold">Core Epitope Specificity Share</text>
        <text x="310" y="282" class="tbl-txt">47.4% (Rest D4 = 52.6%)</text>
        <text x="560" y="282" class="tbl-txt">73.0% (Rest D4 = 27.0%)</text>
        <text x="780" y="282" class="tbl-txt">≥ 40.0%</text>
        <text x="910" y="282" class="text-pass">Pass</text>

        <!-- Row 5: Delta COM -->
        <rect y="308" width="1040" height="64" fill="#FEE2E2" />
        <text x="20" y="348" font-weight="800" font-size="18px" fill="#9F2A2A">Center-of-Mass Drift (ΔCOM)</text>
        <text x="310" y="348" font-weight="800" font-size="18px" fill="#9F2A2A">1.441 nm (2.9× cutoff)</text>
        <text x="560" y="348" font-weight="800" font-size="18px" fill="#9F2A2A">1.256 nm (2.5× cutoff)</text>
        <text x="780" y="348" class="tbl-txt">≤ 0.50 nm</text>
        <text x="910" y="348" font-weight="800" font-size="18px" fill="#9F2A2A">FAIL BOTH</text>

        <!-- Row 6: Loop Collapse -->
        <rect y="376" width="1040" height="58" fill="#FFFFFF" />
        <text x="20" y="412" class="tbl-txt-bold">Loop 573–576 Pocket Collapse</text>
        <text x="310" y="412" class="text-fail">TRUE (Collapse)</text>
        <text x="560" y="412" class="tbl-txt">FALSE</text>
        <text x="780" y="412" class="tbl-txt">Must be F</text>
        <text x="910" y="412" class="text-fail">FAIL (2 ns)</text>

        <!-- Row 7: Overall Verdict Banner -->
        <rect y="440" width="1040" height="70" rx="12" fill="#9F2A2A" />
        <text x="20" y="484" font-weight="800" font-size="19px" fill="#FFFFFF">OVERALL ESF-2 VERDICT</text>
        <text x="310" y="484" font-weight="800" font-size="17.5px" fill="#FEE2E2">REJECT (Rules 4, 5)</text>
        <text x="560" y="484" font-weight="800" font-size="17.5px" fill="#FEE2E2">REJECT (Rules 2, 4)</text>
        <text x="780" y="484" font-weight="700" font-size="16px" fill="#FFFFFF">All 5 Pass</text>
        <text x="910" y="484" font-weight="900" font-size="16.5px" fill="#FFFFFF">UNANIMOUS REJECT</text>
      </g>

      <!-- Rich Biophysical Mechanism Panel -->
      <g transform="translate(0, 570)">
        <rect width="1040" height="770" class="inner-card" fill="#F8FAFC" />
        <text x="30" y="45" class="body-bold" font-size="21" fill="#0B1F33">Biophysical Failure Mechanism &amp; Diagnostic:</text>
        
        <g transform="translate(25, 75)">
          <rect width="990" height="105" rx="12" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5" />
          <text x="20" y="34" font-weight="700" font-size="18" fill="#1E40AF">1. Polar Anchor Persistence (Arm 1 · Pro557/Glu558):</text>
          <text x="20" y="68" class="body-p" font-size="17">Forms robust electrostatic &amp; hydrogen bonding networks with basic residues (Lys569, His542, Arg577).</text>
        </g>

        <g transform="translate(25, 200)">
          <rect width="990" height="105" rx="12" fill="#FFF7ED" stroke="#FED7AA" stroke-width="1.5" />
          <text x="20" y="34" font-weight="700" font-size="18" fill="#9A3412">2. Hydrophobic Delamination (Arm 2 · Phe573):</text>
          <text x="20" y="68" class="body-p" font-size="17">Unmodified canonical RNA lacks non-polar aromatic groups, causing rapid water penetration and peeling.</text>
        </g>

        <g transform="translate(25, 325)">
          <rect width="990" height="110" rx="12" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5" />
          <text x="20" y="36" font-weight="700" font-size="18" fill="#991B1B">3. Center-of-Mass Migration &amp; Early Gating:</text>
          <text x="20" y="70" class="body-p" font-size="17">Centroid drift (&gt;1.2 nm) triggers ESF-2 Rule 4, preventing false-positive advancement to costly wet-lab assays.</text>
        </g>

        <g transform="translate(25, 455)">
          <rect width="990" height="270" rx="12" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
          <text x="20" y="38" font-weight="800" font-size="18.5" fill="#0B1F33">Biophysical Takeaway for Computational RNA Design:</text>
          <text x="20" y="75" class="body-p" font-size="17">• Rigid-body docking places RNA in arbitrary shallow minima with high scores (-364.66).</text>
          <text x="20" y="112" class="body-p" font-size="17">• Explicit water solvates exposed phosphate backbones, inducing severe inter-arm torques.</text>
          <text x="20" y="150" class="body-p" font-size="17">• A 2–5 ns MD run is sufficient to unmask structural instability that static scoring cannot see.</text>
          <text x="20" y="188" class="body-p" font-size="17">• <tspan font-weight="700" fill="#0F5C56">ESF-2 acts as an indispensable computational triage filter before experimental commitment.</tspan></text>
        </g>
      </g>
    </g>
  </g>


  <!-- ================= COLUMN 3 (Right: x 2425, width 1110) ================= -->

  <!-- CARD 05: Solvation Energetics (y: 565, h: 1240) -->
  <g transform="translate(2425, 565)" filter="url(#panelShadow)">
    <rect width="1110" height="1240" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">05</text>
      <text x="75" y="28" class="sec-title">Solvation Energetics</text>
      <text x="75" y="58" class="sec-sub">End-State Free Energy Analysis (gmx_MMPBSA)</text>
    </g>

    <g transform="translate(35, 125)">
      <text x="0" y="25" class="body-p">Evaluated across trajectory frames 101–201 of the 2.0 ns run (the uncoupled window). Single trajectory without conformational entropy:</text>

      <!-- Stat Box 1: MM-GBSA -->
      <g transform="translate(0, 65)">
        <rect width="1040" height="165" rx="16" fill="#E6F6F4" stroke="#0F5C56" stroke-width="2" />
        <rect x="25" y="22" width="170" height="32" rx="6" fill="#0F5C56" />
        <text x="110" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">MM-GBSA (igb = 8)</text>
        
        <text x="25" y="102" font-weight="900" font-size="40" fill="#0B1F33">−0.15 ± 1.15 <tspan font-size="24" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="142" font-size="16.5" font-weight="600" fill="#0F5C56">Near-neutral energetic baseline  ·  Confidence interval spans zero</text>
      </g>

      <!-- Stat Box 2: MM-PBSA -->
      <g transform="translate(0, 255)">
        <rect width="1040" height="165" rx="16" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="22" width="170" height="32" rx="6" fill="#9F2A2A" />
        <text x="110" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">MM-PBSA (PB)</text>
        
        <text x="25" y="102" font-weight="900" font-size="40" fill="#9F2A2A">+11.98 ± 3.02 <tspan font-size="24" font-weight="600">kcal/mol</tspan></text>
        <text x="25" y="142" font-size="16.5" font-weight="600" fill="#9F2A2A">Thermodynamically unfavorable in finite-difference continuum solvent</text>
      </g>

      <g transform="translate(0, 455)">
        <text x="0" y="25" class="body-p">Per-residue decomposition confirms that unmodified nucleobases</text>
        <text x="0" y="58" class="body-p">provide near-zero binding energy at Phe573 (<tspan class="body-bold">−0.004 ± 5.0 kcal/mol</tspan>).</text>
        <text x="0" y="91" class="body-p">Nanomolar binding requires ~−12 kcal/mol. <tspan font-weight="800" fill="#9F2A2A">We do not have that.</tspan></text>
      </g>
    </g>
  </g>


  <!-- CARD 06: What We Will Say (y: 1835, h: 1350) -->
  <g transform="translate(2425, 1835)" filter="url(#panelShadow)">
    <rect width="1110" height="1350" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">06</text>
      <text x="75" y="28" class="sec-title">What We Will Say</text>
      <text x="75" y="58" class="sec-sub">Rigorous &amp; Defensible Conference Talking Points</text>
    </g>

    <g transform="translate(35, 125)">
      <!-- 5 Bullet Cards -->
      <g transform="translate(0, 10)">
        <!-- Bullet 1 -->
        <g transform="translate(0, 0)">
          <rect width="1040" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Static docking scores (−364.66) can be highly misleading false positives.</text>
        </g>

        <!-- Bullet 2 -->
        <g transform="translate(0, 82)">
          <rect width="1040" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">ESF-2 successfully rejected this candidate twice (ΔCOM &gt; 1.2 nm both runs).</text>
        </g>

        <!-- Bullet 3 -->
        <g transform="translate(0, 164)">
          <rect width="1040" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Unmodified canonical RNA cannot concurrently stabilize both epitope patches.</text>
        </g>

        <!-- Bullet 4 -->
        <g transform="translate(0, 246)">
          <rect width="1040" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">5-NapdU SOMAmers are a rational future design hypothesis, not simulated data.</text>
        </g>

        <!-- Bullet 5 -->
        <g transform="translate(0, 328)">
          <rect width="1040" height="66" class="inner-card" />
          <circle cx="35" cy="33" r="12" fill="#0F5C56" />
          <text x="65" y="41" class="tbl-txt-bold" font-size="18.5">Zero experimental overreach: No SPR, no BLI, no Fab competition claimed.</text>
        </g>
      </g>

      <!-- Navy One-Sentence Summary Card -->
      <g transform="translate(0, 425)">
        <rect width="1040" height="260" rx="18" fill="#0B1F33" stroke="#1E3A5F" stroke-width="2.5" />
        <rect x="30" y="25" width="170" height="32" rx="6" fill="#C4A35A" />
        <text x="115" y="47" font-weight="800" font-size="15" fill="#0B1F33" text-anchor="middle">ONE-SENTENCE PITCH</text>

        <text x="30" y="105" font-size="25" font-weight="700" fill="#FFFFFF">"A 46-nt unmodified RNA aimed at the</text>
        <text x="30" y="145" font-size="25" font-weight="700" fill="#FFFFFF">Trastuzumab cleft was rejected by ESF-2 in</text>
        <text x="30" y="185" font-size="25" font-weight="700" fill="#FFFFFF">two explicit MD runs;</text>
        <text x="30" y="225" font-size="26" font-weight="800" fill="#38BDF8">the physical filter is the deliverable."</text>
      </g>

      <!-- Rational SOMAmer Hypothesis Card -->
      <g transform="translate(0, 715)">
        <rect width="1040" height="460" class="inner-card" fill="#F8FAFC" />
        <text x="30" y="40" class="body-bold" font-size="20" fill="#0F5C56">Future Rational Design Hypothesis (Untested Chemical Biology):</text>
        <text x="30" y="78" class="body-p" font-size="17">• Canonical pyrimidines (U/C) lack aromatic surface area to stack with Phe573.</text>
        <text x="30" y="112" class="body-p" font-size="17">• Modifying Arm 2 with <tspan class="body-bold">5-(1-naphthylmethyl)-dU (5-NapdU)</tspan> provides hydrophobic bulk.</text>
        <text x="30" y="146" class="body-p" font-size="17">• 2'-OMe / 2'-Fluoro ribose modifications enhance in vivo serum nuclease resistance.</text>
        <text x="30" y="180" class="body-p" font-size="17">• This is a prospective chemical hypothesis — not a validated simulation result.</text>
      </g>
    </g>
  </g>


  <!-- CARD 07: Methodological Caveats & Prior Art (y: 3215, h: 1425) -->
  <g transform="translate(2425, 3215)" filter="url(#panelShadow)">
    <rect width="1110" height="1425" class="card-bg" fill="url(#cardGrad)" />
    
    <g transform="translate(35, 40)">
      <rect x="0" y="0" width="8" height="36" rx="4" fill="#0F5C56" />
      <text x="22" y="28" class="sec-num">07</text>
      <text x="75" y="28" class="sec-title">Caveats &amp; Prior Art</text>
      <text x="75" y="58" class="sec-sub">Scientific Transparency for Referees &amp; Judges</text>
    </g>

    <g transform="translate(35, 125)">
      <g transform="translate(0, 10)">
        <text x="0" y="25" class="body-p">• <tspan class="body-bold">Sampling Scale:</tspan> n = 2 independent runs from same NPT equilibration.</text>
        <text x="0" y="60" class="body-p">• <tspan class="body-bold">Generous Cutoff:</tspan> 4.5 Å binary contact threshold includes hydrogen atoms.</text>
        <text x="0" y="95" class="body-p">• <tspan class="body-bold">MM-PBSA Window:</tspan> Calculated over frames 101–201 (uncoupled phase).</text>
        <text x="0" y="130" class="body-p">• <tspan class="body-bold">Literature Audit:</tspan> HB5 targeted a Domain IV peptide (residues 606–625),</text>
        <text x="0" y="162" class="body-p">  not the Pro557/Phe573 cleft. Katsuba et al. (2025) previously ran ~600 ns MD.</text>
      </g>

      <!-- Prior Art Matrix Table -->
      <g transform="translate(0, 205)">
        <rect width="1040" height="44" class="tbl-header" />
        <text x="20" y="28" class="tbl-head-txt">Study / Group</text>
        <text x="260" y="28" class="tbl-head-txt">Target Epitope</text>
        <text x="560" y="28" class="tbl-head-txt">MD / Assay Method</text>
        <text x="840" y="28" class="tbl-head-txt">Outcome / Finding</text>

        <!-- Row 1 -->
        <rect y="48" width="1040" height="46" fill="#F8FAFC" />
        <text x="20" y="77" class="tbl-txt-bold">Mahlknecht (2013)</text>
        <text x="260" y="77" class="tbl-txt">Domain I / II</text>
        <text x="560" y="77" class="tbl-txt">In vitro SELEX</text>
        <text x="840" y="77" class="tbl-txt">Non-epitope binder</text>

        <!-- Row 2 -->
        <rect y="96" width="1040" height="46" fill="#FFFFFF" />
        <text x="20" y="125" class="tbl-txt-bold">He et al. (2017)</text>
        <text x="260" y="125" class="tbl-txt">Domain IV adjacent</text>
        <text x="560" y="125" class="tbl-txt">Cell SELEX</text>
        <text x="840" y="125" class="tbl-txt">Micromolar affinity</text>

        <!-- Row 3 -->
        <rect y="144" width="1040" height="46" fill="#F8FAFC" />
        <text x="20" y="173" class="tbl-txt-bold">Katsuba (2025)</text>
        <text x="260" y="173" class="tbl-txt">HER2 Domain IV</text>
        <text x="560" y="173" class="tbl-txt">600 ns Explicit MD</text>
        <text x="840" y="173" class="tbl-txt">Conformational drift</text>

        <!-- Row 4 (This work) -->
        <rect y="192" width="1040" height="48" fill="#FEE2E2" />
        <text x="20" y="222" class="tbl-txt-bold" fill="#9F2A2A">This Work (2026)</text>
        <text x="260" y="222" font-weight="700" fill="#9F2A2A">Pro557 / Phe573 Cleft</text>
        <text x="560" y="222" font-weight="700" fill="#9F2A2A">ESF-2 Gating (2–5 ns)</text>
        <text x="840" y="222" font-weight="800" fill="#9F2A2A">REJECT (Negative Filter)</text>
      </g>

      <!-- Forbidden Slogans Warning Card -->
      <g transform="translate(0, 480)">
        <rect width="1040" height="200" rx="16" fill="#FEE2E2" stroke="#9F2A2A" stroke-width="2" />
        <rect x="25" y="22" width="240" height="32" rx="6" fill="#9F2A2A" />
        <text x="145" y="44" font-weight="800" font-size="14.5" fill="#FFFFFF" text-anchor="middle">STRICT EDITORIAL DISCIPLINE</text>
        
        <text x="25" y="95" font-weight="800" font-size="18.5px" fill="#9F2A2A">Do not claim: "First epitope aptamer" · "Nanomolar lead"</text>
        <text x="25" y="130" font-weight="800" font-size="18.5px" fill="#9F2A2A">· "Trastuzumab blockade" · "100% dual-hotspot lock" · "NUPACK 4.0".</text>
        <text x="25" y="168" font-size="16.5px" font-weight="600" fill="#7F1D1D">The scientific value lies in honest negative gating and mechanistic failure diagnosis.</text>
      </g>
    </g>
  </g>


  <!-- ================= FOOTER SECTION (y: 4670 to 4760) ================= -->
  <g class="card-shadow">
    <rect x="65" y="4670" width="3470" height="90" rx="16" fill="#0B1F33" stroke="#1E3A5F" stroke-width="1.5" />
    <text x="105" y="4726" font-size="17" font-weight="600" fill="#FFFFFF">Direct Machine Data from Live ESF-2 JSONs  ·  Contact Cutoff: 4.5 Å  ·  HDOCK Score: −364.66 (Model 9)  ·  Dual MM-GBSA / PB Reporting</text>
    <text x="3500" y="4726" font-size="17" font-weight="700" fill="#E5C378" text-anchor="end">36 × 48 in Portrait  ·  NGIDD 2026 Poster Presentation  ·  NIT Raipur</text>
  </g>

</svg>
"""

out_svg = PACK_DIR / "NGIDD_2026_ESF2_POSTER.svg"
out_svg.write_text(svg_content)
print(f"Rendered SVG: {out_svg} ({out_svg.stat().st_size / 1024:.1f} KB)")

out_pdf = PACK_DIR / "NGIDD_2026_ESF2_POSTER.pdf"
out_png = PACK_DIR / "NGIDD_2026_ESF2_POSTER.png"

print("Exporting PNG Preview at 72 DPI...")
cairosvg.svg2png(url=str(svg_content.encode("utf-8")), write_to=str(out_png), dpi=72)
print(f"Exported PNG: {out_png}")

print("Exporting Print-Ready PDF...")
cairosvg.svg2pdf(url=str(svg_content.encode("utf-8")), write_to=str(out_pdf))
print(f"Exported PDF: {out_pdf}")
print("ALL DELIVERABLES SUCCESSFULLY CREATED!")
