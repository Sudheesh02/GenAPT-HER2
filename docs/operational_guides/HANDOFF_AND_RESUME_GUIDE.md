# GenApt-HER2: Campaign Summary & Master Directory Guide

**Target Conference:** Next-Generation Innovations in Drug Discovery (NGIDD 2026), NIT Raipur  
**Title:** *Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV*  
**Status:** All Simulations (2.0 ns & 5.0 ns), ESF-2 Evaluations, MM-PBSA Analyses, and Reports **100% COMPLETED**  

---

## 1. Executive Scientific Summary

- **The Problem:** Designing RNA aptamers targeting the bipartite Trastuzumab epitope on HER2 Domain IV (PDB 1N8Z: `Pro557/Glu558` and `Phe573`, $11.75\text{ \AA}$ C$\alpha$–C$\alpha$).
- **The Finding:** Static rigid-body docking (HDOCK score $-364.66$) predicted high binding affinity. However, when subjected to all-atom explicit-solvent MD (CHARMM36m, 150 mM NaCl), our **Early Stability Filter (ESF-2)** detected that Arm 2 uncouples from `Phe573` under thermal motion ($\Delta\text{COM} = 1.25\text{--}1.44\text{ nm}$, $\Delta\text{SASA} \to 0\text{ \AA}^2$).
- **The Verdict:** **`REJECT`** — Demonstrating that ESF-2 is a critical negative-selection filter that eliminates false-positive docking leads.
- **The Future Direction:** Provides the structural rationale for **SOMAmer chemistry (5-NapdU)** to introduce hydrophobic $\pi$-$\pi$ stacking into the `Phe573` pocket.

---

## 2. Directory of Master Reports (`final_rescue/reports/`)

| Report Document | File Path | Key Data & Insight |
|---|---|---|
| **Master Scientific Report** | [`final_rescue/reports/FINAL_RESCUE_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/FINAL_RESCUE_REPORT.md) | Full methodology, 1N8Z geometry ($11.75\text{ \AA}$), ESF-2 gating |
| **5.0 ns Production MD Report** | [`final_rescue/reports/5NS_PRODUCTION_MD_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/5NS_PRODUCTION_MD_REPORT.md) | Authoritative 5.0 ns ESF-2 metrics (Rule 2 & 4 triggered, REJECT) |
| **NGIDD 2026 Conference Dossier** | [`final_rescue/reports/NGIDD_2026_CONFERENCE_READINESS_REVIEW.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/NGIDD_2026_CONFERENCE_READINESS_REVIEW.md) | 11-slide presentation guide & scripted referee defense |
| **MM-PBSA / MM-GBSA Report** | [`final_rescue/reports/MMPBSA_BINDING_ENERGY_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/MMPBSA_BINDING_ENERGY_REPORT.md) | MM-GBSA ($-0.15\text{ kcal/mol}$) vs MM-PBSA ($+11.98\text{ kcal/mol}$) |
| **Multi-Tool Evaluation Summary** | [`final_rescue/reports/MULTI_TOOL_CROSS_VALIDATION_SUMMARY.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/MULTI_TOOL_CROSS_VALIDATION_SUMMARY.md) | Consolidated cross-check across all computational modules |
| **Interface Chemistry & SASA** | [`final_rescue/reports/ORTHOGONAL_INTERFACE_CHEMISTRY_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/ORTHOGONAL_INTERFACE_CHEMISTRY_REPORT.md) | Time-series $\Delta\text{SASA}$ decay ($2059 \to 0\text{ \AA}^2$), H-bond dynamics |
| **Thermodynamics Report** | [`final_rescue/reports/ORTHOGONAL_THERMODYNAMICS_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/ORTHOGONAL_THERMODYNAMICS_REPORT.md) | Multi-parameter ViennaRNA nearest-neighbor ensemble analysis |
| **Literature Audit Report** | [`final_rescue/reports/LITERATURE_BENCHMARKING_REPORT.md`](file:///home/sudheesh02/bioe3/final_rescue/reports/LITERATURE_BENCHMARKING_REPORT.md) | 35-year comparative audit of published HER2 aptamers |
