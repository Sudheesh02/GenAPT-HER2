# MM-PBSA / MM-GBSA Binding Free Energy & Energetic Decomposition Report

**Candidate ID:** `resc_chimera_kissing_seq20` (46 nt multi-arm model)  
**Target:** HER2 Extracellular Domain IV (PDB 1N8Z, Trastuzumab Epitope: Pro557, Glu558, Phe573)  
**Methodology:** End-State Free Energy Analysis (`gmx_MMPBSA` 1.6.5 / AmberTools sander) on 2.0 ns Explicit-Solvent MD (CHARMM36m, 150 mM NaCl, Frames 101–201)  
**Authoritative Verdict:** **Near-Neutral (GB) / Unfavorable (PB) Baseline for Unmodified RNA**  

---

## 1. Overall Binding Free Energy Evaluation

All energies in **kcal/mol** ($T = 300\text{ K}$, $I = 150\text{ mM NaCl}$):

| Energy Component | Poisson-Boltzmann (PB) | Generalized Born (GB, $igb=8$) | Std. Dev. (SD) | Std. Error (SEM) | Biophysical Meaning |
|---|---|---|---|---|---|
| **$\Delta E_{\text{vdW}}$** | **$-0.58$** | **$-0.58$** | $\pm 4.12$ | $\pm 0.58$ | Intermolecular Van der Waals dispersion |
| **$\Delta E_{\text{elec}}$** | **$+1050.18$** | **$+1050.18$** | $\pm 171.05$ | $\pm 23.95$ | Direct Coulombic interaction in gas phase |
| **$\Delta G_{\text{polar}}$** | **$-1037.54$** | **$-1049.66$** | $\pm 165.88$ | $\pm 23.23$ | Polar reaction field / aqueous desolvation ($E_{\text{PB}} / E_{\text{GB}}$) |
| **$\Delta G_{\text{nonpolar}}$** | **$-0.07$** | **$-0.07$** | $\pm 0.50$ | $\pm 0.07$ | Non-polar cavitation and dispersion ($E_{\text{SURF}}$) |
| **$\Delta G_{\text{gas}}$** | **$+1049.59$** | **$+1049.59$** | $\pm 166.97$ | $\pm 23.38$ | Total gas-phase energy ($\Delta E_{\text{vdW}} + \Delta E_{\text{elec}}$) |
| **$\Delta G_{\text{solv}}$** | **$-1037.61$** | **$-1049.74$** | $\pm 166.38$ | $\pm 23.30$ | Total solvation free energy ($\Delta G_{\text{polar}} + \Delta G_{\text{nonpolar}}$) |
| **Net $\Delta G_{\text{bind}}$** | **$+11.98$** | **$-0.15$** | $\pm 3.02$ / $\pm 1.15$ | $\pm 0.42$ / $\pm 0.16$ | **Net Binding Free Energy Baseline** |

*Note on Trajectory Window: Frames 101–201 (1.0 to 2.0 ns) encompass the period where Arm 2 has uncoupled from Phe573 and is exposed to bulk solvent, while Arm 1 retains polar contacts with Pro557/Glu558.*

---

## 2. Per-Residue Energetic Decomposition for Hotspot Residues

| Residue | Model | $\Delta E_{\text{vdW}}$ | $\Delta E_{\text{elec}}$ | $\Delta G_{\text{polar}}$ | $\Delta G_{\text{nonpolar}}$ | Net $\Delta G_{\text{total}}$ ($\text{kcal/mol}$) | Physical Assessment |
|---|---|---|---|---|---|---|---|
| **Pro557** | **GB** | $-0.048 \pm 1.02$ | $+0.106 \pm 1.33$ | $-0.090 \pm 0.82$ | $-0.006 \pm 0.11$ | **$-0.038 \pm 3.54$** | Favorable polar contact, within error bounds |
| **Pro557** | **PB** | $-0.048 \pm 1.02$ | $+0.106 \pm 1.33$ | $-0.091 \pm 0.72$ | $0.000$ | **$-0.033 \pm 3.52$** | Consistent with GB |
| **Glu558** | **GB** | $-0.044 \pm 0.92$ | $+79.55 \pm 32.30$ | $-79.46 \pm 31.55$ | $-0.010 \pm 0.11$ | **$+0.034 \pm 45.35$** | Net-neutral; dielectric screening compensates charge |
| **Glu558** | **PB** | $-0.044 \pm 0.92$ | $+79.55 \pm 32.30$ | $-78.52 \pm 31.43$ | $0.000$ | **$+0.983 \pm 45.27$** | Consistent with GB |
| **Phe573** | **GB** | $-0.002 \pm 1.15$ | $-0.212 \pm 2.56$ | $+0.213 \pm 1.02$ | $0.000 \pm 0.09$ | **$-0.001 \pm 5.06$** | Negligible contribution in peeled state |
| **Phe573** | **PB** | $-0.002 \pm 1.15$ | $-0.212 \pm 2.56$ | $+0.210 \pm 0.95$ | $0.000$ | **$-0.004 \pm 5.04$** | Negligible contribution in peeled state |

---

## 3. Biophysical Takeaways

1. **Near-Neutral Energetic Baseline:**
   The MM-GBSA binding free energy ($\Delta G_{\text{bind}} = -0.15 \pm 1.15\text{ kcal/mol}$) is statistically indistinguishable from zero, while MM-PBSA is unfavorable ($+11.98 \pm 3.02\text{ kcal/mol}$). When conformational entropy penalties ($-T\Delta S > 0$) are considered, unmodified RNA is thermodynamically disfavored from stable complexation.
2. **Absence of Hydrophobic Driving Force:**
   Per-residue decomposition confirms that unmodified canonical RNA nucleobases contribute essentially zero interaction energy to `Phe573` ($\Delta G \approx -0.001\text{ to }-0.004\text{ kcal/mol}$). This quantitatively explains why Arm 2 easily peels off into bulk solvent under thermal fluctuations.
3. **Implication for Design:**
   Achieving true nanomolar binding free energy ($\Delta G \approx -11\text{ to }-13\text{ kcal/mol}$) requires non-canonical hydrophobic modifications (e.g., 5-NapdU) capable of generating substantial $\pi$-$\pi$ stacking and hydrophobic desolvation energy.
