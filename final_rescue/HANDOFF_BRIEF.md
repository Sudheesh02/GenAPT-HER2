# GenApt-HER2 Final Rescue: Handoff & Crash Recovery Brief

**Workspace Location:** `/home/sudheesh02/bioe3/final_rescue`  
**Symlink Location:** `/home/sudheesh02/bioe3/final rescue`  
**Status:** Autonomous Stateful Execution with Automatic Checkpointing  
**Date:** August 2026  

---

## 1. Quick-Start Crash Recovery Command

If your laptop reboots, power cuts off, or the session disconnects at any point, simply run this **single command** in your terminal:

```bash
bash /home/sudheesh02/bioe3/final_rescue/scripts/resume_pipeline.sh
```

### What Happens When Resuming?
1. The master controller (`scripts/auto_resume.py`) inspects `CHECKPOINT.json` and verifies existing output files.
2. **Completed stages are automatically skipped** (no redundant compute).
3. The pipeline picks up at the exact incomplete stage (e.g. Stage 3 RhoFold, Stage 4 HDOCK, or Stage 5 MD).
4. Periodic compressed snapshots are saved to `final_rescue/backups/`.

---

## 2. Directory Layout & Key Artifacts

```
final_rescue/
├── CHECKPOINT.json               <-- Master state tracking file (auto-updated)
├── HANDOFF_BRIEF.md              <-- This document
├── scaffolds/                    <-- 100% genuine coordinate 3D scaffolds
│   ├── scaffold_library.json
│   ├── resc_sc01_3wj_unimolecular.pdb
│   ├── resc_sc02_kissing_unimolecular.pdb
│   └── resc_sc03_srl_bidentate.pdb
├── generation/                   <-- Inverse-folded candidates & 3D models
│   ├── raw_candidates.fasta / .json       (Stage 1: 75 gRNAde sequences)
│   ├── vienna_survivors.fasta / .json     (Stage 2: 34 thermodynamic passes)
│   ├── rhofold_all.json                   (Stage 3: 34 3D structures + pLDDT/RMSD)
│   └── rhofold_pdbs/                      (Predicted 3D PDB coordinate files)
├── hdock/                        <-- Restrained macromolecular docking
│   ├── hdock_all.json                     (Stage 4: Docking scores & contacts)
│   ├── hdock_accepted.json                (Accepted triad-contact poses)
│   └── work/                              (Per-candidate docking runs)
├── md/                           <-- GPU explicit-solvent MD simulations
│   ├── md_all_completed.json              (Stage 5: Trajectory paths & runtimes)
│   └── <cand_id>/                         (XTC trajectories, TPR, GRO, logs)
├── esf2/                         <-- Early Stability Filter evaluation
│   └── <cand_id>/<cand_id>_esf2.json     (5-rule feature tables)
├── reports/                      <-- Final scientific summaries
│   ├── esf2_master_summary.csv
│   └── FINAL_RESCUE_REPORT.md
├── backups/                      <-- Automated snapshot archives (.tar.gz)
├── logs/                         <-- Real-time pipeline execution log
│   └── rescue_pipeline.log
└── scripts/                      <-- Modular execution scripts
    ├── auto_resume.py            (Master stateful supervisor)
    ├── resume_pipeline.sh        (One-click bash runner)
    ├── build_rescue_scaffolds.py (Scaffold constructor)
    ├── 01_sample_rescue_grnade.py(3D inverse folder)
    ├── 02_vienna_rescue_filter.py(ViennaRNA thermodynamic gate)
    ├── 03_rhofold_rescue_predict.py (RhoFold 3D modeler)
    ├── 04_hdock_rescue_screen.py (Parallel restrained HDOCK)
    ├── 06_run_rescue_md.py       (GROMACS GPU MD runner)
    └── 07_run_esf2_screen.py     (ESF-2 evaluation runner)
```

---

## 3. Pipeline Stages & Verification Checklist

| Stage | Script | Output Checkpoint Artifact |
|---|---|---|
| **0. Scaffolds** | `build_rescue_scaffolds.py` | `scaffolds/scaffold_library.json` |
| **1. 3D Inverse Folding** | `01_sample_rescue_grnade.py` | `generation/raw_candidates.json` |
| **2. ViennaRNA Gating** | `02_vienna_rescue_filter.py` | `generation/vienna_survivors.json` |
| **3. RhoFold 3D Prediction**| `03_rhofold_rescue_predict.py` | `generation/rhofold_all.json` |
| **4. HDOCK Restrained Dock**| `04_hdock_rescue_screen.py` | `hdock/hdock_accepted.json` |
| **5. 2.0 ns MD Simulation** | `06_run_rescue_md.py` | `md/md_all_completed.json` |
| **6. ESF-2 Gating Screen** | `07_run_esf2_screen.py` | `reports/esf2_master_summary.csv` |

---

## 4. Manual Verification Commands

To check on active GPU / CPU tasks or review live progress logs:

```bash
# View live pipeline log
tail -f /home/sudheesh02/bioe3/final_rescue/logs/rescue_pipeline.log

# Check GPU utilization during MD
nvidia-smi

# Inspect checkpoint state
cat /home/sudheesh02/bioe3/final_rescue/CHECKPOINT.json
```
