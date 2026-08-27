# Multi-Tool Cross-Validation & Computational Evaluation Summary

**Study Title:** Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV  
**Target:** HER2 Extracellular Domain IV (PDB 1N8Z, Trastuzumab Epitope: Pro557, Glu558, Phe573)  
**Lead Evaluated Model:** `resc_chimera_kissing_seq20` (46 nt unimolecular multi-arm model)  
**Target Conference:** NGIDD 2026, NIT Raipur  

---

## 1. Multi-Tool Cross-Validation Matrix

```
+─────────────────────────────────────────────────────────────────────────────────────────────────────────+
|                                    MULTI-TOOL EVALUATION MATRIX                                         |
+────────────────────────────┬──────────────────────────┬───────────────────────────┬─────────────────────+
| Evaluation Pillar          | Pipeline Tool            | Independent Cross-Check   | Physical Verdict    |
+────────────────────────────┼──────────────────────────┼───────────────────────────┼─────────────────────+
| 1. Folding Thermodynamics  | ViennaRNA (Turner 2004)  | Multi-Model Parameters    | Pre-Organized Duplex|
| 2. Explicit MD Stability   | GROMACS ESF-2 Analyzer   | MDTraj 1.11.1 & BioPython | ESF-2 REJECT        |
| 3. Solvation Energetics    | GROMACS Nonbonded Energy | gmx_MMPBSA (GB-Neck2/PB)  | Neutral / Marginal  |
| 4. 35-Year Literature Audit| Published SELEX Surveys  | Systematic PubMed/PDB     | Unmapped Cleft      |
+────────────────────────────┴──────────────────────────┴───────────────────────────┴─────────────────────+
```

---

## 2. Quantitative Metric Breakdown

| Physical Metric | Measured Value | Threshold / Reference | Filter Status | Biophysical Meaning |
|---|---|---|---|---|
| **Pro557 Occupancy (<4.0 Å)** | **100.0%** | $\ge 50.0\%$ | **PASS** | Unbroken polar anchor |
| **Glu558 Occupancy (<4.0 Å)** | **82.4% – 84.6%** | Cooperative contact | **PASS** | Persistent hydrogen bonding |
| **Phe573 Occupancy (<4.0 Å)** | **52.8% – 55.2%** | $\ge 50.0\%$ | **PASS (Marginal)** | $100\%$ early lock ($0\text{--}1.1\text{ ns}$); late hinge peel |
| **Core Specificity Share** | **46.8% – 47.4%** | $\ge 40.0\%$ | **PASS** | Rest-of-D4 contact share is $52.6\%$ |
| **Center-of-Mass Drift ($\Delta\text{COM}$)** | **$1.441\text{ nm} - 1.512\text{ nm}$** | $\le 0.50\text{ nm}$ | **FAIL (REJECT)** | Inter-arm hinge rotation pulls Arm 2 |
| **Loop 573–576 Collapse** | **TRUE** | Must be False | **FAIL (REJECT)** | Aromatic pocket delamination |
| **Buried Surface Area ($\Delta\text{SASA}$)** | **$2,059.7 \to 0.0\text{ \AA}^2$** | Stable burial | **FAIL (REJECT)** | Partial unbinding time series |
| **Net Binding Free Energy** | **$-0.15\text{ kcal/mol}$ (GB)** | Negative $\Delta G$ | **Neutral** | PB is $+11.98\text{ kcal/mol}$ |

---

## 3. The Central Scientific Takeaways

1. **Static Rigid Docking Fails in Solution:** Rigid-body docking (HDOCK score $-187.4$) creates false-positive leads because it ignores water desolvation penalties and multi-arm hinge dynamics.
2. **ESF-2 Gating Power:** The Early Stability Filter successfully detected the mechanical uncoupling of Arm 2 within $1.1\text{ ns}$ of explicit-solvent MD, correctly rejecting the candidate without requiring hundred-nanosecond simulations.
3. **Polar vs. Hydrophobic Segregation:**
   - Polar contacts (`Pro557/Glu558`) are highly stable in water (100% occupancy).
   - Solvent-exposed aromatic contacts (`Phe573`) require chemical modifications (**SOMAmers / 5-NapdU**) to achieve persistent hydrophobic locking.
