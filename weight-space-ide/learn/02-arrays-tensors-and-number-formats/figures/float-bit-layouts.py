# Source for a diagram in the Weight Space IDE learning path. Run with Python 3 and matplotlib.
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

INK, MUTED, ACCENT, LIGHT, SAND, LINE = "#1a2332", "#5a6577", "#0d6e6e", "#d9eeee", "#f3efe7", "#c9c3b8"
plt.rcParams.update({"font.family": ["DM Sans", "DejaVu Sans"], "font.size": 12, "text.color": INK,
                     "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
                     "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white"})
OUT = pathlib.Path(__file__).with_suffix(".png")

def save(fig):
    fig.savefig(OUT, dpi=200, facecolor="white", transparent=False, bbox_inches="tight", pad_inches=0.25)

def box(ax, x, y, w, h, text="", fc="white", ec=MUTED, fs=11, color=INK, weight="normal", lw=1.2):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color, weight=weight)

def arrow(ax, a, b, color=MUTED, lw=1.4):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, color=color, linewidth=lw))

fig, ax = plt.subplots(figsize=(11, 4.2))
ax.set_xlim(-6.5, 32.5); ax.set_ylim(-0.6, 3.4); ax.axis("off")
rows = [("float32", 2.4, 1, 8, 23), ("bfloat16", 1.2, 1, 8, 7), ("float16", 0.0, 1, 5, 10)]
cols = {"sign": "#f2d7c9", "exp": LIGHT, "frac": SAND}
for name, y, s, e, f in rows:
    ax.text(-0.6, y + 0.4, name, ha="right", va="center", fontsize=13, weight="bold")
    x = 0
    for kind, n in (("sign", s), ("exp", e), ("frac", f)):
        for i in range(n):
            box(ax, x + i, y, 1, 0.8, fc=cols[kind], ec="white", lw=1)
        label = {"sign": "s", "exp": f"exponent, {n} bits", "frac": f"fraction, {n} bits"}[kind]
        ax.text(x + n / 2, y + 0.4, label, ha="center", va="center", fontsize=10 if n > 3 else 10)
        x += n
    ax.text(x + 0.4, y + 0.4, f"{s + e + f} bits", ha="left", va="center", fontsize=11, color=MUTED)
ax.text(0, -0.45, "bfloat16 keeps the sign and all 8 exponent bits of float32 and keeps only the top 7 of its 23 fraction bits.",
        fontsize=10.5, color=MUTED)
save(fig)
