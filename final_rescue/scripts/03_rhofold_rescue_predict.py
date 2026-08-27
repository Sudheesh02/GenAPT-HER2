#!/usr/bin/env python3
"""Stage 3: 3D Structure Prediction and Fidelity Gating with RhoFold."""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
import numpy as np
import torch

RESCUE_DIR = Path(__file__).resolve().parents[1]
GRNADE_DIR = Path("/home/sudheesh02/bioe3/gRNAde/gRNAde")
RF_CKPT = GRNADE_DIR / "checkpoints" / "rhofold" / "rhofold_20221010.pt"

OUT_DIR = RESCUE_DIR / "generation"
PDB_OUT_DIR = OUT_DIR / "rhofold_pdbs"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

os.environ["PROJECT_PATH"] = str(GRNADE_DIR)
os.environ["DATA_PATH"] = str(GRNADE_DIR / "data")
os.environ["X3DNA"] = str(GRNADE_DIR / "tools")
os.environ["ETERNAFOLD"] = str(GRNADE_DIR / "tools")
os.environ["WANDB_MODE"] = "disabled"
sys.path.insert(0, str(GRNADE_DIR))

from tools.rhofold.config import rhofold_config  # noqa: E402
from tools.rhofold.rf import RhoFold  # noqa: E402

PLDDT_CUTOFF = 0.70
RMSD_CUTOFF = 6.0


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def extract_c4_coords(pdb_path: Path) -> np.ndarray:
    pts = []
    with open(pdb_path) as fh:
        for line in fh:
            if line.startswith("ATOM") and line[12:16].strip() == "C4'":
                pts.append([float(line[30:38]), float(line[38:46]), float(line[46:54])])
    return np.asarray(pts, dtype=float)


def kabsch_rmsd(p_coords: np.ndarray, q_coords: np.ndarray) -> float:
    n = min(len(p_coords), len(q_coords))
    if n < 3:
        return 99.0
    P, Q = p_coords[:n].copy(), q_coords[:n].copy()
    p0, q0 = P.mean(0), Q.mean(0)
    P_c, Q_c = P - p0, Q - q0
    A = P_c.T @ Q_c
    U, S, Vt = np.linalg.svd(A)
    R = Vt.T @ U.T
    if np.linalg.det(R) < 0:
        Vt[-1] *= -1
        R = Vt.T @ U.T
    aligned = P_c @ R.T + q0
    diff = aligned - Q
    return float(np.sqrt((diff ** 2).sum(axis=1).mean()))


def parse_plddt(pdb_path: Path) -> float:
    vals = []
    with open(pdb_path) as fh:
        for line in fh:
            if line.startswith("ATOM"):
                try:
                    vals.append(float(line[60:66]))
                except ValueError:
                    pass
    if not vals:
        return 0.0
    m = sum(vals) / len(vals)
    return m / 100.0 if m > 1.5 else m


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 3 - RHOFOLD 3D STRUCTURE PREDICTION & GATING")
    log("=" * 70)
    log(f"Cutoffs: pLDDT >= {PLDDT_CUTOFF}, C4' RMSD < {RMSD_CUTOFF} A")

    input_json = OUT_DIR / "vienna_survivors.json"
    candidates = json.loads(input_json.read_text())
    log(f"Loaded {len(candidates)} ViennaRNA survivors from {input_json}")

    scaffold_json = RESCUE_DIR / "scaffolds" / "scaffold_library.json"
    scaffolds = {s["id"]: s for s in json.loads(scaffold_json.read_text())}

    parent_c4_dict = {}
    for sid, sdata in scaffolds.items():
        p_path = RESCUE_DIR / sdata["pdb_rna_only"]
        parent_c4_dict[sid] = extract_c4_coords(p_path)
        log(f"  Scaffold {sid}: reference C4' atoms = {len(parent_c4_dict[sid])}")

    device = torch.device("cpu")
    log(f"Initializing RhoFold on {device} with checkpoint {RF_CKPT}...")
    model = RhoFold(rhofold_config, device)
    ckpt = torch.load(RF_CKPT, map_location=device)
    model.load_state_dict(ckpt["model"] if "model" in ckpt else ckpt)
    model.eval()

    PDB_OUT_DIR.mkdir(parents=True, exist_ok=True)
    temp_dir = OUT_DIR / "temp_rf"
    temp_dir.mkdir(parents=True, exist_ok=True)

    evaluated = []
    survivors = []
    survivor_fasta = []

    for idx, c in enumerate(candidates, 1):
        cand_id = c["cand_id"]
        sid = c["scaffold"]
        seq = c["sequence"]

        fa_file = temp_dir / f"{cand_id}.fasta"
        fa_file.write_text(f">{cand_id}\n{seq}\n")
        out_pdb = PDB_OUT_DIR / f"{cand_id}.pdb"

        with torch.no_grad():
            model.predict(str(fa_file), str(out_pdb), use_relax=False)

        plddt = parse_plddt(out_pdb)
        c4_pred = extract_c4_coords(out_pdb)
        parent_c4 = parent_c4_dict.get(sid)

        if parent_c4 is not None and len(c4_pred) > 0:
            rmsd = kabsch_rmsd(c4_pred, parent_c4)
        else:
            rmsd = 99.0

        c["rhofold_plddt"] = round(plddt, 4)
        c["rhofold_c4_rmsd"] = round(rmsd, 2)
        c["rhofold_pdb"] = str(out_pdb)
        c["rhofold_pass"] = (plddt >= PLDDT_CUTOFF) and (rmsd < RMSD_CUTOFF)

        status_str = "PASS" if c["rhofold_pass"] else f"FAIL (pLDDT={plddt:.3f}, RMSD={rmsd:.2f}A)"
        log(f"  [{idx:02d}/{len(candidates):02d}] {cand_id} ({sid}): pLDDT={plddt:.3f}, C4' RMSD={rmsd:.2f} A -> {status_str}")

        evaluated.append(c)
        if c["rhofold_pass"]:
            survivors.append(c)
            survivor_fasta.append(
                f">{cand_id} scaffold={sid} pLDDT={plddt:.3f} RMSD={rmsd:.2f}A MFE={c['mfe_dg']:.1f}\n{seq}\n"
            )

    (OUT_DIR / "rhofold_all.json").write_text(json.dumps(evaluated, indent=2) + "\n")
    (OUT_DIR / "rhofold_survivors.json").write_text(json.dumps(survivors, indent=2) + "\n")
    (OUT_DIR / "rhofold_survivors.fasta").write_text("".join(survivor_fasta))

    log("\n" + "=" * 70)
    log(f"STAGE 3 COMPLETE: {len(survivors)} / {len(candidates)} candidates passed RhoFold 3D gating")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
