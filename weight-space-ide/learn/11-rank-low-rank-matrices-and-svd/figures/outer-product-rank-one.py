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

u = np.array([1, 2, -1, 0.5]); v = np.array([3, 0, 1, -2, 1])
M = np.outer(u, v) + 0.0  # + 0.0 turns -0.0 into 0.0
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.set_xlim(-0.5, 17); ax.set_ylim(-1.8, 5.4); ax.axis("off")
ax.text(0, 4.9, "u : [4]", fontsize=12, weight="bold")
for i in range(4): box(ax, 0, 3.4 - i, 1.2, 1.0, f"{u[i]:g}", fc=LIGHT)
ax.text(1.9, 2.4, "outer", fontsize=12, ha="center", va="center")
ax.text(2.7, 4.9, "v : [5]", fontsize=12, weight="bold")
for j in range(5): box(ax, 2.7 + j * 1.1, 3.4, 1.1, 1.0, f"{v[j]:g}", fc=SAND)
ax.text(8.6, 2.4, "=", fontsize=20, ha="center", va="center")
ax.text(9.3, 4.9, "u outer v : [4, 5], rank one", fontsize=12, weight="bold")
for i in range(4):
    for j in range(5):
        box(ax, 9.3 + j * 1.3, 3.4 - i, 1.3, 1.0, f"{M[i, j]:g}", fc="white")
ax.text(0, -0.7, "Every row of the result is a multiple of v, so 4 + 5 = 9 numbers describe all 20 entries.", fontsize=10.5, color=MUTED)
ax.text(0, -1.3, "For a 4,096 by 4,096 matrix, a rank-one change is 8,192 numbers instead of 16,777,216.", fontsize=10.5, color=MUTED)
save(fig)
