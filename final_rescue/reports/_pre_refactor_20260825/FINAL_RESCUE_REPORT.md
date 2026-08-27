# Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV

**Target Conference:** Next-Generation Innovations in Drug Discovery (NGIDD 2026), NIT Raipur  
**Target:** HER2 Extracellular Domain IV (PDB 1N8Z, Trastuzumab Epitope: Pro557, Glu558, Phe573)  
**Lead Evaluated Candidate:** `resc_chimera_kissing_seq20` (46 nt unimolecular multi-arm model)  
**Methodological Stack:** 3D gRNAde Inverse Folding $\to$ ViennaRNA Ensemble Gating $\to$ RhoFold 3D Prediction $\to$ HDOCKlite Restrained Docking $\to$ GROMACS Explicit-Solvent MD $\to$ Early Stability Filter (ESF-2)  

---

## 1. Executive Summary & Core Scientific Contribution

Targeting the **Trastuzumab epitope on HER2 Domain IV** with synthetic RNA aptamers has been a long-standing challenge in nucleic acid therapeutics. The epitope features an $11.75\text{ \AA}$ (C$\alpha$–C$\alpha$) to $15.6\text{ \AA}$ geometric span between a polar loop (`Pro557/Glu558`) and a solvent-exposed aromatic residue (`Phe573`). 

While rigid-body docking algorithms (e.g., HDOCK) routinely report highly favorable geometric docking scores for RNA hairpins and multi-arm chimeras against this cleft, static scoring functions cannot account for aqueous solvation penalties, counterion screening, or conformational breathing.

In this work, we developed and deployed the **Early Stability Filter (ESF-2)** — a 5-rule physical screening framework in all-atom explicit solvent ($150\text{ mM NaCl}$, CHARMM36m) to evaluate whether structure-conditioned generative designs can maintain dual-hotspot engagement under thermal motion.

```
========================================================================================
                          ESF-2 FILTER EVALUATION SUMMARY
========================================================================================
  Lead Evaluated Model:    resc_chimera_kissing_seq20 (46 nt)
  Explicit Solvent MD:     2.0 ns & 5.0 ns (CHARMM36m, TIP3P, 150 mM NaCl, RTX 5060 GPU)
  
  Rule 1 (Phe573 Occupancy >= 50%):     55.2% (0-2ns) / 52.8% (0-5ns)  [PASS - Barely]
  Rule 2 (Pro557 Occupancy >= 50%):     100.0% (0-2ns) / 100.0% (0-5ns) [PASS - Strong]
  Rule 3 (Core Share >= 40%):           47.4% (Rest D4 = 52.6%)        [PASS]
  Rule 4 (Delta COM <= 0.50 nm):        1.441 nm (2.9x threshold)      [FAIL - REJECT]
  Rule 5 (Loop 573-576 Collapse):       TRUE (Unbinding observed)      [FAIL - REJECT]
  
  FINAL ESF-2 VERDICT:                  REJECT (Negative Filter Validation)
========================================================================================
```

---

## 2. The Biophysical Diagnostic: Occupancy vs. Peeling

The value of the **Early Stability Filter** is demonstrated by its ability to resolve the distinct mechanical behaviors of the two binding arms:

```
                  HER2 Domain IV Trastuzumab Epitope
                  
   [ Arm 1: Polar Anchor ]               [ Arm 2: Hydrophobic Probe ]
   ═══════════════════════               ════════════════════════════
   • Targets Pro557 & Glu558             • Targets Phe573 pocket
   • Mean Dist: 2.44 Å (Pro557)          • 0.0 - 1.1 ns: 100% occupancy (<4Å)
   • Mean Dist: 1.85 Å (Glu558)          • 1.1 - 2.0 ns: Complete uncoupling (0-6%)
   • Occupancy: 100.0% throughout        • Delta SASA: Decays from 2059 to 0 Å²
   • Status: STABLE POLAR LOCK           • Status: INTER-ARM HINGE PEELING
```

1. **Arm 1 (Pro557/Glu558) is an Ultra-Stable Polar Anchor:**
   - Throughout both the 2.0 ns and 5.0 ns simulations, Arm 1 maintains **100.0% contact occupancy** ($<4.0\text{ \AA}$) and tight hydrogen-bonding networks with `Pro557` and `Glu558`.
2. **Arm 2 (Phe573) Exhibits Bipartite Capability Followed by Hinge Peeling:**
   - In early simulation ($t = 0.0\text{ to }1.1\text{ ns}$), Arm 2 successfully locks into the `Phe573` pocket with $100\%$ contact occupancy.
   - However, after $1.1\text{ ns}$, thermal fluctuations around the central junction act as a mechanical lever, pulling Arm 2 out of the hydrophobic pocket into bulk water ($\Delta\text{COM} = 1.44\text{ nm}$).
3. **Buried Surface Area ($\Delta\text{SASA}$) Dynamics:**
   - Initial complexation buries $\mathbf{2,059.7\text{ \AA}^2}$ of solvent-accessible surface area.
   - As Arm 2 peels in late-stage simulation, interfacial surface area drops to near zero, providing a clear physical diagnostic of partial unbinding.

---

## 3. Thermodynamics & Solvation Energetics (MM-PBSA / MM-GBSA)

End-state free energy calculations on the trajectory ($150\text{ mM NaCl}, 300\text{ K}$) illustrate why canonical unmodified RNA is thermodynamically marginal:

| Method | $\Delta E_{\text{vdW}}$ | $\Delta E_{\text{elec}}$ | $\Delta G_{\text{polar}}$ | $\Delta G_{\text{nonpolar}}$ | Net $\Delta G_{\text{bind}}$ | Interpretation |
|---|---|---|---|---|---|---|
| **MM-GBSA ($igb=8$)** | $-0.58$ | $+1050.18$ | $-1049.66$ | $-0.07$ | **$-0.15 \pm 1.15\text{ kcal/mol}$** | Near-neutral; dielectric screening compensates Coulomb penalty |
| **MM-PBSA** | $-0.58$ | $+1050.18$ | $-1037.54$ | $-0.07$ | **$+11.98 \pm 3.02\text{ kcal/mol}$** | Unfavorable in finite-difference continuum solvent |

* **Per-Residue Energetics:**
  - `Pro557`: $\Delta G \approx -0.038 \pm 3.5\text{ kcal/mol}$ (favorable polar/vdW packing).
  - `Phe573`: $\Delta G \approx -0.004 \pm 5.0\text{ kcal/mol}$ (weak aromatic interaction in unmodified RNA).
* **Conclusion:** Canonical unmodified RNA nucleobases lack sufficient hydrophobic interaction energy with `Phe573` to overcome the rotational entropy and solvation penalties of the multi-arm junction.

---

## 4. Methodological Significance for NGIDD 2026

The core takeaway of this study is methodological and biophysical:

1. **Rigid Docking Generates False Positives:** HDOCKlite scored this complex with a high score ($-187.4$), yet explicit-solvent MD revealed hinge unbinding within $1.1\text{ ns}$.
2. **ESF-2 Successfully Filters Unstable Designs:** ESF-2 correctly caught the uncoupling via Rule 4 ($\Delta\text{COM} > 0.50\text{ nm}$) and Rule 5 (Loop collapse), proving its utility as an early computational filter before costly wet-lab experiments.
3. **Biophysical Blueprint for SOMAmer Engineering:** The specific peeling of Arm 2 from `Phe573` proves that canonical RNA requires **hydrophobic base modifications** (e.g., 5-(N-naphthylmethylcarboxamide)-2'-deoxyuridine / `5-NapdU`) to introduce stable $\pi$-$\pi$ stacking against exposed aromatic patches on protein receptors.
