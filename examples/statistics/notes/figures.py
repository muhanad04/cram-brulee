"""Charts for the statistics example (sample.svg and errors.svg are drawn by hand). Needs matplotlib, scipy and the Carlito font. Run: python figures.py"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

OUT = Path(__file__).with_name("figures")
CLAIM, DATA, INK, SOFT = "#8a5a2b", "#1b7f79", "#222222", "#8a8a8a"
plt.rcParams.update({"font.family": "Carlito", "font.size": 12.5, "svg.fonttype": "path",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False})


def bare(ax, label):
    ax.set_yticks([])
    ax.set_xlabel(label, color=INK)
    ax.tick_params(colors=INK, length=3)
    ax.spines["bottom"].set_color(SOFT)


def spread():
    fig, ax = plt.subplots(figsize=(6.6, 2.25))
    x = np.linspace(330, 370, 600)
    for n, colour, width, spot in ((1, "#c9c9c9", 1.8, (365.5, .041)), (4, "#7fb8b4", 2, (359, .064)), (25, DATA, 2.6, (355.3, .128))):
        ax.plot(x, stats.norm.pdf(x, 350, 12 / n ** .5), color=colour, lw=width)
        text = {1: "single cups", 4: "averages of 4 cups", 25: "averages of 25 cups"}[n]
        ax.text(*spot, text, color=INK if n == 1 else DATA, ha="left", weight="bold" if n == 25 else "normal")
    ax.plot([350, 350], [0, .176], color=CLAIM, lw=1.4, ls=(0, (4, 3)))
    ax.text(349, .172, "true mean", color=CLAIM, ha="right")
    ax.set_ylim(0, .185)
    bare(ax, "millilitres in the cup")
    fig.savefig(OUT / "spread.svg", bbox_inches="tight")


def intervals():
    rng = np.random.default_rng(22)
    fig, ax = plt.subplots(figsize=(6.6, 2.7))
    missed = 0
    for row in range(20):
        cups = rng.normal(350, 12, 25)
        half = stats.t.ppf(.975, 24) * cups.std(ddof=1) / 5
        low, high = cups.mean() - half, cups.mean() + half
        hit = low < 350 < high
        missed += not hit
        ax.plot([low, high], [row, row], color=DATA if hit else "#c0392b", lw=2.4, solid_capstyle="round")
        ax.plot(cups.mean(), row, "o", ms=4.5, color=DATA if hit else "#c0392b")
        if not hit:
            ax.text(max(high, 350) + 1.2, row, "this one missed", color="#c0392b", va="center")
    ax.plot([350, 350], [-1, 19.9], color=INK, lw=1.2, ls=(0, (4, 3)))
    ax.set_xticks(range(340, 366, 5))
    ax.text(350, 20.2, "the true mean, which in real life nobody knows", ha="center", va="bottom", color=INK)
    ax.set_ylim(-1, 21.5)
    bare(ax, "millilitres")
    fig.savefig(OUT / "intervals.svg", bbox_inches="tight")
    return missed


def curve():
    fig, ax = plt.subplots(figsize=(6.6, 2.5))
    x = np.linspace(-4, 4, 600)
    y, edge = stats.t.pdf(x, 24), stats.t.ppf(.975, 24)
    ax.plot(x, y, color=CLAIM, lw=2.2)
    for side in (x <= -edge, x >= edge):
        ax.fill_between(x[side], y[side], color=CLAIM, alpha=.35, lw=0)
    ax.plot([-2.5, -2.5], [0, .13], color=DATA, lw=2.4)
    ax.plot(-2.5, .13, "o", color=DATA, ms=7)
    ax.text(-2.62, .145, "our 25 cups\nt = −2.5", color=DATA, ha="right", va="bottom", weight="bold")
    ax.text(0, .12, "95% of samples\nland here if the\ncafé is right", ha="center", color=CLAIM)
    ax.text(3.0, .065, "2.5%", ha="center", color=CLAIM)
    ax.set_xticks([-edge, 0, edge], ["−2.064", "0\nexactly as claimed", "2.064"])
    bare(ax, "")
    fig.savefig(OUT / "curve.svg", bbox_inches="tight")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    spread()
    print("intervals that missed:", intervals())
    curve()
    t = (344 - 350) / (12 / 25 ** .5)
    half = stats.t.ppf(.975, 24) * 12 / 5
    print(f"t={t:.2f} p={2 * stats.t.sf(abs(t), 24):.4f} CI {344 - half:.2f} to {344 + half:.2f} (half {half:.2f})")
