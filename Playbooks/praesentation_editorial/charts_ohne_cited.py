"""Grafiken „mit gegen ohne cited“ im Stil von charts.py (Creme, Terrakotta, Tinte).
Alle Zahlen: results/files/ohne_cited_kennzahlen.json (Nachrechnung_ohne_cited.ipynb). Aufruf: python charts_ohne_cited.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from charts import INK, TERRA, MUTED, SAND, SIZE, de, save   # Stil und Helfer (charts.py rendert beim Import seine Grafiken neu)

K = json.loads((Path(__file__).parents[2] / "results/files/ohne_cited_kennzahlen.json").read_text(encoding="utf-8"))
MIT, OHNE = "mit cited (7 Klassen)", "ohne cited (6 Klassen)"


def pair(name, cats, a, b, ylim, ylabel):
    fig, ax = plt.subplots(figsize=SIZE)
    x = range(len(cats)); w = 0.38
    ax.bar([i - w / 2 for i in x], a, w, color=SAND, label=MIT)
    ax.bar([i + w / 2 for i in x], b, w, color=TERRA, label=OHNE)
    for i in x:
        ax.text(i - w / 2, a[i] + ylim[1] * 0.012, de(a[i]), ha="center", fontsize=11, color=MUTED)
        ax.text(i + w / 2, b[i] + ylim[1] * 0.012, de(b[i]), ha="center", fontsize=12, weight="bold")
    ax.set_xticks(list(x)); ax.set_xticklabels(cats, fontsize=11)
    ax.set_ylim(*ylim); ax.set_yticks([])
    ax.set_ylabel(ylabel, color=MUTED, fontsize=12)
    ax.legend(frameon=False, loc="upper left", fontsize=11)
    save(fig, name)


def two_lines(name, xs, a, b, pick_a, pick_b, ylabel, ylim, band_a=None, band_b=None, loc="lower left"):
    fig, ax = plt.subplots(figsize=SIZE)
    for ys, col, lab, pick, band, dy in ((a, MUTED, MIT, pick_a, band_a, -16), (b, TERRA, OHNE, pick_b, band_b, 9)):
        if band:
            ax.axhspan(ys[pick] - band, ys[pick] + band, color=col, alpha=0.15, lw=0)
        ax.plot(xs, ys, "-o", color=col, lw=2.2, ms=6, label=lab)
        ax.plot([xs[pick]], [ys[pick]], "o", color=col, ms=14, zorder=5, mfc="none", mew=2.2)
        for x, y in zip(xs, ys):
            ax.annotate(de(y), (x, y), textcoords="offset points", xytext=(0, dy), ha="center", fontsize=11, color=col)
    ax.legend(frameon=False, loc=loc, fontsize=11)
    ax.set_xlabel("alpha (L2-Regularisierung), Ring = gewählt" + (", Band = Rauschen" if band_a else ""), color=MUTED, fontsize=12)
    ax.set_ylabel(ylabel, color=MUTED, fontsize=12)
    ax.spines["left"].set_visible(True); ax.yaxis.set_tick_params(left=True)
    ax.set_ylim(*ylim)
    save(fig, name)


nb, net, w2v, p8, sp = K["naive_bayes"], K["netz_binaer"], K["word2vec"], K["part8_logreg"], K["split"]
base = K["daten"]["baseline"]
pair("O1_split", ["zufällig gemischt\n(Part-4-Split)", "nach Urteil gruppiert\n(Blöcke à 100)"],
     [sp["mit"]["zufaellig"], sp["mit"]["gruppiert"]], [sp["ohne"]["zufaellig"], sp["ohne"]["gruppiert"]], (0, 0.5), "Makro-F1, 5-fache CV")
pair("O2_ngramme", ["binär Top-1000\n(Val)", "1–3-Gramme\n(Val)", "1–3-Gramme\n(Test)"],
     [p8["mit"]["val_r0"], p8["mit"]["val_final"], 0.353], [p8["ohne"]["val_r0"], p8["ohne"]["val_final"], p8["ohne"]["test"]["A-FINAL"]["macro_f1"]],
     (0, 0.56), "Makro-F1, logistische Regression")
xs = ["0,0001", "0,01", "0,1", "1,0"]
am = [net["alpha_val_mit"][f"alpha={a}"] for a in ("0.0001", "0.01", "0.1", "1")]
ao = [net["alpha_val"][a] for a in ("0.0001", "0.01", "0.1", "1.0")]
two_lines("O3_alpha_netz", xs, am, ao, 3, 3, "Makro-F1 Val", (0.22, 0.40), net["rauschpegel_val_mit"], net["rauschpegel_val"], "lower right")
fig, ax = plt.subplots(figsize=SIZE)
cats = ["Netz binär\nmit cited", "Netz binär\nohne cited", "word2vec\nmit cited", "word2vec\nohne cited"]
tr_ = [net["mit"]["train_acc"], net["train_acc"], 0.969, w2v["ohne"]["train_acc"]]
te_ = [net["mit"]["test_acc"], net["test_acc"], 0.383, w2v["ohne"]["test_acc"]]
x = range(4); w = 0.38
ax.bar([i - w / 2 for i in x], tr_, w, color=SAND, label="Train-Accuracy"); ax.bar([i + w / 2 for i in x], te_, w, color=INK, label="Test-Accuracy")
for i in x:
    ax.text(i - w / 2, tr_[i] + 0.015, de(tr_[i]), ha="center", fontsize=10, color=MUTED)
    ax.text(i + w / 2, te_[i] + 0.015, de(te_[i]), ha="center", fontsize=11, weight="bold")
ax.set_xticks(list(x)); ax.set_xticklabels(cats, fontsize=10); ax.set_ylim(0, 1.25); ax.set_yticks([])
ax.legend(frameon=False, loc="upper right", fontsize=11); save(fig, "O4_ueberanpassung")
pair("O5_vergleich", ["immer\nMehrheit", "Naive\nBayes", "Netz binär\n128/64/128", "Netz binär\n128/64", "Netz\nword2vec"],
     [base["mit"]["test"]["macro_f1"], nb["mit"]["test_macro_f1"], net["mit"]["test_macro_f1"], 0.295, w2v["mit"]["test_macro_f1"]],
     [base["ohne"]["test"]["macro_f1"], nb["ohne"]["test_macro_f1"], net["test_macro_f1"], net["klein_128_64_test_macro_f1"], w2v["ohne"]["test_macro_f1"]],
     (0, 0.45), "Test-Makro-F1")
wm = [w2v["mit"]["alpha"][a]["val_macro_f1"] for a in ("0.0001", "0.01", "0.1", "1.0")]
wo = [w2v["ohne"]["alpha"][a]["val_macro_f1"] for a in ("0.0001", "0.01", "0.1", "1.0")]
two_lines("O6_alpha_word2vec", xs, wm, wo, 0, 2, "Makro-F1 Val", (0, 0.42))
