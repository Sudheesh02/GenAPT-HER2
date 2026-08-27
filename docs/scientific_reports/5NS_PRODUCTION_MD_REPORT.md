# GenApt-HER2: 5.0 ns Production MD Trajectory & ESF-2 Analysis Report

**OVERALL VERDICT:** **REJECT**  
**Candidate ID:** `resc_chimera_kissing_seq20_5ns` (46 nt unimolecular multi-arm model)  
**Simulation Setup:** 5.0 ns independent production MD from NPT state ($2,500,000$ steps at 2 fs, CHARMM36m, 150 mM NaCl, TIP3P, $r_{\text{vdw}} = 1.0\text{ nm}$, RTX 5060 GPU)  
**Trajectory File:** `final_rescue/md/resc_chimera_kissing_seq20/md_5ns.xtc` (142.2 MB, 501 frames, 0.0 to 5000.0 ps)  
**ESF-2 JSON Source:** `final_rescue/esf2_5ns/resc_chimera_kissing_seq20_5ns_esf2.json`  
**Date:** 2026-08-25 05:05:53 UTC  

---

## 1. Authoritative 5.0 ns ESF-2 Gating Record

```
========================================================================================
                     5.0 NS EXPLICIT-SOLVENT ESF-2 GATING RECORD
========================================================================================
  Evaluated Model:         resc_chimera_kissing_seq20_5ns (46 nt)
  Sampling Window:         0.0 - 5.0 ns (501 frames) | Cutoff: 0.45 nm (4.5 Å)
  
  Rule 1 (Phe573 Occ >= 50%):     100.0%              [PASS]
  Rule 2 (Pro557 Occ >= 50%):     49.1%              [FAIL - Triggered Rule 2]
  Rule 3 (Core Share >= 40%):     73.0% (Rest = 27.0%) [PASS]
  Rule 4 (Delta COM <= 0.50 nm):  1.256 nm (2.5x threshold)  [FAIL - Triggered Rule 4]
  Rule 5 (Loop 573-576 Collapse): FALSE                   [PASS]
  
  Triggered Rules:         2, 4
  FINAL ESF-2 VERDICT:     REJECT
========================================================================================
```

---

## 2. Cross-Trajectory Comparison: 2.0 ns vs. 5.0 ns Independent Production Runs

*Note: The 2.0 ns and 5.0 ns simulations are two separate production runs launched from the same NPT equilibration state with distinct non-bonded parameterizations ($r_{\text{vdw}} = 0.9\text{ nm}$ for 2 ns; $r_{\text{vdw}} = 1.0\text{ nm}$ for 5 ns).*

| Metric (4.5 Å Cutoff) | 2.0 ns Production Run (`md_2ns.xtc`) | 5.0 ns Production Run (`md_5ns.xtc`) | Physical Insight |
|---|---|---|---|
| **Phe573 Occupancy** | **55.2%** (100% early $	o$ 0% late) | **100.0%** | Aromatic contact maintained in 5 ns run |
| **Pro557 Occupancy** | **100.0%** (Binary contact $\ge 1$) | **49.1%** (Rule 2 FAIL) | Arm 1 uncouples in 5 ns run |
| **Glu558 Occupancy** | **100.0%** | **95.6%** | Cooperative polar contact |
| **Core Specificity Share** | **47.4%** | **73.0%** | Core contact dominance |
| **Center-of-Mass Drift ($\Delta\text{COM}$)** | **1.441 nm** (Rule 4 FAIL) | **1.256 nm** (Rule 4 FAIL) | **Hinge uncoupling in both runs** |
| **Loop 573–576 Collapse** | **True** (Rule 5 FAIL) | **False** | Conformation-dependent |
| **ESF-2 Overall Verdict** | **REJECT** | **REJECT** | **Unanimous Negative Selection** |

---

## 3. Biophysical Conclusions
1. **Hinge See-Saw Dynamics:** The two independent simulations demonstrate anti-correlated rocking of the multi-arm junction:
   - In the 2.0 ns run, Arm 1 locked to `Pro557` (100%) while Arm 2 peeled from `Phe573`.
   - In the 5.0 ns run, Arm 2 engaged `Phe573` (100%) while Arm 1 slipped from `Pro557` (49.1%).
2. **Unanimous Filter Rejection:** In both runs, the molecule failed to maintain simultaneous dual-hotspot binding, drifting by $>1.2\text{ nm}$ and triggering ESF-2 **`REJECT`**.
3. **Rigid Docking vs. Solvation Reality:** HDOCKlite scored this pose at $-364.66$ (model 9), but explicit solvent proves that unmodified RNA lacks the conformational rigidity and hydrophobic drive to stabilize both epitopes concurrently.
