# NGIDD 2026 Presentation Blueprint (NIT Raipur)

**Title:** Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV  
**Conference:** Next-Generation Innovations in Drug Discovery (NGIDD 2026), NIT Raipur  
**Poster file:** `final_rescue/poster/NGIDD_2026_ESF2_POSTER.pptx`  
**Number sources:** `esf2/..._esf2.json` (2 ns) and `esf2_5ns/..._5ns_esf2.json` (5 ns)

**Do not say on the floor:** first epitope aptamer, nanomolar, trastuzumab blockade, 100% Phe573 lock for 5 ns as a dual lock, NUPACK 4.0, 5-NapdU already modeled, HDOCK −187.4.

---

## 1. Poster / 10–12 min talk (same numbers)

| # | Panel | One data point |
|---|---|---|
| 1 | Title | Methods + negative result. ESF-2 **REJECT**. |
| 2 | Problem | 1N8Z Cα Pro557–Phe573 **11.75 Å**; Pro557–Ala576 **15.86 Å**. Compact hairpins failed Phase 7. |
| 3 | Funnel | gRNAde → Vienna → RhoFold → HDOCK model 9 (**−364.66**) → short MD → ESF-2. |
| 4 | Filter | Five reject rules. Occupancy = ≥1 contact at **4.5 Å**. ΔCOM ceiling **0.50 nm**. |
| 5 | Two productions | Same NPT start; **not** a 5 ns continuation. 2 ns: Phe573 peels ~1.1 ns. 5 ns: Pro557 slips after ~2.5 ns. |
| 6 | Time series | Occupancy vs time (the money plot). ΔSASA 2059 → 0 Å² on the 2 ns pose. |
| 7 | Table | Dual-run ESF-2: both **REJECT**. ΔCOM 1.441 / 1.256 nm. |
| 8 | Energetics | GB **−0.15 ± 1.15**; PB **+11.98 ± 3.02**. Not a Kd. |
| 9 | Caveats | RhoFold pLDDT 0.38; unmodified RNA; n = 2; 5-NapdU untested. |
| 10 | Close | The filter is the contribution. Wet lab not claimed. |

---

## 2. Talking points

**Problem.** Trastuzumab binds Domain IV. An oligonucleotide that copies that cleft must span polar Pro557/Glu558 and aromatic Phe573. Measured Cα gap to Phe573 is 11.75 Å, not 15.6 Å.

**Design.** 46-nt multi-arm RNA, 3D-conditioned inverse fold, docked to 1N8Z. HDOCK looked favorable (model 9, −364.66). RhoFold of the lead failed the campaign’s own gate (pLDDT 0.38, RMSD 18.7 Å) and was docked anyway — say this if asked.

**ESF-2.** Five rules on 0–2 ns (and reapplied on the independent 5 ns production). Fail any one → REJECT.

**Result.** Two short CHARMM36 productions from the same NPT state:

- 2 ns: Pro557 100%, Phe573 55.2% then gone after 1.1 ns, ΔCOM 1.441 nm, loop collapse true → **REJECT**.
- 5 ns: Phe573 100%, Pro557 49.1%, ΔCOM 1.256 nm → **REJECT**.

Unmodified RNA did not hold both hotspots in the same trajectory. COM drifted >1.2 nm both times.

**Energetics.** GB ≈ 0, PB +12, on the peeled 2 ns window. Do not call this affinity.

**Chemistry.** 5-NapdU is a sentence of future work, not a result. MD was 2′-OH RNA.

---

## 3. Scripted Q&A

**Q. Did the candidate pass?**  
No. ESF-2 REJECT in both productions. That is the finding: docking was a false positive.

**Q. Why two different occupancy stories?**  
They are two independent mdruns from `npt.gro`, different `rvdw`. One keeps Pro557 and loses Phe573; the other keeps Phe573 and loses Pro557. Both fail ΔCOM. n = 2, not a replica pair with new velocities.

**Q. Binding energy?**  
MM-GBSA −0.15 ± 1.15 kcal/mol (includes zero). MM-PBSA +11.98 ± 3.02. Single-trajectory, no entropy, peeled frames. Not nanomolar.

**Q. First trastuzumab-epitope aptamer?**  
No. We aimed at that cleft computationally and did not stabilize it. HB5 is a Domain IV peptide (606–625), not Pro557/Phe573. No SPR, no Fab competition.

**Q. Did you simulate 5-NapdU?**  
No. Hypothesis only.

**Q. Is 5 ns enough?**  
No for claiming a binder. Yes for showing that a 2–5 ns filter can reject a pose that docking scored well. ESF-2’s own next step after PASS would have been 10 ns replicas; this pose never earned that.

**Q. HDOCK −187.4?**  
Wrong number. File value is **−364.66**.

---

## 4. Floor discipline

Lead with REJECT. Show the occupancy time series. Quote 4.5 Å. Quote both runs. Stop at “untested chemistry.” If a judge wants a binder, say we do not have one yet.
