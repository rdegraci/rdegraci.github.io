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

names = ["Alice", "Bob", "Carol", "David", "Emma", "Frank", "Grace", "Henry", "Iris", "Jack", "Kate", "Liam",
         "Mia", "Noah", "Olivia", "Paul", "Quinn", "Rosa", "Sam", "Tara", "Uma", "Victor", "Wendy", "Yusuf"]
relations = {"lives in": ["Paris", "Rome", "Tokyo", "Cairo", "Lima", "Oslo", "Delhi", "Perth"],
             "likes": ["tea", "coffee", "juice", "milk", "soda", "water"],
             "plays": ["chess", "tennis", "piano", "guitar", "golf", "cards"]}
# the same construction as build_facts in wsp/zoo.py
vocab = ["<bos>", "."] + names + sorted({w for r in relations for w in r.split()}) + [o for objs in relations.values() for o in objs]
assert len(vocab) == 50
words = ["<bos>", "Alice", "lives", "in", "Paris", "."]
ids = [vocab.index(w) for w in words]
fig, ax = plt.subplots(figsize=(11, 3.9))
ax.set_xlim(-2.6, 13.3); ax.set_ylim(-1.3, 3.7); ax.axis("off")
ax.text(0, 3.3, 'text:  "Alice lives in Paris ."  (word mode, with the <bos> that starts every training sequence)', fontsize=11.5)
for k, (w, i) in enumerate(zip(words, ids)):
    x = k * 2.2
    box(ax, x, 1.7, 2.0, 0.9, w, fc=SAND, fs=12)
    arrow(ax, (x + 1.0, 1.65), (x + 1.0, 0.95))
    box(ax, x, 0.0, 2.0, 0.9, str(i), fc=LIGHT, fs=13, weight="bold")
ax.text(-0.3, 2.15, "tokens", fontsize=11, color=MUTED, ha="right", va="center")
ax.text(-0.3, 0.45, "token ids", fontsize=11, color=MUTED, ha="right", va="center")
ax.text(0, -0.8, "The ids are indexes into the facts model's vocabulary of 50 symbols, built in build_facts in wsp/zoo.py.", fontsize=10.5, color=MUTED)
save(fig)
