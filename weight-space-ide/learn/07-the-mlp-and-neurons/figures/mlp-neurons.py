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

fig, ax = plt.subplots(figsize=(11, 5.2))
ax.set_xlim(-0.5, 21); ax.set_ylim(-1.6, 8.4); ax.axis("off")
def vec(x, y0, n, w, h, hl=None, label=None, fc=SAND):
    for k in range(n):
        box(ax, x, y0 + (n - 1 - k) * h, w, h, fc=LIGHT if k == hl else fc, ec=LINE, lw=0.8)
    if label: ax.text(x + w / 2, y0 + n * h + 0.25, label, ha="center", fontsize=11, weight="bold")
vec(0, 1.6, 6, 1.0, 0.8, label="h\n[d_model]")
ax.text(1.9, 4.0, "@", fontsize=16, ha="center", va="center")
# W_in [d_model, d_mlp]
for r in range(6):
    for c in range(10):
        box(ax, 2.6 + c * 0.55, 1.6 + (5 - r) * 0.8, 0.55, 0.8, fc=LIGHT if c == 6 else "white", ec=LINE, lw=0.7)
ax.text(2.6 + 2.75, 6.65, "W_in [d_model, d_mlp]", ha="center", fontsize=11, weight="bold")
ax.text(2.6 + 6.5 * 0.55, 1.2, "column n:\nread vector", ha="center", fontsize=9.5, color=ACCENT, va="top")
arrow(ax, (8.3, 4.0), (9.3, 4.0))
ax.text(8.8, 4.3, "+ b_in, act", ha="center", fontsize=9.5, color=MUTED)
for c in range(10):
    box(ax, 9.5 + c * 0.55, 3.6, 0.55, 0.8, fc=LIGHT if c == 6 else SAND, ec=LINE, lw=0.7)
ax.text(9.5 + 2.75, 4.65, "post [d_mlp]", ha="center", fontsize=11, weight="bold")
ax.text(9.5 + 6.5 * 0.55, 3.45, "activation\nof neuron n", ha="center", fontsize=9.5, color=ACCENT, va="top")
ax.text(15.4, 4.0, "@", fontsize=16, ha="center", va="center")
# W_out [d_mlp, d_model]
for r in range(10):
    for c in range(6):
        box(ax, 16.0 + c * 0.55, 0.2 + (9 - r) * 0.72, 0.55, 0.72, fc=LIGHT if r == 6 else "white", ec=LINE, lw=0.7)
ax.text(16.0 + 1.65, 7.6, "W_out [d_mlp, d_model]", ha="center", fontsize=11, weight="bold")
ax.text(19.5, 0.2 + 3 * 0.72 + 0.36, "row n:\nwrite vector", ha="left", fontsize=9.5, color=ACCENT, va="center")
ax.text(0, -0.6, "Neuron n reads the input with column n of W_in, applies the activation function, and adds row n of W_out", fontsize=10.5, color=MUTED)
ax.text(0, -1.1, "to the output, scaled by its activation. In the facts model d_model is 64 and d_mlp is 256.", fontsize=10.5, color=MUTED)
save(fig)
