#!/usr/bin/env python3
"""Print-proof PNG of the NGIDD poster at 20x15 in (preview scale)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image as PILImage

ROOT = Path("/home/sudheesh02/bioe3/final_rescue/poster")
FIG = ROOT / "assets" / "occupancy_two_productions.png"
OUT = ROOT / "preview" / "poster_proof.png"

NAVY = "#0B1F33"
INK = "#0F172A"
MUTE = "#475569"
PAPER = "#F6F1E8"
CARD = "#FFFFFF"
TEAL = "#0F5C56"
RUST = "#9F2A2A"
GOLD = "#C4A35A"
TEAL_SOFT = "#E6F2F0"
RUST_SOFT = "#F8E8E8"


def card(ax, x, y, w, h, bar, z=2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0",
                                facecolor=CARD, edgecolor="none", zorder=z,
                                mutation_aspect=1))
    ax.add_patch(Rectangle((x, y + h - 0.08), w, 0.08, facecolor=bar, zorder=z + 1))


def wrapped(ax, x, y, w, text, **kw):
    ax.text(x, y, text, wrap=False, va="top", ha="left", **kw)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    W, H = 20.0, 15.0
    fig = plt.figure(figsize=(W, H), facecolor=PAPER)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), W, H, facecolor=PAPER, zorder=0))

    # header
    ax.add_patch(Rectangle((0, 13.45), W, 1.55, facecolor=NAVY, zorder=1))
    ax.add_patch(Rectangle((0, 13.40), W, 0.05, facecolor=GOLD, zorder=2))
    ax.text(0.28, 14.78, "NGIDD 2026  ·  NIT Raipur  ·  Next-Generation Innovations in Drug Discovery",
            color=GOLD, fontsize=8, fontweight="bold", va="top")
    ax.text(0.28, 14.48, "Early Stability Filtering for Computational RNA Aptamer Design\nAgainst HER2 Domain IV",
            color="white", fontsize=15, fontweight="bold", va="top", linespacing=1.15)
    ax.text(0.28, 13.62, "Lead: unmodified 46-nt RNA  resc_chimera_kissing_seq20   ·   PDB 1N8Z   ·   Sudheesh and team",
            color="#D6CBB8", fontsize=7.5, va="bottom")
    ax.add_patch(Rectangle((16.55, 13.62), 3.2, 1.18, facecolor=RUST, zorder=2))
    ax.text(18.15, 14.55, "ESF-2 VERDICT", color="#F8E8E8", fontsize=7, fontweight="bold",
            ha="center", va="top")
    ax.text(18.15, 14.18, "REJECT", color="white", fontsize=20, fontweight="bold",
            ha="center", va="top")
    ax.text(18.15, 13.75, "both productions", color="#F8E8E8", fontsize=7,
            ha="center", va="bottom")

    # columns (inches)
    yb = 0.55
    c1x, c1w = 0.22, 4.55
    c2x, c2w = 4.90, 10.15
    c3x, c3w = 15.18, 4.58
    top = 13.22

    # col1 top
    card(ax, c1x, 8.35, c1w, top - 8.35, TEAL)
    ax.text(c1x + 0.15, top - 0.22, "1  ·  The problem", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c1x + 0.15, top - 0.52,
            "Trastuzumab binds a bipartite cleft on HER2 Domain IV.\n"
            "An RNA must hold polar Pro557/Glu558 and aromatic\n"
            "Phe573 at the same time, in water.",
            color=INK, fontsize=7.2, va="top", linespacing=1.25)
    ax.text(c1x + 0.15, 11.55,
            "1N8Z Cα   Pro557–Phe573  11.75 Å\n"
            "          Glu558–Phe573   8.16 Å\n"
            "          Pro557–Ala576  15.86 Å  (old 15.6 Å slogan)",
            color=INK, fontsize=7.2, va="top", family="DejaVu Sans Mono", linespacing=1.35)
    ax.text(c1x + 0.15, 10.55,
            "Phase 7 28-nt hairpins lost Phe573 in water.\n"
            "This campaign tested a 46-nt multi-arm RNA\n"
            "after gRNAde + HDOCKlite (model 9, −364.66).",
            color=INK, fontsize=7.2, va="top", linespacing=1.25)
    ax.add_patch(Rectangle((c1x + 0.15, 8.52), c1w - 0.3, 1.55, facecolor=TEAL_SOFT, zorder=3))
    ax.text(c1x + 0.25, 9.92, "What we claim", color=TEAL, fontsize=7.5, fontweight="bold", va="top", zorder=4)
    ax.text(c1x + 0.25, 9.68,
            "A short explicit-solvent filter (ESF-2) can\n"
            "reject a docking false positive before long\n"
            "MD or wet lab. The filter is the contribution.",
            color=INK, fontsize=7.2, va="top", linespacing=1.25, zorder=4)

    card(ax, c1x, yb, c1w, 8.20 - yb, "#0F4C81")
    ax.text(c1x + 0.15, 8.05, "2  ·  Pipeline and ESF-2", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c1x + 0.15, 7.72,
            "gRNAde → ViennaRNA → RhoFold → HDOCK →\nGROMACS GPU MD → ESF-2",
            color=INK, fontsize=7.2, va="top", linespacing=1.25)
    ax.text(c1x + 0.15, 7.12,
            "RhoFold lead: pLDDT 0.38, RMSD 18.71 Å\n(failed own gate; still docked)",
            color=MUTE, fontsize=6.8, va="top", linespacing=1.25)
    ax.text(c1x + 0.15, 6.52, "Reject if any rule is true", color=NAVY, fontsize=7.5, fontweight="bold", va="top")
    ax.text(c1x + 0.15, 6.28,
            "1  Phe573 occupancy     < 50%\n"
            "2  Pro557 occupancy     < 50%\n"
            "3  Core epitope share   < 40%\n"
            "4  ΔCOM (end − t0)      > 0.50 nm\n"
            "5  Loop 573–576 collapse  true",
            color=INK, fontsize=7.0, va="top", family="DejaVu Sans Mono", linespacing=1.35)
    ax.text(c1x + 0.15, 4.55,
            "Occupancy = ≥1 contact at 4.5 Å (includes H).\n"
            "2 ns and 5 ns are independent productions\n"
            "from the same NPT state — not a continuation,\n"
            "not velocity replicas.\n\n"
            "MD species: unmodified 2′-OH RNA.\n"
            "NUPACK 4.0 was not run.",
            color=MUTE, fontsize=6.8, va="top", linespacing=1.28)

    # center
    card(ax, c2x, 5.15, c2w, top - 5.15, RUST)
    ax.text(c2x + 0.18, top - 0.22, "3  ·  Two productions, one verdict", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c2x + 0.18, top - 0.50,
            "Production 1 keeps Pro557 and loses Phe573 after ~1.1 ns.  Production 2 keeps Phe573 and loses Pro557 after ~2.5 ns.  ΔCOM > 1.2 nm both times.",
            color=INK, fontsize=7.0, va="top")
    card(ax, c2x, yb, c2w, 5.00 - yb, NAVY)
    ax.text(c2x + 0.18, 4.85, "4  ·  ESF-2 scorecard  (live JSON)", color=NAVY, fontsize=10, fontweight="bold", va="top")
    table = (
        "Metric                  2.0 ns                 5.0 ns                 Gate        Call\n"
        "Phe573 occ              55.2%  (peel ~1.1 ns)  100.0%                 ≥50%        pass / pass\n"
        "Pro557 occ              100.0%                 49.1%  (slip ~2.5 ns)  ≥50%        5 ns FAIL\n"
        "Glu558 occ              100.0%                 95.6%                  info        —\n"
        "Core share              47.4% (rest 52.6%)     73.0% (rest 27.0%)     ≥40%        pass coded\n"
        "ΔCOM                    1.441 nm FAIL          1.256 nm FAIL          ≤0.50 nm    FAIL both\n"
        "Loop collapse           true FAIL              false                  must false  FAIL 2 ns\n"
        "VERDICT                 REJECT (4, 5)          REJECT (2, 4)          all five    UNANIMOUS"
    )
    ax.text(c2x + 0.18, 4.52, table, color=INK, fontsize=6.4, va="top",
            family="DejaVu Sans Mono", linespacing=1.38)
    ax.text(c2x + 0.18, 1.35,
            "n = 2 from one NPT start. Complementary single-arm persistence; not a dual-hotspot lock.",
            color=MUTE, fontsize=6.8, va="top")

    # right
    card(ax, c3x, 9.35, c3w, top - 9.35, GOLD)
    ax.text(c3x + 0.15, top - 0.22, "5  ·  Energetics", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c3x + 0.15, top - 0.52, "Frames 101–201 of 2 ns (peeled window).\nSingle-trajectory. No entropy. Not a Kd.",
            color=MUTE, fontsize=6.8, va="top", linespacing=1.25)
    ax.add_patch(Rectangle((c3x + 0.15, 11.35), c3w - 0.3, 1.15, facecolor=TEAL_SOFT, zorder=3))
    ax.text(c3x + 0.25, 12.35, "MM-GBSA", color=TEAL, fontsize=7, fontweight="bold", va="top", zorder=4)
    ax.text(c3x + 0.25, 12.10, "−0.15 ± 1.15 kcal/mol", color=NAVY, fontsize=10, fontweight="bold", va="top", zorder=4)
    ax.text(c3x + 0.25, 11.55, "includes zero  ·  igb = 8", color=MUTE, fontsize=6.5, va="top", zorder=4)
    ax.add_patch(Rectangle((c3x + 0.15, 10.05), c3w - 0.3, 1.15, facecolor=RUST_SOFT, zorder=3))
    ax.text(c3x + 0.25, 11.05, "MM-PBSA", color=RUST, fontsize=7, fontweight="bold", va="top", zorder=4)
    ax.text(c3x + 0.25, 10.80, "+11.98 ± 3.02 kcal/mol", color=RUST, fontsize=10, fontweight="bold", va="top", zorder=4)
    ax.text(c3x + 0.25, 10.25, "unfavorable  ·  report both", color=MUTE, fontsize=6.5, va="top", zorder=4)
    ax.text(c3x + 0.15, 9.92, "Per-residue −0.038 / −0.004 ± several kcal/mol = noise. nM is ~−12.",
            color=INK, fontsize=6.8, va="top")

    card(ax, c3x, 5.05, c3w, 4.15, TEAL)
    ax.text(c3x + 0.15, 9.05, "6  ·  What we will say", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c3x + 0.15, 8.72,
            "• Docking can score well and fail in water.\n"
            "• ESF-2 rejected this pose twice; ΔCOM > 1.2 nm.\n"
            "• Unmodified RNA did not hold both hotspots.\n"
            "• 5-NapdU is future chemistry, not a result.\n"
            "• No SPR, no Fab competition, no Kd.",
            color=INK, fontsize=7.0, va="top", linespacing=1.4)
    ax.add_patch(Rectangle((c3x + 0.15, 5.25), c3w - 0.3, 1.55, facecolor=NAVY, zorder=3))
    ax.text(c3x + 0.25, 6.65, "One sentence", color=GOLD, fontsize=7, fontweight="bold", va="top", zorder=4)
    ax.text(c3x + 0.25, 6.42,
            "A 46-nt unmodified RNA aimed at the\n"
            "trastuzumab cleft was rejected by ESF-2\n"
            "in two short productions; the filter is\n"
            "the deliverable.",
            color="white", fontsize=7.0, va="top", linespacing=1.25, zorder=4)

    card(ax, c3x, yb, c3w, 4.35, MUTE)
    ax.text(c3x + 0.15, 4.75, "7  ·  Caveats for judges", color=NAVY, fontsize=10, fontweight="bold", va="top")
    ax.text(c3x + 0.15, 4.42,
            "n = 2, same NPT, different rvdw. Occupancy\n"
            "is generous (4.5 Å). MMPBSA used the unbound\n"
            "half of the 2 ns run. HB5 is Domain IV peptide\n"
            "606–625, not Pro557/Phe573. Katsuba 2025 ran\n"
            "~600 ns MD on other HER2 aptamers.",
            color=INK, fontsize=6.8, va="top", linespacing=1.3)
    ax.text(c3x + 0.15, 2.15,
            "Do not say: first epitope aptamer ·\nnanomolar · trastuzumab blockade ·\n100% dual lock · NUPACK 4.0.",
            color=RUST, fontsize=7.0, fontweight="bold", va="top", linespacing=1.3)

    # footer
    ax.add_patch(Rectangle((0, 0), W, 0.42, facecolor=NAVY, zorder=5))
    ax.text(0.25, 0.21, "Live ESF-2 JSON  ·  4.5 Å  ·  HDOCK −364.66  ·  GB and PB both reported  ·  5-NapdU untested",
            color="#D6CBB8", fontsize=6.5, va="center", zorder=6)
    ax.text(19.75, 0.21, "Print the PPTX at 48 × 36 in",
            color=GOLD, fontsize=6.5, va="center", ha="right", zorder=6)

    # place occupancy figure with imshow in center card
    # data coords: figure area inside center top card
    im = plt.imread(FIG)
    # Use a dedicated inset
    ins = fig.add_axes([c2x / W, 5.40 / H, c2w / W, 6.85 / H])
    ins.imshow(im)
    ins.axis("off")

    fig.savefig(OUT, dpi=140)
    print("wrote", OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
