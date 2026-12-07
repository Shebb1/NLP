"""Fügt die Part-9-Ergebnisfolie (gruppierter Vergleich aller Modelle, Links zu den Demos) vor dem Gesamtfazit ein.
Aufruf aus dem Repo-Wurzelordner: python Playbooks/praesentation_editorial/part9_folie.py"""
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor

PPTX = "results/Abschlusspraesentation_1F.pptx"
prs = Presentation(PPTX)
title = lambda sl: sl.shapes.title.text if sl.shapes.title is not None else ""
assert not any("Part 9" in title(sl) for sl in prs.slides), "Folie existiert schon"
from pptx.opc.packuri import PackURI
# frühere Umbauten hinterlassen verwaiste Folienteile und doppelte Namen; alle Folienteile im Paket eindeutig neu nummerieren
W, H = prs.slide_width, prs.slide_height
s =prs.slides.add_slide(prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[-1])


def box(x, y, w, h, text, size, bold=False, color="1C1B19", link=None):
    tb = s.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)); tb.text_frame.word_wrap = True
    r = tb.text_frame.paragraphs[0].add_run(); r.text = text
    r.font.size, r.font.bold, r.font.color.rgb = Pt(size), bold, RGBColor.from_string(color)
    if link: r.hyperlink.address = link


m = int(W * 0.05)
box(m, int(H * .05), W - 2 * m, int(H * .1), "Part 9: Alle Modelle auf denselben gruppierten Folds", 28, True)
box(m, int(H * .14), W - 2 * m, int(H * .08),
    "A-FINAL bleibt vorn (0,235), belastbar gegen alle anderen. Alle Werte sinken gegenüber dem Zufallssplit.", 16, color="6B6458")
pic = s.shapes.add_picture("results/part9/figures/modellvergleich_gruppiert.png", m, int(H * .23), height=int(H * .62))
x2 = m + pic.width + int(W * .02)
box(x2, int(H * .30), W - x2 - m, int(H * .08), "Interaktiv (offline, im Browser):", 14, True)
box(x2, int(H * .37), W - x2 - m, int(H * .06), "▶ Modellvergleich und Folds", 14, color="B5532F", link="demos/modellvergleich.html")
box(x2, int(H * .43), W - x2 - m, int(H * .06), "▶ LDA: Themenzahl K", 14, color="B5532F", link="demos/lda_themenzahl.html")
box(x2, int(H * .52), W - x2 - m, int(H * .30),
    "Belastbar (Δ ≥ 0,015, Intervall ohne 0):\nA-FINAL vs. R0 +0,029\nA-FINAL vs. Netz +0,020\nNetz vs. Naive Bayes +0,022\n\nNicht belastbar: Netz vs. R0, w2v standardisiert vs. roh", 12)
box(m, int(H * .90), W - 2 * m, int(H * .06),
    "Quelle: results/Part9_Abschliessende_Validierung.ipynb, Abschnitte 3–4; results/part9/ergebnisse_gesamt.csv, paarvergleiche.csv", 9, color="6B6458")
s.notes_slide.notes_text_frame.text = (
    "Part 9 beantwortet die offene Frage aus Part 8: Hält die Rangfolge, wenn alle Modelle auf denselben gruppierten Folds gemessen werden? "
    "Ja für A-FINAL: 5 von 5 Folds besser, Intervalle ohne 0. Nein für den Vorsprung des Netzes vor R0. "
    "Word2Vec standardisiert behebt den Kollaps, ist gruppiert aber nicht besser als roh mit kleinem alpha. "
    "Vokabular, Wortlisten, IDF und Scaler werden nur im Trainingsfold gelernt. Kein t-Test, weil die Folds sich Trainingsdaten teilen. "
    "KURZ ERKLÄRT: Gruppiert heißt, Texte aus demselben Urteil landen nie gleichzeitig in Training und Test. "
    "Die Demos liegen als HTML im Ordner results/demos und laufen ohne Internet; danach mit Alt+Tab zurück.")
lst = prs.slides._sldIdLst; el = lst[-1]; lst.remove(el)
hits = [i for i, sl in enumerate(prs.slides) if "Gesamtfazit" in title(sl)]
idx = hits[0] if hits else len(lst) - 2
lst.insert(idx, el)
sp = list({id(p): p for p in prs.part.package.iter_parts() if str(p.partname).startswith("/ppt/slides/slide")}.values())
for i, p in enumerate(sp):
    p.partname = PackURI(f"/ppt/slides/slide{i + 1}.xml")
prs.save(PPTX)
print("eingefügt an Position", idx + 1, "von", len(prs.slides))
