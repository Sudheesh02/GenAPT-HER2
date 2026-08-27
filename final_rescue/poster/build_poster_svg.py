#!/usr/bin/env python3
"""Build print-ready scientific poster for NGIDD 2026 following AGY_POSTER_BUILD_PROMPT.md."""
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
      .title {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; fill: #FFFFFF; }}
      .kicker {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; fill: #C4A35A; letter-spacing: 1.5px; }}
      .meta {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; fill: #D6CBB8; }}
      .authors {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; fill: #FFFFFF; }}
      
      .sec-head {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 30px; fill: #0B1F33; }}
      .body-text {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-size: 18.5px; fill: #1A2332; line-height: 1.35; }}
      .body-bold {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 18.5px; fill: #1A2332; }}
      .mute-text {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-size: 15px; fill: #5B6570; }}
      .caption {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-size: 14px; font-style: italic; fill: #5B6570; }}
      
      .tbl-head {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 16px; fill: #FFFFFF; }}
      .tbl-cell {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-size: 15.5px; fill: #1A2332; }}
      .tbl-cell-bold {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 15.5px; fill: #1A2332; }}
      .tbl-fail {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 15.5px; fill: #9F2A2A; }}
      .tbl-pass {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 15.5px; fill: #0F5C56; }}
      
      .badge-title {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 16px; fill: #F8E8E8; }}
      .badge-main {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-weight: bold; font-size: 66px; fill: #FFFFFF; letter-spacing: 2px; }}
      .badge-sub {{ font-family: 'DejaVu Sans', 'Liberation Sans', 'Arial', sans-serif; font-size: 15px; fill: #F8E8E8; }}
      
      .card-bg {{ fill: #FFFFFF; stroke: #E6DCCB; stroke-width: 1.5px; }}
    </style>
    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#9F2A2A" />
    </marker>
  </defs>

  <!-- ================= PAGE BACKGROUND ================= -->
  <rect x="0" y="0" width="3600" height="4800" fill="#F7F3EA" />

  <!-- ================= HEADER BLOCK (y: 55 to 535) ================= -->
  <rect x="55" y="55" width="3490" height="480" rx="16" fill="#0B1F33" />
  <rect x="55" y="531" width="3490" height="4" fill="#C4A35A" />

  <!-- Header Left Content -->
  <text x="95" y="115" class="kicker" font-size="17">NGIDD 2026  ·  NIT Raipur  ·  Next-Generation Innovations in Drug Discovery</text>
  <text x="95" y="200" class="title" font-size="76">Early Stability Filtering for Computational RNA Aptamer Design</text>
  <text x="95" y="285" class="title" font-size="76">Against HER2 Domain IV</text>
  <text x="95" y="375" class="meta" font-size="16.5">Lead: unmodified 46-nt RNA  resc_chimera_kissing_seq20   ·   PDB 1N8Z   ·   CHARMM36m / TIP3P / 150 mM NaCl</text>
  <text x="95" y="445" class="authors" font-size="20">Sudheesh and team</text>

  <!-- Header Right REJECT Badge -->
  <rect x="2830" y="105" width="670" height="340" rx="16" fill="#9F2A2A" stroke="#F8E8E8" stroke-width="2" />
  <text x="3165" y="165" class="badge-title" text-anchor="middle">ESF-2 VERDICT</text>
  <text x="3165" y="275" class="badge-main" text-anchor="middle">REJECT</text>
  <text x="3165" y="365" class="badge-sub" text-anchor="middle">both independent productions</text>


  <!-- ================= COLUMN 1 (Left: x 55, width 1115) ================= -->

  <!-- CARD 1A: 1 · The problem (y: 555, h: 1530) -->
  <g transform="translate(55, 555)">
    <rect width="1115" height="1530" rx="18" class="card-bg" />
    <text x="25" y="55" class="sec-head">1  ·  The problem</text>
    <rect x="25" y="68" width="140" height="4" fill="#0F5C56" />

    <!-- Text Block 1 -->
    <text x="25" y="115" class="body-text">Trastuzumab binds a <tspan font-weight="bold">bipartite</tspan> cleft on HER2 Domain IV (PDB <tspan font-weight="bold">1N8Z</tspan>).</text>
    <text x="25" y="142" class="body-text">An RNA that copies that site must hold <tspan font-weight="bold">Pro557/Glu558</tspan> (polar) and</text>
    <text x="25" y="169" class="body-text"><tspan font-weight="bold">Phe573</tspan> (aromatic) at the same time, in water.</text>

    <!-- Geometry Table -->
    <g transform="translate(25, 205)">
      <rect width="1065" height="36" rx="6" fill="#0B1F33" />
      <text x="20" y="24" class="tbl-head">1N8Z Cα–Cα Residue Pair</text>
      <text x="800" y="24" class="tbl-head">Crystal Distance</text>

      <rect y="38" width="1065" height="34" fill="#F8FAFC" />
      <text x="20" y="61" class="tbl-cell">Pro557 – Phe573 (Primary Bipartite Span)</text>
      <text x="800" y="61" class="tbl-cell-bold">11.75 Å</text>

      <rect y="74" width="1065" height="34" fill="#FFFFFF" />
      <text x="20" y="97" class="tbl-cell">Glu558 – Phe573 (Polar-to-Aromatic Core)</text>
      <text x="800" y="97" class="tbl-cell-bold">8.16 Å</text>

      <rect y="110" width="1065" height="34" fill="#F8FAFC" />
      <text x="20" y="133" class="tbl-cell">Pro557 – Ala576 (Full Flanking Loop Face)</text>
      <text x="800" y="133" class="tbl-cell-bold">15.86 Å</text>
      <line x1="0" y1="146" x2="1065" y2="146" stroke="#E6DCCB" stroke-width="1.5" />
    </g>

    <text x="25" y="385" class="caption">The older "15.6 Å gap" is the full Pro557–Ala576 face, not Pro557–Phe573.</text>

    <text x="25" y="430" class="body-text">Phase 7 28-nt hairpins lost Phe573 in water. This campaign asked whether</text>
    <text x="25" y="457" class="body-text">a 46-nt multi-arm RNA, inverse-folded with gRNAde and docked with</text>
    <text x="25" y="484" class="body-text">HDOCKlite, could keep both patches in explicit solvent.</text>

    <!-- Claim Box -->
    <g transform="translate(25, 520)">
      <rect width="1065" height="150" rx="10" fill="#E7F2F0" stroke="#0F5C56" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0F5C56">What we claim</text>
      <text x="20" y="68" class="body-text">A 2–5 ns explicit-solvent filter (ESF-2) can reject a docking false</text>
      <text x="20" y="95" class="body-text">positive before long MD or wet lab. <tspan font-weight="bold">The filter is the contribution.</tspan></text>
      <text x="20" y="122" class="body-text"><tspan font-weight="bold">Not a binder.</tspan></text>
    </g>

    <!-- Figure A: Cleft Schematic -->
    <g transform="translate(25, 700)">
      <rect width="1065" height="420" rx="10" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33">Figure A  ·  HER2 Domain IV Bipartite Cleft Architecture</text>
      
      <!-- Protein Surface Boundary -->
      <path d="M 80,320 C 180,240 280,340 400,280 C 520,220 620,330 780,260 C 880,210 980,300 1020,350 L 1020,390 L 80,390 Z" fill="#E2E8F0" stroke="#CBD5E1" stroke-width="2" />
      <text x="120" y="365" class="mute-text" font-size="14">HER2 Extracellular Domain IV Surface (PDB 1N8Z)</text>

      <!-- Polar Anchor Site (Pro557 & Glu558) -->
      <circle cx="280" cy="240" r="28" fill="#0F4C81" stroke="#FFFFFF" stroke-width="3" />
      <text x="280" y="246" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="14" fill="#FFFFFF" text-anchor="middle">P557</text>
      
      <circle cx="345" cy="220" r="24" fill="#0F4C81" stroke="#FFFFFF" stroke-width="3" />
      <text x="345" y="226" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="13" fill="#FFFFFF" text-anchor="middle">E558</text>
      <text x="260" y="195" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#0F4C81">Polar Anchor</text>

      <!-- Hydrophobic Patch (Phe573 & Ala576) -->
      <polygon points="760,195 785,210 785,240 760,255 735,240 735,210" fill="#C2410C" stroke="#FFFFFF" stroke-width="3" />
      <text x="760" y="230" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="13" fill="#FFFFFF" text-anchor="middle">F573</text>

      <circle cx="850" cy="220" r="20" fill="#94A3B8" stroke="#FFFFFF" stroke-width="2" />
      <text x="850" y="225" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="12" fill="#FFFFFF" text-anchor="middle">A576</text>
      <text x="720" y="175" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#C2410C">Aromatic Pocket</text>

      <!-- Dimension Line 1: Pro557 to Phe573 (11.75 A) -->
      <line x1="280" y1="120" x2="760" y2="120" stroke="#0B1F33" stroke-width="2.5" />
      <line x1="280" y1="110" x2="280" y2="210" stroke="#0B1F33" stroke-width="1.5" stroke-dasharray="4,4" />
      <line x1="760" y1="110" x2="760" y2="190" stroke="#0B1F33" stroke-width="1.5" stroke-dasharray="4,4" />
      <rect x="470" y="102" width="120" height="34" rx="6" fill="#0B1F33" />
      <text x="530" y="125" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#FFFFFF" text-anchor="middle">11.75 Å</text>

      <!-- Dimension Line 2: Pro557 to Ala576 (15.86 A) -->
      <line x1="280" y1="70" x2="850" y2="70" stroke="#64748B" stroke-width="1.5" stroke-dasharray="5,5" />
      <line x1="850" y1="65" x2="850" y2="200" stroke="#64748B" stroke-width="1.5" stroke-dasharray="4,4" />
      <rect x="520" y="55" width="110" height="28" rx="4" fill="#E2E8F0" />
      <text x="575" y="74" font-family="'DejaVu Sans', sans-serif" font-size="13" fill="#475569" text-anchor="middle">15.86 Å (Loop)</text>

      <text x="530" y="305" class="caption" text-anchor="middle">Bipartite cleft, not a single pocket. Requires multi-arm geometry to bridge.</text>
    </g>

    <text x="25" y="1150" class="caption">Figure A: Trastuzumab-binding cleft on HER2 Domain IV showing spatial separation of contact centers.</text>
  </g>


  <!-- CARD 1B: 2 · Pipeline and ESF-2 (y: 2115, h: 2500) -->
  <g transform="translate(55, 2115)">
    <rect width="1115" height="2500" rx="18" class="card-bg" />
    <text x="25" y="55" class="sec-head">2  ·  Pipeline and ESF-2</text>
    <rect x="25" y="68" width="180" height="4" fill="#0F5C56" />

    <text x="25" y="115" class="body-text">Pipeline workflow conditioned on atomic coordinates:</text>
    <text x="25" y="145" class="body-bold">gRNAde 3D → ViennaRNA 2D → RhoFold → HDOCK → GROMACS MD → ESF-2</text>

    <!-- Figure B: Funnel Schematic (6 Steps) -->
    <g transform="translate(25, 175)">
      <!-- Step 1: gRNAde -->
      <rect x="0" y="0" width="340" height="75" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
      <text x="170" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33" text-anchor="middle">1. gRNAde Inverse Fold</text>
      <text x="170" y="56" class="mute-text" font-size="13" text-anchor="middle">100% genuine 3D coords</text>

      <!-- Step 2: ViennaRNA -->
      <rect x="360" y="0" width="340" height="75" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
      <text x="530" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33" text-anchor="middle">2. ViennaRNA 2D Filter</text>
      <text x="530" y="56" class="mute-text" font-size="13" text-anchor="middle">MFE &lt; −10, ED ≤ 0.18</text>

      <!-- Step 3: RhoFold -->
      <rect x="720" y="0" width="345" height="75" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5" />
      <text x="892" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#B45309" text-anchor="middle">3. RhoFold 3D Predict</text>
      <text x="892" y="56" class="mute-text" font-size="13" text-anchor="middle">Lead pLDDT 0.38 (bypassed)</text>

      <!-- Step 4: HDOCK -->
      <rect x="0" y="95" width="340" height="75" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
      <text x="170" y="127" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33" text-anchor="middle">4. HDOCKlite Docking</text>
      <text x="170" y="151" class="mute-text" font-size="13" text-anchor="middle">Top Score −364.66 (Model 9)</text>

      <!-- Step 5: MD -->
      <rect x="360" y="95" width="340" height="75" rx="8" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.5" />
      <text x="530" y="127" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33" text-anchor="middle">5. Explicit Solvent MD</text>
      <text x="530" y="151" class="mute-text" font-size="13" text-anchor="middle">2.0 ns + 5.0 ns on GPU</text>

      <!-- Step 6: ESF-2 REJECT -->
      <rect x="720" y="95" width="345" height="75" rx="8" fill="#9F2A2A" stroke="#7F1D1D" stroke-width="2" />
      <text x="892" y="127" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="17" fill="#FFFFFF" text-anchor="middle">6. ESF-2 Gating</text>
      <text x="892" y="151" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="14" fill="#F8E8E8" text-anchor="middle">UNANIMOUS REJECT</text>
    </g>

    <text x="25" y="385" class="mute-text">HDOCKlite score −364.66  ·  rest contacts 40 &gt; core 29</text>
    <text x="25" y="412" class="mute-text">RhoFold of the lead: pLDDT 0.38, C4′ RMSD 18.71 Å (failed 3D gate; still docked)</text>

    <!-- ESF-2 Rules Definition -->
    <text x="25" y="475" class="body-bold">Early Stability Filter (ESF-2) Rules — Reject if any rule triggers:</text>

    <g transform="translate(25, 495)">
      <rect width="1065" height="36" rx="6" fill="#0B1F33" />
      <text x="25" y="24" class="tbl-head">Rule #</text>
      <text x="140" y="24" class="tbl-head">Physical Stability Parameter</text>
      <text x="750" y="24" class="tbl-head">Rejection Threshold</text>

      <rect y="38" width="1065" height="34" fill="#F8FAFC" />
      <text x="25" y="61" class="tbl-cell-bold">Rule 1</text>
      <text x="140" y="61" class="tbl-cell">Phe573 Contact Occupancy (&lt; 4.5 Å)</text>
      <text x="750" y="61" class="tbl-fail">&lt; 50.0% of frames</text>

      <rect y="74" width="1065" height="34" fill="#FFFFFF" />
      <text x="25" y="97" class="tbl-cell-bold">Rule 2</text>
      <text x="140" y="97" class="tbl-cell">Pro557 Contact Occupancy (&lt; 4.5 Å)</text>
      <text x="750" y="97" class="tbl-fail">&lt; 50.0% of frames</text>

      <rect y="110" width="1065" height="34" fill="#F8FAFC" />
      <text x="25" y="133" class="tbl-cell-bold">Rule 3</text>
      <text x="140" y="133" class="tbl-cell">Core Epitope Specificity Share</text>
      <text x="750" y="133" class="tbl-fail">&lt; 40.0% of total contacts</text>

      <rect y="146" width="1065" height="34" fill="#FFFFFF" />
      <text x="25" y="169" class="tbl-cell-bold">Rule 4</text>
      <text x="140" y="169" class="tbl-cell">Center-of-Mass Drift (ΔCOM)</text>
      <text x="750" y="169" class="tbl-fail">&gt; 0.50 nm from t0</text>

      <rect y="182" width="1065" height="34" fill="#F8FAFC" />
      <text x="25" y="205" class="tbl-cell-bold">Rule 5</text>
      <text x="140" y="205" class="tbl-cell">Loop 573–576 Pocket Collapse</text>
      <text x="750" y="205" class="tbl-fail">True (Aromatic Delamination)</text>
      <line x1="0" y1="218" x2="1065" y2="218" stroke="#E6DCCB" stroke-width="1.5" />
    </g>

    <!-- Methodological Caveats -->
    <g transform="translate(25, 755)">
      <rect width="1065" height="150" rx="8" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1.5" />
      <text x="20" y="32" class="mute-text" font-size="14.5">Occupancy = frames with ≥1 contact at <tspan font-weight="bold">4.5 Å</tspan> (includes H). Not hydrogen-bond occupancy.</text>
      <text x="20" y="60" class="mute-text" font-size="14.5">The 2.0 ns and 5.0 ns files are <tspan font-weight="bold">two productions from the same NPT state</tspan> (rvdw 0.9 vs 1.0 nm).</text>
      <text x="20" y="88" class="mute-text" font-size="14.5">Not one 5 ns movie. Not velocity replicas. MD species: unmodified 2′-OH canonical RNA.</text>
      <text x="20" y="116" class="mute-text" font-size="14.5">NUPACK 4.0 was not run. ViennaRNA 2.7.2 multi-parameter nearest-neighbor models evaluated.</text>
    </g>
  </g>


  <!-- ================= COLUMN 2 (Center: x 1205, width 1200) ================= -->

  <!-- CARD 2A: 3 · Two productions, one verdict (y: 555, h: 2580) -->
  <g transform="translate(1205, 555)">
    <rect width="1200" height="2580" rx="18" class="card-bg" />
    <text x="30" y="55" class="sec-head">3  ·  Two productions, one verdict</text>
    <rect x="30" y="68" width="220" height="4" fill="#0F5C56" />

    <text x="30" y="115" class="body-text">Production 1 keeps Pro557 and loses Phe573 after ~1.1 ns. Production 2 keeps</text>
    <text x="30" y="142" class="body-text">Phe573 and loses Pro557 after ~2.5 ns. COM drift exceeds 0.50 nm in both.</text>

    <!-- Embedded Occupancy SVG / PNG -->
    <g transform="translate(30, 175)">
      <rect width="1140" height="1350" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5" />
      <image href="data:image/png;base64,{occ_png_b64}" x="10" y="10" width="1120" height="1330" preserveAspectRatio="xMidYMid meet" />
    </g>

    <!-- Caption -->
    <g transform="translate(30, 1550)">
      <text x="0" y="24" class="caption" font-size="14.5">Rolling occupancy (0.20 ns window) and protein–RNA COM. Cutoff 4.5 Å, binary ≥1 contact.</text>
      <text x="0" y="50" class="caption" font-size="14.5">JSON: <tspan font-family="monospace">esf2/..._esf2.json</tspan> (2 ns) and <tspan font-family="monospace">esf2_5ns/..._5ns_esf2.json</tspan> (5 ns).</text>
      <text x="0" y="76" class="caption" font-size="14.5">Orthogonal 2 ns ΔSASA (MDTraj): 2059.7 → 0 Å². Late 2 ns H-bond is non-epitope Trp499–G1, not G13–Pro557.</text>
    </g>

    <!-- Figure C: See-Saw Cartoon -->
    <g transform="translate(30, 1660)">
      <rect width="1140" height="300" rx="10" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0B1F33">Figure C  ·  See-Saw Hinge Rocking Mechanism (n = 2 Independent Productions)</text>

      <!-- Panel 1: Production 1 -->
      <g transform="translate(40, 60)">
        <rect width="500" height="210" rx="8" fill="#FFFFFF" stroke="#CBD5E1" />
        <text x="20" y="30" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#0B1F33">Production 1 (2.0 ns)</text>
        <!-- Arm 1 Lock -->
        <circle cx="100" cy="110" r="22" fill="#0F4C81" />
        <text x="100" y="115" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="11" fill="#FFFFFF" text-anchor="middle">P557</text>
        <text x="100" y="155" class="tbl-pass" font-size="13" text-anchor="middle">Arm 1: 100% Lock</text>

        <!-- Fulcrum / Hinge -->
        <line x1="122" y1="110" x2="380" y2="70" stroke="#0B1F33" stroke-width="5" />
        <polygon points="240,120 255,95 225,95" fill="#64748B" />

        <!-- Arm 2 Peel -->
        <polygon points="380,55 395,70 395,90 380,105 365,90 365,70" fill="#C2410C" />
        <text x="380" y="83" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="11" fill="#FFFFFF" text-anchor="middle">F573</text>
        
        <!-- Red Peel Arrow -->
        <path d="M 380,50 Q 410,20 440,35" fill="none" stroke="#9F2A2A" stroke-width="3" />
        <text x="380" y="155" class="tbl-fail" font-size="13" text-anchor="middle">Arm 2: Peels at 1.1 ns</text>
      </g>

      <!-- Panel 2: Production 2 -->
      <g transform="translate(600, 60)">
        <rect width="500" height="210" rx="8" fill="#FFFFFF" stroke="#CBD5E1" />
        <text x="20" y="30" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#0B1F33">Production 2 (5.0 ns)</text>
        
        <!-- Arm 1 Slip -->
        <circle cx="100" cy="70" r="22" fill="#0F4C81" />
        <text x="100" y="75" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="11" fill="#FFFFFF" text-anchor="middle">P557</text>
        <!-- Red Slip Arrow -->
        <path d="M 100,45 Q 70,15 40,30" fill="none" stroke="#9F2A2A" stroke-width="3" />
        <text x="100" y="155" class="tbl-fail" font-size="13" text-anchor="middle">Arm 1: Slips (49.1%)</text>

        <!-- Fulcrum / Hinge -->
        <line x1="100" y1="70" x2="380" y2="110" stroke="#0B1F33" stroke-width="5" />
        <polygon points="240,120 255,95 225,95" fill="#64748B" />

        <!-- Arm 2 Lock -->
        <polygon points="380,95 395,110 395,130 380,145 365,130 365,110" fill="#C2410C" />
        <text x="380" y="123" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="11" fill="#FFFFFF" text-anchor="middle">F573</text>
        <text x="380" y="175" class="tbl-pass" font-size="13" text-anchor="middle">Arm 2: 100% Engaged</text>
      </g>
    </g>

    <text x="30" y="2000" class="caption">Not a dual lock. Anti-correlated see-saw hinge rocking; unmodified RNA lacks stiffness to hold both.</text>
  </g>


  <!-- CARD 2B: 4 · ESF-2 scorecard (live JSON) (y: 3165, h: 1450) -->
  <g transform="translate(1205, 3165)">
    <rect width="1200" height="1450" rx="18" class="card-bg" />
    <text x="30" y="55" class="sec-head">4  ·  ESF-2 scorecard (live JSON)</text>
    <rect x="30" y="68" width="220" height="4" fill="#0F5C56" />

    <!-- Table -->
    <g transform="translate(30, 105)">
      <rect width="1140" height="40" rx="6" fill="#0B1F33" />
      <text x="20" y="26" class="tbl-head">Stability Metric</text>
      <text x="270" y="26" class="tbl-head">2.0 ns Production</text>
      <text x="560" y="26" class="tbl-head">5.0 ns Production</text>
      <text x="840" y="26" class="tbl-head">ESF-2 Gate</text>
      <text x="980" y="26" class="tbl-head">Verdict Call</text>

      <!-- Row 1: Phe573 -->
      <rect y="44" width="1140" height="38" fill="#F8FAFC" />
      <text x="20" y="68" class="tbl-cell-bold">Phe573 occupancy</text>
      <text x="270" y="68" class="tbl-cell">55.2% (peel ~1.1 ns)</text>
      <text x="560" y="68" class="tbl-cell-bold">100.0%</text>
      <text x="840" y="68" class="tbl-cell">≥ 50%</text>
      <text x="980" y="68" class="tbl-pass">Pass / Pass</text>

      <!-- Row 2: Pro557 -->
      <rect y="84" width="1140" height="38" fill="#FFFFFF" />
      <text x="20" y="108" class="tbl-cell-bold">Pro557 occupancy</text>
      <text x="270" y="108" class="tbl-cell-bold">100.0%</text>
      <text x="560" y="108" class="tbl-fail">49.1% (slip ~2.5 ns)</text>
      <text x="840" y="108" class="tbl-cell">≥ 50%</text>
      <text x="980" y="108" class="tbl-fail">5 ns FAIL</text>

      <!-- Row 3: Glu558 -->
      <rect y="124" width="1140" height="38" fill="#F8FAFC" />
      <text x="20" y="148" class="tbl-cell-bold">Glu558 occupancy</text>
      <text x="270" y="148" class="tbl-cell">100.0%</text>
      <text x="560" y="148" class="tbl-cell">95.6%</text>
      <text x="840" y="148" class="tbl-cell">info</text>
      <text x="980" y="148" class="tbl-cell">—</text>

      <!-- Row 4: Core share -->
      <rect y="164" width="1140" height="38" fill="#FFFFFF" />
      <text x="20" y="188" class="tbl-cell-bold">Core epitope share</text>
      <text x="270" y="188" class="tbl-cell">47.4% (rest 52.6%)</text>
      <text x="560" y="188" class="tbl-cell">73.0% (rest 27.0%)</text>
      <text x="840" y="188" class="tbl-cell">≥ 40%</text>
      <text x="980" y="188" class="tbl-pass">Pass as coded</text>

      <!-- Row 5: Delta COM -->
      <rect y="204" width="1140" height="38" fill="#F8E8E8" />
      <text x="20" y="228" class="tbl-fail">ΔCOM (Centroid drift)</text>
      <text x="270" y="228" class="tbl-fail">1.441 nm</text>
      <text x="560" y="228" class="tbl-fail">1.256 nm</text>
      <text x="840" y="228" class="tbl-cell">≤ 0.50 nm</text>
      <text x="980" y="228" class="tbl-fail">FAIL both</text>

      <!-- Row 6: Loop collapse -->
      <rect y="244" width="1140" height="38" fill="#FFFFFF" />
      <text x="20" y="268" class="tbl-cell-bold">Loop 573–576 collapse</text>
      <text x="270" y="268" class="tbl-fail">true</text>
      <text x="560" y="268" class="tbl-cell">false</text>
      <text x="840" y="268" class="tbl-cell">must be false</text>
      <text x="980" y="268" class="tbl-fail">FAIL 2 ns</text>

      <!-- Row 7: Overall Verdict -->
      <rect y="284" width="1140" height="44" fill="#9F2A2A" />
      <text x="20" y="312" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#FFFFFF">ESF-2 OVERALL VERDICT</text>
      <text x="270" y="312" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15.5" fill="#F8E8E8">REJECT (rules 4, 5)</text>
      <text x="560" y="312" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15.5" fill="#F8E8E8">REJECT (rules 2, 4)</text>
      <text x="840" y="312" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15.5" fill="#FFFFFF">all five pass</text>
      <text x="980" y="312" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15.5" fill="#FFFFFF">UNANIMOUS REJECT</text>
      <line x1="0" y1="330" x2="1140" y2="330" stroke="#E6DCCB" stroke-width="1.5" />
    </g>

    <text x="30" y="490" class="mute-text" font-size="15.5">n = 2 short productions from one NPT start. Complementary single-arm persistence. Not a dual-hotspot lock.</text>
  </g>


  <!-- ================= COLUMN 3 (Right: x 2440, width 1105) ================= -->

  <!-- CARD 3A: 5 · Energetics (y: 555, h: 1190) -->
  <g transform="translate(2440, 555)">
    <rect width="1105" height="1190" rx="18" class="card-bg" />
    <text x="25" y="55" class="sec-head">5  ·  Energetics</text>
    <rect x="25" y="68" width="130" height="4" fill="#0F5C56" />

    <text x="25" y="110" class="mute-text" font-size="14.5">gmx_MMPBSA on frames 101–201 of 2 ns production (the peeled window).</text>
    <text x="25" y="132" class="mute-text" font-size="14.5">Single-trajectory. No entropy. Not a Kd.</text>

    <!-- Stat Card 1: MM-GBSA -->
    <g transform="translate(25, 160)">
      <rect width="1055" height="115" rx="10" fill="#E7F2F0" stroke="#0F5C56" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#0F5C56">MM-GBSA Net Free Energy</text>
      <text x="20" y="75" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="28" fill="#0B1F33">−0.15 ± 1.15 kcal/mol</text>
      <text x="20" y="100" class="mute-text" font-size="14">includes zero  ·  igb = 8  ·  near-neutral baseline</text>
    </g>

    <!-- Stat Card 2: MM-PBSA -->
    <g transform="translate(25, 295)">
      <rect width="1055" height="115" rx="10" fill="#F8E8E8" stroke="#9F2A2A" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#9F2A2A">MM-PBSA Net Free Energy</text>
      <text x="20" y="75" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="28" fill="#9F2A2A">+11.98 ± 3.02 kcal/mol</text>
      <text x="20" y="100" class="mute-text" font-size="14">unfavorable  ·  report both models</text>
    </g>

    <text x="25" y="445" class="body-text">Per-residue Pro557 −0.038 ± 3.5 and Phe573 −0.004 ± 5.0 kcal/mol</text>
    <text x="25" y="472" class="body-text">are noise. Nanomolar is ~−12 kcal/mol. <tspan font-weight="bold">We do not have that.</tspan></text>
  </g>


  <!-- CARD 3B: 6 · What we will say (y: 1775, h: 1510) -->
  <g transform="translate(2440, 1775)">
    <rect width="1105" height="1510" rx="18" class="card-bg" />
    <text x="25" y="55" class="sec-head">6  ·  What we will say</text>
    <rect x="25" y="68" width="160" height="4" fill="#0F5C56" />

    <!-- 5 Bullet Points -->
    <g transform="translate(25, 105)">
      <circle cx="10" cy="10" r="4" fill="#0F5C56" />
      <text x="25" y="16" class="body-text">Docking can score well and still fail in water.</text>

      <circle cx="10" cy="55" r="4" fill="#0F5C56" />
      <text x="25" y="61" class="body-text">ESF-2 rejected this pose twice, with ΔCOM &gt; 1.2 nm both times.</text>

      <circle cx="10" cy="100" r="4" fill="#0F5C56" />
      <text x="25" y="106" class="body-text">Unmodified RNA did not hold Pro557 and Phe573 concurrently.</text>

      <circle cx="10" cy="145" r="4" fill="#0F5C56" />
      <text x="25" y="151" class="body-text">5-NapdU / 2′-F / 2′-OMe are future chemistry, not a computed result.</text>

      <circle cx="10" cy="190" r="4" fill="#0F5C56" />
      <text x="25" y="196" class="body-text">No SPR, no Fab competition, no Kd.</text>
    </g>

    <!-- Navy One-Sentence Summary Box -->
    <g transform="translate(25, 335)">
      <rect width="1055" height="175" rx="12" fill="#0B1F33" />
      <text x="25" y="35" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="14" fill="#C4A35A">One sentence</text>
      <text x="25" y="75" font-family="'DejaVu Sans', sans-serif" font-size="20" fill="#FFFFFF">A 46-nt unmodified RNA aimed at the trastuzumab</text>
      <text x="25" y="105" font-family="'DejaVu Sans', sans-serif" font-size="20" fill="#FFFFFF">cleft was rejected by ESF-2 in two short explicit-solvent</text>
      <text x="25" y="135" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="20" fill="#FFFFFF">productions; the filter is the deliverable.</text>
    </g>
  </g>


  <!-- CARD 3C: 7 · Caveats for judges (y: 3315, h: 1300) -->
  <g transform="translate(2440, 3315)">
    <rect width="1105" height="1300" rx="18" class="card-bg" />
    <text x="25" y="55" class="sec-head">7  ·  Caveats for judges</text>
    <rect x="25" y="68" width="160" height="4" fill="#0F5C56" />

    <text x="25" y="115" class="body-text">n = 2, same NPT seed, different rvdw. Occupancy is generous (4.5 Å,</text>
    <text x="25" y="142" class="body-text">any H). MMPBSA used the unbound half of the 2 ns run. Literature</text>
    <text x="25" y="169" class="body-text">recap is not PRISMA. HB5 is a Domain IV peptide (residues 606–625),</text>
    <text x="25" y="196" class="body-text">not Pro557/Phe573. Katsuba 2025 already ran ~600 ns MD on other</text>
    <text x="25" y="223" class="body-text">HER2 aptamers.</text>

    <!-- Banned Words Box -->
    <g transform="translate(25, 270)">
      <rect width="1055" height="120" rx="10" fill="#F8E8E8" stroke="#9F2A2A" stroke-width="1.5" />
      <text x="20" y="32" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="15" fill="#9F2A2A">Strict Scientific Discipline:</text>
      <text x="20" y="65" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#9F2A2A">Do not say: first epitope aptamer · nanomolar · trastuzumab blockade</text>
      <text x="20" y="95" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="16" fill="#9F2A2A">· 100% dual lock · NUPACK 4.0.</text>
    </g>
  </g>


  <!-- ================= FOOTER BLOCK (y: 4635 to 4745) ================= -->
  <rect x="55" y="4635" width="3490" height="110" rx="12" fill="#0B1F33" />
  <text x="95" y="4700" font-family="'DejaVu Sans', sans-serif" font-size="14.5" fill="#FFFFFF">Numbers from live ESF-2 JSON  ·  occupancy cutoff 4.5 Å  ·  HDOCK −364.66 (model 9)  ·  GB and PB both reported  ·  5-NapdU not simulated</text>
  <text x="3500" y="4700" font-family="'DejaVu Sans', sans-serif" font-weight="bold" font-size="14.5" fill="#C4A35A" text-anchor="end">36 × 48 in portrait  ·  methods / negative result</text>

</svg>
"""

out_svg = PACK_DIR / "NGIDD_2026_ESF2_POSTER.svg"
out_svg.write_text(svg_content)
print(f"Generated SVG: {out_svg} ({out_svg.stat().st_size / 1024:.1f} KB)")

out_pdf = PACK_DIR / "NGIDD_2026_ESF2_POSTER.pdf"
out_png = PACK_DIR / "NGIDD_2026_ESF2_POSTER.png"

print("Rendering PDF...")
cairosvg.svg2pdf(url=str(out_svg), write_to=str(out_pdf))
print(f"Generated PDF: {out_pdf} ({out_pdf.stat().st_size / (1024*1024):.2f} MB)")

print("Rendering PNG (150 DPI preview)...")
cairosvg.svg2png(url=str(out_svg), write_to=str(out_png), dpi=150)
print(f"Generated PNG: {out_png} ({out_png.stat().st_size / (1024*1024):.2f} MB)")
print("ALL POSTER ARTIFACTS GENERATED SUCCESSFULLY!")
