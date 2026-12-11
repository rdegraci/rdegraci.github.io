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

rng = np.random.default_rng(3)
fig, ax = plt.subplots(figsize=(11, 5.0))
ax.set_xlim(-0.5, 17); ax.set_ylim(-1.4, 7.2); ax.axis("off")
ax.text(0, 6.8, "W_E : [d_vocab, d_model]", fontsize=12, weight="bold")
rows = ["0  <bos>", "1  .", "2  Alice", "3  Bob", "...", "28  lives", "...", "49  cards"]
for r, label in enumerate(rows):
    y = 5.6 - r * 0.72
    ax.text(2.0, y + 0.33, label, ha="right", va="center", fontsize=10.5, color=MUTED)
    for c in range(8):
        hl = label.startswith("2 ")
        fc = LIGHT if hl else ("white" if label == "..." else SAND)
        box(ax, 2.2 + c * 0.6, y, 0.6, 0.66, "" if label != "..." else "", fc=fc, ec="white" if label == "..." else LINE, lw=0.8)
ax.text(2.2 + 2.4, 6.35, "64 columns in the facts model (8 drawn)", ha="center", fontsize=9.5, color=MUTED)
arrow(ax, (7.3, 4.47), (9.2, 4.47), color=ACCENT, lw=2)
ax.text(8.25, 4.75, "row 2", ha="center", fontsize=10.5, color=ACCENT)
ax.text(9.4, 5.4, "embedding of Alice, a vector of length d_model", fontsize=11)
v = rng.normal(0, 1, 8)
for c in range(8):
    box(ax, 9.4 + c * 0.85, 4.1, 0.85, 0.72, f"{v[c]:.1f}", fc=LIGHT, fs=9.5)
ax.text(9.4, 3.3, "Looking up token id 2 is indexing row 2, as in", fontsize=10.5, color=MUTED)
ax.text(9.4, 2.8, 'p["embed.W_E"][tokens] in forward().', fontsize=10.5, color=MUTED)
ax.text(9.4, 1.9, "The vector then has W_pos[p] added for its position,", fontsize=10.5, color=MUTED)
ax.text(9.4, 1.4, "and at the end W_U : [d_model, d_vocab] maps the final", fontsize=10.5, color=MUTED)
ax.text(9.4, 0.9, "vector back to one score per token.", fontsize=10.5, color=MUTED)
ax.text(0, -0.9, "The values in the drawn vector are placeholders and do not come from a trained model.", fontsize=10, color=MUTED)
save(fig)
