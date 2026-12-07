"""Baut die Abschlusspräsentation um: Abschnitt 07 (Part 8) aufgelöst, roter Faden „mit und ohne cited“.

Eingabe ist die bisherige pptx (Stand master, 32 Folien), Ausgabe die neue Datei. Design, Folienlayouts und Formatierung
bleiben erhalten: Texte werden in den vorhandenen Formen ersetzt, Fortschrittsleiste, Seitenzähler und Abschnittschips
werden aus der neuen Reihenfolge neu berechnet. Inhalte: inhalte_ohne_cited.py, Zahlen: results/files/ohne_cited_kennzahlen.json.
Aufruf: python charts_ohne_cited.py && python umbau_ohne_cited.py <alt.pptx> <neu.pptx>   (python-pptx, matplotlib)
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Pt

import inhalte_ohne_cited as C

HERE = Path(__file__).parent
TERRA, INK, GREY = RGBColor(0xB5, 0x53, 0x2F), RGBColor(0x1C, 0x1B, 0x19), RGBColor(0xA3, 0x9B, 0x8B)
X0, WIDTH, GAP = 548640, 11094415, 54864           # Geometrie der Fortschrittsleiste wie im Original
NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main", "p": "http://schemas.openxmlformats.org/presentationml/2006/main"}


def set_text(shape, text: str):
    """Ersetzt den Text absatzweise (``\\n`` trennt Absätze); Format des ersten Laufs je Absatz bleibt."""
    tf = shape.text_frame
    paras = text.split("\n")
    while len(tf.paragraphs) < len(paras):
        tf.paragraphs[-1]._p.addnext(copy.deepcopy(tf.paragraphs[-1]._p))
    for p in tf.paragraphs[len(paras):]:
        p._p.getparent().remove(p._p)
    for p, t in zip(tf.paragraphs, paras):
        for r in p.runs[1:]:
            p._p.remove(r._r)
        p.runs[0].text = t


def named(slide, name):
    return [s for s in slide.shapes if s.name == name]


def duplicate(prs, src):
    """Kopiert eine Folie (Formen ohne Bilder) ans Ende."""
    new = prs.slides.add_slide(src.slide_layout)
    bg = src._element.cSld.bg
    if bg is not None:
        new._element.cSld.insert(0, copy.deepcopy(bg))
    for s in list(new.shapes):
        s._element.getparent().remove(s._element)
    for el in src.shapes._spTree.iterchildren():
        if el.tag.endswith(("}sp", "}grpSp", "}cxnSp")):
            new.shapes._spTree.append(copy.deepcopy(el))
    return new


def reorder(prs, slides):
    lst = prs.slides._sldIdLst
    by_id = {int(el.get("id")): el for el in lst}
    ids = [s.slide_id for s in slides]
    for el in list(lst):
        lst.remove(el)
    for i in ids:
        lst.append(by_id[i])


def _place(tree, el, left, width, name=None):
    el.find(".//a:xfrm/a:off", NS).set("x", str(int(left)))
    el.find(".//a:xfrm/a:ext", NS).set("cx", str(int(width)))
    if name:
        el.find(".//p:cNvPr", NS).set("name", name)
    tree.append(el)


def progress(slide, units, sec, unit_in_sec):
    """Fortschrittsleiste neu: eine Spur je Abschnitt (Breite ~ Inhaltsfolien), Füllung bis zur aktuellen Folie."""
    tpl = {n: copy.deepcopy(named(slide, n)[0]._element) for n in ("Fortschritt Spur", "Fortschritt Füllung", "Fortschritt Marke")}
    tpl_lab = copy.deepcopy([s for s in slide.shapes if s.name.startswith("Fortschritt Abschnitt")][0]._element)
    for s in [s for s in slide.shapes if s.name.startswith("Fortschritt")]:
        s._element.getparent().remove(s._element)
    tree = slide.shapes._spTree
    unit = (WIDTH - GAP * (len(units) - 1)) / sum(units)
    x, marke = X0, None
    for i, u in enumerate(units):
        w = u * unit
        _place(tree, copy.deepcopy(tpl["Fortschritt Spur"]), x, w)
        if i <= sec:
            _place(tree, copy.deepcopy(tpl["Fortschritt Füllung"]), x, w if i < sec else unit_in_sec * unit)
        if i == sec:
            marke = copy.deepcopy(tpl["Fortschritt Marke"])
            d = int(marke.find(".//a:xfrm/a:ext", NS).get("cx"))
            marke.find(".//a:xfrm/a:off", NS).set("x", str(int(x + unit_in_sec * unit - d / 2)))
        _place(tree, copy.deepcopy(tpl_lab), x, w, f"Fortschritt Abschnitt {i + 1:02d}")
        x += w + GAP
    tree.append(marke)
    for s in slide.shapes:
        if s.name.startswith("Fortschritt Abschnitt"):
            i = int(s.name[-2:]) - 1
            r = s.text_frame.paragraphs[0].runs[0]
            r.text = f"{i + 1:02d}"
            r.font.color.rgb = TERRA if i == sec else INK if i < sec else GREY


def replace_picture(slide, png):
    old = named(slide, "Grafik")[0]
    new = slide.shapes.add_picture(str(png), old.left, old.top, old.width, old.height)
    new.name = "Grafik"
    old._element.addprevious(new._element)
    old._element.getparent().remove(old._element)


def main(src, dst):
    prs = Presentation(src)
    old = list(prs.slides)
    extra = {k: duplicate(prs, old[base - 1]) for k, base in C.EXTRA.items()}
    keys = [o for o, _ in C.ORDER]
    slides = [old[o - 1] if isinstance(o, int) else extra[o] for o in keys]
    reorder(prs, slides)
    secs = [s for _, s in C.ORDER]
    units = [sum(1 for o, s in C.ORDER if s == i and o not in C.TRANSITIONS) for i in range(len(C.SECTIONS))]
    n = len(slides)
    for pos, (o, slide) in enumerate(zip(keys, slides), 1):
        sec = secs[pos - 1]
        before = sum(1 for oo, ss in C.ORDER[:pos - 1] if ss == sec and oo not in C.TRANSITIONS)
        progress(slide, units, sec, max(1, before + (0 if o in C.TRANSITIONS else 1)))
        num, label, chip_w = C.SECTIONS[sec]
        for s in named(slide, "Seitenzähler"):
            set_text(s, f"{pos:02d} / {n}")
        for s in named(slide, "Abschnitt"):
            set_text(s, f"{num}  {label}"); s.width = chip_w
        for key, text in C.TEXTS.get(o, {}).items():
            name, idx = key if isinstance(key, tuple) else (key, 0)
            set_text(named(slide, name)[idx], text)
        for name, pt in C.SIZES.get(o, {}).items():
            for s in named(slide, name):
                for p in s.text_frame.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(pt)
        if o in C.NOTES:
            slide.notes_slide.notes_text_frame.text = C.NOTES[o]
        if o in C.PICTURES:
            replace_picture(slide, HERE / "grafiken" / C.PICTURES[o])
    C.toc(slides[1], set_text, named)
    prs.save(dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
