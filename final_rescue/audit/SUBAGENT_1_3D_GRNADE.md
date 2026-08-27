# Subagent 1 — 3D Structural Biology & Generative AI

**Track:** scaffold geometry, gRNAde inverse folding, chimeric kissing dimer  
**Lead:** `resc_chimera_kissing_seq20` (46 nt)  
**Scripts actually present:** `scripts/build_rescue_scaffolds.py`, `scripts/01_sample_rescue_grnade.py`  
(the prompt names `01_build_rescue_scaffolds.py` / `02_grnade_rescue_sample.py` do not exist)

## Verdict

Real experimental RNA coordinates and a working 3D gRNAde path exist. That is **not** a demonstration that a unimolecular kissing dimer spans a 15.6 Å Pro557/Glu558–Phe573 gap, nor that the architecture rescued Phase 7 hairpin failure. The lead **fails the project's own RhoFold and ESF-2 gates**.

## Strengths

- Sampling aborts if any backbone equals `FILL_VALUE` (1e-5). Featurizer `split="test"`, `drop_prob_3d=0.0`. This is a genuine fix vs Phase 1 dummy beads.
- Parent motifs 1BAU, 1Y26, 1Q9A are experimental RNA.
- Log records `FILL_VALUE=0` for `resc_chimera_kissing.pdb`.
- Pipeline JSON/PDB/logs are inspectable.

## Weaknesses

### 15.6 Å gap is hardcoded, not measured

`scaffold_library.json` stores `"arm_span_A": 15.6`. No 1N8Z distance is computed.

1N8Z chain C Cα (from `phase0_target/1N8Z_HER2_ECD.pdb`):

| Pair | Distance |
|---|---:|
| Pro557–Phe573 Cα | **11.75 Å** |
| Glu558–Phe573 Cα | **8.16 Å** |
| Pro557–Ala576 Cα | **15.86 Å** (closest to 15.6) |

Logged “C4 span 76.61 Å” is the axis-aligned bounding-box diagonal of the RNA scaffold, not the epitope gap. Inverse folding **never sees HER2**.

### “Unimolecular chimeric kissing dimer” is a concatenate

Native 1BAU is **two 23-nt HIV-1 DIS chains**. The scaffold is `ch_a + ch_b` with **no covalent linker**. C4′ of nt 23 vs nt 24 is **~63 Å**. Designed 2D is two isolated hairpins `((((((((.......))))))))×2`, which **unpairs** the DIS palindrome.

Lead seq20 origin = `grnade_3d_sample`, sequence `GGUGGUGUAGUAGUGGAGCCACCCUUGGUGUAACAUUAUAGCCAAG`. Loops `UAGUAGU` / `AACAUUA` have **no palindromic complementarity**. Vienna MFE ≠ designed SS; P(MFE) **0.1723**; target ED **0.3008**.

MD was started from a **RhoFold model of a different sequence**, not from 1BAU.

### Funnel gates written, then bypassed

| Stage | Stated gate | What happened |
|---|---|---|
| RhoFold | pLDDT ≥ 0.70 and C4′ RMSD < 6.0 Å | **0/32 pass.** `generation/rhofold_survivors.json` = `[]` |
| seq20 | implied 3D fidelity | pLDDT **0.3837**, RMSD **18.71 Å**, `rhofold_pass: false` |
| HDOCK | “survivors” docked | reads **`rhofold_all.json`**; seq20 rest/core = **40/29**, pose **model 9** |
| ESF-2 | all 5 rules | **REJECT** (ΔCOM 1.441 nm + loop collapse) |

## vs Phase 7

Compact 28-nt hairpins did fail to hold 557+558+573. The new construct does **not** show a stable bidentate span of that triad. Same class of outcome as Phase 7 (early 557 contact, Phe573 peel, leave), with a wider scaffold slogan.

## Reviewer line

Do not treat this as a rescued dual-hotspot architecture. Rebuild a covalently valid unimolecular scaffold (or keep a true two-chain kiss). Enforce RhoFold survivors. Measure 557–573 on 1N8Z instead of copying 15.6 Å.
