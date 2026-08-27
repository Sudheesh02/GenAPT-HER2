#!/usr/bin/env python3
"""Occupancy + COM figure. Labels sit in reserved bands, never on traces."""
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

BASE2 = Path("/home/sudheesh02/bioe3/final_rescue/esf2/resc_chimera_kissing_seq20")
BASE5 = Path("/home/sudheesh02/bioe3/final_rescue/esf2_5ns")
P2 = "resc_chimera_kissing_seq20"
P5 = "resc_chimera_kissing_seq20_5ns"
OUT = Path("/home/sudheesh02/bioe3/final_rescue/poster/assets/occupancy_two_productions")

NAVY = "#0B1F33"
INK = "#0F172A"
MUTE = "#64748B"
BLUE = "#0F4C81"
ORANGE = "#C2410C"
RUST = "#9F2A2A"


def parse_xvg(path: Path):
    t, v = [], []
    for line in path.read_text().splitlines():
        if not line.strip() or line[0] in "#@&":
            continue
        p = line.split()
        t.append(float(p[0]))
        v.append(float(p[1]))
    t = np.asarray(t)
    v = np.asarray(v)
    if t.size and t[-1] > 20:
        t = t / 1000.0
    return t, v


def rolling_occ(t, v, win=0.20):
    occ = np.empty_like(t)
    half = win / 2.0
    for i, ti in enumerate(t):
        m = (t >= ti - half) & (t <= ti + half)
        occ[i] = 100.0 * np.mean(v[m] >= 1.0)
    return occ


def main():
    t2, c557_2 = parse_xvg(BASE2 / f"{P2}_contacts_557.xvg")
    _, c573_2 = parse_xvg(BASE2 / f"{P2}_contacts_573.xvg")
    t5, c557_5 = parse_xvg(BASE5 / f"{P5}_contacts_557.xvg")
    _, c573_5 = parse_xvg(BASE5 / f"{P5}_contacts_573.xvg")
    _, com2 = parse_xvg(BASE2 / f"{P2}_com.xvg")
    _, com5 = parse_xvg(BASE5 / f"{P5}_com.xvg")

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 1.05,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })

    fig, axes = plt.subplots(
        2, 2,
        figsize=(12.4, 7.6),
        gridspec_kw={"height_ratios": [1.12, 1.0], "hspace": 0.50, "wspace": 0.32},
    )
    fig.subplots_adjust(left=0.07, right=0.985, top=0.82, bottom=0.09)

    occ_specs = [
        (axes[0, 0], t2, c557_2, c573_2, "Production 1  ·  2.0 ns", "ESF-2 REJECT  ·  rules 4, 5"),
        (axes[0, 1], t5, c557_5, c573_5, "Production 2  ·  5.0 ns  (independent from NPT)", "ESF-2 REJECT  ·  rules 2, 4"),
    ]
    for ax, t, a, b, title, verdict in occ_specs:
        ax.plot(t, rolling_occ(t, a), color=BLUE, lw=2.35, zorder=3)
        ax.plot(t, rolling_occ(t, b), color=ORANGE, lw=2.35, zorder=3)
        ax.axhline(50, color=MUTE, ls="--", lw=1.0, zorder=1)
        ax.set_ylim(-4, 118)
        ax.set_xlim(t[0], t[-1])
        ax.set_ylabel("Rolling occupancy (%)", fontsize=10, color=INK)
        ax.set_xlabel("Time (ns)", fontsize=10, color=INK)
        ax.set_title(title, loc="left", fontsize=12, fontweight="bold", color=NAVY, pad=22)
        ax.text(
            0.0, 1.04, verdict, transform=ax.transAxes,
            ha="left", va="bottom", fontsize=9.5, color=RUST, fontweight="bold",
            clip_on=False,
        )
        ax.tick_params(labelsize=9, colors=INK)

    com_specs = [
        (axes[1, 0], t2, com2),
        (axes[1, 1], t5, com5),
    ]
    for ax, t, com in com_specs:
        d = float(com[-1] - com[0])
        gate = float(com[0] + 0.50)
        ymax = max(com.max(), gate) + 0.55
        ymin = min(com.min(), gate) - 0.18
        ax.plot(t, com, color="#334155", lw=1.85, zorder=3)
        ax.axhline(gate, color=RUST, ls="--", lw=1.15, zorder=2)
        ax.set_xlim(t[0], t[-1])
        ax.set_ylim(ymin, ymax)
        ax.set_xlabel("Time (ns)", fontsize=10, color=INK)
        ax.set_ylabel("COM (nm)", fontsize=10, color=INK)
        ax.set_title("Protein–RNA COM distance", loc="left", fontsize=12, fontweight="bold", color=NAVY, pad=8)
        ax.tick_params(labelsize=9, colors=INK)
        # Reserved top band: annotation in axes fraction, above the data ceiling.
        ax.text(
            0.02, 0.96,
            f"ΔCOM = {d:.3f} nm    |    dashed = t0 + 0.50 nm gate",
            transform=ax.transAxes, ha="left", va="top",
            fontsize=9, color=RUST, fontweight="bold",
            bbox=dict(boxstyle="square,pad=0.35", facecolor="white", edgecolor="#E7D8D8", linewidth=0.8),
            zorder=5, clip_on=False,
        )

    fig.suptitle(
        "ESF-2 occupancy and COM drift   ·   cutoff 4.5 Å   ·   binary ≥1 contact",
        fontsize=13.5, fontweight="bold", color=NAVY, y=0.98,
    )
    fig.legend(
        handles=[
            Line2D([0], [0], color=BLUE, lw=2.4, label="Pro557 occupancy"),
            Line2D([0], [0], color=ORANGE, lw=2.4, label="Phe573 occupancy"),
            Line2D([0], [0], color=MUTE, lw=1.1, ls="--", label="50% occupancy gate"),
            Line2D([0], [0], color=RUST, lw=1.15, ls="--", label="t0 + 0.50 nm COM gate"),
        ],
        loc="upper center", bbox_to_anchor=(0.5, 0.935), ncol=4,
        frameon=False, fontsize=9.5,
    )

    for ext in (".png", ".pdf", ".svg"):
        fig.savefig(OUT.with_suffix(ext), dpi=240, bbox_inches="tight", pad_inches=0.18)
        print("wrote", OUT.with_suffix(ext))


if __name__ == "__main__":
    main()
