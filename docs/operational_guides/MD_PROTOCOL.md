# MD + MM-GBSA protocol (realistic on RTX 3050 6GB)

**Engine preference:** GROMACS (CUDA) + gmx_MMPBSA.  
**Fallback:** if only CPU GROMACS installs, cut production to **2 ns** and record that in `status/master_status.txt`.

## System

| Item | Choice |
|------|--------|
| Start pose | HDOCKlite top-1 `*_HDOCK_top1.pdb` |
| Receptor | HER2 Domain IV C:480–607 |
| Ligand | RNA chain R, ADE/CYT/GUA/URA → A/C/G/U |
| Force field | CHARMM36 (protein + RNA) if available; else Amber14SB + RNA.OL3 |
| Water | TIP3P, 1.0 nm box |
| Ions | 0.15 M NaCl, neutralize |
| Constraints | H-bonds (LINCS), dt = 2 fs |
| Temperature / pressure | 300 K v-rescale, 1 bar Parrinello–Rahman |
| Nonbonded | PME, 1.0 nm cutoff |

Dry complex ≈ 1.9k atoms → solvated ≈ 40–70k atoms. Fits in 6 GB.

## Schedule (per candidate)

| Stage | Length | Checkpoint | Resume file |
|-------|--------|------------|-------------|
| prepare | — | cleaned PDB + `topol.top` | `complex_clean.pdb` |
| em | 50 000 steps SD | `em.gro` | |
| nvt | 100 ps | `nvt.gro` / `nvt.cpt` | `-cpi nvt.cpt` |
| npt | 200 ps | `npt.gro` / `npt.cpt` | `-cpi npt.cpt` |
| **md** | **10 ns** | **every 1 ns** (`nstcheckpoint` + `-cpi md.cpt`) | `md.cpt` |
| mmpbsa | last **2 ns**, 20 frames | `FINAL_MMGBSA.csv` | |

Frames: compressed xtc every **50 ps** (200 frames / 10 ns). MMPBSA uses the last 40 (2 ns).

## GPU launch

```bash
gmx mdrun -deffnm md -cpi md.cpt -append \
  -nb gpu -pme gpu -bonded gpu -update gpu \
  -ntomp 6 -pin on \
  -nstlist 100
```

**Never** two `mdrun` processes. One candidate at a time.

## gmx_MMPBSA

```text
&general
  startframe=1, endframe=40, interval=1,
  temperature=300, protein_ff="oldff/leaprc.ff14SB",
  ligand_ff="leaprc.RNA.OL3",
/
&gb
  igb=5, saltcon=0.150,
/
```

Decomposition off (RAM). If MMPBSA OOMs, drop to 10 frames and log it.

## Time estimate (GPU GROMACS)

~6–16 h per 10 ns → **~2–5 days** for 7 candidates if the laptop stays **plugged in and awake**.

## What “finished” means

`status=finished` only when `FINAL_MMGBSA.csv` exists **or** production `md.gro` exists and MMPBSA was marked skipped with a reason. A 10 ns `md.cpt` alone is `running`/`md`, not finished.
