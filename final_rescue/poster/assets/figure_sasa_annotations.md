# Figure SASA Decay: Data Points, Annotations & Callout Text

This document contains all exact physical metrics, time-window averages, and callout text blocks for `figure_sasa_decay.png`. You can copy, modify, and adjust these into your poster or presentation slides as needed.

---

## 1. Exact Physical Values (from MDTraj / Shrake-Rupley probe r = 1.4 Å)

| Timepoint / Window | Metric | Value | Biophysical Meaning |
|---|---|---|---|
| **t = 0.00 ns (Initial)** | Initial $\Delta\text{SASA}$ | **2059.69 Å²** | In vacuo docked state; high apparent contact |
| **t = 0.00 ns (Initial)** | Interface BSA ($\Delta\text{SASA}/2$) | **1029.84 Å²** | Initial buried interface surface area |
| **0 - 500 ps Window** | Mean $\Delta\text{SASA}$ | **1448.12 Å²** | Phase 1: Intact bidentate contact at Arm 1 & Arm 2 |
| **500 - 1000 ps Window** | Mean $\Delta\text{SASA}$ | **813.23 Å²** | Phase 2: Arm 2 unzipping; kissing loop hinge strain |
| **1000 - 1500 ps Window** | Mean $\Delta\text{SASA}$ | **0.00 Å²** | Phase 3: Arm 2 fully detached; BSA drops to baseline |
| **1500 - 2000 ps Window** | Mean $\Delta\text{SASA}$ | **13.91 Å²** | Phase 3: Flapping terminal G1 tether; zero epitope BSA |
| **t = 2.00 ns (Final)** | Final $\Delta\text{SASA}$ | **0.00 Å²** | Total interface dissolution / complete delamination |
| **Trajectory Mean (0-2ns)** | Mean $\Delta\text{SASA} \pm \text{SD}$ | **571.28 ± 659.56 Å²** | Severe overall delamination |

---

## 2. Text Blocks for Presentation Slides & Poster Cards

### Box A: The ESF-2 Gating Status Card
```
ESF-2 DECISION GATE: REJECT
• Rule 4 (ΔCOM = 1.441 nm > 0.50 nm): FAIL
• Rule 5 (573–576 Loop Collapse): FAIL
• Trajectory Interface Mean: 571.3 ± 659.6 Å²
```

### Box B: Arm 2 Rupture Callout
```
Arm 2 (Phe573) Unzipping & Delamination (0.8–1.15 ns):
Thermal motion on the flexible kissing-loop junction causes
Arm 2 to pop out of the Phe573 groove between 800–1100 ps.
```

### Box C: Complete Interface Collapse Summary
```
Complete Interface Collapse:
• Epitope ΔSASA drops to 0.00 Å² by 1.1 ns.
• Arm 1 holds Pro557/Glu558, while Arm 2 swings into bulk solvent.
• Only non-epitope Trp499–G1 distal tether remains active.
```
