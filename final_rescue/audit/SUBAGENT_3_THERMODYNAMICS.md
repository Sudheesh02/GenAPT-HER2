# Subagent 3 — RNA Folding Thermodynamics

**Lead sequence:** `5'-GGUGGUGUAGUAGUGGAGCCACCCUUGGUGUAACAUUAUAGCCAAG-3'` (46 nt)  
**Designed SS:** `((((((((.......))))))))((((((((.......))))))))`

## Verdict

Several headline numbers are real ViennaRNA outputs. The interpretation (NUPACK orthogonality, “highly specific,” 94.8% stem fidelity, computed Tm, 94–99% unpaired loops, “explains HER2 binding”) is not.

## What was actually run

Four **ViennaRNA parameter files**, not four engines, and **not NUPACK 4.0**. Workspace grep: zero `import nupack` / NUPACK CLI. Turner 1999 is only *labeled* “Classic NUPACK Base.”

| Model (37 °C, 0.15 M) | P(MFE) | ED vs MFE | ED vs designed SS |
|---|---:|---:|---:|
| Turner 2004 | 22.80% | **0.1571** | **0.2818** |
| Turner 1999 | 18.63% | **0.2437 (fails ≤0.18)** | 0.3635 |
| Andronescu 2007 | 29.45% | 0.0661 | 0.2097 |
| Langdon 2018 | 88.06% | 0.0098 | 0.1801 |

**Not 100% concordant.** Ground state, occupancy, and defect move a lot.

## Claim-by-claim

| Claim | Status |
|---|---|
| Four NN sets | **Run**, all inside ViennaRNA |
| NUPACK 4.0 orthogonal check | **False** |
| ED = 0.1571 | **True vs MFE** at Turner 2004 / 0.15 M; **0.28 vs design** |
| “Highly specific” | No. ~7 nt expected error vs MFE; P(MFE) ~23% |
| Pij = 94.8% | **Stem 1 mean only**. Stem 2 mean **87.5%**, one pair **52.5%** |
| Tm = 79.0 °C | **Hardcoded**; generator never sweeps temperature |
| Loops 94–99% unpaired | **Core 4–6 nt only**; necks 37–75% |
| PolyU | Pass (max run = 2) |
| Thermo ⇒ HER2 binding | **Invalid** (free RNA, nested 2D, no protein, no kissing PK) |

MFE structure is `((((((...........))))))(((((((((....)))).)))))` — 6+9 bp with an irregular arm-2 hairpin, not the designed 8+8 kissing dimer. Pair overlap vs design: TP 11, FN 5, sensitivity **0.69**. Two near-isoenergetic macrostates (ΔΔG 0.08 kcal/mol). Not a single well.

Stage 2 gated `ensemble_defect(mfe_struct)` — circular. The number that should have been gated is **ED_target ≈ 0.30**.

Free-RNA nearest-neighbor 2D **cannot** certify protein binding or a kissing-loop 3D motif (non-nested pairs).
