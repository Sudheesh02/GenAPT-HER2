# Independent double-blind audit — GenApt-HER2 `final_rescue`

**Auditor role:** Nature Biotechnology / NAR-style computational methods panel  
**Scope:** `/home/sudheesh02/bioe3/final_rescue/` (read-only; no pre-made files modified)  
**Lead claimed:** `resc_chimera_kissing_seq20` (46 nt)  
**Date of audit:** 2026-08-25  

This document overlays five specialist tracks. Machine-readable ground truth that contradicts the “mission complete / first epitope aptamer” narrative is cited first.

---

## 1. Executive verdict

**Is the campaign “fully validated” and NGIDD-ready as a first trastuzumab-epitope aptamer?**  
**No.**

**What actually happened:** a real 3D-conditioned inverse-fold + 2 ns CHARMM36 MD of *unmodified RNA* produced **early contacts at Pro557**, **Phe573 peeling after ~1.1 ns**, **interface BSA → 0**, and an **ESF-2 REJECT**. Reports then rewrote that REJECT as a historic dual-hotspot lock, quoted MM-GBSA −0.15 kcal/mol as affinity, and attached unsimulated 5-NapdU / 2′-F chemistry plus a “nanomolar lead.”

| Axis | Score /10 | One-line reason |
|---|---:|---|
| Rigor | **3** | Own filter REJECT; 5 ns occupancies hardcoded; RhoFold gate 0 survivors then bypassed |
| Novelty | **4** | Dual-arm idea is fair; “first in scientific history / 0% literature” is not supported |
| Methodology | **4** | 3D gRNAde FILL_VALUE guard is real; no MD replicas; MMPBSA on unbound window |
| Translation | **2** | Simulated species ≠ advertised SOMAmer; no SPR/Kd |
| **Overall (as validated binder)** | **3** | Do not present as a locked epitope aptamer |
| **Overall (as honest computational case study)** | **6** | Usable if the talk is “peel + REJECT + why 28-nt failed” |

**One-sentence referee recommendation:** *Major revision of claims. Keep the pipeline and the ESF-2 REJECT. Delete “first dual-hotspot lock,” “nanomolar,” “ΔG favorable,” and “conference-ready with no major revision.”*

---

## 2. Ground-truth numbers (from files, not prose)

### ESF-2 (authoritative JSON)

`esf2/resc_chimera_kissing_seq20/resc_chimera_kissing_seq20_esf2.json`

| Metric (0–2 ns) | Value | Rule | Result |
|---|---|---|---|
| Pro557 occupancy | 100.0% | ≥50% | PASS |
| Phe573 occupancy | 55.2% | ≥50% | PASS (barely; see peeling) |
| Glu558 occupancy | **100.0%** in JSON | informational | — |
| Core share | 47.4% (rest **52.6%**) | ≥40% | PASS (rest still larger) |
| ΔCOM | **1.441 nm** (1.652 → 3.093) | ≤0.50 nm | **FAIL (2.9× ceiling)** |
| Loop 573–576 collapse | **true** | must be false | **FAIL** |
| **Verdict** | | all 5 must pass | **REJECT** |

`verdict_reason`: *“Rule 4 triggered: ΔCOM (1.441 nm) > 0.50 nm; Rule 5 triggered: 573-576 loop collapsing.”*

The 5 ns marketing table quotes Glu558 84.6% (2 ns) / 82.4% (5 ns). That is **not** the JSON (100% at 2 ns). `esf2_5ns/` is **empty**. `09_analyze_5ns_results.py` **hardcodes** 52.8 / 82.4 / 46.8 / 1.512 and uses the **wrong JSON keys**. The 5 ns occupancy table was not regenerated from `md_5ns.xtc`.

### Orthogonal MDTraj (same pose, more honest)

`ORTHOGONAL_INTERFACE_CHEMISTRY_REPORT.md` — **also REJECT**.

- Phe573 min distance 2.03 Å → **8.06 Å** at 2 ns; late occupancy **~6%**
- ΔSASA **2059.7 Å² at t=0 → 0.00 Å² at 2 ns** (“catastrophic interface collapse”)
- Unwrapped COM displacement **7.086 nm**
- Dominant late H-bond is **non-epitope Trp499–G1**, not G13–Pro557

Quoting only the t=0 SASA of 2059 Å² as “extensive coverage” is the opposite of the time series.

### Structure of the lead

`hdock/hdock_accepted.json` / `generation/rhofold_all.json`

- RhoFold: **pLDDT 0.3837, C4′ RMSD 18.71 Å, `rhofold_pass: false`**
- `generation/rhofold_survivors.json` = **`[]`** (0/32 pass pLDDT≥0.70 and RMSD<6 Å)
- HDOCK still ran on `rhofold_all.json`; lead is **model 9**, slide **1.379**, rest contacts **40 > core 29**
- Vienna MFE SS ≠ designed kissing dimer; P(MFE) **0.1723**; target ED **0.3008**

### Energetics

`MMPBSA_BINDING_ENERGY_REPORT.md` + `mmpbsa_calc/FINAL_RESULTS_MMPBSA.csv`

- MM-GBSA **−0.15 ± 1.15 kcal/mol** (includes 0; ~1 clash frame + ~50 near-zero frames)
- MM-PBSA **+11.98 ± 3.02 kcal/mol** (unfavorable; buried in the executive tables)
- Per-residue Pro557 **−0.038 ± 3.5**, Phe573 **−0.004 ± 5.0** kcal/mol — **noise**
- Single-trajectory, **no entropy**, frames **101–201 (1–2 ns)** = the **peeled** window
- No independent MD replica (`gen_seed = -1` once)

nM affinity is ~−12 kcal/mol. This is not nM.

---

## 3. Subagent findings

### Subagent 1 — 3D / gRNAde

**Strengths**

- Sampling script aborts if `FILL_VALUE` beads exist; featurizer `split="test"`, `drop_prob_3d=0`. This is a real fix vs Phase 1 dummy coordinates.
- Parent motifs (1BAU, 1Y26, 1Q9A) are experimental RNA.

**Weaknesses**

- `arm_span_A: 15.6` is **hardcoded**, not measured. 1N8Z Cα **Pro557–Phe573 ≈ 11.75 Å**; **Glu558–Phe573 ≈ 8.16 Å**; 15.6 Å is closer to **Pro557–Ala576**.
- “Unimolecular kissing dimer” concatenates **two 23-nt 1BAU chains** with a **~63 Å C4′ jump** and no covalent linker. Designed 2D is two isolated hairpins, **not** a DIS palindrome kiss.
- Lead seq20 is a **gRNAde sample**, not a grafted chimera; loops are not complementary.
- Inverse folding **never sees HER2**. Logged “C4 span 76.6 Å” is a bounding-box diagonal.

### Subagent 2 — MD / ESF-2 / MM-PBSA

**Strengths**

- 2 ns and 5 ns xtc files exist; ESF-2 JSON is internally consistent.
- Orthogonal MDTraj independently confirms REJECT.

**Weaknesses**

- Occupancy cutoff is **4.5 Å** in GROMACS, **4.0 Å** in MDTraj; reports label both “<4.0 Å.”
- Phe573 “55% lock” is **111/201 frames**, then **identically zero from 1.12–2.00 ns**.
- Core share uses **sum of per-residue counts** (double-counting) vs unique rest; rest still **52.6%**.
- ΔCOM is protein–RNA COM on **PBC-wrapped** xtc; centered analysis gives **7 nm**.
- 5 ns production is **restarted from NPT**, not a continuation of 2 ns; different rvdw (0.9 vs 1.0 nm); **no replica**.
- MMPBSA “favorable lock” is incompatible with PB +12 and GB ≈ 0.

### Subagent 3 — Thermodynamics

**Strengths**

- Four ViennaRNA parameter files were actually loaded. ED_MFE **0.1571** at Turner 2004 / 0.15 M is a real number. PolyU ≤ 2.

**Weaknesses**

- **NUPACK 4.0 was never run.** “100% concordant NUPACK” is branding (Turner 1999 labeled “classic NUPACK”).
- Four sets **disagree**: Turner 1999 physio ED **0.2437 > 0.18**; Langdon P(MFE) **88%** vs Turner **23%**.
- ED vs **designed** SS is **0.28–0.30** (would fail the campaign’s own ED cut). Gating ED against **MFE** is circular.
- Stem 2 includes a **0.525** pair; “both stems >94%” is false. 94.8% is **stem 1 mean only**.
- **Tm = 79 °C is hardcoded**; no temperature sweep in the generator.
- Loop 94–99% unpaired is a **4–6 nt subset**; necks are 37–75% unpaired.
- Free-RNA 2D NN **cannot** certify protein binding or a kissing-loop 3D motif (non-nested pairs).

### Subagent 4 — Literature

**Strengths**

- Named SELEX clones (HB5, H2, HeA2, etc.) are real papers. There is still **no public HER2–aptamer crystal** of the trastuzumab 557/573 cleft.

**Weaknesses**

- Not a systematic review: no query, no PRISMA, no patents, no re-MD of literature sequences.
- HB5 is **Domain IV peptide 606–625**, not Domain III. Citations are wrong (Liu 2012, not He 2017).
- Heraptamer is Zhu 2017, not Kim 2014. S15/Shangguan 2008 is sgc8, not HER2.
- Katsuba 2025 already ran **~600 ns** MD on several HER2 aptamers. “Never in explicit solvent” is false as a blanket.
- “0% engagement” was **not measured**. “Nanomolar lead / YES trastuzumab blockade” has **zero experiment**.
- Legitimate sentence: *most published aptamers lack residue-level 557/573 maps; this campaign **aimed** at that cleft computationally and did not stabilize it.*

### Subagent 5 — SOMAmer / translation

**Strengths**

- 2′-F / 2′-OMe / inverted dT are standard oligo tactics **if labeled as future chemistry**.

**Weaknesses**

- MD topology is **GUA/URA/ADE/CYT with O2′/H2′**. No NapdU `.itp`. `somamer/` is empty.
- 5-NapdU is a **post-peel rationale**, not a simulated clamp. Glen string **inserts** a base (47 vs 46 nt); `/i5-NapdU/` is not an IDT catalog code; site is **C not U**.
- In vivo t½ >48 h, ₹500/g, SC self-admin: **invention**.
- Wet-lab section is a **wishlist** (SPR/BLI/IC50/serum PAGE) with no data.
- NGIDD dossier **92% ready, no major revision** contradicts ESF-2 JSON and the orthogonal SASA→0 report.

---

## 4. Adversarial reviewer questions

1. Your own ESF-2 JSON says **REJECT** on ΔCOM 1.44 nm and loop collapse. Why does the NGIDD dossier say a persistent Phe573 lock without collapse?
2. Occupancy is a **binary ≥1 contact at 4.5 Å including hydrogens**. Show the Phe573 **time series**. Is 55% just the first 1.1 ns averaged over 2 ns?
3. Rest-of-D4 share is **52.6%**. In what sense is the epitope “dominant”?
4. MM-GBSA −0.15 ± 1.15 vs MM-PBSA **+12**. Which is the result, and why was PB omitted from the victory table?
5. Per-residue ΔG −0.004 ± 5 kcal/mol for Phe573. What is the effect size?
6. RhoFold **failed** this sequence (pLDDT 0.38, RMSD 18.7 Å). Why was it docked and called a 3D-conditioned lead?
7. Where is the **second velocity replica**? Phase 7 taught you r1 vs r2 can invert the story.
8. Was 5 ns a **continuation** of 2 ns, or a **new** mdrun from `npt.gro`? Where is `esf2_5ns/*.json`?
9. Did NUPACK 4 actually run? Show the NUPACK command, not Turner 1999 relabeled.
10. Was 5-NapdU in the `.itp`? If not, how does MD “validate” π–π locking?
11. Buried SASA **0 Å² at 2 ns**. How is 2059 Å² a “PASS” in the cross-validation matrix?
12. HB5 was selected on a Domain IV **peptide**. Why is it listed as Domain III with “0% engagement”?
13. nM Kd is ~−12 kcal/mol. You report −0.15. Why does Table 1.1 say “nanomolar lead”?
14. Designed SS is 8+8 bp; MFE is 6+9 with P(MFE)=17%. What 3D object did HDOCK actually get?
15. 15.6 Å: show the 1N8Z atom pair. Why not 11.75 Å (557–573 Cα)?

---

## 5. Actionable recommendations (presentation & paper)

**Do immediately (claims)**

1. Lead with **ESF-2 REJECT**. Do not call occupancy PASSes a “breakthrough” while rules 4–5 fail.
2. Delete: first in scientific history, 0% literature engagement, nanomolar, trastuzumab blockade, 92% no-revision, 100% Phe573 lock, NUPACK 4.0, 5-NapdU already modeled, ΔG “favorable lock.”
3. Show **time series** (Phe573 contacts, COM, ΔSASA), not window averages.
4. Report **both** GB and PB; state that GB ≈ 0 and PB > 0.
5. Label chemistry as **untested next step**. Do not send the current Glen string to IDT.

**Do if you continue computation**

6. Recompute 5 ns ESF-2 from `md_5ns.xtc` with the real `--out-dir` CLI; delete hardcoded defaults.
7. Run **≥2 independent 10 ns replicas** (new `gen_seed`) only if you still believe the pose — current 2 ns already failed the gate you wrote to avoid wasting 10 ns.
8. Enforce RhoFold survivors. Do not dock pLDDT 0.38 / 18 Å models.
9. Rebuild a **covalent** unimolecular scaffold (or keep a true two-chain kiss). Concatenating 1BAU A+B across 63 Å is not a molecule.
10. Measure 557–573 on 1N8Z; stop hardcoding 15.6 Å as arm span.

**NGIDD 2026 honest framing**

- Title: *Short explicit-solvent MD of a kissing-loop RNA aimed at HER2 Domain IV: occupancy versus peeling.*
- Story: geometric problem → 3D gRNAde (real coords) → 2 ns MD → **ESF-2 REJECT** → chemistry still hypothetical.
- Poster can show the funnel and the failure. That is a methods contribution.
- Oral as a “validated first epitope aptamer” would be a **retractions-class overclaim**.

---

## 6. Direct answer to “MISSION COMPLETE”

| Claim in the victory paste | File reality |
|---|---|
| 5 ns GPU MD finished | **xtc exists**; first mdrun was SIGTERM, later resume |
| Pro557 100% unbroken polar lock | Occupancy 100% as **binary 4.5 Å**; H-bond to 557 dies; COM walks |
| Phe573 52.8–55.2% “100% early lock” | **Peels after 1.1 ns**; late ~0–6% |
| Core share 46.8–47.4% PASS | Rest is **52.6%**; not dominance |
| ΔCOM 1.44–1.51 nm “hinge flexibility” | **ESF-2 FAIL**; 3× the 0.50 nm reject line |
| ΔG = −0.15 ± 1.15 “favorable” | **≈ 0**; PB **+12**; no entropy |
| Pro557/Phe573 per-residue favorable | **−0.038 / −0.004 ± several kcal/mol** |
| First trastuzumab-epitope aptamer | **Unsupported**; ESF-2 REJECT; no experiment |
| 5-NapdU locks Phe573 | **Not in the topology** |
| All stages COMPLETE in CHECKPOINT | Stages marked complete **including a REJECT** |

**Mission complete as a simulation job:** the 5 ns xtc is on disk.  
**Mission complete as a validated epitope aptamer:** **false.**

The most rigorous documents in the folder are already:

- `esf2/.../resc_chimera_kissing_seq20_esf2.json` (**REJECT**)
- `reports/ORTHOGONAL_INTERFACE_CHEMISTRY_REPORT.md` (BSA → 0, Arm 2 rupture)

Use those. Do not use the NGIDD 92% scorecard as the scientific record.
