# BUILD THIS POSTER NOW — NGIDD 2026 (do not use Adobe Illustrator)

You are on Linux. **Do not try to launch Adobe Illustrator.** Illustrator is not installed and has no Linux CLI.

Build a **print-ready scientific poster** as **SVG + PDF + PNG** using Python (svgwrite or raw SVG) and optionally Inkscape CLI for PDF/PNG export.

**Output directory (create if needed):**
`/home/sudheesh02/bioe3/final_rescue/poster/illustrator_pack/`

Write:
1. `NGIDD_2026_ESF2_POSTER.svg`  — master, editable in Illustrator later on Windows/Mac
2. `NGIDD_2026_ESF2_POSTER.pdf`  — print file
3. `NGIDD_2026_ESF2_POSTER.png`  — 150 DPI preview

**Physical size (locked):**
- **Width 36 inches**
- **Height 48 inches**
- **Portrait**
- SVG `viewBox="0 0 2592 3456"` if 72 user-units/inch, **or** `0 0 3600 4800` if 100 units/inch. Pick one scale and use it for ALL coordinates. Recommend **100 units = 1 inch**, so canvas **3600 × 4800**.

Do **not** reuse `build_poster.js` / the 48×36 landscape PPTX. That size is wrong. This board is **36 wide × 48 tall**.

Do **not** invent numbers. Use only the numbers in this prompt.

---

## 0. Forbidden (if any of these appear, the poster fails)

Do NOT write:
- first epitope aptamer / first in scientific history / 0% of published aptamers
- nanomolar lead / trastuzumab blockade / 100% dual-hotspot lock
- NUPACK 4.0 (it was not run)
- HDOCK score −187.4  (correct is **−364.66**)
- 5 ns as a “continuation” of 2 ns
- Pro557 100% for 5 ns  (correct 5 ns Pro557 = **49.1%**)
- Phe573 52.8%  (that was a hardcoded fake)
- 5-NapdU already modeled / π–π lock validated
- occupancy cutoff “<4.0 Å” for ESF-2 (it is **4.5 Å**)

Tone: methods + negative result. Calm, sparse, journal-poster. Not a startup pitch.

---

## 1. Canvas, margins, grid

**Background:** `#F7F3EA` (warm paper). Not pure white, not dark mode.

**Page margins:** 0.55 in all sides  
Safe area: x = 0.55–35.45 in, y = 0.55–47.45 in

**Header block:** y = 0.55 to 5.35 in (full width inside margins)  
**Footer block:** y = 46.35 to 47.45 in  
**Body:** y = 5.55 to 46.15 in

**Three columns** in the body, gutters 0.35 in:

| Col | x (in) | width (in) |
|---|---|---|
| 1 left | 0.55 | 11.15 |
| 2 center | 12.05 | 12.00 |
| 3 right | 24.40 | 11.05 |

**Cards:** white `#FFFFFF`, no drop-shadow blur > 4px, 1.5 pt stroke `#E6DCCB` optional. 0.18 in corner radius max. **0.22 in padding** inside every card.

**Vertical rhythm:** 0.28 in between stacked cards in a column.

---

## 2. Color tokens (use ONLY these)

```
NAVY    #0B1F33    header, titles, one-sentence box
INK     #1A2332    body text
MUTE    #5B6570    captions, caveats
TEAL    #0F5C56    methods / claim
TEALBG  #E7F2F0    claim fill
RUST    #9F2A2A    REJECT / FAIL
RUSTBG  #F8E8E8    FAIL cells, PB card
GOLD    #C4A35A    4 px gold hairline under header only
BLUE    #0F4C81    Pro557
ORANGE  #C2410C    Phe573
PAPER   #F7F3EA    page
WHITE   #FFFFFF    cards
RULE    #E6DCCB    table lines
```

No rainbow, no gradients except a flat header. No icons from the web. No stock photos. No AI “hero RNA” art.

**Type:**
- Titles: DejaVu Sans / Liberation Sans / Calibri equivalent, **bold**
- Body: same family, regular
- Tables: same family, 0.20–0.24 in (≈14–17 pt at poster scale)
- SVG `font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif"`

**Type sizes at 36×48 in (must read from 4–5 ft):**

| Role | Size |
|---|---|
| Title | 78–86 pt |
| Header kicker | 16–18 pt |
| Section heads | 28–32 pt |
| Body | 18–20 pt |
| Table | 15–17 pt |
| Captions | 14–15 pt |
| Footer | 13–14 pt |
| REJECT badge | 56–64 pt |

Line-height 1.25. Do not hyphenate titles.

---

## 3. Header (y 0.55–5.35)

Full-width navy rectangle `#0B1F33`.

**Gold hairline** 4 px / 0.04 in directly under the navy, color `#C4A35A`.

Left side of header (x 0.75, width 26.5 in):
- Kicker, gold, 16 pt, tracking slightly open:  
  `NGIDD 2026  ·  NIT Raipur  ·  Next-Generation Innovations in Drug Discovery`
- Title, white, 82 pt bold, two lines:  
  `Early Stability Filtering for Computational RNA Aptamer Design`  
  `Against HER2 Domain IV`
- Meta, `#D6CBB8`, 16 pt:  
  `Lead: unmodified 46-nt RNA  resc_chimera_kissing_seq20   ·   PDB 1N8Z   ·   CHARMM36m / TIP3P / 150 mM NaCl`
- Authors, white, 18 pt: `Sudheesh and team`

**REJECT badge** (right of header):
- Rectangle x ≈ 28.6 in, y ≈ 1.05 in, w 6.7 in, h 3.4 in, fill `#9F2A2A`
- `ESF-2 VERDICT` 14 pt, `#F8E8E8`, centered
- `REJECT` 60 pt bold white, centered
- `both independent productions` 14 pt `#F8E8E8`, centered

---

## 4. Footer (y 46.35–47.45)

Navy bar full width.
White/gold 13.5 pt:

Left: `Numbers from live ESF-2 JSON  ·  occupancy cutoff 4.5 Å  ·  HDOCK −364.66 (model 9)  ·  GB and PB both reported  ·  5-NapdU not simulated`

Right: `36 × 48 in portrait  ·  methods / negative result`

---

## 5. Column 1 cards (left)

### Card 1A — “1  ·  The problem”  (height ≈ 10.6 in)

Section head teal underline 4 px.

Body (18–19 pt):
> Trastuzumab binds a **bipartite** cleft on HER2 Domain IV (PDB **1N8Z**). An RNA that copies that site must hold **Pro557/Glu558** (polar) and **Phe573** (aromatic) at the same time, in water.

**Geometry table** (white header navy):

| 1N8Z Cα–Cα | Distance |
|---|---|
| Pro557–Phe573 | **11.75 Å** |
| Glu558–Phe573 | **8.16 Å** |
| Pro557–Ala576 | **15.86 Å** |

Caption 14 pt mute italic:  
`The older “15.6 Å gap” is the full Pro557–Ala576 face, not Pro557–Phe573.`

Then 18 pt:  
> Phase 7 28-nt hairpins lost Phe573 in water. This campaign asked whether a 46-nt multi-arm RNA, inverse-folded with gRNAde and docked with HDOCKlite, could keep both patches in explicit solvent.

**Claim box** fill `#E7F2F0`, teal label `What we claim`:  
> A 2–5 ns explicit-solvent filter (ESF-2) can reject a docking false positive before long MD or wet lab. **The filter is the contribution. Not a binder.**

**Figure A (draw as SVG, do not download BioRender):** schematic of Domain IV cleft. Grey protein surface. Gold dots labeled Pro557 and Glu558. Orange hexagon/dot labeled Phe573. Dimension line **11.75 Å** between 557 and 573. Lighter dimension **15.86 Å** 557 to 576. No RNA. No antibody photorealism. Caption: `Bipartite cleft, not a single pocket.`

### Card 1B — “2  ·  Pipeline and ESF-2”  (fills rest of column to y 46.15)

Body:
> gRNAde (real 3D coords) → ViennaRNA 2D → RhoFold → HDOCKlite model 9 → GROMACS GPU MD → ESF-2

Mute 15 pt:  
`HDOCKlite score −364.66  ·  rest contacts 40 > core 29`  
`RhoFold of the lead: pLDDT 0.38, C4′ RMSD 18.71 Å (failed our own 3D gate; still docked)`

**Figure B (SVG schematic):** six rounded rectangles in a vertical or 2×3 flow, labeled:

1. gRNAde  
2. ViennaRNA  
3. RhoFold  
4. HDOCK −364.66  
5. MD 2 ns + 5 ns  
6. ESF-2 **REJECT**

Box 6 fill `#9F2A2A` white text. Tiny note on box 3: `pLDDT 0.38`.

Then `Reject if any rule is true` + table:

| # | Rule | Fail if |
|---|---|---|
| 1 | Phe573 occupancy | < 50% |
| 2 | Pro557 occupancy | < 50% |
| 3 | Core epitope share | < 40% |
| 4 | ΔCOM (end − t0) | > 0.50 nm |
| 5 | Loop 573–576 collapse | true |

Mute 15 pt:  
> Occupancy = frames with ≥1 contact at **4.5 Å** (includes H). Not hydrogen-bond occupancy. The 2.0 ns and 5.0 ns files are **two productions from the same NPT state** (rvdw 0.9 vs 1.0 nm). Not one 5 ns movie. Not velocity replicas. MD species: unmodified 2′-OH RNA. NUPACK 4.0 was not run.

---

## 6. Column 2 cards (center — this is the visual heart)

### Card 2A — “3  ·  Two productions, one verdict”  (height ≈ 22.2 in)

Body 18 pt:  
> Production 1 keeps Pro557 and loses Phe573 after ~1.1 ns. Production 2 keeps Phe573 and loses Pro557 after ~2.5 ns. COM drift exceeds the 0.50 nm gate in both.

**EMBED THIS FILE (do not redraw the data, do not put extra labels on the traces):**

`/home/sudheesh02/bioe3/final_rescue/poster/assets/occupancy_two_productions.svg`

Prefer the **SVG**. Fallback PNG at same stem `.png` (already fixed: ΔCOM and REJECT sit in reserved bands, not on the lines).

Place the figure with **contain** fit, ~11.4 in wide, ~13.2 in tall, **white** behind it. Do not stretch. Do not add a second ΔCOM label on top of it.

Caption 14 pt italic mute:  
> Rolling occupancy (0.20 ns window) and protein–RNA COM. Cutoff 4.5 Å, binary ≥1 contact. JSON: `esf2/..._esf2.json` (2 ns) and `esf2_5ns/..._5ns_esf2.json` (5 ns). Orthogonal 2 ns ΔSASA (MDTraj): 2059.7 → 0 Å². Late 2 ns H-bond is non-epitope Trp499–G1, not G13–Pro557.

Optional tiny **Figure C** under caption (SVG, 11.4 × 2.4 in): two cartoons, “see-saw”, labeled n = 2. Left: RNA arm on 557, 573 peeling. Right: RNA arm on 573, 557 slipping. Red drift arrows. Title: `Not a dual lock.` No SOMAmer, no naphthyl rings.

### Card 2B — “4  ·  ESF-2 scorecard (live JSON)”  (remaining height)

Table — FAIL cells use rust text `#9F2A2A` bold. PASS teal `#0F5C56`. Header row navy fill white text.

| Metric | 2.0 ns production | 5.0 ns production | Gate | Call |
|---|---|---|---|---|
| Phe573 occupancy | 55.2% (peel ~1.1 ns) | 100.0% | ≥ 50% | 2 ns pass / 5 ns pass |
| Pro557 occupancy | 100.0% | 49.1% (slip ~2.5 ns) | ≥ 50% | **5 ns FAIL** |
| Glu558 occupancy | 100.0% | 95.6% | info | — |
| Core epitope share | 47.4% (rest 52.6%) | 73.0% (rest 27.0%) | ≥ 40% | pass as coded |
| ΔCOM | **1.441 nm** | **1.256 nm** | ≤ 0.50 nm | **FAIL both** |
| Loop 573–576 collapse | **true** | false | must be false | **FAIL 2 ns** |
| **ESF-2 verdict** | **REJECT (rules 4, 5)** | **REJECT (rules 2, 4)** | all five | **UNANIMOUS REJECT** |

One line under table, 15 pt mute:  
`n = 2 short productions from one NPT start. Complementary single-arm persistence. Not a dual-hotspot lock.`

---

## 7. Column 3 cards (right)

### Card 3A — “5  ·  Energetics”  (height ≈ 9.6 in)

15 pt mute:  
`gmx_MMPBSA on frames 101–201 of the 2 ns production (the peeled window). Single-trajectory. No entropy. Not a Kd.`

Two stacked stat cards:

1. Fill `#E7F2F0`  
   label `MM-GBSA` teal  
   value `−0.15 ± 1.15 kcal/mol` 28 pt navy bold  
   `includes zero  ·  igb = 8`

2. Fill `#F8E8E8`  
   label `MM-PBSA` rust  
   value `+11.98 ± 3.02 kcal/mol` 28 pt rust bold  
   `unfavorable  ·  report both models`

Then 16 pt:  
`Per-residue Pro557 −0.038 ± 3.5 and Phe573 −0.004 ± 5.0 kcal/mol are noise. Nanomolar is ~−12 kcal/mol. We do not have that.`

### Card 3B — “6  ·  What we will say”  (height ≈ 12.4 in)

Five bullets, 18 pt, hanging indent, no unicode emoji:
- Docking can score well and still fail in water.
- ESF-2 rejected this pose twice, with ΔCOM > 1.2 nm both times.
- Unmodified RNA did not hold Pro557 and Phe573 in the same trajectory.
- 5-NapdU / 2′-F / 2′-OMe are future chemistry, not a computed result.
- No SPR, no Fab competition, no Kd.

**Navy box** at bottom of this card, 3.3 in tall, padding 0.22 in:  
Gold 13 pt: `One sentence`  
White 20 pt:  
> A 46-nt unmodified RNA aimed at the trastuzumab cleft was rejected by ESF-2 in two short explicit-solvent productions; **the filter is the deliverable.**

### Card 3C — “7  ·  Caveats for judges”  (fills to y 46.15)

16 pt ink:  
> n = 2, same NPT seed, different rvdw. Occupancy is generous (4.5 Å, any H). MMPBSA used the unbound half of the 2 ns run. Literature recap is not PRISMA. HB5 is a Domain IV peptide (residues 606–625), not Pro557/Phe573. Katsuba 2025 already ran ~600 ns MD on other HER2 aptamers.

Rust 16 pt bold at bottom of card:  
> Do not say: first epitope aptamer · nanomolar · trastuzumab blockade · 100% dual lock · NUPACK 4.0.

---

## 8. Images — allowlist

**Use (embed):**
- `/home/sudheesh02/bioe3/final_rescue/poster/assets/occupancy_two_productions.svg` (preferred)
- same stem `.pdf` or `.png` if SVG embed is painful

**Draw as original SVG groups in the poster (BioRender-style, original artwork, no copyrighted traces):**
- Figure A: 1N8Z cleft + 11.75 / 15.86 Å
- Figure B: six-step funnel ending REJECT
- Figure C (optional): see-saw two-run cartoon

**Do not use:**
- `poster/preview/poster_proof.png` (layout junk)
- `poster/NGIDD_2026_ESF2_POSTER.pptx` (wrong 48×36 landscape)
- Phase 8 Imagine collages / Grok watermarks
- Any 5-NapdU stacking glamour shot
- Screenshots of CSVs, terminals, nvidia-smi
- External web images

You cannot call BioRender from this machine. **Draw the three schematics yourself in SVG.** Keep them flat, 2–3 colors, labeled, publication-style.

---

## 9. QA before you stop

1. Canvas exactly 36×48 in portrait.
2. Grep the SVG text for forbidden strings (`nanomolar`, `−187.4`, `52.8`, `NUPACK 4`, `first in scientific`). Count must be 0 except if they appear inside the “Do not say” caveats line.
3. Occupancy figure: no extra text overlapping traces.
4. Columns do not collide; 0.35 in gutters; 0.55 in page margin.
5. REJECT appears in the header badge AND in the scorecard, not as a claim of a binder.
6. Export PDF + 150 DPI PNG preview. If Inkscape exists:  
   `inkscape NGIDD_2026_ESF2_POSTER.svg --export-type=pdf --export-filename=NGIDD_2026_ESF2_POSTER.pdf`  
   `inkscape NGIDD_2026_ESF2_POSTER.svg --export-type=png --export-dpi=150 --export-filename=NGIDD_2026_ESF2_POSTER.png`
7. Open the PNG conceptually: header navy, three columns, money plot is the largest object on the board.

When done, print a 10-line summary of file paths and confirm the scorecard numbers match the table in this prompt exactly.
