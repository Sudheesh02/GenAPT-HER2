# Subagent 4 — 35-Year Literature & Prior Art

## Verdict

The literature report is a **short named-list recap** with several wrong citations and domain assignments, not a systematic review. “0% of published aptamers / first trastuzumab-epitope aptamer in scientific history” is **not supported**.

## What was actually searched

`LITERATURE_BENCHMARKING_REPORT.md` asserts PubMed + PDB + patents, 1990–2026.

**Missing:** search strings, hit counts, inclusion/exclusion, PRISMA, patent numbers, any re-dock or re-MD of literature sequences.

**Present:** a table of eight names (HB5, H2, HeA2_1/3, Heraptamer, S15, E2) plus GenApt.

## Named-list quality

| Name in report | Problem |
|---|---|
| HB5 | Liu 2012, Domain **IV peptide** 606–625, **not Domain III**; not “He 2017” |
| H2 | Mixes Mahlknecht 2013 2′-F RNA with a different DNA H2 |
| HeA2 | Gijs 2016 is real; assigned lengths/domains/competition are unsourced |
| Heraptamer | Zhu 2017, **not** Kim 2014 |
| S15 | Shangguan 2008 is **sgc8** (PTK7), not HER2 |
| E2 | No standard “E2, Kim 2012” |

Katsuba 2025 already ran **~600 ns** explicit-solvent MD on several HER2 aptamers. “Never in explicit solvent” is false as a blanket. Those papers do **not** show a 557+573 lock; they also were **not re-run here**. “0% engagement” was **asserted, not measured**.

Missed well-known clones include SE15-8, TSA14, ECD_Apt1, HY6, H1–H7, Apt-6, C1/E1 (Thiel 2012), HMAP7, and patent tables.

## Claim vs this campaign’s own data

A “first epitope-specific aptamer” cannot be declared from:

- ESF-2 **REJECT**
- ΔCOM **1.44 nm** vs gate 0.50 nm
- MM-GBSA **−0.15 ± 1.15** (≈ 0) and MM-PBSA **+12**
- no SPR/BLI, no Fab competition, unmodified RNA

Trastuzumab’s epitope is **three loops** (P557–Q561, D570–F573, K593–P603), not two residues.

## Legitimate novelty sentence

> Most published HER2 aptamers lack residue-level maps of the trastuzumab Domain IV cleft (loops 557–561, 570–573, 593–603). We computationally aimed a 46-nt RNA at Pro557/Phe573; a single short explicit-solvent trajectory retained early contact with those residues while failing COM-drift and loop-stability gates. Affinity and trastuzumab competition remain untested.

That is a **design hypothesis**, not a validated first-in-class binder.
