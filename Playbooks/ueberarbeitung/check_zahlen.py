"""Konsistenzlauf S12: meldet Zahlen in Docs, Folientexten (PPTX) und charts(), die in keiner
results/files/part*_decisions.json und in keinem Notebook-Output vorkommen.
Aufruf (Projektwurzel): python Playbooks/ueberarbeitung/check_zahlen.py [--alle]
Dezimalzahlen (deutsch "0,2948") und Zahlen mit Tausenderleerzeichen ("549 143"); Prozent wird als Anteil (x/100) mitgeprüft.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NUM = re.compile(r"-?\d+(?:\.\d+)?")
DE_DEC = re.compile(r"(?<![\w.,/])(\d{1,3}(?: \d{3})*|\d+),(\d+)(?![\w,])")
DE_INT = re.compile(r"(?<![\w.,/])(\d{1,3}(?: \d{3})+)(?![\w,]|\.\d)")


def leaves(o):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from leaves(k); yield from leaves(v)
    elif isinstance(o, list):
        for v in o: yield from leaves(v)
    elif isinstance(o, bool) or o is None:
        return
    elif isinstance(o, (int, float)):
        yield abs(float(o))
    elif isinstance(o, str):
        yield from (float(x) for x in NUM.findall(o.replace(",", "")) if x)
        yield from (float(x) for x in NUM.findall(o))


def source_numbers():
    s = set()
    for f in sorted((ROOT / "results/files").glob("part*_decisions.json")):
        s.update(leaves(json.loads(f.read_text(encoding="utf-8"))))
    for f in (ROOT / "results").glob("*.ipynb"):
        for c in json.loads(f.read_text(encoding="utf-8"))["cells"]:
            for o in c.get("outputs", []):
                t = o.get("text") or o.get("data", {}).get("text/plain") or ""
                t = "".join(t) if isinstance(t, list) else t
                s.update(abs(float(x)) for x in NUM.findall(t))
                s.update(float(x.replace(",", "")) for x in re.findall(r"\d{1,3}(?:,\d{3})+", t))
    return s


def known(x, d, src):
    return any(round(v, d) == x or round(v * 100, d) == x or round(v / 100, d) == x for v in src)


def check(text, src):
    out = []
    for m in DE_DEC.finditer(text):
        i, dec = m.group(1).replace(" ", ""), m.group(2)
        x = float(f"{i}.{dec}")
        if not known(x, len(dec), src):
            out.append(m.group(0))
    for m in DE_INT.finditer(text):
        x = float(m.group(1).replace(" ", ""))
        if x not in src:
            out.append(m.group(0))
    return out


def pptx_text():
    from pptx import Presentation
    p = Presentation(ROOT / "results/Abschlusspraesentation_1F.pptx")
    for i, s in enumerate(p.slides, 1):
        t = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame) + " " + s.notes_slide.notes_text_frame.text
        yield f"PPTX Folie {i}", t


def charts_text():
    src = (ROOT / "Playbooks/praesentation/build_pptx.py").read_text(encoding="utf-8")
    body = src[src.index("def charts"):src.index("def rgb")]
    # Literale im Quelltext (englisches Format) in deutsches Format wandeln
    lits = re.findall(r"(?<![\w.])\d+\.\d+|\b\d{4,}\b", body)
    yield "build_pptx.charts()", " ; ".join(re.sub(r"(\d)\.(\d)", r"\1,\2", x) if "." in x else f"{int(x):,}".replace(",", " ") for x in lits)


if __name__ == "__main__":
    src = source_numbers()
    docs = [(f"Docs/{f.name}", f.read_text(encoding="utf-8")) for f in sorted((ROOT / "Docs").glob("*.md"))]
    sl = json.loads((ROOT / "Playbooks/praesentation/stufe3_slides.json").read_text(encoding="utf-8"))
    docs += [(f"Folien-JSON {s['nr']}", " ".join([s["title"], *s["bullets"], s["notes"]])) for s in sl]
    docs += list(pptx_text()) + list(charts_text())
    exc = (ROOT / "Playbooks/ueberarbeitung/logs/S12_ausnahmen.md")
    ok = set(re.findall(r"`([^`]+)`", exc.read_text(encoding="utf-8"))) if exc.exists() else set()
    n = 0
    for name, text in docs:
        miss = sorted(set(check(text, src)) - ok)
        if miss:
            n += len(miss)
            print(f"{name}: {', '.join(miss)}")
    print(f"{len(src)} Quellzahlen, {n} gemeldet (ohne die begründeten Ausnahmen aus logs/S12_ausnahmen.md)")
