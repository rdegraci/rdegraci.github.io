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

Pd = np.array([0.7, 0.2, 0.1]); Qd = np.array([0.5, 0.3, 0.2])
terms = Pd * np.log(Pd / Qd)
fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.2))
x = np.arange(3); w = 0.36
ax = axes[0]
ax.bar(x - w / 2, Pd, w, label="P (base)", color=ACCENT)
ax.bar(x + w / 2, Qd, w, label="Q (edited)", color=SAND, edgecolor=MUTED)
for i in range(3):
    ax.text(i - w / 2, Pd[i] + 0.015, f"{Pd[i]:g}", ha="center", fontsize=10)
    ax.text(i + w / 2, Qd[i] + 0.015, f"{Qd[i]:g}", ha="center", fontsize=10)
ax.set_xticks(x, ["outcome 1", "outcome 2", "outcome 3"]); ax.set_ylim(0, 0.85); ax.legend(frameon=False)
ax.set_title("two distributions over three outcomes", fontsize=12)
ax = axes[1]
cols = [ACCENT if t > 0 else "#c98a6b" for t in terms]
ax.bar(x, terms, 0.5, color=cols)
ax.axhline(0, color=MUTED, lw=0.8)
for i, t in enumerate(terms):
    ax.text(i, t + (0.008 if t > 0 else -0.02), f"{t:+.4f}", ha="center", fontsize=10.5)
ax.set_xticks(x, ["outcome 1", "outcome 2", "outcome 3"]); ax.set_ylim(-0.12, 0.3)
ax.set_title(f"terms P ln(P/Q): sum KL(P||Q) = {terms.sum():.4f} nats", fontsize=12)
ax.text(1.5, 0.17, f"the other order, KL(Q||P), is {(Qd * np.log(Qd / Pd)).sum():.4f} nats", ha="center", fontsize=10.5, color=MUTED)
for a in axes: a.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
save(fig)
