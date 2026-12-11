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

fig, ax = plt.subplots(figsize=(12, 3.8))
ax.set_xlim(-0.2, 24.5); ax.set_ylim(-2.0, 3.0); ax.axis("off")
box(ax, 0, 0.6, 2.4, 1.2, "N\nu64 LE", fc="#f2d7c9", fs=11)
box(ax, 2.4, 0.6, 7.6, 1.2, "JSON header, N bytes\nname -> dtype, shape, data_offsets", fc=LIGHT, fs=11)
box(ax, 10.0, 0.6, 5.0, 1.2, "tensor A bytes", fc=SAND, fs=11)
box(ax, 15.0, 0.6, 3.2, 1.2, "tensor B", fc=SAND, fs=11)
box(ax, 18.2, 0.6, 6.0, 1.2, "tensor C ...", fc=SAND, fs=11)
for x, t in [(0, "0"), (2.4, "8"), (10.0, "8 + N")]:
    ax.text(x, 2.05, t, ha="center", fontsize=10.5, color=MUTED)
    ax.plot([x, x], [1.8, 1.95], color=MUTED, lw=1)
ax.text(0, 2.55, "byte offset in the file", fontsize=10.5, color=MUTED)
ax.annotate("", xy=(10.0, 0.35), xytext=(15.0, 0.35), arrowprops=dict(arrowstyle="<->", color=ACCENT))
ax.text(12.5, -0.05, "data_offsets [begin, end] of A", ha="center", fontsize=10.5, color=ACCENT)
ax.text(0, -1.0, "A reader parses the header and then seeks straight to any tensor, because data_offsets are counted from the byte at 8 + N.", fontsize=10.5, color=INK)
ax.text(0, -1.55, "Each tensor's bytes are a row-major array in the dtype the header names.", fontsize=10.5, color=MUTED)
save(fig)
