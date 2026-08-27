# Subagent 5 — SOMAmer Chemistry & Wet-Lab Translation

## Verdict

The MD that exists is **unmodified 2′-OH RNA** under CHARMM36. The 2′-F / 2′-OMe / 5-NapdU / inverted-dT story is a **post-hoc synthesis wishlist**. NGIDD is not ready as a “fully validated first epitope aptamer.”

`somamer/` is empty. No NapdU `.itp`.

## MD vs advertised molecule

| Advertised | Simulated |
|---|---|
| 46-nt 2′-F/2′-OMe SOMAmer | 46-nt canonical RNA (`GUA/URA/ADE/CYT`, O2′ + H2′) |
| 5-NapdU π-stack on Phe573 | Unmodified A32/C34; NapdU never built |
| Inverted dT caps | Standard RNA 5′-OH / 3′-OH |
| “Atom-specific NapdU modeling” | CHARMM36 RNA only |
| Dual-hotspot lock / nM lead | ESF-2 REJECT; BSA → 0 by ~1 ns |

## 5-NapdU

Not computed. It is a **rationale after Phe573 peel**, not a ΔG from a modified trajectory.

Glen string bugs (do not send to IDT as-is):

- Inserts `/i5-NapdU/` → **47 nt**, not 46
- `/i5-NapdU/` is **not** an IDT catalog code
- Site is described as position 34, which is **C**, while 5-NapdU is a **dU analog**
- MD Phe573 partners are **A32 / U31**, not C34

2′-F / 2′-OMe / inverted dT are **standard oligo tactics if labeled as future chemistry**. They do not convert this pose into a SOMAmer.

Invented translational claims: in vivo t½ >48 h, ₹500–2,000/g, SC self-admin, “nanomolar lead,” “YES trastuzumab blockade.” nM Kd is ~−12 kcal/mol; reported GB is −0.15.

Wet-lab section is a **wishlist** (SPR/BLI, Fab IC50, serum PAGE, MTT) with **zero measured numbers**.

## NGIDD 2026

`NGIDD_2026_CONFERENCE_READINESS_REVIEW.md` scores **92% ready, no major revision** and claims **“100% Phe573 occupancy without loop collapse.”** That contradicts:

- ESF-2 JSON: Phe573 **55.2%**, loop collapse **true**, verdict **REJECT**
- Orthogonal interface report: BSA → 0, Arm 2 rupture
- Mixes seq20 (557 100%, 573 ~55%, collapse) with seq08 (573 100%, 557 **24.9%**)

**Honest framing:** methods / case-study poster of occupancy vs peeling. **Not** a validated epitope aptamer oral.
