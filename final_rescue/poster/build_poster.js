const pptxgen = require("pptxgenjs");
const path = require("path");

const FIG = path.join(__dirname, "assets", "occupancy_two_productions.png");
const OUT = path.join(__dirname, "NGIDD_2026_ESF2_POSTER.pptx");

const C = {
  navy: "0B1F33",
  ink: "0F172A",
  mute: "475569",
  paper: "F6F1E8",
  card: "FFFFFF",
  rule: "D6CBB8",
  teal: "0F5C56",
  tealSoft: "E6F2F0",
  rust: "9F2A2A",
  rustSoft: "F8E8E8",
  gold: "C4A35A",
  blue: "0F4C81",
};

function shadow() {
  return { type: "outer", color: "000000", blur: 8, offset: 2, angle: 135, opacity: 0.08 };
}

const pres = new pptxgen();
pres.defineLayout({ name: "POSTER_48x36", width: 48, height: 36 });
pres.layout = "POSTER_48x36";
pres.title = "Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV";
pres.author = "Sudheesh and team";
pres.subject = "NGIDD 2026 NIT Raipur — ESF-2 REJECT case study";

const s = pres.addSlide();
s.background = { color: C.paper };

// Header
s.addShape(pres.shapes.RECTANGLE, {
  x: 0, y: 0, w: 48, h: 3.55, fill: { color: C.navy },
});
s.addShape(pres.shapes.RECTANGLE, {
  x: 0, y: 3.55, w: 48, h: 0.12, fill: { color: C.gold },
});
s.addText("NGIDD 2026  ·  NIT Raipur  ·  Next-Generation Innovations in Drug Discovery", {
  x: 0.55, y: 0.22, w: 36, h: 0.38,
  fontFace: "Calibri", fontSize: 16, color: C.gold, margin: 0, bold: true,
});
s.addText("Early Stability Filtering for Computational RNA Aptamer Design\nAgainst HER2 Domain IV", {
  x: 0.55, y: 0.62, w: 38.5, h: 1.85,
  fontFace: "Calibri", fontSize: 36, color: "FFFFFF", bold: true, margin: 0, valign: "middle",
});
s.addText("Lead: unmodified 46-nt RNA  resc_chimera_kissing_seq20   ·   PDB 1N8Z  ·   CHARMM36m / TIP3P / 150 mM NaCl", {
  x: 0.55, y: 2.55, w: 38, h: 0.38,
  fontFace: "Calibri", fontSize: 15, color: "D6CBB8", margin: 0,
});
s.addText("Sudheesh and team", {
  x: 0.55, y: 2.95, w: 20, h: 0.35,
  fontFace: "Calibri", fontSize: 16, color: "FFFFFF", margin: 0,
});

// Verdict badge
s.addShape(pres.shapes.RECTANGLE, {
  x: 40.15, y: 0.55, w: 7.3, h: 2.45, fill: { color: C.rust },
});
s.addText("ESF-2 VERDICT", {
  x: 40.15, y: 0.68, w: 7.3, h: 0.4,
  fontFace: "Calibri", fontSize: 14, color: "F8E8E8", align: "center", margin: 0, bold: true,
});
s.addText("REJECT", {
  x: 40.15, y: 1.05, w: 7.3, h: 1.05,
  fontFace: "Calibri", fontSize: 48, color: "FFFFFF", align: "center", bold: true, margin: 0,
});
s.addText("both independent productions", {
  x: 40.15, y: 2.15, w: 7.3, h: 0.5,
  fontFace: "Calibri", fontSize: 13, color: "F8E8E8", align: "center", margin: 0,
});

// Column geometry
const y0 = 4.0;
const hCol = 30.4;
const c1x = 0.4, c1w = 11.15;
const c2x = 11.75, c2w = 24.5;
const c3x = 36.45, c3w = 11.15;

function card(x, y, w, h) {
  s.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h, fill: { color: C.card }, shadow: shadow(),
  });
}
function hbar(x, y, w, color) {
  s.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h: 0.11, fill: { color },
  });
}
function head(x, y, w, t) {
  s.addText(t, {
    x, y, w, h: 0.48,
    fontFace: "Calibri", fontSize: 20, color: C.navy, bold: true, margin: 0,
  });
}

// ===== COL 1 =====
card(c1x, y0, c1w, 11.55);
hbar(c1x, y0, c1w, C.teal);
head(c1x + 0.35, y0 + 0.28, c1w - 0.7, "1  ·  The problem");
s.addText("Trastuzumab binds a bipartite cleft on HER2 Domain IV. An RNA that copies that site must hold a polar patch (Pro557/Glu558) and an aromatic patch (Phe573) at the same time, in water.", {
  x: c1x + 0.35, y: y0 + 0.85, w: c1w - 0.7, h: 1.7,
  fontFace: "Calibri", fontSize: 15, color: C.ink, margin: 0, valign: "top",
});

const geo = [
  [
    { text: "1N8Z Cα pair", options: { bold: true, color: "FFFFFF", fill: { color: C.navy } } },
    { text: "Distance", options: { bold: true, color: "FFFFFF", fill: { color: C.navy } } },
  ],
  ["Pro557 – Phe573", "11.75 Å"],
  ["Glu558 – Phe573", "8.16 Å"],
  ["Pro557 – Ala576", "15.86 Å"],
];
s.addTable(geo, {
  x: c1x + 0.35, y: y0 + 2.65, w: c1w - 0.7, colW: [6.3, 3.5],
  border: [{ pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }],
  fontFace: "Calibri", fontSize: 13, color: C.ink, align: "left", valign: "middle",
});
s.addText("The older “15.6 Å epitope gap” is the full Pro557–Ala576 face, not Pro557–Phe573.", {
  x: c1x + 0.35, y: y0 + 4.85, w: c1w - 0.7, h: 0.85,
  fontFace: "Calibri", fontSize: 13, color: C.mute, italic: true, margin: 0,
});
s.addText("Phase 7 28-nt hairpins lost Phe573 in water. This campaign asked whether a 46-nt multi-arm RNA, 3D-conditioned by gRNAde and docked by HDOCKlite, could keep both patches under explicit solvent.", {
  x: c1x + 0.35, y: y0 + 5.8, w: c1w - 0.7, h: 2.0,
  fontFace: "Calibri", fontSize: 14, color: C.ink, margin: 0,
});
s.addShape(pres.shapes.RECTANGLE, {
  x: c1x + 0.35, y: y0 + 8.0, w: c1w - 0.7, h: 3.15, fill: { color: C.tealSoft },
});
s.addText("What we claim", {
  x: c1x + 0.5, y: y0 + 8.15, w: c1w - 1.0, h: 0.35,
  fontFace: "Calibri", fontSize: 13, color: C.teal, bold: true, margin: 0,
});
s.addText("A short explicit-solvent filter (ESF-2) can reject a docking false positive before long MD or wet lab. That filter — not a binder — is the contribution.", {
  x: c1x + 0.5, y: y0 + 8.55, w: c1w - 1.0, h: 2.35,
  fontFace: "Calibri", fontSize: 15, color: C.ink, margin: 0,
});

card(c1x, y0 + 11.8, c1w, 18.6);
hbar(c1x, y0 + 11.8, c1w, C.blue);
head(c1x + 0.35, y0 + 12.08, c1w - 0.7, "2  ·  Pipeline and ESF-2");
s.addText("gRNAde (real 3D coords, FILL_VALUE guard)  →  ViennaRNA 2D  →  RhoFold  →  HDOCKlite model 9  →  GROMACS GPU MD  →  ESF-2", {
  x: c1x + 0.35, y: y0 + 12.65, w: c1w - 0.7, h: 1.15,
  fontFace: "Calibri", fontSize: 14, color: C.ink, margin: 0,
});
s.addText("HDOCKlite score  −364.66   ·   rest contacts 40 > core 29\nRhoFold of the lead  pLDDT 0.38, C4′ RMSD 18.71 Å  (failed own gate; still docked)", {
  x: c1x + 0.35, y: y0 + 13.85, w: c1w - 0.7, h: 1.15,
  fontFace: "Calibri", fontSize: 13, color: C.mute, margin: 0,
});
s.addText("Reject if any rule is true", {
  x: c1x + 0.35, y: y0 + 15.1, w: c1w - 0.7, h: 0.35,
  fontFace: "Calibri", fontSize: 14, color: C.navy, bold: true, margin: 0,
});

const rules = [
  [
    { text: "#", options: { bold: true, color: "FFFFFF", fill: { color: C.navy } } },
    { text: "Rule", options: { bold: true, color: "FFFFFF", fill: { color: C.navy } } },
    { text: "Fail if", options: { bold: true, color: "FFFFFF", fill: { color: C.navy } } },
  ],
  ["1", "Phe573 occupancy", "< 50%"],
  ["2", "Pro557 occupancy", "< 50%"],
  ["3", "Core epitope share", "< 40%"],
  ["4", "ΔCOM (end − t0)", "> 0.50 nm"],
  ["5", "Loop 573–576 collapse", "true"],
];
s.addTable(rules, {
  x: c1x + 0.35, y: y0 + 15.5, w: c1w - 0.7, colW: [0.7, 5.5, 3.6],
  border: [{ pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }],
  fontFace: "Calibri", fontSize: 13, color: C.ink, valign: "middle",
});
s.addText("Occupancy = fraction of frames with ≥1 atom–atom contact at 4.5 Å (includes hydrogens). Not a hydrogen-bond occupancy.\n\nThe 2.0 ns and 5.0 ns files are two productions from the same NPT state (rvdw 0.9 vs 1.0 nm). They are not one continuous 5 ns movie and not independent velocity replicas.", {
  x: c1x + 0.35, y: y0 + 19.85, w: c1w - 0.7, h: 2.7,
  fontFace: "Calibri", fontSize: 13, color: C.mute, margin: 0,
});
s.addText("MD species: unmodified 2′-OH RNA. 2′-F, 2′-OMe, inverted dT, and 5-NapdU were not in the topology.", {
  x: c1x + 0.35, y: y0 + 22.7, w: c1w - 0.7, h: 1.3,
  fontFace: "Calibri", fontSize: 13, color: C.ink, margin: 0,
});
s.addText("ViennaRNA was run on four parameter files. NUPACK 4.0 was not run. Free-RNA 2D folding does not certify protein binding.", {
  x: c1x + 0.35, y: y0 + 24.1, w: c1w - 0.7, h: 1.35,
  fontFace: "Calibri", fontSize: 13, color: C.mute, margin: 0,
});

// ===== COL 2: figure + table =====
card(c2x, y0, c2w, 19.55);
hbar(c2x, y0, c2w, C.rust);
head(c2x + 0.4, y0 + 0.28, c2w - 0.8, "3  ·  Two productions, one verdict");
s.addText("Rolling occupancy (0.20 ns window) and protein–RNA COM. Production 1 keeps Pro557 and loses Phe573 after ~1.1 ns. Production 2 keeps Phe573 and loses Pro557 after ~2.5 ns. COM drift exceeds the 0.50 nm gate in both.", {
  x: c2x + 0.4, y: y0 + 0.82, w: c2w - 0.8, h: 1.05,
  fontFace: "Calibri", fontSize: 14, color: C.ink, margin: 0,
});
s.addImage({
  path: FIG,
  x: c2x + 0.35, y: y0 + 1.95, w: 23.8, h: 13.95,
  sizing: { type: "contain", w: 23.8, h: 13.95 },
});
s.addText("Figure. Binary occupancy at 4.5 Å from gmx mindist. JSON sources: esf2/resc_chimera_kissing_seq20_esf2.json and esf2_5ns/resc_chimera_kissing_seq20_5ns_esf2.json. 2 ns ΔSASA (MDTraj, orthogonal): 2059.7 → 0 Å².", {
  x: c2x + 0.4, y: y0 + 16.05, w: c2w - 0.8, h: 0.85,
  fontFace: "Calibri", fontSize: 12, color: C.mute, italic: true, margin: 0,
});
s.addText("On the 2 ns pose the late H-bond is non-epitope Trp499–G1, not G13–Pro557.", {
  x: c2x + 0.4, y: y0 + 16.9, w: c2w - 0.8, h: 0.4,
  fontFace: "Calibri", fontSize: 12, color: C.mute, italic: true, margin: 0,
});

card(c2x, y0 + 19.8, c2w, 10.6);
hbar(c2x, y0 + 19.8, c2w, C.navy);
head(c2x + 0.4, y0 + 20.08, c2w - 0.8, "4  ·  ESF-2 scorecard  (authoritative JSON)");

const hdr = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: C.navy }, align: "center" } });
const fail = (t) => ({ text: t, options: { bold: true, color: C.rust, align: "center" } });
const pass = (t) => ({ text: t, options: { color: C.teal, align: "center" } });
const mid = (t) => ({ text: t, options: { align: "center" } });

const score = [
  [hdr("Metric"), hdr("2.0 ns production"), hdr("5.0 ns production"), hdr("Gate"), hdr("Call")],
  ["Phe573 occupancy", mid("55.2%  (peel ~1.1 ns)"), mid("100.0%"), mid("≥ 50%"), pass("2 ns pass / 5 ns pass")],
  ["Pro557 occupancy", mid("100.0%"), mid("49.1%  (slip ~2.5 ns)"), mid("≥ 50%"), fail("5 ns FAIL")],
  ["Glu558 occupancy", mid("100.0%"), mid("95.6%"), mid("info"), mid("—")],
  ["Core epitope share", mid("47.4%  (rest 52.6%)"), mid("73.0%  (rest 27.0%)"), mid("≥ 40%"), pass("pass as coded")],
  ["ΔCOM", fail("1.441 nm"), fail("1.256 nm"), mid("≤ 0.50 nm"), fail("FAIL both")],
  ["Loop 573–576 collapse", fail("true"), mid("false"), mid("must be false"), fail("FAIL 2 ns")],
  [
    { text: "ESF-2 verdict", options: { bold: true } },
    fail("REJECT  (rules 4, 5)"),
    fail("REJECT  (rules 2, 4)"),
    mid("all five"),
    fail("UNANIMOUS REJECT"),
  ],
];
s.addTable(score, {
  x: c2x + 0.4, y: y0 + 20.65, w: c2w - 0.8,
  colW: [4.6, 5.3, 5.6, 2.6, 4.6],
  border: [{ pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }, { pt: 0.5, color: C.rule }],
  fontFace: "Calibri", fontSize: 13, color: C.ink, valign: "middle",
});
s.addText("n = 2 short productions from one NPT start. Complementary single-arm persistence is observed; simultaneous dual-hotspot lock is not. Do not describe this as a 5 ns “extension” of the 2 ns run.", {
  x: c2x + 0.4, y: y0 + 28.85, w: c2w - 0.8, h: 1.15,
  fontFace: "Calibri", fontSize: 13, color: C.mute, margin: 0,
});

// ===== COL 3 =====
card(c3x, y0, c3w, 9.7);
hbar(c3x, y0, c3w, C.gold);
head(c3x + 0.35, y0 + 0.28, c3w - 0.7, "5  ·  Energetics");
s.addText("gmx_MMPBSA on frames 101–201 of the 2 ns production (the peeled window). Single-trajectory. No entropy. Not a Kd.", {
  x: c3x + 0.35, y: y0 + 0.85, w: c3w - 0.7, h: 1.15,
  fontFace: "Calibri", fontSize: 13, color: C.mute, margin: 0,
});
s.addShape(pres.shapes.RECTANGLE, {
  x: c3x + 0.35, y: y0 + 2.15, w: c3w - 0.7, h: 2.35, fill: { color: C.tealSoft },
});
s.addText("MM-GBSA", {
  x: c3x + 0.5, y: y0 + 2.28, w: c3w - 1.0, h: 0.32,
  fontFace: "Calibri", fontSize: 12, color: C.teal, bold: true, margin: 0,
});
s.addText("−0.15 ± 1.15 kcal/mol", {
  x: c3x + 0.5, y: y0 + 2.58, w: c3w - 1.0, h: 0.55,
  fontFace: "Calibri", fontSize: 22, color: C.navy, bold: true, margin: 0,
});
s.addText("includes zero  ·  igb = 8", {
  x: c3x + 0.5, y: y0 + 3.15, w: c3w - 1.0, h: 0.35,
  fontFace: "Calibri", fontSize: 12, color: C.mute, margin: 0,
});
s.addShape(pres.shapes.RECTANGLE, {
  x: c3x + 0.35, y: y0 + 4.7, w: c3w - 0.7, h: 2.35, fill: { color: C.rustSoft },
});
s.addText("MM-PBSA", {
  x: c3x + 0.5, y: y0 + 4.83, w: c3w - 1.0, h: 0.32,
  fontFace: "Calibri", fontSize: 12, color: C.rust, bold: true, margin: 0,
});
s.addText("+11.98 ± 3.02 kcal/mol", {
  x: c3x + 0.5, y: y0 + 5.13, w: c3w - 1.0, h: 0.55,
  fontFace: "Calibri", fontSize: 22, color: C.rust, bold: true, margin: 0,
});
s.addText("unfavorable  ·  report both models", {
  x: c3x + 0.5, y: y0 + 5.7, w: c3w - 1.0, h: 0.35,
  fontFace: "Calibri", fontSize: 12, color: C.mute, margin: 0,
});
s.addText("Per-residue Pro557 −0.038 ± 3.5 and Phe573 −0.004 ± 5.0 kcal/mol are noise. Nanomolar is ~−12 kcal/mol. We do not have that.", {
  x: c3x + 0.35, y: y0 + 7.25, w: c3w - 0.7, h: 2.05,
  fontFace: "Calibri", fontSize: 13, color: C.ink, margin: 0,
});

card(c3x, y0 + 9.95, c3w, 11.0);
hbar(c3x, y0 + 9.95, c3w, C.teal);
head(c3x + 0.35, y0 + 10.23, c3w - 0.7, "6  ·  What we will say");
s.addText([
  { text: "Docking can score well and still fail in water.", options: { bullet: true, breakLine: true } },
  { text: "ESF-2 rejected this pose twice, for complementary reasons, with ΔCOM > 1.2 nm both times.", options: { bullet: true, breakLine: true } },
  { text: "Unmodified RNA did not hold Pro557 and Phe573 in the same trajectory.", options: { bullet: true, breakLine: true } },
  { text: "5-NapdU / 2′-F / 2′-OMe are future chemistry, not a computed result.", options: { bullet: true, breakLine: true } },
  { text: "No SPR, no Fab competition, no Kd.", options: { bullet: true } },
], {
  x: c3x + 0.35, y: y0 + 10.85, w: c3w - 0.7, h: 5.5,
  fontFace: "Calibri", fontSize: 14, color: C.ink, valign: "top",
});
s.addShape(pres.shapes.RECTANGLE, {
  x: c3x + 0.35, y: y0 + 16.55, w: c3w - 0.7, h: 4.05, fill: { color: C.navy },
});
s.addText("One sentence", {
  x: c3x + 0.5, y: y0 + 16.7, w: c3w - 1.0, h: 0.35,
  fontFace: "Calibri", fontSize: 12, color: C.gold, bold: true, margin: 0,
});
s.addText("A 46-nt unmodified RNA aimed at the trastuzumab cleft was rejected by ESF-2 in two short explicit-solvent productions; the filter is the deliverable.", {
  x: c3x + 0.5, y: y0 + 17.15, w: c3w - 1.0, h: 3.15,
  fontFace: "Calibri", fontSize: 16, color: "FFFFFF", margin: 0,
});

card(c3x, y0 + 21.2, c3w, 9.2);
hbar(c3x, y0 + 21.2, c3w, C.mute);
head(c3x + 0.35, y0 + 21.48, c3w - 0.7, "7  ·  Caveats for judges");
s.addText("n = 2, same NPT seed, different rvdw. Not velocity replicas. 5 ns is not long enough to claim a binder. Occupancy is generous (4.5 Å, any H). MMPBSA used the unbound half of the 2 ns run. Literature recap is not PRISMA; HB5 is a Domain IV peptide (606–625), not Pro557/Phe573. Katsuba 2025 already ran ~600 ns MD on other HER2 aptamers.", {
  x: c3x + 0.35, y: y0 + 22.1, w: c3w - 0.7, h: 4.55,
  fontFace: "Calibri", fontSize: 13, color: C.ink, margin: 0,
});
s.addText("Do not say: first epitope aptamer · nanomolar · trastuzumab blockade · 100% dual lock · NUPACK 4.0.", {
  x: c3x + 0.35, y: y0 + 26.75, w: c3w - 0.7, h: 1.35,
  fontFace: "Calibri", fontSize: 13, color: C.rust, bold: true, margin: 0,
});

// Footer
s.addShape(pres.shapes.RECTANGLE, {
  x: 0, y: 34.55, w: 48, h: 1.45, fill: { color: C.navy },
});
s.addText("Numbers from live ESF-2 JSON  ·  occupancy cutoff 4.5 Å  ·  HDOCK −364.66 (model 9)  ·  MM-GBSA and MM-PBSA both reported  ·  5-NapdU untested", {
  x: 0.5, y: 34.7, w: 31.2, h: 0.55,
  fontFace: "Calibri", fontSize: 13, color: "D6CBB8", margin: 0, valign: "middle",
});
s.addText("NGIDD 2026  ·  computational methods / negative result", {
  x: 0.5, y: 35.25, w: 31.2, h: 0.45,
  fontFace: "Calibri", fontSize: 14, color: "FFFFFF", margin: 0,
});
s.addText("Print 48 × 36 in   ·   A0-scale landscape", {
  x: 33.2, y: 34.95, w: 14.3, h: 0.55,
  fontFace: "Calibri", fontSize: 14, color: C.gold, align: "right", margin: 0,
});

pres.writeFile({ fileName: OUT }).then(() => {
  console.log("wrote", OUT);
});
