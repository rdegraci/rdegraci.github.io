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

rng = np.random.default_rng(0)
A = rng.normal(size=(40, 3)) @ rng.normal(size=(3, 30)) + 0.15 * rng.normal(size=(40, 30))
s = np.linalg.svd(A, compute_uv=False)
fig = plt.figure(figsize=(12, 4.4))
ax = fig.add_axes([0.0, 0.0, 0.58, 1.0]); ax.axis("off"); ax.set_xlim(0, 15); ax.set_ylim(-1.2, 6)
box(ax, 0.2, 0.5, 2.4, 4.0, "M\n[m, n]", fc=SAND, fs=13)
ax.text(3.1, 2.5, "=", fontsize=20, ha="center", va="center")
box(ax, 3.6, 0.5, 2.4, 4.0, "U\n[m, k]", fc=LIGHT, fs=12)
for k in range(6):
    box(ax, 6.4 + k * 0.4, 4.1 - k * 0.4, 0.4, 0.4, fc=ACCENT, ec=ACCENT)
ax.add_patch(Rectangle((6.4, 2.1), 2.4, 2.4, fill=False, edgecolor=MUTED))
ax.text(7.6, 1.8, "diag(S)\n[k, k]", ha="center", va="top", fontsize=11)
box(ax, 9.2, 2.1, 2.4, 2.4, "Vh\n[k, n]", fc=LIGHT, fs=12)
ax.text(0.2, -0.6, "Here m > n, so k = n. Keeping the first r columns of U, values of S and rows of Vh", fontsize=10.5, color=MUTED)
ax.text(0.2, -1.1, "gives the closest rank-r matrix to M.", fontsize=10.5, color=MUTED)
ax2 = fig.add_axes([0.66, 0.16, 0.32, 0.72])
ax2.bar(range(1, 16), s[:15], color=[ACCENT] * 3 + [LINE] * 12)
ax2.set_title("singular values of a 40 by 30 matrix\nthat is rank 3 plus small noise", fontsize=11)
ax2.set_xticks([1, 3, 5, 7, 9, 11, 13, 15]); ax2.set_xlabel("index, largest first"); ax2.spines[["top", "right"]].set_visible(False)
save(fig)
