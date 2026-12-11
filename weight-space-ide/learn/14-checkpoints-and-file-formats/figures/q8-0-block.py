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

rng = np.random.default_rng(5)
vals = np.round(rng.normal(0, 0.5, 32), 3); vals[3] = -1.27; vals[0] = 0.5; vals[1] = 0.02
scale = np.abs(vals).max() / 127
codes = np.round(vals / scale).astype(int)
dec = codes * scale
fig, ax = plt.subplots(figsize=(12, 5.6))
ax.set_xlim(-2.6, 16.2); ax.set_ylim(-3.0, 6.0); ax.axis("off")
for half in range(2):
    y0 = 3.4 - half * 2.6
    for k in range(16):
        i = half * 16 + k
        box(ax, k, y0 + 1.0, 1, 0.9, f"{vals[i]:.2f}", fc=SAND, ec="white", fs=9)
        box(ax, k, y0, 1, 0.9, f"{codes[i]}", fc=LIGHT, ec="white", fs=9.5)
    ax.text(-0.2, y0 + 1.45, f"values {half * 16}-{half * 16 + 15}", ha="right", va="center", fontsize=10)
    ax.text(-0.2, y0 + 0.45, "int8 codes", ha="right", va="center", fontsize=10)
ax.text(0, 5.6, f"one Q8_0 block of 32 float32 values; the largest |value| is {np.abs(vals).max():.2f}", fontsize=11.5, weight="bold")
box(ax, 0, -0.9, 4.6, 0.9, f"scale = {scale:.4f}, float16", fc="#f2d7c9", fs=10.5)
ax.text(5.0, -0.45, "stored per block: one float16 scale (2 bytes) and 32 int8 codes (32 bytes), 34 bytes instead of 128", fontsize=10.5, va="center")
err = np.abs(dec - vals).max()
ax.text(0, -1.9, f"code = round(value / scale) and decoded value = code * scale. The largest error in this block is {err:.4f}.", fontsize=10.5, color=MUTED)
ax.text(0, -2.5, "The values are drawn from a fixed random seed, with 0.50, 0.02 and -1.27 placed among the first four values for the worked example.", fontsize=10.5, color=MUTED)
save(fig)
