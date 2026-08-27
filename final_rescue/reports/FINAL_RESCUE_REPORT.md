# Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV

**Target Conference:** Next-Generation Innovations in Drug Discovery (NGIDD 2026), NIT Raipur  
**Target:** HER2 Extracellular Domain IV (PDB 1N8Z; trastuzumab epitope residues Pro557, Glu558, Phe573)  
**Lead evaluated:** `resc_chimera_kissing_seq20` (46 nt unmodified RNA)  
**Stack:** 3D gRNAde inverse folding → ViennaRNA ensemble gating → RhoFold → HDOCKlite → GROMACS explicit-solvent MD → Early Stability Filter (ESF-2)

**Authoritative ESF-2 records**

- 2.0 ns: `esf2/resc_chimera_kissing_seq20/resc_chimera_kissing_seq20_esf2.json`
- 5.0 ns: `esf2_5ns/resc_chimera_kissing_seq20_5ns_esf2.json`

Occupancy cutoff is **4.5 Å** (`gmx mindist -d 0.45`), binary (≥1 contact, all atoms including H). The 2.0 ns and 5.0 ns trajectories are **two independent productions from the same NPT state**, not one continuous movie (`rvdw` 0.9 nm vs 1.0 nm).

---

## 1. Executive summary

The trastuzumab cleft on HER2 Domain IV is bipartite: polar Pro557/Glu558 versus solvent-exposed Phe573. Measured 1N8Z Cα distances:

| Pair | Cα–Cα |
|---|---:|
| Pro557–Phe573 | **11.75 Å** |
| Glu558–Phe573 | **8.16 Å** |
| Pro557–Ala576 | **15.86 Å** (source of the older 15.6 Å slogan) |

Rigid docking of a 46-nt multi-arm RNA (HDOCKlite **model 9**, score **−364.66**) placed contacts on both patches. Explicit-solvent MD did not keep both patches at once. ESF-2 **REJECT**ed the pose in both productions.

```
========================================================================================
                     ESF-2 FILTER EVALUATION  (resc_chimera_kissing_seq20)
========================================================================================
  Contact cutoff:          4.5 Å  |  occupancy = frames with ≥1 contact

                         2.0 ns production          5.0 ns production
                         (md_2ns.xtc, 201 fr)       (md_5ns.xtc, 501 fr)
  Rule 1  Phe573 ≥ 50%   55.2%   PASS (peel ~1.1 ns) 100.0%  PASS
  Rule 2  Pro557 ≥ 50%   100.0%  PASS                49.1%   FAIL
  Rule 3  core share≥40% 47.4%   PASS (rest 52.6%)   73.0%   PASS (rest 27.0%)
  Rule 4  ΔCOM ≤ 0.50 nm 1.441 nm FAIL (2.9×)        1.256 nm FAIL (2.5×)
  Rule 5  loop collapse  TRUE    FAIL                FALSE   PASS

  VERDICT                REJECT (rules 4, 5)         REJECT (rules 2, 4)
========================================================================================
```

**Contribution:** ESF-2 is an early physical gate that stops a docking false positive before long MD or wet lab. This is a methods / negative-result case study, not a validated binder.

---

## 2. What each run actually did

Occupancy is a window average of a binary contact. Time series (from `contacts_*.xvg`):

**2.0 ns production**

- Pro557: 100% of frames occupied.
- Phe573: contacts through ~1.11 ns, then **identically zero** from 1.12–2.00 ns (overall 55.2% = 111/201 frames).
- Orthogonal MDTraj (4.0 Å): ΔSASA **2059.7 → 0 Å²** by ~2 ns; late Phe573 occupancy ~6%.
- Dominant late H-bond is non-epitope Trp499–G1, not G13–Pro557.

**5.0 ns production** (independent restart from `npt.gro`)

- Phe573: 100% occupancy in every 0.5-ns bin from 0–5 ns (mean ~102 contacts).
- Pro557: 100% through ~1.5 ns; **~2% occupancy in 2.5–3.5 ns**; overall **49.1%**.
- Glu558: 95.6% overall (still occupied after Pro557 slips).
- ΔCOM 1.652 → 2.908 nm.

The two runs do **not** demonstrate a reproducible dual-hotspot lock. They show complementary single-arm persistence plus COM drift **>1.2 nm** in both cases. That is why both verdicts are REJECT. With n = 2, different cutoffs, and no independent velocity replica, “see-saw hinge physics” is a description of these trajectories, not a proven molecular mechanism.

---

## 3. Energetics (MM-GBSA / MM-PBSA)

Computed on **frames 101–201 of the 2 ns production** (the peeled window), single-trajectory, no entropy. This is an end-state enthalpy estimate, not a Kd.

| Method | Net ΔG (reported) | Reading |
|---|---|---|
| MM-GBSA (igb=8) | **−0.15 ± 1.15 kcal/mol** | Indistinguishable from zero |
| MM-PBSA | **+11.98 ± 3.02 kcal/mol** | Unfavorable |

Per-residue: Pro557 **−0.038 ± 3.5**, Phe573 **−0.004 ± 5.0** kcal/mol — noise relative to the SD. Nanomolar affinity is ~−12 kcal/mol; these numbers do not support that claim.

---

## 4. Design caveats that stay in the record

- Inverse folding never saw HER2. RhoFold for seq20: pLDDT **0.3837**, C4′ RMSD **18.71 Å**, `rhofold_pass: false`; HDOCK still used that model.
- Vienna MFE secondary structure is not the designed 8+8 kissing dimer; P(MFE) **0.1723**; ED vs design **0.3008**. NUPACK 4.0 was not run.
- MD topology is unmodified 2′-OH RNA (CHARMM36). 2′-F / 2′-OMe / 5-NapdU / inverted dT were **not simulated**.
- 5-NapdU is a **future chemistry hypothesis** motivated by hydrophobic peeling at Phe573, not a computed π–π lock.

---

## 5. What this means for NGIDD 2026

1. **Docking can look excellent and still fail in water.** Score −364.66 did not predict dual-hotspot persistence.
2. **ESF-2 did its job.** Both productions fail the 0.50 nm ΔCOM gate; the 2 ns run also fails loop-collapse; the 5 ns run also fails Pro557 occupancy.
3. **Next experiments (untested):** nuclease-stable chemistry and, if pursued, 5-position aromatic dU at a correctly mapped U site — only after new parameters and new MD. No SPR, no Fab competition, no Kd.

**One-sentence result:** A 46-nt unmodified RNA aimed at the trastuzumab cleft was rejected by ESF-2 in two short explicit-solvent productions; the filter, not a claimed aptamer, is the deliverable.
