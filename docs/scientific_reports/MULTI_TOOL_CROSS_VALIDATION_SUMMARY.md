# Multi-Tool Cross-Validation Summary

**Study title:** Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV  
**Lead:** `resc_chimera_kissing_seq20` (46 nt unmodified RNA)  
**Sources of truth:**  
`esf2/.../resc_chimera_kissing_seq20_esf2.json` (2.0 ns) and  
`esf2_5ns/.../resc_chimera_kissing_seq20_5ns_esf2.json` (5.0 ns)

The 2.0 ns and 5.0 ns files are **independent productions from the same NPT state**. Occupancy cutoff **4.5 Å**. Do not average them into one “5 ns extension” table.

---

## 1. Tool matrix

| Pillar | What was actually run | Independent check | Verdict |
|---|---|---|---|
| Free-RNA 2D folding | ViennaRNA, four parameter files | Turner 1999 / Andronescu / Langdon (all ViennaRNA) | Pre-organized stems; **not** NUPACK 4.0 |
| Explicit MD + ESF-2 | GROMACS CHARMM36m, 150 mM NaCl | MDTraj interface / SASA on the 2 ns pose | **REJECT** both productions |
| End-state energetics | gmx_MMPBSA GB (igb=8) and PB | Same frames, two solvation models | GB ≈ 0; PB **+12 kcal/mol** |
| Prior art | Named SELEX recap (HB5, H2, HeA2, Heraptamer, …) | Not a PRISMA review; Katsuba 2025 MD exists | Cleft largely unmapped; **this pose is not a binder** |

---

## 2. ESF-2 numbers (one set; two runs)

| Metric (4.5 Å) | 2.0 ns (`md_2ns.xtc`) | 5.0 ns (`md_5ns.xtc`) | Gate | Result |
|---|---:|---:|---|---|
| Phe573 occupancy | **55.2%** (peel after ~1.1 ns) | **100.0%** | ≥50% | 2 ns barely pass; 5 ns pass |
| Pro557 occupancy | **100.0%** | **49.1%** (slip after ~2.5 ns) | ≥50% | 2 ns pass; **5 ns FAIL** |
| Glu558 occupancy | **100.0%** (JSON) | **95.6%** | informational | persistent in both |
| Core epitope share | **47.4%** (rest **52.6%**) | **73.0%** (rest 27.0%) | ≥40% | pass as coded |
| ΔCOM | **1.441 nm** | **1.256 nm** | ≤0.50 nm | **FAIL both** |
| Loop 573–576 collapse | **true** | **false** | must be false | **FAIL 2 ns** |
| **ESF-2 verdict** | **REJECT** (rules 4, 5) | **REJECT** (rules 2, 4) | all five | **unanimous reject** |

Orthogonal 2 ns MDTraj (4.0 Å): ΔSASA **2059.7 → 0 Å²**. Quote the time series, not the t = 0 value as “coverage.”

HDOCKlite: **model 9**, score **−364.66**, rest contacts 40 > core 29. RhoFold: pLDDT **0.38**, C4′ RMSD **18.71 Å**.

---

## 3. Energetics (2 ns peeled window only)

| Method | Value | Status |
|---|---|---|
| MM-GBSA | **−0.15 ± 1.15 kcal/mol** | includes 0; not a Kd |
| MM-PBSA | **+11.98 ± 3.02 kcal/mol** | unfavorable |
| Pro557 per-residue | −0.038 ± 3.5 kcal/mol | noise |
| Phe573 per-residue | −0.004 ± 5.0 kcal/mol | noise |

Frames 101–201 of the 2 ns run; single-trajectory; no entropy.

---

## 4. Takeaways (keep these; delete the rest)

1. Rigid docking score −364.66 did not predict dual-hotspot persistence in water.
2. ESF-2 rejected the same sequence in two short productions for complementary reasons (Phe573 peel vs Pro557 slip) with ΔCOM > 1.2 nm in both.
3. Unmodified RNA was simulated. 5-NapdU / 2′-F / 2′-OMe remain **untested chemistry**, not a result.
4. ViennaRNA free-RNA 2D folding does not certify protein binding. Tm = 79 °C was not computed in the generator.

**Master verdict:** ESF-2 **REJECT**. Present as a filter case study.
