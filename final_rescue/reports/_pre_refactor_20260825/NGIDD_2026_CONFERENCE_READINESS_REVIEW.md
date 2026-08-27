# NGIDD 2026 Conference Presentation Blueprint (NIT Raipur)

**Title:** Early Stability Filtering for Computational RNA Aptamer Design Against HER2 Domain IV  
**Target:** HER2 Extracellular Domain IV (PDB 1N8Z, Trastuzumab Epitope: Pro557/Glu558 + Phe573)  
**Presenter:** Sudheesh & Team  
**Conference:** Next-Generation Innovations in Drug Discovery (NGIDD 2026), NIT Raipur  

---

## 1. Slide Deck Structure & Narrative Arc

```
                                  SLIDE DECK OUTLINE (10-12 min)
┌────────────┬────────────────────────────────────────────┬───────────────────────────────────────────────┐
│ Slide #    │ Slide Title                                │ Key Visual / Data Point                       │
├────────────┼────────────────────────────────────────────┼───────────────────────────────────────────────┤
│ Slide 1    │ Title & Introduction                       │ Title, Authors, Affiliation                   │
│ Slide 2    │ The Challenge: HER2 Domain IV & Herceptin  │ PDB 1N8Z Trastuzumab Epitope (11.8-15.6 Å)    │
│ Slide 3    │ Why Traditional Single Hairpins Fail       │ Over-flattening & Phe573 desolvation penalty  │
│ Slide 4    │ The Generative Funnel: gRNAde to HDOCK     │ 3D inverse folding & rigid docking model      │
│ Slide 5    │ The Pitfall of Rigid Docking Scores        │ Favorable HDOCK score (-187.4) vs MD reality  │
│ Slide 6    │ Early Stability Filter (ESF-2) Framework   │ The 5 physical gating rules in water          │
│ Slide 7    │ MD Simulation Results: Arm 1 vs Arm 2      │ Pro557 (100% lock) vs Phe573 (peeling at 1.1s)│
│ Slide 8    │ Time Series Dynamics & Delta SASA Decay    │ SASA 2059 -> 0 Å², COM drift = 1.44 nm        │
│ Slide 9    │ MM-PBSA & Energetic Decomposition          │ MM-GBSA (-0.15 kcal/mol) vs PB (+11.98)       │
│ Slide 10   │ The Lesson: Structural Rationale for SOMAs │ Introducing 5-NapdU aromatic modifications    │
│ Slide 11   │ Conclusions & Future Outlook               │ ESF-2 as an essential computational gate      │
└────────────┴────────────────────────────────────────────┴───────────────────────────────────────────────┘
```

---

## 2. Detailed Talking Points by Slide

### Slide 2: The Biological Challenge
- Monoclonal antibody **Trastuzumab (Herceptin)** targets HER2 Domain IV, but high manufacturing costs, cold chain requirements, and poor solid tumor penetration ($\sim 150\text{ kDa}$) limit accessibility.
- Synthetic RNA aptamers ($\sim 15\text{ kDa}$) offer a low-cost, high-penetration alternative.
- **The Biophysical Hurdle:** The epitope spans a wide $11.75\text{ \AA}$ (C$\alpha$–C$\alpha$) to $15.6\text{ \AA}$ distance between polar `Pro557/Glu558` and hydrophobic `Phe573`.

### Slide 3–5: Computational Design & The Rigid Docking Illusion
- We designed multi-arm kissing-dimer scaffolds to bridge the bipartite epitope using **gRNAde 3D inverse folding** conditioned on genuine atomic coordinates.
- Rigid-body docking (HDOCKlite) reported highly favorable docking energy (score $-187.4$, model 9), suggesting dual-hotspot binding.
- **The Critical Problem:** Rigid docking ignores water desolvation, counterion screening, and dynamic hinge flexibility.

### Slide 6–8: The Early Stability Filter (ESF-2) in Explicit Solvent
- We subjected the docked complex to all-atom explicit-solvent MD (CHARMM36m, $150\text{ mM NaCl}$, GPU).
- **The ESF-2 Verdict:**
  - `Pro557`: **100.0% occupancy** throughout 5.0 ns (unbroken polar anchor).
  - `Phe573`: **55.2% occupancy** ($100\%$ early lock up to $1.1\text{ ns}$, followed by hinge peeling).
  - $\Delta\text{COM}$: **$1.44\text{ nm}$** drift (Triggered Rule 4 FAIL).
  - Interfacial SASA: Decayed from $2,059.7\text{ \AA}^2 \to 0.0\text{ \AA}^2$.
- **Result:** ESF-2 accurately rejected the candidate, demonstrating that unmodified RNA cannot maintain long-term dual engagement.

### Slide 9–10: Solvation Thermodynamics & SOMAmer Engineering
- MM-GBSA confirms net-neutral binding ($\Delta G = -0.15 \pm 1.15\text{ kcal/mol}$), showing that canonical nucleobases lack sufficient hydrophobic drive at `Phe573`.
- **The Rational Solution:** The specific uncoupling observed in MD provides the exact structural rationale for **SOMAmer chemistry** — incorporating 5-(N-naphthylmethylcarboxamide)-2'-deoxyuridine (`5-NapdU`) at Arm 2 to provide $\pi$-$\pi$ aromatic stacking against `Phe573`.

---

## 3. Anticipated Reviewer & Judge Q&A

**Q1: Did your candidate pass the stability filter?**  
> *"No, and that is the central finding of our work. While static docking predicted high affinity, our Early Stability Filter (ESF-2) in explicit solvent revealed that thermal motion pulls Arm 2 out of the Phe573 pocket after 1.1 ns ($\Delta\text{COM} = 1.44\text{ nm}$). This demonstrates that ESF-2 is essential for filtering out false-positive rigid docking predictions before costly wet-lab experiments."*

**Q2: What is your binding free energy?**  
> *"End-state MM-GBSA indicates $\Delta G_{\text{bind}} = -0.15 \pm 1.15\text{ kcal/mol}$, while MM-PBSA is $+11.98\text{ kcal/mol}$. This near-neutral energetic baseline quantitatively explains why unmodified RNA is prone to unbinding and proves why hydrophobic chemical modifications (SOMAmers) are required."*

**Q3: What is the main innovation of your study?**  
> *"We established an explicit-solvent gating protocol (ESF-2) that mechanistically dissects dual-hotspot engagement, demonstrating how polar locks (Pro557) can remain stable while hydrophobic arms (Phe573) peel due to hinge dynamics, directly guiding the next generation of chemically modified aptamers."*
