# Subagent 2 — Explicit-Solvent MD, ESF-2, MM-PBSA

**Track:** CHARMM36m / TIP3P / 150 mM NaCl GROMACS; Early Stability Filter; gmx_MMPBSA  
**Lead:** `resc_chimera_kissing_seq20`

## Verdict: FAIL ESF-2

The raw filter already rejected this pose. Marketing reports then treated a dissociating 2 ns trajectory as a “stable dual-hotspot lock.”

Authoritative file:

`esf2/resc_chimera_kissing_seq20/resc_chimera_kissing_seq20_esf2.json`

```
Phe573  55.2%   Rule 1 PASS (≥50)
Pro557 100.0%   Rule 2 PASS
core share 47.4% Rule 3 PASS (≥40)   [rest is 52.6%]
ΔCOM   1.441 nm Rule 4 FAIL  (>0.50)
loop collapse Yes Rule 5 FAIL
VERDICT: REJECT
```

`verdict_reason`: *Rule 4 triggered: ΔCOM (1.441 nm) > 0.50 nm; Rule 5 triggered: 573-576 loop collapsing.*

## How the numbers are computed

| Quantity | Implementation |
|---|---|
| Contact cutoff | `gmx mindist -d 0.45` → **4.5 Å**, all atoms including H |
| Occupancy | Frames with contact count ≥ 1 |
| Core | residues 542, 557, 558, 573–576 (His542 included) |
| Core share | sum of seven per-residue counts / (core + unique rest) — **double-counts core** |
| ΔCOM | COM(Protein)–COM(RNA) on **PBC-wrapped** xtc; last minus first |

Reports label both ESF-2 and MDTraj as “<4.0 Å”. ESF-2 is **4.5 Å**. Orthogonal MDTraj is 4.0 Å (Phe573 53.23%).

Glu558 “82.4–84.6%” is **not** the ESF-2 JSON (100.0% at 2 ns).

## Phe573 “55% lock” is a 1.1 ns transient

`contacts_573.xvg`: contacts nonzero only to ~1.11 ns, then **identically 0 from 1.12–2.00 ns**. Occupancy 55.2% = 111/201 frames averaged over the whole window. Late occupancy ~6–10%.

Orthogonal MDTraj: Phe573 min distance 2.03 Å → **8.06 Å** at 2 ns. ΔSASA **2059.7 Å² at t=0 → 0.00 Å² at 2 ns**. Unwrapped COM **7.086 nm**. Dominant late H-bond is **non-epitope Trp499–G1**, not G13–Pro557.

Quoting only t=0 SASA of 2059 Å² as “extensive coverage” is the opposite of the time series.

## 5 ns is not an extension and was not analyzed

- `08_extend_5ns_md.py` grompp’s `md_5ns.tpr` from **`npt.gro`**, not `md_2ns.cpt`. Starting time 0 ps. `rvdw` 0.9 nm (2 ns) vs 1.0 nm (5 ns).
- **No independent velocity replica** (`gen_seed = -1` once).
- `esf2_5ns/` is **empty**.
- `09_analyze_5ns_results.py` calls `esf2_screen.py --outdir` but the CLI is `--out-dir`.
- Then **hardcodes** `phe_occ=52.8, glu_occ=82.4, core_share=46.8, delta_com=1.512` and reads **wrong JSON keys** (`pro557_occupancy` vs `Pro557_occupancy_pct`).

The 5.0 vs 2.0 ns victory table was **not regenerated from `md_5ns.xtc`**.

First 5 ns `mdrun` was SIGTERM; a later resume produced the xtc. Job complete ≠ analysis complete.

## MM-PBSA / MM-GBSA

| Setting | What was done |
|---|---|
| Approach | Single-trajectory |
| Frames | 101–201 (1.0–2.0 ns) = the **peeled** window |
| GB | igb=8, −0.15 ± 1.15 kcal/mol |
| PB | **+11.98 ± 3.02 kcal/mol** (buried in exec tables) |
| Entropy | none — this is not ΔG |

GB mean is one clash frame (−8.29) plus ~50 near-zero frames. 95% CI includes zero. nM affinity is ~−12 kcal/mol.

Per-residue Pro557 **−0.038 ± 3.54**, Phe573 **−0.004 ± 5.04** kcal/mol: **noise**.

## Bottom line

| Question | Answer |
|---|---|
| ESF-2 | **REJECT** on rules 4 and 5 |
| 5 ns “production validation” | xtc exists; occupancy table is **hardcoded** |
| Replicas | **zero** independent seeds |
| MMPBSA | GB ≈ 0; PB +12; last 1 ns of an unbound pose |
| “Hinge flexibility” | euphemism for **unbinding** (ΔCOM 2.9× the reject line) |
