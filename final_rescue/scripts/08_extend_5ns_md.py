#!/usr/bin/env python3
"""Extend MD production from 2.0 ns to 5.0 ns on GPU for accepted lead candidate."""
from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

RESCUE_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2")
MD_DIR = RESCUE_DIR / "md"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"
GMX_BIN = ROOT_DIR / "env" / "genapt-md" / "bin" / "gmx"
MDP_DIR = RESCUE_DIR / "mdp"


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def run_gmx(cmd: list, cwd: Path, log_file: Path | None = None) -> int:
    env = os.environ.copy()
    libs = [
        str(ROOT_DIR / "env" / "genapt-md" / "lib"),
        str(ROOT_DIR / "env" / "gmxMMPBSA" / "lib"),
    ]
    prev = env.get("LD_LIBRARY_PATH", "")
    env["LD_LIBRARY_PATH"] = ":".join(libs + ([prev] if prev else []))
    p = subprocess.run([str(x) for x in cmd], cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if log_file:
        with log_file.open("a") as fh:
            fh.write(p.stdout)
    return p.returncode


def main():
    cid = "resc_chimera_kissing_seq20"
    work = MD_DIR / cid
    log("=" * 70)
    log(f"FINAL RESCUE: EXTENDING PRODUCTION MD TO 5.0 NS ON GPU ({cid})")
    log("=" * 70)

    if not (work / "npt.gro").exists():
        log(f"ERROR: {work / 'npt.gro'} does not exist!")
        return

    t0 = time.time()
    log(f"[{cid}] Running grompp for 5.0 ns MD...")
    rc = run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "md_5ns.mdp"), "-c", "npt.gro",
                  "-t", "npt.cpt", "-p", "topol.top", "-o", "md_5ns.tpr", "-maxwarn", "2"], work, work / "md_5ns_grompp.log")
    if rc != 0:
        log(f"ERROR: grompp failed for 5.0 ns MD ({rc})")
        return

    log(f"[{cid}] Running 5.0 ns Production MD on GPU (2,500,000 steps)...")
    cmd_m = [GMX_BIN, "mdrun", "-deffnm", "md_5ns", "-ntmpi", "1", "-ntomp", "8",
             "-pin", "on", "-nb", "gpu", "-pme", "gpu", "-bonded", "gpu", "-update", "gpu"]
    rc = run_gmx(cmd_m, work, work / "md_5ns_mdrun.log")
    if rc != 0 or not (work / "md_5ns.xtc").exists():
        log(f"ERROR: mdrun failed for 5.0 ns MD ({rc})")
        return

    dt = (time.time() - t0) / 60.0
    log(f"[{cid}] 5.0 ns Production MD completed in {dt:.1f} minutes!")
    log(f"Trajectory saved -> {work / 'md_5ns.xtc'}")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
