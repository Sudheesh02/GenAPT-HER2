#!/usr/bin/env python3
"""Stage 4: Parallel HDOCKlite Native-RNA Hotspot-Restrained Docking & Contact Gating."""
from __future__ import annotations

import concurrent.futures
import json
import os
import shutil
import subprocess
from pathlib import Path
import numpy as np

RESCUE_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2")
OUT_DIR = RESCUE_DIR / "generation"
HDOCK_DIR = RESCUE_DIR / "hdock"
WORK_DIR = HDOCK_DIR / "work"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

HDOCK_BIN_DIR = ROOT_DIR / "tools" / "HDOCKlite"
HDOCK_BIN = HDOCK_BIN_DIR / "hdock"
CREATEPL_BIN = HDOCK_BIN_DIR / "createpl"

RECEPTOR_SRC = ROOT_DIR / "phase7_retarget" / "receptor" / "HER2_DomainIV_res480-607_HDOCK.pdb"

HOTSPOTS = [557, 558, 573]
CORE_EPITOPE = [542, 557, 558, 573, 574, 575, 576]
CONTACT_CUTOFF_A = 4.5
SLIDE_RATIO_MAX = 1.50

RNA_RESNAME = {
    "A": "ADE", "RA": "ADE", "DA": "ADE",
    "C": "CYT", "RC": "CYT", "DC": "CYT",
    "G": "GUA", "RG": "GUA", "DG": "GUA",
    "U": "URA", "RU": "URA",
    "ADE": "ADE", "CYT": "CYT", "GUA": "GUA", "URA": "URA",
}


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def get_hdock_env() -> dict:
    env = os.environ.copy()
    libs = [
        str(ROOT_DIR / "env" / "genapt-md" / "lib"),
        str(ROOT_DIR / "env" / "gmxMMPBSA" / "lib"),
    ]
    prev = env.get("LD_LIBRARY_PATH", "")
    env["LD_LIBRARY_PATH"] = ":".join(libs + ([prev] if prev else []))
    return env


def write_native_rna_ligand(src_pdb: Path, dst_pdb: Path) -> None:
    lines = src_pdb.read_text(errors="replace").splitlines()
    out = []
    for line in lines:
        if line.startswith(("ATOM", "HETATM")) and len(line) >= 22:
            raw_res = line[17:20].strip().upper()
            new_res = RNA_RESNAME.get(raw_res, raw_res)
            line = f"{line[:17]}{new_res:>3s}{line[20]}R{line[22:]}"
            out.append(line)
    dst_pdb.write_text("\n".join(out) + "\n")


def write_hotspot_rsite(dst_path: Path) -> None:
    content = "".join(f"{res} C\n" for res in HOTSPOTS)
    dst_path.write_text(content)


def parse_atoms(pdb_path: Path):
    prot_atoms, rna_atoms = [], []
    with pdb_path.open() as fh:
        for line in fh:
            if not line.startswith(("ATOM", "HETATM")):
                continue
            chain = line[21]
            try:
                resi = int(line[22:26])
            except ValueError:
                continue
            resn = line[17:20].strip()
            xyz = np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])])
            if chain == "R" or resn in RNA_RESNAME:
                rna_atoms.append((chain, resi, resn, xyz))
            else:
                prot_atoms.append((chain, resi, resn, xyz))
    return prot_atoms, rna_atoms


def analyze_contacts(complex_pdb: Path) -> dict:
    prot, rna = parse_atoms(complex_pdb)
    if not prot or not rna:
        return {"ok": False, "reason": "empty_atoms"}

    pxyz = np.stack([a[3] for a in prot])
    rxyz = np.stack([a[3] for a in rna])

    epi_counts = {r: 0 for r in CORE_EPITOPE}
    hot_counts = {r: 0 for r in HOTSPOTS}
    rest_d4 = 0

    for ch, resi, resn, xyz in prot:
        d = np.linalg.norm(rxyz - xyz, axis=1).min()
        if d <= CONTACT_CUTOFF_A:
            if resi in epi_counts:
                epi_counts[resi] += 1
            if resi in hot_counts:
                hot_counts[resi] += 1
            if 480 <= resi <= 607 and resi not in CORE_EPITOPE:
                rest_d4 += 1

    n_epi = sum(epi_counts.values())
    n_hot_residues = sum(1 for r, count in hot_counts.items() if count > 0)
    all_three_hotspots = (hot_counts[557] > 0 and hot_counts[558] > 0 and hot_counts[573] > 0)
    slide_ratio = rest_d4 / max(n_epi, 1)

    ok = all_three_hotspots and (slide_ratio <= SLIDE_RATIO_MAX)

    reason = []
    if not all_three_hotspots:
        missing = [r for r in HOTSPOTS if hot_counts[r] == 0]
        reason.append(f"missing_hotspots:{missing}")
    if slide_ratio > SLIDE_RATIO_MAX:
        reason.append(f"rest_dominance:{slide_ratio:.2f}>{SLIDE_RATIO_MAX}")

    return {
        "ok": bool(ok),
        "all_three_hotspots": bool(all_three_hotspots),
        "n_hot_residues_hit": n_hot_residues,
        "hot_counts": hot_counts,
        "n_epi_contacts": int(n_epi),
        "n_rest_contacts": int(rest_d4),
        "slide_ratio": round(slide_ratio, 3),
        "epi_per_res": epi_counts,
        "reason": ",".join(reason) if reason else "pass",
    }


def parse_docking_scores(hdock_out: Path) -> list[float]:
    scores = []
    if not hdock_out.exists():
        return scores
    for line in hdock_out.read_text(errors="replace").splitlines():
        parts = line.split()
        if len(parts) >= 9:
            try:
                scores.append(float(parts[6]))
            except ValueError:
                continue
    return scores


def run_single_hdock(c: dict, env: dict) -> dict:
    cand_id = c["cand_id"]
    sid = c["scaffold"]
    job_dir = WORK_DIR / cand_id
    job_dir.mkdir(parents=True, exist_ok=True)

    rec_pdb = job_dir / "rec.pdb"
    lig_pdb = job_dir / "lig.pdb"
    rsite_txt = job_dir / "rsite.txt"
    hdock_out = job_dir / "Hdock.out"

    shutil.copy2(RECEPTOR_SRC, rec_pdb)
    write_hotspot_rsite(rsite_txt)
    write_native_rna_ligand(Path(c["rhofold_pdb"]), lig_pdb)

    cmd_hdock = [str(HDOCK_BIN), "rec.pdb", "lig.pdb", "-rsite", "rsite.txt", "-out", "Hdock.out"]
    subprocess.run(cmd_hdock, cwd=job_dir, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    scores = parse_docking_scores(hdock_out)
    top_score = min(scores) if scores else 0.0

    cmd_createpl = [str(CREATEPL_BIN), "Hdock.out", "model.pdb", "-nmax", "10", "-complex", "-models"]
    subprocess.run(cmd_createpl, cwd=job_dir, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

    best_model_idx = None
    best_stats = None

    for m_idx in range(1, 11):
        model_file = job_dir / f"model_{m_idx}.pdb"
        if not model_file.exists():
            continue
        stats = analyze_contacts(model_file)
        if stats["ok"]:
            best_model_idx = m_idx
            best_stats = stats
            best_stats["model_pdb"] = str(model_file)
            break

    if best_stats is None:
        m1_file = job_dir / "model_1.pdb"
        if m1_file.exists():
            best_stats = analyze_contacts(m1_file)
            best_stats["model_pdb"] = str(m1_file)
            best_model_idx = 1
        else:
            best_stats = {"ok": False, "reason": "no_models_generated", "model_pdb": "N/A"}
            best_model_idx = 0

    c_res = dict(c)
    c_res["hdock_top_score"] = top_score
    c_res["hdock_model_idx"] = best_model_idx
    c_res["hdock_complex_pdb"] = best_stats.get("model_pdb", "N/A")
    c_res["hdock_contact_stats"] = best_stats
    c_res["hdock_pass"] = bool(best_stats.get("ok", False))

    status_str = "ACCEPTED" if c_res["hdock_pass"] else f"REJECTED ({best_stats.get('reason', 'unknown')})"
    hot_str = f"557:{best_stats.get('hot_counts', {}).get(557, 0)} 558:{best_stats.get('hot_counts', {}).get(558, 0)} 573:{best_stats.get('hot_counts', {}).get(573, 0)}"
    log(f"  {cand_id} ({sid}): score={top_score:.1f}, model_{best_model_idx} [{hot_str}], slide={best_stats.get('slide_ratio', 'N/A')} -> {status_str}")

    return c_res


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 4 - PARALLEL HDOCKLITE HOTSPOT-RESTRAINED DOCKING")
    log("=" * 70)
    log(f"Receptor: {RECEPTOR_SRC}")
    log(f"Restraints: Hotspot residues {HOTSPOTS} (Pro557, Glu558, Phe573)")
    log(f"Gating: Must contact ALL 3 hotspots (557, 558, 573) and slide ratio <= {SLIDE_RATIO_MAX}")

    input_json = OUT_DIR / "rhofold_all.json"
    candidates = json.loads(input_json.read_text())
    valid_pdb_candidates = [c for c in candidates if Path(c.get("rhofold_pdb", "")).exists()]
    log(f"Loaded {len(valid_pdb_candidates)} 3D candidate structures from {input_json}")

    WORK_DIR.mkdir(parents=True, exist_ok=True)
    env = get_hdock_env()

    for binary in (HDOCK_BIN, CREATEPL_BIN):
        if not os.access(binary, os.X_OK):
            binary.chmod(0o755)

    all_dock_results = []
    accepted_candidates = []

    n_workers = min(6, len(valid_pdb_candidates))
    log(f"Launching {len(valid_pdb_candidates)} docking jobs across {n_workers} parallel workers...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=n_workers) as executor:
        futures = {executor.submit(run_single_hdock, c, env): c["cand_id"] for c in valid_pdb_candidates}
        for future in concurrent.futures.as_completed(futures):
            try:
                res = future.result()
                all_dock_results.append(res)
                if res["hdock_pass"]:
                    accepted_candidates.append(res)
            except Exception as e:
                cid = futures[future]
                log(f"  {cid} ERROR: {e}")

    all_dock_results.sort(key=lambda x: x["cand_id"])
    accepted_candidates.sort(key=lambda x: x["cand_id"])

    (HDOCK_DIR / "hdock_all.json").write_text(json.dumps(all_dock_results, indent=2) + "\n")
    (HDOCK_DIR / "hdock_accepted.json").write_text(json.dumps(accepted_candidates, indent=2) + "\n")

    log("\n" + "=" * 70)
    log(f"STAGE 4 COMPLETE: {len(accepted_candidates)} / {len(valid_pdb_candidates)} poses accepted for MD")
    by_sc = {}
    for a in accepted_candidates:
        by_sc[a["scaffold"]] = by_sc.get(a["scaffold"], 0) + 1
    for k, v in sorted(by_sc.items()):
        log(f"  - {k}: {v} accepted poses")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
