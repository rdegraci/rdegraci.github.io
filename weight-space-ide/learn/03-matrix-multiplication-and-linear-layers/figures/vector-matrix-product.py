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

x = np.array([1.0, 2.0, 0.5, -1.0])
W = np.array([[0.2, -0.1, 0.0], [0.5, 0.3, -0.2], [-0.4, 0.8, 0.1], [0.1, 0.0, 0.6]])
y = x @ W
fig, ax = plt.subplots(figsize=(11, 4.4))
ax.set_xlim(-0.5, 15.5); ax.set_ylim(-1.6, 5.2); ax.axis("off")
ax.text(0, 4.7, "x : [4]", fontsize=12, weight="bold")
for i in range(4):
    box(ax, 0, 3.4 - i, 1.4, 1.0, f"{x[i]:g}", fc="white")
ax.text(2.0, 1.9, "@", fontsize=20, ha="center", va="center")
ax.text(3.0, 4.7, "W : [4, 3]", fontsize=12, weight="bold")
for i in range(4):
    for j in range(3):
        fc = LIGHT if j == 1 else "white"
        box(ax, 3.0 + j * 1.5, 3.4 - i, 1.5, 1.0, f"{W[i, j]:g}", fc=fc)
ax.text(8.0, 1.9, "=", fontsize=20, ha="center", va="center")
ax.text(9.0, 4.7, "y : [3]", fontsize=12, weight="bold")
for j in range(3):
    fc = LIGHT if j == 1 else "white"
    box(ax, 9.0 + j * 1.5, 1.4, 1.5, 1.0, f"{y[j]:g}", fc=fc)
ax.text(9.0, 0.6, "y[1] = 1(-0.1) + 2(0.3) + 0.5(0.8) + (-1)(0)", fontsize=10.5, color=INK)
ax.text(9.0, 0.1, "     = -0.1 + 0.6 + 0.4 + 0 = 0.9", fontsize=10.5, color=INK)
ax.text(0, -0.9, "Each output y[j] is the dot product of x with column j of W, which is the inner loop over i.", fontsize=10.5, color=MUTED)
ax.text(0, -1.4, "The whole product costs n * m = 4 * 3 = 12 multiply-adds.", fontsize=10.5, color=MUTED)
save(fig)
