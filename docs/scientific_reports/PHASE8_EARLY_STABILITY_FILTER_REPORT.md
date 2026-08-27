# Early Stability Filter

Simple rule-based screen: use the first **2.0 ns** of MD to decide whether a protein–RNA pose is already failing, so 5–10 ns is not spent on it.

This is not a Kd model. A pass means “not already dead,” not “trastuzumab-epitope binder.”

No new MD. No new sequences. All numbers are from trajectories already on disk.

---

## Objective

Future aptamer pipelines dock many poses. Most leave the epitope or slide onto the rest of Domain IV. The filter’s job is to **reject those failures as soon as the first 1–2 ns show it**, with interpretable thresholds.

---

## Data

13 production trajectories.

| phase | id | ns | final_outcome |
|---|---|---:|---|
| 6 | cand_filt_0742 | 10 | Unstable_early |
| 6 | cand_filt_0560 | 2.5 | Unstable_early |
| 6 | cand_filt_0224 | 2.5 | Unstable_early |
| 6 | cand_filt_0568 | 2.5 | Unstable_early |
| 7 | sc05_kissloop_03 | 5 | Unstable_early |
| 7 | sc02_uucg_hotspot_10 | 5 | Unstable_early |
| 6 | cand_filt_0886 | 10 | Dissociated |
| 6 | cand_filt_0389 | 10 | Dissociated |
| 7 | sc05_kissloop_01 | 10 | Dissociated |
| 6 | cand_filt_0026 | 10 | Slid |
| 7 | sc05_kissloop_05_r2 | 10 | Slid |
| 7 | sc05_kissloop_05 (r1) | 10 | Partial_hold |
| 7rescue | rs05_09 | 5 | Partial_hold |

**Outcome definitions**

- **Unstable_early** — core already collapsing inside ~2–3 ns.
- **Dissociated** — survives past ~3 ns, then core contacts go to ~0 and COM walks off.
- **Slid** — leftover protein–RNA contact is rest-of-Domain-IV / Ala576, not the trastuzumab hotspot.
- **Partial_hold** — still on the protein with core contacts, but a hotspot residue is lost (here always Phe573).
- **Other** — unused.

Partial_hold is the **best class in this set**, not a success. Nothing here kept Pro557 + Glu558 + Phe573 together at 5–10 ns.

---

## Feature definitions

Windows: **0.0–1.0 ns** and **0.0–2.0 ns**.

| feature | definition |
|---|---|
| Occupancy | % frames with ≥1 atom pair ≤ 0.45 nm between that residue and RNA |
| Mean contacts | mean number of such pairs |
| Core contacts | residues 542, 557, 558, 573, 574, 575, 576 |
| Epitope share | core / (core + rest of Domain IV) × 100 |
| RestD4 share | 100 − epitope share |
| COM | RNA–protein centre-of-mass distance (nm) |
| ΔCOM | **COM at the last frame of the window − COM at t=0** |
| 573–576 loop collapsing | Yes if mean contacts to 573+574+575 in the last 0.3 ns of the window fall to < 40% of the first 0.3 ns (early mean ≥ 8), **or** Phe573 occupancy drops ≥ 40 percentage points and ends < 50% |

Master table: `phase8_filter/early_features_table.csv` (one row per trajectory).

---

## Master table summary (0–2 ns)

| id | outcome | 573% | 557% | 558% | epi% | rest% | ΔCOM | collapse |
|---|---|---:|---:|---:|---:|---:|---:|---|
| 0742 | Unstable_early | 38 | 48 | 33 | 26 | 74 | 0.31 | Yes |
| 0886 | Dissociated | 29 | 29 | 38 | 15 | 85 | 0.38 | Yes |
| 0026 | Slid | 81 | **29** | 62 | 24 | 76 | 0.42 | Yes |
| 0389 | Dissociated | **10** | 90 | 81 | 23 | 77 | 0.21 | Yes |
| 0560 | Unstable_early | 24 | 24 | 14 | 4 | 96 | 0.51 | Yes |
| 0224 | Unstable_early | 24 | **0** | 14 | 10 | 90 | 0.47 | Yes |
| 0568 | Unstable_early | 5 | 10 | 5 | 3 | 97 | 0.61 | Yes |
| kissloop_01 | Dissociated | 100 | 63 | 88 | **36** | 64 | 0.31 | No |
| kissloop_03 | Unstable_early | 42 | 54 | 56 | 15 | 85 | **1.45** | Yes |
| uucg_10 | Unstable_early | 83 | 100 | 100 | **35** | 65 | 0.44 | No |
| **kissloop_05 r1** | **Partial_hold** | **100** | **100** | **100** | **56** | **44** | **0.37** | **No** |
| kissloop_05 r2 | Slid | 98 | 100 | 100 | 53 | 47 | **0.60** | No |
| rs05_09 | Partial_hold | **22** | 98 | 90 | 38 | 62 | 0.58 | No |

---

## Key predictive findings

1. **Phe573 occupancy at 1–2 ns** is the cleanest hotspot signal. 0389 (10%), 0568 (5%), rs05_09 (22% at 2 ns) are already off 573. 0026 *slide* keeps 573 (81% at 2 ns) — 573 alone does not catch that mode.

2. **Epitope share / RestD4 share** is the best slide detector. 0026 is already rest-dominated at 1 ns (rest 68%) while 573 is fully occupied. Every Phase 6 pose has rest ≥ 68% by 1 ns. The two kissloop_05 replicas are the only rows with epitope share ≥ 50% at 1–2 ns.

3. **Pro557 occupancy < 50%** catches 0026 (29% at 2 ns) and 0224 (0%). Signature of 0026: high 573, weak 557, rest already owns the interface.

4. **ΔCOM at 2 ns > 0.50 nm** is the only early feature that splits the kissloop_05 replicas: r1 0.37 nm (Partial_hold) vs r2 0.60 nm (later Slid). 1 ns ΔCOM does not split them cleanly (0.35 vs 0.42).

5. **Loop-collapsing = Yes at 2 ns** marks 0742, 0886, 0026, 0389, 0560, 0224, 0568, kissloop_03. It is No for both kissloop_05 replicas, kissloop_01, uucg_10, and rs05_09 (rs05_09 never had a strong 573/574/575 loop to collapse from — 573 was already 38% in the first ns).

6. **Glu558 occupancy is a weak filter.** Partial_hold and several later dissociations both keep 558.

7. **1–2 ns cannot certify a binder.** kissloop_05 r1 passes every 2 ns cut and still loses Phe573 by ~4 ns. Replica 10 ns remains mandatory after a pass.

---

## Final filter rules (ESF-2)

After **2.0 ns** of production, **reject** (do not extend) if **any** of:

| # | Rule | Threshold | Tuned to catch |
|---|---|---|---|
| 1 | Phe573 occupancy 0–2 ns | **< 50%** | 0389, 0568, 0742, rs05_09, 0560, 0224, kissloop_03 |
| 2 | Pro557 occupancy 0–2 ns | **< 50%** | 0026 slide, 0224, 0886, 0560, 0568 |
| 3 | Core epitope share 0–2 ns | **< 40%** | RestD4 already ≥ 60%: all Phase 6, kissloop_01, kissloop_03, uucg_10, rs05_09 |
| 4 | ΔCOM = COM(2 ns) − COM(0) | **> 0.50 nm** | kissloop_05 r2 slide; kissloop_03; 0560/0568 |
| 5 | 573–576 loop collapsing 0–2 ns | **Yes** | rapid 573/574/575 drop |

Rule 3 at 40% (not 50%) is intentional: kissloop_05 r1 sits at 56% and r2 at 53%. A 50% cut would still pass both. 40% is the line that kills kissloop_01 (36%) and uucg_10 (35%) without killing the only Partial_hold that still looks intact at 2 ns.

Share < 35% would miss kissloop_01 and uucg_10. Those two later fail. That is why 40% is the working cut.

---

## Validation

Apply ESF-2 to all 13.

**Target reject class** (true failures): Unstable_early + Dissociated + Slid, n=11  
**Better class**: Partial_hold, n=2 (kissloop_05 r1, rs05_09)

| id | class | triggered rules | ESF-2 |
|---|---|---|---|
| 0742 | fail | 1, 3, 5 | REJECT |
| 0886 | fail | 1, 2, 3, 5 | REJECT |
| 0026 | fail | 2, 3, 5 | REJECT |
| 0389 | fail | 1, 3, 5 | REJECT |
| 0560 | fail | 1, 2, 3, 4, 5 | REJECT |
| 0224 | fail | 1, 2, 3, 5 | REJECT |
| 0568 | fail | 1, 2, 3, 4, 5 | REJECT |
| kissloop_01 | fail | 3 | REJECT |
| kissloop_03 | fail | 1, 3, 4, 5 | REJECT |
| uucg_10 | fail | 3 | REJECT |
| kissloop_05 r2 | fail | 4 | REJECT |
| rs05_09 | better | 1, 3, 4 | REJECT |
| kissloop_05 r1 | better | — | **PASS** |

| metric | value |
|---|---|
| True failures correctly rejected | **11 / 11 (100%)** |
| True failures missed | **0 / 11** |
| Partial_hold incorrectly rejected | **1 / 2** (rs05_09) |
| Partial_hold passed | **1 / 2** (kissloop_05 r1) |
| Stable epitope pose rejected | **not defined** (n_success = 0) |

**On rs05_09 as a “false reject.”** It is labelled Partial_hold because core contacts persist at 5 ns, but Phe573 occupancy is already 38% at 1 ns and 22% at 2 ns. Rule 1 is supposed to kill that. Counting it as a false reject of the better class is conservative. Scientifically the reject is correct: the pose had already lost the third hotspot.

**On kissloop_05 r1 as a pass.** This is the only 2 ns pass. It is *not* a true positive epitope pose. It lost Phe573 by ~4 ns, and its independent replica (r2) slid. ESF-2 saved 10 ns on r2 via ΔCOM > 0.50 nm; it could not save the 10 ns on r1.

**≥5 ns delayed-outcome subset** (exclude 0560/0224/0568 whose fate is contemporaneous with 2 ns): n=10.  
Failures 8/8 rejected; Partial_hold 1 pass + 1 reject. Same rules.

**1 ns only** (same occupancy/share cuts, ΔCOM > 0.50 nm, collapse): misses kissloop_05 r2 (ΔCOM 0.42 nm, collapse No, share 51%). That is why the production rule is **2 ns**, not 1 ns. 1 ns is still enough to kill 0389, 0568, 0224, 0560, 0026 (via 557/share), kissloop_03, 0742 (collapse + share).

---

## Limitations

1. n=13, one protein face, one force field. Thresholds are fit on this set.
2. No pose in the set is a true 557+558+573 hold at 5–10 ns, so specificity vs a real binder is unknown.
3. Partial_hold n=2. Do not treat 1/2 as a robust false-reject rate.
4. Phase 6 2.5 ns runs overlap the 2 ns window (Unstable_early by construction). The ≥5 ns subset is the delayed test.
5. Frame spacing is 0.1 ns (Phase 6) vs 0.05 ns (Phase 7). Occupancy is a frame fraction, not identical sampling.
6. A 2 ns pass does not replace an independent replica. r1 vs r2 is the existence proof.

---

## Use in a future pipeline

```
dock → 2 ns MD → ESF-2
  REJECT → stop (do not spend 5–10 ns)
  PASS    → one independent 10 ns replica, same pose, different velocities
            if the replica fails 557/558/573, the pose is not an epitope pose
```

On this campaign that workflow would have:

- Stopped 10 ns on 0742, 0886, 0389, 0026, kissloop_01, and kissloop_05 r2.
- Stopped 5 ns on kissloop_03, uucg_10, rs05_09.
- Still run 10 ns on kissloop_05 r1, which is the only pose that looked intact at 2 ns — and that pose still failed the epitope claim.

Rules-only copy: `phase8_filter/filter_rules.txt`
