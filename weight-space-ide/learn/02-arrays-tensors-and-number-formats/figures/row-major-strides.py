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

fig, ax = plt.subplots(figsize=(11, 4.6))
ax.set_xlim(-1, 25); ax.set_ylim(-3.2, 4.6); ax.axis("off")
ax.text(0, 4.2, "logical view: float32 tensor of shape [3, 4]", fontsize=12, weight="bold")
for i in range(3):
    for j in range(4):
        fc = LIGHT if i == 1 else "white"
        box(ax, j * 1.6, 2.6 - i * 1.0, 1.6, 1.0, f"[{i}][{j}]", fc=fc, fs=11)
ax.text(6.8, 2.1, "row 1 is highlighted", fontsize=10.5, color=MUTED)
ax.text(0, -0.2, "memory: one flat run of 12 elements, last axis fastest", fontsize=12, weight="bold")
for k in range(12):
    i, j = divmod(k, 4)
    fc = LIGHT if i == 1 else "white"
    box(ax, k * 2.0, -1.6, 2.0, 1.0, f"[{i}][{j}]", fc=fc, fs=10.5)
    ax.text(k * 2.0 + 1.0, -2.05, f"{k * 4}", ha="center", fontsize=9.5, color=MUTED)
ax.text(24.2, -2.05, "byte offset", fontsize=9.5, color=MUTED, ha="left")
ax.text(0, -3.0, "offset of [i][j] = (i * 4 + j) * 4 bytes.  Strides: 4 elements (16 bytes) along axis 0, 1 element (4 bytes) along axis 1.",
        fontsize=10.5, color=INK)
save(fig)
