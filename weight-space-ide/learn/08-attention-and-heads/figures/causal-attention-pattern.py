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

toks = ["<bos>", "Alice", "lives", "in", "Paris", "."]
rng = np.random.default_rng(7)
S = rng.normal(0, 1.2, (6, 6))
S[np.arange(6), np.maximum(np.arange(6) - 1, 0)] += 3.0  # a previous-token head, for illustration
mask = np.triu(np.ones((6, 6), bool), 1)
S[mask] = -np.inf
P = np.exp(S - S.max(1, keepdims=True)); P /= P.sum(1, keepdims=True)
fig, ax = plt.subplots(figsize=(7.2, 6.0))
show = np.where(mask, np.nan, P)
from matplotlib.colors import LinearSegmentedColormap
cm = LinearSegmentedColormap.from_list("t", ["#ffffff", ACCENT])
cm.set_bad("#e8e4dc")
im = ax.imshow(show, cmap=cm, vmin=0, vmax=1)
for i in range(6):
    for j in range(6):
        if mask[i, j]:
            ax.text(j, i, "-inf", ha="center", va="center", fontsize=9, color=MUTED)
        else:
            ax.text(j, i, f"{P[i, j]:.2f}", ha="center", va="center", fontsize=10, color="white" if P[i, j] > 0.55 else INK)
ax.set_xticks(range(6), toks); ax.set_yticks(range(6), toks)
ax.set_xlabel("key position j (attended to)"); ax.set_ylabel("query position i (attending)")
ax.text(0.0, -0.17, "The attention weights shown are illustrative values and do not come from a trained model.",
        transform=ax.transAxes, fontsize=10, color=MUTED)
ax.set_title("attention pattern of one head, each row sums to 1", fontsize=12)
fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
save(fig)
