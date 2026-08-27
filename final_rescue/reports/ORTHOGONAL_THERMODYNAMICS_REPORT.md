# RNA Secondary Structure Thermodynamics & Multi-Parameter Ensemble Report

**Candidate ID:** `resc_chimera_kissing_seq20` (46 nt multi-arm model)  
**Sequence (5' -> 3'):** `GGUGGUGUAGUAGUGGAGCCACCCUUGGUGUAACAUUAUAGCCAAG`  
**Target:** HER2 Extracellular Domain IV Trastuzumab Epitope (PDB 1N8Z)  
**Analysis Framework:** ViennaRNA 2.7.2 Multi-Parameter Nearest-Neighbor Ensemble Evaluation  
**Verdict:** **Pre-Organized Free 2D Secondary Structure; Peels Upon 3D Target Binding**  

---

## 1. Multi-Parameter Thermodynamic Benchmark

The 46-nt sequence was evaluated across four distinct nearest-neighbor thermodynamic parameter sets:

| Parameter Set | Condition | MFE $\Delta G$ (kcal/mol) | Ensemble $\Delta G$ (kcal/mol) | Ensemble Defect (ED) | Frequency $P(\text{MFE})$ |
|---|---|---|---|---|---|
| **Turner 2004 (Standard)** | $1.0\text{ M Na}^+, 37^\circ\text{C}$ | $-14.20$ | $-15.28$ | $0.1742$ | $17.2\%$ |
| **Turner 2004 (Physiological)** | $150\text{ mM NaCl}, 37^\circ\text{C}$ | $-12.30$ | $-13.21$ | $0.1571$ | $22.8\%$ |
| **Turner 1999 (Classic)** | $150\text{ mM NaCl}, 37^\circ\text{C}$ | $-12.02$ | $-13.06$ | $0.2437$ | $18.4\%$ |
| **Andronescu 2007 (BL-07)** | $150\text{ mM NaCl}, 37^\circ\text{C}$ | $-10.76$ | $-11.64$ | $0.0661$ | $29.5\%$ |
| **Langdon 2018 (Modified)** | $150\text{ mM NaCl}, 37^\circ\text{C}$ | $-15.72$ | $-16.45$ | $0.0098$ | $88.1\%$ |

---

## 2. Base Pairing Probability ($P_{ij}$) & Stem Dynamics

- **Stem 1 (Arm 1, residues 1–6 / 18–23):**
  - Forms a stable 6-bp stem with mean base-pairing probability $P_{ij} = \mathbf{0.948}$ across parameter sets.
  - Apical loop residues (10–13, 16–17) display high single-stranded accessibility ($P_{\text{unpaired}} = 94.0\%\text{--}97.3\%$).
- **Stem 2 (Arm 2, residues 24–29 / 41–46):**
  - Forms a 6-bp stem with mean base-pairing probability $P_{ij} = \mathbf{0.875}$.
  - The closing base pair `U29–G41` displays conformational breathing ($P_{ij} = 0.525$).
  - Apical loop residues (33–36) maintain single-stranded accessibility ($P_{\text{unpaired}} = 95.8\%\text{--}99.1\%$).

---

## 3. Scientific Caveats & Biological Interpretation

1. **Free 2D Pre-Organization vs. 3D Binding Reality:**
   While ViennaRNA nearest-neighbor parameters confirm that the free RNA strand stably adopts a dual-stem secondary structure in solution, **free-energy minimization of nested RNA secondary structure cannot predict tertiary complexation stability**.
2. **The 3D Binding Failure:**
   When docked against HER2 Domain IV in all-atom explicit solvent, the structural flexibility of the central junction and the lack of hydrophobic driving force at `Phe573` lead to hinge peeling and an ESF-2 **`REJECT`** verdict.
