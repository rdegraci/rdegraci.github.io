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

logits = np.array([2.0, 1.0, 0.1])
def softmax(z):
    e = np.exp(z - z.max()); return e / e.sum()
fig, axes = plt.subplots(1, 4, figsize=(12, 3.8), gridspec_kw={"width_ratios": [1, 1, 1, 1]})
ax = axes[0]
ax.bar(["A", "B", "C"], logits, color=SAND, edgecolor=MUTED)
ax.set_title("logits", fontsize=12)
for i, v in enumerate(logits): ax.text(i, v + 0.05, f"{v:g}", ha="center", fontsize=10.5)
ax.set_ylim(0, 2.5)
for ax, T in zip(axes[1:], [0.5, 1.0, 2.0]):
    pr = softmax(logits / T)
    ax.bar(["A", "B", "C"], pr, color=LIGHT if T != 1.0 else "#b8dcdc", edgecolor=ACCENT)
    for i, v in enumerate(pr): ax.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=10.5)
    ax.set_ylim(0, 1.0)
    ax.set_title(f"softmax, temperature {T:g}", fontsize=12)
for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
save(fig)
