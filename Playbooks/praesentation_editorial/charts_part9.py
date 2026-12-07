"""Grafiken zur gruppierten Basis (Part 9) im Stil von charts.py.
Zahlen: results/part9/ergebnisse_gesamt.csv, diagnose_ohne_cited_gruppiert.csv. Aufruf: python charts_part9.py"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from charts import INK, TERRA, MUTED, SAND, SIZE, de, save

R = Path(__file__).parents[2] / "results/part9"
g = pd.read_csv(R / "ergebnisse_gesamt.csv").set_index("modell")
o = pd.read_csv(R / "diagnose_ohne_cited_gruppiert.csv").groupby("modell").mean(numeric_only=True)

# Q1: alle 9 Modelle gruppiert (Mittel ± Std über 5 Folds)
g = g.sort_values("macro_f1")
fig, ax = plt.subplots(figsize=SIZE)
y = range(len(g))
cols = [TERRA if m == "A-FINAL" else (MUTED if m == "Mehrheit" else SAND) for m in g.index]
ax.barh(list(y), g["macro_f1"], xerr=g["f1_std"], color=cols, ecolor=INK, capsize=3)
for i, (v, s) in enumerate(zip(g["macro_f1"], g["f1_std"])):
    ax.text(v + s + 0.004, i, de(v), va="center", fontsize=11, weight="bold" if g.index[i] == "A-FINAL" else None)
ax.set_yticks(list(y)); ax.set_yticklabels(g.index, fontsize=10); ax.set_xticks([])
ax.set_xlim(0, 0.29); ax.set_xlabel("Makro-F1, GroupKFold(5), 7 Klassen, Mittel ± Std", color=MUTED, fontsize=12)
save(fig, "Q1_gruppiert_alle")

# Q2: mit gegen ohne cited, gruppiert
ms = ["Mehrheit", "Naive Bayes (P4)", "R0 LogReg binär Top-1000", "A-FINAL"]
cats = ["immer\nMehrheit", "Naive\nBayes", "R0 LogReg\nbinär Top-1000", "A-FINAL\n1–3-Gramme"]
a = [pd.read_csv(R / "ergebnisse_gesamt.csv").set_index("modell").loc[m, "macro_f1"] for m in ms]
b = [o.loc[m, "macro_f1"] for m in ms]
fig, ax = plt.subplots(figsize=SIZE)
x = range(4); w = 0.38
ax.bar([i - w / 2 for i in x], a, w, color=SAND, label="mit cited (7 Klassen)")
ax.bar([i + w / 2 for i in x], b, w, color=TERRA, label="ohne cited (6 Klassen)")
for i in x:
    ax.text(i - w / 2, a[i] + 0.004, de(a[i]), ha="center", fontsize=11, color=MUTED)
    ax.text(i + w / 2, b[i] + 0.004, de(b[i]), ha="center", fontsize=12, weight="bold")
ax.set_xticks(list(x)); ax.set_xticklabels(cats, fontsize=11); ax.set_ylim(0, 0.34); ax.set_yticks([])
ax.set_ylabel("Makro-F1, gruppierte 5-fache CV", color=MUTED, fontsize=12)
ax.legend(frameon=False, loc="upper left", fontsize=11)
save(fig, "Q2_mit_ohne_gruppiert")
print([round(v, 3) for v in a], [round(v, 3) for v in b])

# Q3: Paarvergleiche mit 95-%-Intervall (Cluster-Bootstrap), Kriterium Δ ≥ 0,015
p = pd.read_csv(R / "paarvergleiche.csv").iloc[::-1].reset_index(drop=True)
kurz = {"A-FINAL": "A-FINAL", "R0 LogReg binär Top-1000": "R0", "Netz binär 128/64/128 (P5)": "Netz 128/64/128",
        "Naive Bayes (P4)": "Naive Bayes", "LogReg TF-IDF 1–3-Gramme": "TF-IDF 1–3", "Netz binär 128/64 (P5)": "Netz 128/64",
        "Netz w2v standardisiert (P8)": "w2v std.", "Netz w2v roh (P6)": "w2v roh"}
fig, ax = plt.subplots(figsize=SIZE)
for i, r in p.iterrows():
    c = TERRA if r.hilfreich_nach_P8_kriterium else MUTED
    ax.plot([r.ci_lo, r.ci_hi], [i, i], color=c, lw=3)
    ax.plot(r.delta_gepoolt, i, "o", color=c, ms=8)
    ax.text(0.068, i, f"{int(r.folds_positiv)}/5", va="center", fontsize=10, color=c)
ax.axvline(0, color=INK, lw=1); ax.axvline(0.015, color=MUTED, lw=1, ls="--")
ax.set_yticks(range(len(p))); ax.set_yticklabels([f"{kurz[a]} vs. {kurz[b]}" for a, b in zip(p.neu, p.gegen)], fontsize=9)
ax.set_xlim(-0.045, 0.075); ax.spines["bottom"].set_visible(True)
ax.set_xlabel("Δ Makro-F1, 95-%-Intervall; Strich = 0,015; rechts: Folds besser", color=MUTED, fontsize=11)
save(fig, "Q3_paarvergleiche")
