"""Rendert alle Grafiken der Editorial-Präsentation (Creme, Terrakotta, Tinte).
Alle Zahlen: Docs/Gesamtuebersicht_Parts.md (Parts 2-7) und Docs/Part8_Retrospektive_Evaluation.md /
results/files/part8_decisions.json (Part 8). Aufruf: python charts.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent / "grafiken"
CREAM, INK, TERRA, MUTED, SAND = "#F5F0E6", "#1C1B19", "#B5532F", "#A39B8B", "#D8D0BE"
plt.rcParams.update({
    "font.family": ["Carlito", "DejaVu Sans"], "font.size": 13, "text.color": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.facecolor": CREAM, "figure.facecolor": CREAM, "savefig.facecolor": CREAM,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.edgecolor": SAND, "ytick.left": False,
})
SIZE = (6.4, 3.85)


def de(x, d=3):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def save(fig, name):
    fig.tight_layout(pad=0.4)
    fig.savefig(OUT / f"{name}.png", dpi=220)
    plt.close(fig)


def hbar(name, labels, vals, hi, xlabel, d=3, xmax=None):
    fig, ax = plt.subplots(figsize=SIZE)
    cols = [TERRA if i in hi else INK for i in range(len(vals))]
    ax.barh(labels[::-1], vals[::-1], color=cols[::-1], height=0.6)
    for i, v in enumerate(vals[::-1]):
        ax.text(v, i, "  " + de(v, d), va="center", fontsize=13, weight="bold")
    ax.set_xlabel(xlabel, color=MUTED, fontsize=12)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    if xmax:
        ax.set_xlim(0, xmax)
    save(fig, name)


def line(name, xs, ys, pick, xlabel, ylabel, band=None, ylim=None):
    fig, ax = plt.subplots(figsize=SIZE)
    if band:
        ax.axhspan(ys[0] - band, ys[0] + band, color=SAND, alpha=0.7, label="Seed-Rauschen um Standard", lw=0)
    ax.plot(xs, ys, "-o", color=INK, lw=2.2, ms=7)
    ax.plot([xs[pick]], [ys[pick]], "o", color=TERRA, ms=14, zorder=5, label="gewählt")
    for x, y in zip(xs, ys):
        ax.annotate(de(y), (x, y), textcoords="offset points", xytext=(0, 11), ha="center", fontsize=12)
    ax.legend(frameon=False, loc="lower right", fontsize=11)
    ax.set_xlabel(xlabel, color=MUTED, fontsize=12)
    ax.set_ylabel(ylabel, color=MUTED, fontsize=12)
    ax.spines["left"].set_visible(True)
    ax.yaxis.set_tick_params(left=True)
    if ylim:
        ax.set_ylim(*ylim)
    save(fig, name)


def two_bars(name, cats, a, b, la, lb, ylim, fmt=3, hi_b=None):
    fig, ax = plt.subplots(figsize=SIZE)
    x = range(len(cats)); w = 0.38
    ax.bar([i - w / 2 for i in x], a, w, color=SAND, label=la)
    ax.bar([i + w / 2 for i in x], b, w, color=[TERRA if i == hi_b else INK for i in x], label=lb)
    for i in x:
        ax.text(i - w / 2, a[i] + ylim[1] * 0.012, de(a[i], fmt), ha="center", fontsize=11, color=MUTED)
        ax.text(i + w / 2, b[i] + ylim[1] * 0.012, de(b[i], fmt), ha="center", fontsize=12, weight="bold")
    ax.set_xticks(list(x)); ax.set_xticklabels(cats, fontsize=11)
    ax.set_ylim(*ylim); ax.set_yticks([])
    ax.legend(frameon=False, loc="upper right", fontsize=11)
    save(fig, name)


# Part 2 (Gesamtübersicht Abschn. 2)
hbar("G1", ["Rohdaten", "nach Filter/Duplikaten", "ohne Mehrfach-Labels"], [24985, 17920, 16906], {2}, "Anzahl Texte", 0, 31500)
hbar("G2", ["roh", "ohne Satzzeichen", "ohne Zahlen", "ohne Stoppwörter"], [549143, 476547, 447792, 233639], {3}, "Tokens, NLTK-Kette (Stichprobe 1 000 Texte)", 0, 720000)
# Part 3
hbar("G3", ["Unigram MLE", "Bigram Add-1", "Bigram Add-0,01", "Bigram interpoliert"], [720.9, 966.6, 220.6, 156.9], {3}, "Perplexität Test (kleiner = besser)", 1, 1250)
# Part 4
hbar("G4", ["Log + Laplace (gewählt)", "Produkt statt Log", "ohne Glättung"], [0.245, 0.183, 0.090], {0}, "Makro-F1 Validierung", 3, 0.32)
# Part 5/6 Testvergleich (ohne Part 8)
two_bars("G5", ["immer\ncited", "Naive\nBayes", "Netz binär\n128/64/128", "Netz binär\n128/64", "Netz\nword2vec"],
         [0.447, 0.312, 0.406, 0.433, 0.383], [0.088, 0.223, 0.277, 0.295, 0.259], "Accuracy", "Makro-F1", (0, 0.55), 3, 3)
line("G6", ["0,0001", "0,01", "0,1", "1,0"], [0.278, 0.282, 0.296, 0.300], 3, "alpha (L2-Regularisierung)", "Makro-F1 Val", band=0.0145, ylim=(0.25, 0.325))
line("G7", ["0,0001", "0,01", "0,1", "1,0"], [0.260, 0.259, 0.251, 0.090], 0, "alpha (L2-Regularisierung)", "Makro-F1 Val", ylim=(0, 0.33))
line("G8", ["2", "3", "5", "7", "10", "15", "20", "30"], [0.354, 0.395, 0.401, 0.437, 0.465, 0.481, 0.487, 0.492], 5, "Anzahl Topics K", "Kohärenz c_v", ylim=(0.3, 0.53))
two_bars("G10", ["Netz binär (Part 5)", "Netz word2vec (Part 6)"], [0.998, 0.97], [0.41, 0.383], "Train-Accuracy", "Test-Accuracy", (0, 1.25), 3)
# Part 7 Topics
t = ["Insolvenz", "Migration", "Beweisprivileg", "Native Title", "Steuer", "Rechtsmittel", "Marken/Patent", "Prozesswörter", "Strafzahlung/Konkurs", "Vertragsauslegung"]
v = [0.662, 0.604, 0.573, 0.571, 0.566, 0.555, 0.503, 0.41, 0.40, 0.35]
fig, ax = plt.subplots(figsize=SIZE)
ax.barh(t[::-1], v[::-1], color=[SAND if y < 0.45 else INK for y in v[::-1]], height=0.62)
for i, y in enumerate(v[::-1]):
    ax.text(y, i, "  " + de(y, 3 if y >= 0.45 else 2), va="center", fontsize=12)
ax.set_xlim(0, 0.8); ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
ax.set_xlabel("c_v je Topic (K = 15, hell = schwach)", color=MUTED, fontsize=12)
save(fig, "G9")
# Part 8: Leakage (E1.4, part8_decisions.json leakage.cv_*)
fig, ax = plt.subplots(figsize=SIZE)
labs = ["zufällig gemischt\n(Part-4-Split)", "nach Urteil gruppiert\n(Blöcke à 100)"]
vals = [0.306, 0.194]
ax.bar(labs, vals, color=[INK, TERRA], width=0.5)
for i, y in enumerate(vals):
    ax.text(i, y + 0.008, de(y), ha="center", fontsize=20, weight="bold", family="Caladea")
ax.annotate("", xy=(1, 0.255), xytext=(0, 0.255), arrowprops=dict(arrowstyle="-|>", color=MUTED))
ax.text(0.5, 0.262, "−0,112", ha="center", fontsize=13, color=MUTED)
ax.set_ylim(0, 0.37); ax.set_yticks([])
ax.set_ylabel("Makro-F1, 5-fache CV (gleiche Pipeline)", color=MUTED, fontsize=12)
save(fig, "P1")
# Part 8: Testvergleich inkl. A-FINAL (Docs Part 8, 12.1)
hbar("P2", ["immer cited", "Naive Bayes (Part 4)", "Netz word2vec (Part 6)", "Netz 128/64/128 (Part 5)", "Netz 128/64 (Part 5)", "LogReg, 1–3-Gramme (Part 8)"],
     [0.088, 0.223, 0.259, 0.277, 0.295, 0.353], {5}, "Test-Makro-F1 (Part-4-Testmenge, retrospektiv)", 3, 0.43)
