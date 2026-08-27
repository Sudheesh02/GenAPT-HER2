#!/usr/bin/env python3
"""Stage 7: Early Stability Filter (ESF-2) Evaluation on 2.0 ns MD Trajectories."""
from __future__ import annotations

import csv
import json
import subprocess
from pathlib import Path

RESCUE_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2")
MD_DIR = RESCUE_DIR / "md"
ESF2_DIR = RESCUE_DIR / "esf2"
REPORTS_DIR = RESCUE_DIR / "reports"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

ESF2_SCRIPT = ROOT_DIR / "scripts" / "esf2_screen.py"
PYTHON_ENV = ROOT_DIR / "env" / "genapt-md" / "bin" / "python"
GMX_BIN = ROOT_DIR / "env" / "genapt-md" / "bin" / "gmx"


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 6 - EARLY STABILITY FILTER (ESF-2) SCREEN")
    log("=" * 70)

    md_json = MD_DIR / "md_all_completed.json"
    if not md_json.exists():
        log(f"ERROR: {md_json} not found!")
        return

    trajectories = json.loads(md_json.read_text())
    valid_trajs = [t for t in trajectories if Path(t.get("md_xtc", "")).exists()]
    log(f"Loaded {len(valid_trajs)} valid 2.0 ns trajectories from {md_json}\n")

    ESF2_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    n_pass = 0
    n_reject = 0

    for idx, t in enumerate(valid_trajs, 1):
        cand_id = t["cand_id"]
        sid = t["scaffold"]
        c_class = t.get("name", "N/A")
        xtc = Path(t["md_xtc"])
        tpr = Path(t["md_tpr"])
        gro = Path(t["md_gro"])

        cand_esf2_dir = ESF2_DIR / cand_id
        cand_esf2_dir.mkdir(parents=True, exist_ok=True)

        log(f"[{idx}/{len(valid_trajs)}] Evaluating ESF-2 for: {cand_id} ({sid})")

        cmd = [
            str(PYTHON_ENV), str(ESF2_SCRIPT),
            "--xtc", str(xtc),
            "--tpr", str(tpr),
            "--gro", str(gro),
            "--prefix", cand_id,
            "--window-ns", "2.0",
            "--gmx", str(GMX_BIN),
            "--out-dir", str(cand_esf2_dir),
        ]

        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        log(res.stdout)

        rep_json = cand_esf2_dir / f"{cand_id}_esf2.json"
        if rep_json.exists():
            rep = json.loads(rep_json.read_text())
            verdict = rep.get("verdict", "UNKNOWN")
            rules = rep.get("triggered_rule_numbers", [])
            m = rep.get("metrics", {})

            if verdict == "PASS":
                n_pass += 1
            else:
                n_reject += 1

            summary_rows.append({
                "cand_id": cand_id,
                "scaffold": sid,
                "name": c_class,
                "plddt": t.get("rhofold_plddt", "N/A"),
                "rmsd_scaffold_A": t.get("rhofold_c4_rmsd", "N/A"),
                "hdock_score": t.get("hdock_top_score", "N/A"),
                "Phe573_occ_pct": m.get("Phe573_occupancy_pct", "N/A"),
                "Pro557_occ_pct": m.get("Pro557_occupancy_pct", "N/A"),
                "Glu558_occ_pct": m.get("Glu558_occupancy_pct", "N/A"),
                "core_share_pct": m.get("core_epitope_share_pct", "N/A"),
                "rest_share_pct": m.get("rest_d4_share_pct", "N/A"),
                "delta_com_nm": m.get("delta_com_nm", "N/A"),
                "loop_collapse": m.get("loop_573_576_collapse", "N/A"),
                "triggered_rules": ",".join(map(str, rules)),
                "verdict": verdict,
            })

    csv_path = REPORTS_DIR / "esf2_master_summary.csv"
    if summary_rows:
        fieldnames = list(summary_rows[0].keys())
        with csv_path.open("w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(summary_rows)

    log("=" * 70)
    log(f"STAGE 6 COMPLETE: ESF-2 Screening Done")
    log(f"  Total Trajectories Evaluated: {len(valid_trajs)}")
    log(f"  PASS:   {n_pass}")
    log(f"  REJECT: {n_reject}")
    log(f"Master Summary CSV: {csv_path}")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
