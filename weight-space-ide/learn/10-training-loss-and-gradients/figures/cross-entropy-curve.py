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

p = np.linspace(0.005, 1, 400)
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(p, -np.log(p), color=ACCENT, lw=2.2)
for pv in (0.659, 0.01):
    ax.plot([pv], [-np.log(pv)], "o", color=INK)
ax.annotate("p = 0.659, loss = 0.417", (0.659, 0.417), (0.62, 1.6), fontsize=11, arrowprops=dict(arrowstyle="-", color=MUTED))
ax.annotate("p = 0.01, loss = 4.6", (0.01, 4.605), (0.12, 4.4), fontsize=11, arrowprops=dict(arrowstyle="-", color=MUTED))
ax.set_xlabel("probability the model gave to the token that came next")
ax.set_ylabel("cross-entropy loss, -ln p")
ax.set_ylim(0, 5.4); ax.set_xlim(0, 1.02)
ax.spines[["top", "right"]].set_visible(False)
save(fig)
