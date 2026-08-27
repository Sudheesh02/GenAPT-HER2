#!/usr/bin/env python3
"""Stage 5: 2.0 ns Production Molecular Dynamics in Explicit Solvent on Accepted Poses."""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

RESCUE_DIR = Path(__file__).resolve().parents[1]
ROOT_DIR = Path("/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2")
sys.path.insert(0, str(ROOT_DIR / "phase6_md" / "scripts"))
from prepare_complex import clean_complex  # noqa: E402

HDOCK_DIR = RESCUE_DIR / "hdock"
MD_DIR = RESCUE_DIR / "md"
LOG_PATH = RESCUE_DIR / "logs" / "rescue_pipeline.log"

GMX_BIN = ROOT_DIR / "env" / "genapt-md" / "bin" / "gmx"
FF_SRC = RESCUE_DIR / "ff" / "charmm36-jul2022.ff"
MDP_DIR = RESCUE_DIR / "mdp"

NTMPI = 1
NTOMP = 8


def log(msg: str) -> None:
    line = msg if msg.endswith("\n") else msg + "\n"
    print(line, end="", flush=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as fh:
        fh.write(line)


def run_gmx(cmd: list, cwd: Path, log_file: Path | None = None, input_str: str | None = None, timeout: int | None = None) -> int:
    env = os.environ.copy()
    libs = [
        str(ROOT_DIR / "env" / "genapt-md" / "lib"),
        str(ROOT_DIR / "env" / "gmxMMPBSA" / "lib"),
    ]
    prev = env.get("LD_LIBRARY_PATH", "")
    env["LD_LIBRARY_PATH"] = ":".join(libs + ([prev] if prev else []))

    cmd_strs = [str(x) for x in cmd]
    p = subprocess.run(
        cmd_strs, cwd=cwd, env=env, input=input_str, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout
    )
    if log_file:
        with log_file.open("a") as fh:
            fh.write(f"\n$ {' '.join(cmd_strs)}\n")
            fh.write(p.stdout)
            fh.write(f"\n[exit {p.returncode}]\n")
    return p.returncode


def relax_pdb_clashes(src: Path, dst: Path) -> Path:
    lines = src.read_text().splitlines()
    atom_records, coords = [], []
    for idx, l in enumerate(lines):
        if l.startswith("ATOM") or l.startswith("HETATM"):
            coords.append([float(l[30:38]), float(l[38:46]), float(l[46:54])])
            resn, chain = l[17:20].strip(), l[21] if len(l) > 21 else " "
            resi = int(l[22:26]) if len(l) >= 26 and l[22:26].strip().isdigit() else 0
            atom_records.append({"idx": idx, "resn": resn, "chain": chain, "resi": resi, "line": l})

    coords = np.array(coords, dtype=np.float64)
    N = len(coords)
    orig_coords = coords.copy()

    pairs = []
    for i in range(N):
        for j in range(i + 1, N):
            a1, a2 = atom_records[i], atom_records[j]
            if a1["chain"] == a2["chain"] and abs(a1["resi"] - a2["resi"]) <= 1:
                continue
            d0 = np.linalg.norm(coords[i] - coords[j])
            if d0 < 2.0:
                pairs.append((i, j, 1.8))

    def loss_and_grad(flat_c):
        c = flat_c.reshape(-1, 3)
        e_rest = 2.0 * np.sum((c - orig_coords)**2)
        grad = 4.0 * (c - orig_coords)
        e_rep = 0.0
        for i, j, r_cut in pairs:
            diff = c[i] - c[j]
            d = np.linalg.norm(diff)
            if d < r_cut:
                if d < 1e-4:
                    diff = np.array([0.1, 0.1, 0.1])
                    d = np.linalg.norm(diff)
                pen = r_cut - d
                e_rep += 300.0 * (pen**2)
                g = -600.0 * pen * (diff / d)
                grad[i] += g
                grad[j] -= g
        return e_rest + e_rep, grad.flatten()

    if pairs:
        res = minimize(loss_and_grad, coords.flatten(), jac=True, method="L-BFGS-B", options={"maxiter": 300})
        new_coords = res.x.reshape(-1, 3)
    else:
        new_coords = coords

    out_lines = []
    for i, a in enumerate(atom_records):
        l = lines[a["idx"]]
        cx, cy, cz = new_coords[i]
        out_lines.append(f"{l[:30]}{cx:8.3f}{cy:8.3f}{cz:8.3f}{l[54:]}")
    dst.write_text("\n".join(out_lines) + "\n")
    return dst


def gro_atoms(path: Path):
    lines = path.read_text().splitlines()
    n = int(lines[1])
    return lines[2:2 + n], lines[2 + n]


def moltype_name(top: Path) -> str:
    lines = top.read_text().splitlines()
    grab = False
    for line in lines:
        s = line.split(";")[0].strip()
        if s.startswith("[") and "moleculetype" in s.lower():
            grab = True
            continue
        if grab and s:
            return s.split()[0]
    raise RuntimeError(f"no moleculetype in {top}")


def prepare_system(cid: str, work: Path, complex_pdb: Path) -> None:
    work.mkdir(parents=True, exist_ok=True)
    prep_log = work / "prepare.log"

    relaxed_pdb = work / "complex_relaxed.pdb"
    relax_pdb_clashes(complex_pdb, relaxed_pdb)

    clean_pdb = work / "complex_clean.pdb"
    info = clean_complex(relaxed_pdb, clean_pdb)
    log(f"  [{cid}] Cleaned complex: protein atoms={info['protein_atoms']}, RNA atoms={info['rna_atoms']}")

    if FF_SRC.exists() and not (work / FF_SRC.name).exists():
        shutil.copytree(FF_SRC, work / FF_SRC.name)

    prot_lines, rna_lines = [], []
    for ln in clean_pdb.read_text().splitlines():
        if ln.startswith("ATOM"):
            (rna_lines if ln[21] == "R" else prot_lines).append(ln)

    (work / "protein.pdb").write_text("\n".join(prot_lines) + "\nTER\nEND\n")

    rna_fix = []
    for ln in rna_lines:
        if len(ln) >= 16:
            name = ln[12:16].replace("OP1", "O1P").replace("OP2", "O2P")
            ln = ln[:12] + name + ln[16:]
        rna_fix.append(ln)
    (work / "rna_charmm.pdb").write_text("\n".join(rna_fix) + "\nTER\nEND\n")

    # pdb2gmx for protein
    rc = run_gmx(
        [GMX_BIN, "pdb2gmx", "-f", "protein.pdb", "-o", "protein.gro", "-p", "protein.top",
         "-i", "protein_posre.itp", "-water", "tip3p", "-ff", "charmm36-jul2022", "-ignh"],
        work, prep_log
    )
    if rc != 0:
        raise RuntimeError(f"pdb2gmx protein failed for {cid}")

    # pdb2gmx for RNA
    p = subprocess.run(
        [str(GMX_BIN), "pdb2gmx", "-f", "rna_charmm.pdb", "-o", "rna.gro", "-p", "rna.top",
         "-i", "rna_posre.itp", "-water", "tip3p", "-ff", "charmm36-jul2022", "-ignh", "-ter"],
        cwd=work, input="6\n6\n", text=True, capture_output=True, timeout=180,
    )
    prep_log.open("a").write(p.stdout + p.stderr + f"\n[exit {p.returncode}]\n")
    if p.returncode != 0:
        raise RuntimeError(f"pdb2gmx RNA failed for {cid}")

    # Merge gro files
    pa, _ = gro_atoms(work / "protein.gro")
    ra, box = gro_atoms(work / "rna.gro")
    atoms = pa + ra
    gro = [f"HER2-RNA Complex {cid}", f"{len(atoms):5d}"] + atoms + [box]
    (work / "processed.gro").write_text("\n".join(gro) + "\n")

    # Merge topol.top
    rt = (work / "rna.top").read_text()
    i = rt.find("[ moleculetype ]")
    j = rt.find("; Include water topology")
    (work / "rna.itp").write_text(rt[i:j].replace("rna_rna_posre.itp", "rna_posre.itp"))

    pt = (work / "protein.top").read_text()
    sysi = pt.find("[ system ]")
    merged = pt[:sysi] + '#include "rna.itp"\n\n' + pt[sysi:]
    merged = merged[:merged.find("[ molecules ]")]
    pnm = moltype_name(work / "protein.top")
    rnm = moltype_name(work / "rna.top")
    merged += f"[ molecules ]\n; Compound        #mols\n{pnm}     1\n{rnm}         1\n"
    (work / "topol.top").write_text(merged)

    # Box setup (dodecahedron, 1.0 nm margin)
    if run_gmx([GMX_BIN, "editconf", "-f", "processed.gro", "-o", "box.gro",
                "-c", "-d", "1.0", "-bt", "dodecahedron"], work, prep_log) != 0:
        raise RuntimeError(f"editconf failed for {cid}")

    # Solvation
    if run_gmx([GMX_BIN, "solvate", "-cp", "box.gro", "-cs", "spc216.gro",
                "-o", "solv.gro", "-p", "topol.top"], work, prep_log) != 0:
        raise RuntimeError(f"solvate failed for {cid}")

    # Neutralize with 150 mM NaCl
    if run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "em.mdp"), "-c", "solv.gro",
                "-p", "topol.top", "-o", "ions.tpr", "-maxwarn", "5"], work, prep_log) != 0:
        raise RuntimeError(f"grompp ions failed for {cid}")

    p = subprocess.run(
        [str(GMX_BIN), "genion", "-s", "ions.tpr", "-o", "ions.gro", "-p", "topol.top",
         "-pname", "NA", "-nname", "CL", "-neutral", "-conc", "0.15"],
        cwd=work, input="SOL\n", text=True, capture_output=True, timeout=180,
    )
    prep_log.open("a").write(p.stdout + p.stderr + f"\n[exit {p.returncode}]\n")
    if p.returncode != 0:
        raise RuntimeError(f"genion failed for {cid}")

    log(f"  [{cid}] System prepared with solvent & 150 mM NaCl")


def run_equilibration_and_production(cid: str, work: Path) -> None:
    # 1. EM
    if not (work / "em.gro").exists():
        log(f"  [{cid}] Running Energy Minimization...")
        if run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "em.mdp"), "-c", "ions.gro",
                    "-p", "topol.top", "-o", "em.tpr", "-maxwarn", "2"], work, work / "em_grompp.log") != 0:
            raise RuntimeError(f"grompp em failed for {cid}")
        cmd = [GMX_BIN, "mdrun", "-deffnm", "em", "-ntmpi", "1", "-ntomp", str(NTOMP), "-pin", "on"]
        if run_gmx(cmd, work, work / "em_mdrun.log", timeout=1800) != 0 or not (work / "em.gro").exists():
            raise RuntimeError(f"mdrun em failed for {cid}")

    # 2. NVT (100 ps, GPU)
    if not (work / "nvt.gro").exists():
        log(f"  [{cid}] Running NVT Equilibration (100 ps, GPU)...")
        if run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "nvt.mdp"), "-c", "em.gro",
                    "-r", "em.gro", "-p", "topol.top", "-o", "nvt.tpr", "-maxwarn", "2"], work, work / "nvt_grompp.log") != 0:
            raise RuntimeError(f"grompp nvt failed for {cid}")
        cmd = [GMX_BIN, "mdrun", "-deffnm", "nvt", "-ntmpi", str(NTMPI), "-ntomp", str(NTOMP),
               "-pin", "on", "-nb", "gpu", "-pme", "gpu", "-bonded", "gpu", "-update", "gpu"]
        if run_gmx(cmd, work, work / "nvt_mdrun.log", timeout=1800) != 0 or not (work / "nvt.gro").exists():
            raise RuntimeError(f"mdrun nvt failed for {cid}")

    # 3. NPT (100 ps, GPU)
    if not (work / "npt.gro").exists():
        log(f"  [{cid}] Running NPT Equilibration (100 ps, GPU)...")
        if run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "npt.mdp"), "-c", "nvt.gro",
                    "-r", "nvt.gro", "-t", "nvt.cpt", "-p", "topol.top", "-o", "npt.tpr", "-maxwarn", "2"], work, work / "npt_grompp.log") != 0:
            raise RuntimeError(f"grompp npt failed for {cid}")
        cmd = [GMX_BIN, "mdrun", "-deffnm", "npt", "-ntmpi", str(NTMPI), "-ntomp", str(NTOMP),
               "-pin", "on", "-nb", "gpu", "-pme", "gpu", "-bonded", "gpu", "-update", "gpu"]
        if run_gmx(cmd, work, work / "npt_mdrun.log", timeout=1800) != 0 or not (work / "npt.gro").exists():
            raise RuntimeError(f"mdrun npt failed for {cid}")

    # 4. Production MD (2.0 ns, GPU)
    if not (work / "md_2ns.xtc").exists():
        log(f"  [{cid}] Running 2.0 ns Production MD on GPU...")
        t0 = time.time()
        if run_gmx([GMX_BIN, "grompp", "-f", str(MDP_DIR / "md_2ns.mdp"), "-c", "npt.gro",
                    "-t", "npt.cpt", "-p", "topol.top", "-o", "md_2ns.tpr", "-maxwarn", "2"], work, work / "md_grompp.log") != 0:
            raise RuntimeError(f"grompp md_2ns failed for {cid}")
        cmd = [GMX_BIN, "mdrun", "-deffnm", "md_2ns", "-ntmpi", str(NTMPI), "-ntomp", str(NTOMP),
               "-pin", "on", "-nb", "gpu", "-pme", "gpu", "-bonded", "gpu", "-update", "gpu"]
        if run_gmx(cmd, work, work / "md_mdrun.log", timeout=7200) != 0 or not (work / "md_2ns.xtc").exists():
            raise RuntimeError(f"mdrun md_2ns failed for {cid}")
        dt = (time.time() - t0) / 60.0
        log(f"  [{cid}] 2.0 ns Production MD completed in {dt:.1f} minutes")


def main():
    log("=" * 70)
    log("FINAL RESCUE: STAGE 5 - 2.0 NS PRODUCTION MOLECULAR DYNAMICS")
    log("=" * 70)

    acc_file = HDOCK_DIR / "hdock_accepted.json"
    if not acc_file.exists():
        log(f"ERROR: {acc_file} not found!")
        return

    accepted = json.loads(acc_file.read_text())
    log(f"Loaded {len(accepted)} accepted poses from {acc_file}\n")

    completed = []

    for idx, c in enumerate(accepted, 1):
        cand_id = c["cand_id"]
        sid = c["scaffold"]
        c_pdb = Path(c["hdock_complex_pdb"])

        log(f"[{idx}/{len(accepted)}] Processing MD for candidate: {cand_id} ({sid})")
        log(f"  Complex PDB: {c_pdb}")

        job_dir = MD_DIR / cand_id
        t0 = time.time()

        try:
            if job_dir.exists():
                shutil.rmtree(job_dir)
            prepare_system(cand_id, job_dir, c_pdb)
            run_equilibration_and_production(cand_id, job_dir)

            dt = (time.time() - t0) / 60.0
            c_copy = dict(c)
            c_copy["md_dir"] = str(job_dir)
            c_copy["md_xtc"] = str(job_dir / "md_2ns.xtc")
            c_copy["md_tpr"] = str(job_dir / "md_2ns.tpr")
            c_copy["md_gro"] = str(job_dir / "md_2ns.gro")
            c_copy["md_status"] = "COMPLETED"
            c_copy["md_runtime_min"] = round(dt, 2)
            completed.append(c_copy)
            log(f"  [{cand_id}] MD 2.0 ns trajectory ready -> {c_copy['md_xtc']}\n")

        except Exception as e:
            log(f"  [{cand_id}] MD FAILED: {e}\n")

    (MD_DIR / "md_all_completed.json").write_text(json.dumps(completed, indent=2) + "\n")
    log("=" * 70)
    log(f"STAGE 5 COMPLETE: {len(completed)} / {len(accepted)} MD trajectories successfully finished")
    log("=" * 70 + "\n")


if __name__ == "__main__":
    main()
