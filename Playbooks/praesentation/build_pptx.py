"""Baut results/Abschlusspraesentation_1F.pptx aus stufe3_slides.json.
Alle Zahlen stammen aus Docs/Gesamtuebersicht_Parts.md (Abschnitt in Klammern).
Aufruf: python playbooks/praesentation/build_pptx.py [slides.json]
"""
import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt

HERE = Path(__file__).parent
ROOT = HERE.parents[1]
FIG = HERE / "grafiken"
BLUE, ORANGE, GREY = "#1F3A5F", "#D9822B", "#9AA5B1"
plt.rcParams.update({"font.size": 15, "axes.spines.top": False, "axes.spines.right": False})


def de(x, d=3):
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / f"{name}.png", dpi=200)
    plt.close(fig)


def hbar(name, labels, vals, hi, xlabel, d=3, xmax=None):
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.barh(labels[::-1], vals[::-1], color=[ORANGE if i in hi else BLUE for i in range(len(vals))][::-1])
    for i, v in enumerate(vals[::-1]):
        ax.text(v, i, " " + de(v, d), va="center", fontsize=14)
    ax.set_xlabel(xlabel)
    if xmax:
        ax.set_xlim(0, xmax)
    ax.xaxis.set_major_locator(plt.MaxNLocator(4))
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: de(v, d if d > 1 else 0)))
    save(fig, name)


def line(name, xs, ys, pick, xlabel, ylabel, band=None, ylim=None):
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.plot(xs, ys, "-o", color=BLUE, lw=2.5, ms=8)
    ax.plot([xs[pick]], [ys[pick]], "o", color=ORANGE, ms=15, zorder=5, label="gewählt")
    if band:
        ax.axhspan(ys[0] - band, ys[0] + band, color=GREY, alpha=0.25, label="Seed-Rauschen um Standard")
    ax.legend(frameon=False, loc="lower right", fontsize=12)
    for x, y in zip(xs, ys):
        ax.annotate(de(y), (x, y), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=12)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if ylim:
        ax.set_ylim(*ylim)
    save(fig, name)


def charts():
    FIG.mkdir(exist_ok=True)
    # G1 (Abschn. 2 A4, 4 P2, 10)
    hbar("G1", ["Rohdaten", "nach Filter/Duplikaten", "ohne Label-Widersprüche"],
         [24985, 17920, 16906], {2}, "Anzahl Texte", d=0, xmax=31000)
    # G2 (part2_decisions.json sample.nltk, Stichprobe 1 000 Texte; nur die NLTK-Kette, spaCy steht im Folientext)
    hbar("G2", ["roh", "ohne Satzzeichen", "ohne Zahlen", "ohne Stoppwörter"],
         [549143, 476547, 447792, 233639], {3}, "Tokens, NLTK-Kette (Stichprobe 1 000 Texte)", d=0, xmax=700000)
    # G3 (part3_decisions.json ppl, Variante mit Satzmarkern; Bigram MLE = unendlich, nicht darstellbar)
    hbar("G3", ["Unigram MLE", "Bigram Add-1", "Bigram Add-0,01", "Bigram interpoliert"],
         [720.9, 966.6, 220.6, 156.9], {3}, "Perplexität Test (kleiner = besser)", d=1, xmax=1180)
    # G4 (Abschn. 4 P8/P9, Makro-F1 Validierung)
    hbar("G4", ["Log + Laplace (gewählt)", "Produkt statt Log", "ohne Glättung"],
         [0.245, 0.183, 0.090], {0}, "Makro-F1 Validierung", xmax=0.31)
    # G5 (Abschn. 8, Test, 7 Klassen)
    names = ["immer\n'cited'", "Naive\nBayes", "Netz binär\n128/64/128", "Netz binär\n128/64", "Netz\nword2vec"]
    acc = [0.447, 0.312, 0.406, 0.433, 0.383]
    f1 = [0.088, 0.223, 0.277, 0.295, 0.259]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    x = range(len(names))
    w = 0.38
    ax.bar([i - w / 2 for i in x], acc, w, color=GREY, label="Accuracy")
    ax.bar([i + w / 2 for i in x], f1, w, color=[ORANGE if i == 3 else BLUE for i in x], label="Makro-F1")
    for i in x:
        ax.text(i - w / 2, acc[i] + 0.006, de(acc[i]), ha="center", fontsize=11)
        ax.text(i + w / 2, f1[i] + 0.006, de(f1[i]), ha="center", fontsize=12, weight="bold")
    ax.set_xticks(list(x))
    ax.set_xticklabels(names, fontsize=12)
    ax.set_ylim(0, 0.53)
    ax.legend(frameon=False, loc="upper right")
    ax.set_ylabel("Testmenge")
    save(fig, "G5")
    # G6 (Abschn. 5 V8; Rauschpegel Std 0,0145)
    line("G6", ["0,0001", "0,01", "0,1", "1,0"], [0.278, 0.282, 0.296, 0.300], 3,
         "alpha (L2-Regularisierung)", "Makro-F1 Val", band=0.0145, ylim=(0.25, 0.32))
    # G7 (Abschn. 6 V6)
    line("G7", ["0,0001", "0,01", "0,1", "1,0"], [0.260, 0.259, 0.251, 0.090], 0,
         "alpha (L2-Regularisierung)", "Makro-F1 Val", ylim=(0, 0.32))
    # G8 (Abschn. 7 V8)
    line("G8", ["2", "3", "5", "7", "10", "15", "20", "30"],
         [0.354, 0.395, 0.401, 0.437, 0.465, 0.481, 0.487, 0.492], 5,
         "Anzahl Topics K", "Kohärenz c_v", ylim=(0.3, 0.53))
    # G10 (Abschn. 5 Test-Ergebnis: Train 0,998 gegen Test 0,41; Abschn. 6: Train 0,97, Test 0,383)
    fig, ax = plt.subplots(figsize=(8, 4.6))
    xs = ["Netz binär (Part 5)", "Netz word2vec (Part 6)"]
    tr, te = [0.998, 0.97], [0.41, 0.383]
    ax.bar([0 - 0.2, 1 - 0.2], tr, 0.4, color=GREY, label="Train-Accuracy")
    ax.bar([0 + 0.2, 1 + 0.2], te, 0.4, color=BLUE, label="Test-Accuracy")
    for i in range(2):
        ax.text(i - 0.2, tr[i] + 0.02, de(tr[i], 3 if i == 0 else 2), ha="center", fontsize=13)
        ax.text(i + 0.2, te[i] + 0.02, de(te[i], 2 if i == 0 else 3), ha="center", fontsize=13)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(xs)
    ax.set_ylim(0, 1.3)
    ax.legend(frameon=False, loc="upper right")
    save(fig, "G10")
    # G9 (Abschn. 7, Haupt-Notebook, K = 15)
    t = ["Insolvenz", "Migration", "Beweisprivileg", "Native Title", "Steuer", "Rechtsmittel",
         "Marken/Patent", "Prozesswörter", "Strafzahlung/Konkurs", "Vertragsauslegung"]
    v = [0.662, 0.604, 0.573, 0.571, 0.566, 0.555, 0.503, 0.41, 0.40, 0.35]
    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.barh(t[::-1], v[::-1], color=[GREY if y < 0.45 else BLUE for y in v[::-1]])
    for i, y in enumerate(v[::-1]):
        ax.text(y, i, " " + de(y, 2 if y < 0.45 else 3), va="center", fontsize=12)
    ax.set_xlabel("c_v je Topic (K = 15, grau = schwach)")
    ax.set_xlim(0, 0.8)
    ax.tick_params(axis="y", labelsize=13)
    save(fig, "G9")


def rgb(h):
    return RGBColor.from_string(h[1:])


def words(s):
    return len(re.findall(r"\S+", s))


def check(slides):
    errs = []
    for s in slides:
        if s["nr"] == 1:
            continue
        b = s.get("bullets", [])
        if len(b) > 4:
            errs.append(f"Folie {s['nr']}: {len(b)} Stichpunkte")
        errs += [f"Folie {s['nr']}: Stichpunkt mit {words(x)} Wörtern" for x in b if words(x) > 12]
        if sum(map(words, b)) > 45:
            errs.append(f"Folie {s['nr']}: {sum(map(words, b))} Wörter")
        if words(s["title"]) > 12:
            errs.append(f"Folie {s['nr']}: Titel mit {words(s['title'])} Wörtern")
    return errs


def build(slides):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for s in slides:
        sl = prs.slides.add_slide(prs.slide_layouts[6])
        cover = s["nr"] == 1
        bar = sl.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height if cover else Inches(0.15))
        bar.fill.solid()
        bar.fill.fore_color.rgb = rgb(BLUE)
        bar.line.fill.background()
        tf = sl.shapes.add_textbox(Inches(0.6), Inches(1.8 if cover else 0.35), Inches(12.1), Inches(1.4)).text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = s["title"]
        p.font.bold = True
        p.font.size = Pt(40 if cover else 30)
        p.font.color.rgb = rgb("#FFFFFF" if cover else BLUE)
        if s.get("chart"):
            sl.shapes.add_picture(str(FIG / f"{s['chart']}.png"), Inches(5.7), Inches(1.8), width=Inches(7.2))
            box = (Inches(0.6), Inches(1.9), Inches(4.9), Inches(4.9))
        else:
            box = (Inches(0.6), Inches(3.8 if cover else 1.9), Inches(12.1), Inches(3.0 if cover else 4.9))
        body = sl.shapes.add_textbox(*box).text_frame
        body.word_wrap = True
        for i, b in enumerate(s.get("bullets", [])):
            p = body.paragraphs[0] if i == 0 else body.add_paragraph()
            p.text = b if cover else "• " + b
            p.font.size = Pt(24 if cover else 22)
            p.font.color.rgb = rgb("#FFFFFF" if cover else "#222222")
            p.space_after = Pt(14)
        ft = sl.shapes.add_textbox(Inches(0.6), Inches(6.95), Inches(12.1), Inches(0.4)).text_frame
        p = ft.paragraphs[0]
        p.text = f"Gruppe 1F · {s['speaker']} · Quelle: {s.get('source', '')}    {s['nr']}"
        p.font.size = Pt(11)
        p.font.color.rgb = rgb("#DDDDDD" if cover else "#777777")
        sl.notes_slide.notes_text_frame.text = s.get("notes", "")
    out = ROOT / "results" / "Abschlusspraesentation_1F.pptx"
    prs.save(out)
    print("gespeichert:", out)


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "stufe3_slides.json"
    slides = json.loads((HERE / name).read_text(encoding="utf-8"))
    charts()
    print("\n".join(check(slides)) or "Wortgrenzen eingehalten")
    build(slides)
