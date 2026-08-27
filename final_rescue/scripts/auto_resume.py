#!/usr/bin/env python3
"""Stateful Auto-Resume and Backup Controller for GenApt-HER2 Final Rescue.

Design Principles:
1. Idempotent: Every stage verifies whether its output artifacts exist and are non-empty before executing.
2. Crash-Proof: If a power cut or WiFi disconnect occurs at any second, running this script automatically
   picks up exactly where execution left off without duplicating completed work.
3. Automatic Backups: Periodically snapshots critical JSON, reports, and checkpoints to final_rescue/backups/.
"""
from __future__ import annotations

import datetime
import json
import os
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

RESCUE_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = RESCUE_DIR / "scripts"
CHECKPOINT_FILE = RESCUE_DIR / "CHECKPOINT.json"
BACKUP_DIR = RESCUE_DIR / "backups"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

PYTHON_GRNADE = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/grnade/bin/python")
PYTHON_MD = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/genapt-md/bin/python")


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def load_checkpoint() -> dict:
    if CHECKPOINT_FILE.exists():
        try:
            return json.loads(CHECKPOINT_FILE.read_text())
        except Exception:
            pass
    return {
        "pipeline_name": "GenApt-HER2 Final Rescue",
        "created_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "last_updated": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "stages": {
            "stage0_scaffolds": {"status": "PENDING", "completed_at": None},
            "stage1_grnade": {"status": "PENDING", "completed_at": None},
            "stage2_vienna": {"status": "PENDING", "completed_at": None},
            "stage3_rhofold": {"status": "PENDING", "completed_at": None},
            "stage4_hdock": {"status": "PENDING", "completed_at": None},
            "stage5_md": {"status": "PENDING", "completed_at": None},
            "stage6_esf2": {"status": "PENDING", "completed_at": None},
            "stage7_report": {"status": "PENDING", "completed_at": None},
        }
    }


def save_checkpoint(cp: dict) -> None:
    cp["last_updated"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    CHECKPOINT_FILE.write_text(json.dumps(cp, indent=2) + "\n")


def create_snapshot_backup(tag: str) -> Path:
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    tar_path = BACKUP_DIR / f"snapshot_{tag}_{ts}.tar.gz"

    with tarfile.open(tar_path, "w:gz") as tar:
        for sub in ["scaffolds", "generation", "hdock", "reports", "CHECKPOINT.json"]:
            p = RESCUE_DIR / sub
            if p.exists():
                tar.add(p, arcname=sub)

    log(f"  [Backup] Snapshot archive created -> {tar_path.name}")
    return tar_path


def run_stage(stage_id: str, desc: str, script_name: str, py_bin: Path, artifact_check: Path) -> bool:
    cp = load_checkpoint()
    stage_data = cp["stages"].get(stage_id, {"status": "PENDING"})

    if artifact_check.exists() and artifact_check.stat().st_size > 50:
        log(f"\n[SKIP] {desc}: Artifacts already verified ({artifact_check.relative_to(RESCUE_DIR)})")
        stage_data["status"] = "COMPLETED"
        if not stage_data.get("completed_at"):
            stage_data["completed_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        cp["stages"][stage_id] = stage_data
        save_checkpoint(cp)
        return True

    log(f"\n" + "=" * 70)
    log(f"[RUN] Starting {desc} ...")
    log(f"  Script: {script_name} via {py_bin.name}")
    log("=" * 70)

    script_path = SCRIPTS_DIR / script_name
    stage_data["status"] = "RUNNING"
    stage_data["started_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    cp["stages"][stage_id] = stage_data
    save_checkpoint(cp)

    res = subprocess.run([str(py_bin), str(script_path)], cwd=RESCUE_DIR)

    if res.returncode == 0 and artifact_check.exists() and artifact_check.stat().st_size > 50:
        log(f"[SUCCESS] {desc} finished cleanly.")
        stage_data["status"] = "COMPLETED"
        stage_data["completed_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        cp["stages"][stage_id] = stage_data
        save_checkpoint(cp)
        create_snapshot_backup(stage_id)
        return True
    else:
        log(f"[ERROR] {desc} failed with exit code {res.returncode}!")
        stage_data["status"] = "FAILED"
        stage_data["failed_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        cp["stages"][stage_id] = stage_data
        save_checkpoint(cp)
        return False


def main():
    log("=" * 70)
    log("GENAPT-HER2 FINAL RESCUE: MASTER AUTO-RESUME CONTROLLER")
    log(f"Workspace: {RESCUE_DIR}")
    log(f"Timestamp: {datetime.datetime.now(datetime.timezone.utc).isoformat()}")
    log("=" * 70)

    # Stage 0: Scaffolds
    if not run_stage(
        "stage0_scaffolds",
        "Stage 0: Unimolecular Scaffolds Construction",
        "build_rescue_scaffolds.py",
        PYTHON_GRNADE,
        RESCUE_DIR / "scaffolds" / "scaffold_library.json"
    ):
        return

    # Stage 1: gRNAde Sampling
    if not run_stage(
        "stage1_grnade",
        "Stage 1: 3D gRNAde Inverse Folding",
        "01_sample_rescue_grnade.py",
        PYTHON_GRNADE,
        RESCUE_DIR / "generation" / "raw_candidates.json"
    ):
        return

    # Stage 2: ViennaRNA Gating
    if not run_stage(
        "stage2_vienna",
        "Stage 2: ViennaRNA Thermodynamic Filtering",
        "02_vienna_rescue_filter.py",
        PYTHON_GRNADE,
        RESCUE_DIR / "generation" / "vienna_survivors.json"
    ):
        return

    # Stage 3: RhoFold 3D Prediction
    if not run_stage(
        "stage3_rhofold",
        "Stage 3: RhoFold 3D Structure Prediction",
        "03_rhofold_rescue_predict.py",
        PYTHON_GRNADE,
        RESCUE_DIR / "generation" / "rhofold_all.json"
    ):
        return

    # Stage 4: HDOCKlite Docking
    if not run_stage(
        "stage4_hdock",
        "Stage 4: HDOCKlite Restrained Docking Screen",
        "04_hdock_rescue_screen.py",
        PYTHON_GRNADE,
        RESCUE_DIR / "hdock" / "hdock_all.json"
    ):
        return

    # Stage 5: 2.0 ns MD
    if not run_stage(
        "stage5_md",
        "Stage 5: 2.0 ns Production MD on GPU",
        "06_run_rescue_md.py",
        PYTHON_MD,
        RESCUE_DIR / "md" / "md_all_completed.json"
    ):
        return

    # Stage 6: ESF-2 Screen
    if not run_stage(
        "stage6_esf2",
        "Stage 6: Early Stability Filter (ESF-2) Evaluation",
        "07_run_esf2_screen.py",
        PYTHON_MD,
        RESCUE_DIR / "reports" / "esf2_master_summary.csv"
    ):
        return

    log("\n" + "=" * 70)
    log("ALL STAGES IN RESCUE PIPELINE COMPLETED SUCCESSFULLY!")
    log("=" * 70)


if __name__ == "__main__":
    main()
