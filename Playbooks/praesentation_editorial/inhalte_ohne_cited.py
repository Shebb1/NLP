"""Inhalte der umgebauten Abschlusspräsentation (roter Faden: mit und ohne cited).

Zahlen „mit cited“: Notebooks Part 2 bis 8. Zahlen „ohne cited“: results/Nachrechnung_ohne_cited.ipynb
(results/files/ohne_cited_kennzahlen.json). Gleicher Split, cited-Texte nur entfernt.
"""

W = " "  # geschütztes Leerzeichen

SECTIONS = [
    ("01", "DATEN & VORVERARBEITUNG", 3370478),
    ("02", "SPRACHMODELLE & N-GRAMME", 3478000),
    ("03", "KLASSIFIKATION & SPLIT", 3262000),
    ("04", "NEURONALE NETZE", 2507285),
    ("05", "REPRÄSENTATIONEN", 2615184),
    ("06", "TOPIC MODELING", 2399386),
    ("07", "FAZIT", 1428293),
]

ORDER = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0),
         (7, 1), (8, 1), (28, 1), (29, 1),
         (9, 2), (10, 2), (11, 2), (12, 2), (27, 2),
         (13, 3), (14, 3), (15, 3), (16, 3), (17, 3),
         (18, 4), (19, 4), (20, 4), (21, 4),
         (22, 5), (23, 5), (24, 5), (25, 5),
         (30, 6), ("X", 6), (31, 6), (32, 6)]
TRANSITIONS = {7, 9, 13, 18, 22, 30}
EXTRA = {"X": 29}
SIZES = {"X": {"Kennzahl": 26}}

TOC = [
    ("01", "DATEN & VORVERARBEITUNG", "cited ist 49 % der Daten: der Ausgangspunkt  ·  Rrecaj", "01–06"),
    ("02", "SPRACHMODELLE & N-GRAMME", "Perplexität, N-Gramme 0,353 → 0,403, Nulleffekte  ·  Rrecaj", "07–10"),
    ("03", "KLASSIFIKATION & SPLIT", "Naive Bayes 0,223 → 0,271, Split-Leck bleibt  ·  Tahir-Sukumar", "11–15"),
    ("04", "NEURONALE NETZE", "Netz 0,277 → 0,347, Überanpassung bleibt  ·  Tahir-Sukumar", "16–20"),
    ("05", "REPRÄSENTATIONEN", "word2vec: alpha-Wahl kippt, 0,259 → 0,307  ·  Dimitriadis", "21–24"),
    ("06", "TOPIC MODELING", "LDA findet weiter Rechtsgebiete  ·  Dimitriadis", "25–28"),
    ("07", "FAZIT", "cited ist Häufigkeit, nicht Sprache  ·  Dimitriadis", "29–32"),
]


def toc(slide, set_text, named):
    for i, (num, ab, desc, fol) in enumerate(TOC):
        set_text(named(slide, "Inhalt Nummer")[i], num)
        set_text(named(slide, "Inhalt Abschnitt")[i], ab)
        set_text(named(slide, "Inhalt Beschreibung")[i], desc)
        set_text(named(slide, "Inhalt Folien")[i], "FOLIE " + fol)
    for n in ("Inhalt Nummer", "Inhalt Abschnitt", "Inhalt Beschreibung", "Inhalt Folien"):
        for s in named(slide, n)[len(TOC):]:
            s._element.getparent().remove(s._element)
    lines = named(slide, "Trennlinie")
    if len(lines) >= len(TOC):
        for s in lines[len(TOC) - 1:]:
            s._element.getparent().remove(s._element)


def transition(anlass, titel, bisher, jetzt, sprecher):
    return {"Anlass": anlass, "Titel": titel, ("Titelzeile", 0): "Bisher: " + bisher,
            ("Titelzeile", 1): "Jetzt: " + jetzt, ("Titelzeile", 2): "Sprecher: " + sprecher}


TEXTS = {
    1: {"Titel": "Ohne cited steigt jeder Makro‑F1,\ndie Befunde bleiben",
        ("Titelzeile", 2): "Kaggle Legal Text Classification · Parts 2 bis 8, mit und ohne cited · 9. Dezember"},
    3: {"Titel": "Wir sagen vorher, wie ein Urteil einen Fall zitiert, mit und ohne cited",
        "Stichpunkte": "Text: case_text, Label: case_outcome (Zitierrolle)\n10 Klassen, ab Part 4 auf 7 reduziert\n"
                       "cited ist mit 49 % die häufigste Klasse, ohne cited bleiben 6\n"
                       "Wir rechnen alles zweimal: mit cited (7) und ohne cited (6)",
        "Kennzahl": f"≈{W}49{W}%",
        "Kennzahl Text": "der Texte sind cited; ohne cited führt referred to mit 33 %"},
    4: {"Stichpunkte": "176 fehlende Texte, 6 889 überzählige Zeilen entfernt\n1 014 Texte mit mehreren Labels entfernt\n"
                       "Split 80/10/10, Seed 42: 13 306 / 1 659 / 1 665 Texte\n"
                       "Ohne cited derselbe Split: 7 329 / 890 / 920 Texte"},
    5: {"Stichpunkte": "Gemessen an 1 000 Texten, Schritt für Schritt\nVokabular: 20 124 → 14 256 Typen\n"
                       "spaCy mit Lemma: 217 185 Tokens, 12 780 Typen\nUnabhängig von den Labels, also mit und ohne cited gleich"},
    6: {"Stichpunkte": "Satzzeichen zuerst: p. wird p, aus 2 Sätzen wird 1\nLower vor NER: 3 statt 5 Entitäten, Goldberg J fehlt\n"
                       "Stoppwörter nach Lemma: 2 632 Tokens mehr entfernt\nFeste Reihenfolge gilt für beide Varianten"},
    7: transition("ABSCHNITT 02 · SPRACHMODELLE", "Sprachmodelle und N‑Gramme:\nwas Wortfolgen leisten",
                  "16 906 Texte; cited ist 49 % davon", "Perplexität, dann N‑Gramme im Klassifikator, mit und ohne cited", "Rrecaj"),
    8: {"Stichpunkte": "Ohne Glättung ∞: 15,4 % der Test-Bigramme ungesehen\nInterpoliert, λ = 0,8: Perplexität 156,9 gegen 720,9\n"
                       "Labels spielen keine Rolle: cited ändert hier nichts"},
    28: {"Titel": "N‑Gramme helfen mit und ohne cited: Test 0,353 → 0,403",
         "Stichpunkte": "Val: 0,271 → 0,395 (mit), 0,314 → 0,430 (ohne)\nGleiche Wahl in beiden Fällen: 1–3‑Gramme, C = 10, keine Gewichtung\n"
                        "Test-Accuracy 0,490 über Mehrheit 0,447 (mit); 0,463 über 0,333 (ohne)\n"
                        "Gruppierte CV: +0,029 (mit), +0,030 (ohne), in allen 5 Folds positiv"},
    29: {"Titel": "Vieles bringt nichts, auch ohne cited: Gewichtung schadet sogar",
         "Quelle": "QUELLE   Part 8, E2, E4 bis E7 (mit cited); Nachrechnung ohne cited, Abschnitt 6 (Gewichtung)",
         ("Kennzahl", 0): "−0,022",
         ("Kennzahl Text", 0): "Klassengewichtung ohne cited (mit: ≤ 0,002)"},
    9: transition("ABSCHNITT 03 · KLASSIFIKATION & SPLIT", "Klassifikation: Verraten\ndie Wörter die Zitierrolle?",
                  "N‑Gramme bringen 0,403 ohne cited", "Naive Bayes von Hand, dann die Frage nach dem Split", "Tahir-Sukumar"),
    10: {"Titel": "Unser Aufbau: 7 oder 6 Klassen, Makro‑F1, Test nur einmal",
         ("Stichpunkte", 0): "Eingabe: Ausschnitt aus einem Urteil\nLabel: wie ein anderer Fall zitiert wird\n16 630 Texte (7 Klassen), ohne cited 9 139 (6)",
         ("Karte Titel", 2): "Mehrheitsklasse",
         ("Stichpunkte", 2): "Mit: „immer cited“, Makro‑F1 0,088\nOhne: „immer referred to“, 0,083\nMakro‑F1 von 7 und 6 Klassen nicht 1:1 vergleichbar"},
    11: {"Stichpunkte": "Die 1 000 häufigsten Wörter aus Train (global)\nProdukt statt Log: Underflow, Val 0,183 statt 0,245\n"
                        "Ohne Glättung: Val nur 0,090\nOhne cited: gleiche Wahl, Val 0,284"},
    12: {"Titel": "Ohne cited gewinnt Naive Bayes in allen sechs Klassen",
         "Stichpunkte": "Makro‑F1 0,223 → 0,271; Accuracy 0,312 → 0,319\nreferred to: F1 0,28 → 0,47, applied 0,21 → 0,28\n"
                        "Verwechslung Nr. 1: cited → referred to (124), danach applied → referred to (55)\n"
                        "Top-Wörter in allen Klassen weiter fast gleich: not, v, court",
         "Kennzahl": "0,271",
         "Kennzahl Text": "Test-Makro‑F1 ohne cited (mit: 0,223; Mehrheit 0,083)"},
    27: {"Titel": "Der Zufallssplit täuscht, mit und ohne cited",
         "Quelle": "QUELLE   Part 8, E1; Nachrechnung ohne cited, Abschnitt 7 (5-fache CV)",
         "Stichpunkte": "Derselbe Absatz zitiert verschiedene Fälle: Texte gleichen sich\n"
                        "Zufällig 0,306, gruppiert 0,194 (mit): −0,112\nZufällig 0,380, gruppiert 0,256 (ohne): −0,124\n"
                        "cited zu streichen beseitigt das Leck nicht"},
    13: transition("ABSCHNITT 04 · NEURONALE NETZE", "Neuronale Netze: Hilft ein\nlernfähigeres Modell?",
                   "Naive Bayes 0,271 ohne cited; Split-Leck bleibt", "Netz auf Binärvektoren, Tuning nur über dem Seed-Rauschen", "Tahir-Sukumar"),
    14: {"Titel": "Unser Netz: 1 000 Binärwerte rein, 7 oder 6 Klassen raus",
         ("Stichpunkte", 2): "5 Seeds je Variante\nRauschen: Std 0,0145 (mit), 0,012 (ohne)\nNur Änderungen darüber übernommen"},
    15: {"Titel": "Ohne cited ist alpha egal: der Vorsprung liegt im Rauschen",
         "Stichpunkte": "Mit cited: alpha 1,0 vorn, +0,023 auf Val, über dem Rauschen 0,0145\n"
                        "Ohne cited: 0,356 bis 0,366, Abstand 0,003 unter 0,012\nWir bleiben bei alpha = 1,0: Entscheidung bleibt"},
    16: {"Titel": "Überanpassung bleibt: Train 0,996, Test 0,40",
         "Stichpunkte": "Test-Makro‑F1 0,277 → 0,347 (128/64/128), 0,295 → 0,340 (128/64)\n"
                        "Train-Accuracy 0,998 → 0,996, Test 0,41 → 0,40\ncited weg ändert die Lücke nicht"},
    17: {"Titel": "Ohne cited liegt jedes Modell klar über der Mehrheitsklasse",
         "Stichpunkte": "Netz 0,347, word2vec 0,307, Naive Bayes 0,271, Mehrheit 0,083\n"
                        "Mit cited erreichte keine Accuracy bis Part 6 die 0,447 von „immer cited“\n"
                        "Ohne cited: Netz-Accuracy 0,399 über 0,333 von „immer referred to“"},
    18: transition("ABSCHNITT 05 · REPRÄSENTATIONEN", "Repräsentationen: Hilft eine\ndichtere Eingabe?",
                   "Netz 0,347 ohne cited, Train 0,996 gegen Test 0,40", "word2vec, und warum cited die alpha-Wahl kippt", "Dimitriadis"),
    19: {("Stichpunkte", 0): "1 000 Wörter: Test 0,277 → 0,347\nAlle Wörter, 1–3-Gramme: Val 0,395 → 0,430\nBeste Konfiguration in beiden Fällen",
         ("Stichpunkte", 1): "1 000 Wörter: Val 0,255 gegen binär 0,263\nGroßes Vokabular: +0,021, nicht signifikant\nNur mit cited gemessen",
         ("Stichpunkte", 2): "Mittelwert der Wortvektoren je Text\nTest 0,259 → 0,307\nalpha-Wahl ändert sich ohne cited"},
    20: {"Titel": "Ohne cited kippt die alpha-Wahl bei word2vec: 0,0001 → 0,1",
         "Stichpunkte": "alpha 1,0: mit cited nur noch cited (0,090), ohne 93 % referred to (0,102)\n"
                        "Mit cited: alpha 0,0001 vorn (Val 0,272)\nOhne cited: alpha 0,1 vorn (0,344 gegen 0,314, über Rauschen 0,012)\n"
                        "Die stärkste Regularisierung kollabiert in beiden Fällen zur Mehrheit"},
    21: {"Titel": "word2vec schlägt Naive Bayes, aber nicht die Binärvektoren, auch ohne cited",
         "Stichpunkte": "Test-Makro‑F1: word2vec 0,307, binär 0,347, Naive Bayes 0,271 (ohne)\n"
                        "Mit cited: 0,259, 0,277, 0,223: gleiche Reihenfolge\nKlassen-Mittelwerte fast gleich, Kosinus über 0,99 (beide)\n"
                        "Embeddings erfassen das Rechtsgebiet, nicht die Zitierrolle",
         "Kennzahl": "0,307",
         "Kennzahl Text": "Test-Makro‑F1 word2vec ohne cited (mit: 0,259)"},
    22: transition("ABSCHNITT 06 · TOPIC MODELING", "Topic Modeling: Was steckt\nohne Labels in den Texten?",
                   "word2vec 0,307; Kosinus der Klassen über 0,99", "LDA mit 15 Themen, auf beiden Korpora", "Dimitriadis"),
    23: {("Stichpunkte", 0): "LDA auf Train, Val als Held‑out\nGleicher Split wie Parts 4 bis 6\nOhne cited: eigenes LDA auf 7 329 Texten",
         ("Karte Titel", 1): "5 307 bzw. 4 037 Wörter"},
    24: {"Stichpunkte": "c_v steigt von 0,354 (K = 2) auf 0,492 (K = 30)\nRauschpegel über Seeds: 0,0226\n"
                        "K = 15 aus dem Lauf mit cited, ohne cited übernommen"},
    25: {"Titel": "LDA findet Rechtsgebiete, mit und ohne cited",
         "Stichpunkte": "Gleiche Themen: Steuer, Migration, Insolvenz, Marken, Native Title\n"
                        "NMI Val 0,021 → 0,034: Klassenbezug bleibt fast null\n"
                        "Themenanteile: Makro‑F1 0,154 → 0,210 (Mehrheit 0,090 / 0,083)"},
    30: transition("ABSCHNITT 07 · FAZIT", "Fazit: Was ändert cited\nan unseren Ergebnissen?",
                   "LDA findet Rechtsgebiete, auch ohne cited", "Alle Zahlen mit und ohne cited, dann das Gesamtbild", "Dimitriadis"),
    "X": {"Titel": "Ohne cited steigt jeder Makro‑F1, die Reihenfolge bleibt",
          "Quelle": "QUELLE   Notebooks Part 4 bis 8; Nachrechnung_ohne_cited.ipynb (Test, retrospektiv)",
          ("Kennzahl", 0): "0,223 → 0,271", ("Kennzahl Text", 0): "Naive Bayes, Test-Makro‑F1",
          ("Kennzahl", 1): "0,277 → 0,347", ("Kennzahl Text", 1): "Netz binär 128/64/128",
          ("Kennzahl", 2): "0,259 → 0,307", ("Kennzahl Text", 2): "word2vec; alpha 0,0001 → 0,1",
          ("Kennzahl", 3): "0,353 → 0,403", ("Kennzahl Text", 3): "LogReg mit 1–3‑Grammen",
          ("Kennzahl", 4): "0,194 → 0,256", ("Kennzahl Text", 4): "gruppierte CV: Leck bleibt",
          ("Kennzahl", 5): "0,088 → 0,083", ("Kennzahl Text", 5): "Mehrheitsklasse: Basis fast gleich"},
    31: {"Titel": "Gesamtfazit: cited ist Häufigkeit, nicht Sprache",
         "Stichpunkte": "Ohne cited steigt jedes Modell um 0,05 bis 0,07, die Reihenfolge bleibt\n"
                        "Nur eine Entscheidung kippt: alpha bei word2vec (0,0001 → 0,1)\n"
                        "Bleibt: Überanpassung, Split-Leck, Rechtsgebiete statt Zitierrollen\n"
                        "Gelernt: Rauschpegel messen, Makro‑F1 melden, nach Urteil splitten",
         "Kennzahl": "0,403",
         "Kennzahl Text": "höchster Test-Makro‑F1 ohne cited (mit: 0,353), LogReg mit N‑Grammen"},
    32: {("Kennzahl", 0): "0,353 → 0,403", ("Kennzahl Text", 0): "bester Test-Makro‑F1, mit → ohne cited",
         ("Kennzahl", 1): "0,194 → 0,256", ("Kennzahl Text", 1): "gruppierter Split, mit → ohne",
         ("Kennzahl", 2): "0,0001 → 0,1", ("Kennzahl Text", 2): "word2vec-alpha: einzige gekippte Wahl"},
}

K = "\n\nKURZ ERKLÄRT\n"
NOTES = {
    3: "Unsere Aufgabe: Zitierrolle aus dem Urteilstext. cited ist fast die Hälfte der Daten, deshalb rechnen wir alles "
       "zweimal: mit cited (7 Klassen) und ohne cited (6 Klassen), gleicher Split, cited-Texte nur entfernt."
       + K + "- cited = 49 % der Texte\n- ohne cited: referred to ist mit 33 % die größte Klasse\n- Makro-F1, weil Accuracy die große Klasse belohnt",
    4: "Bereinigung wie gehabt. Ohne cited bleiben 7 329 Train-, 890 Val- und 920 Test-Texte; jeder Text liegt im selben Teil wie vorher."
       + K + "- Split unverändert\n- nur die cited-Zeilen fallen weg",
    8: "Das Sprachmodell nutzt keine Labels. cited spielt hier keine Rolle; die Perplexität bleibt 156,9 gegen 720,9."
       + K + "- Bigram mit Interpolation schlägt Unigram\n- mit oder ohne cited egal",
    28: "Logistische Regression mit allen Wörtern und 1-3-Grammen ist in beiden Varianten am besten. Die Wahl (C = 10, keine "
        "Gewichtung) ist dieselbe; ohne cited Test 0,403 statt 0,353. Der Vorsprung in der gruppierten CV ist in allen 5 Folds positiv."
        + K + "- N-Gramme helfen in beiden Fällen\n- Entscheidung bleibt gleich",
    29: "Die Nulleffekte stammen aus Part 8 mit cited. Ohne cited haben wir die Gewichtung nachgeprüft: balanced liegt 0,022 unter "
        "ungewichtet, also bleibt es bei keiner Gewichtung. Die übrigen Karten sind mit cited gemessen."
        + K + "- Gewichtung hilft nicht, ohne cited schadet sie\n- sonst: Preprocessing, Early Stopping, Themen ohne Effekt",
    10: "Aufbau gleich, nur die Mehrheitsklasse wechselt: ohne cited ist es referred to. Die Basis bleibt fast gleich (0,088 und 0,083). "
        "Makro-F1 über 7 und über 6 Klassen ist nicht 1:1 vergleichbar, wir zeigen deshalb auch die F1 je Klasse."
        + K + "- Mehrheit: cited bzw. referred to\n- Entscheidungen nur auf Validierung",
    11: "Log-Form und Laplace bleiben Pflicht. Ohne cited dieselbe Wahl, Val-Makro-F1 0,284." + K + "- Log statt Produkt\n- Laplace-Glättung",
    12: "Ohne cited steigt Naive Bayes in jeder der sechs verbleibenden Klassen, am stärksten referred to (0,28 auf 0,47). "
        "Die häufigste Verwechslung war cited gegen referred to; ohne cited ist es applied gegen referred to mit 55 Fällen."
        + K + "- jede Klasse gewinnt\n- cited hat vor allem referred to geschluckt",
    27: "Gleiche Pipeline, 5-fache CV: zufällig gemischt gegen nach Urteil gruppiert. Der Abfall ist ohne cited genauso groß. "
        "Das Leck kommt aus wiederholten Absätzen, nicht aus der Klasse cited."
        + K + "- gruppiert ist ehrlicher\n- cited weg heilt das Leck nicht",
    14: "Netz wie in Part 5. Seed-Rauschen ohne cited 0,012 statt 0,0145." + K + "- 5 Seeds je Variante\n- nur Unterschiede über dem Rauschen zählen",
    15: "Mit cited war alpha 1,0 klar vorn. Ohne cited liegen alle alpha-Werte innerhalb des Rauschens; wir behalten 1,0."
        + K + "- Entscheidung bleibt, Begründung wird schwächer",
    16: "Test-Makro-F1 steigt ohne cited auf 0,347, die Lücke zwischen Train und Test bleibt gleich groß."
        + K + "- Netz lernt Train fast auswendig\n- mit und ohne cited",
    17: "Ohne cited liegen alle Modelle beim Makro-F1 weit über der Mehrheitsklasse, das Netz auch bei der Accuracy."
        + K + "- Reihenfolge: Netz, word2vec, Naive Bayes",
    20: "Bei word2vec kollabiert alpha 1,0 in beiden Fällen auf die Mehrheitsklasse. Mit cited gewann 0,0001, ohne cited 0,1 "
        "mit 0,03 Vorsprung, über dem Rauschen. Das ist die einzige Entscheidung, die cited umdreht."
        + K + "- einzige gekippte Entscheidung\n- starke Regularisierung = Mehrheit raten",
    21: "Ohne cited: word2vec 0,307, Binärvektoren 0,347, Naive Bayes 0,271. Gleiche Reihenfolge wie mit cited. "
        "Die Klassen-Mittelwerte bleiben fast identisch."
        + K + "- word2vec zwischen NB und binär\n- Embeddings zeigen das Thema",
    23: "Ohne cited haben wir LDA neu trainiert, Wörterbuch 4 037 statt 5 307 Wörter." + K + "- LDA ohne Labels\n- zwei Korpora",
    24: "K = 15 kommt aus dem Lauf mit cited; ohne cited übernommen." + K + "- kleinstes K im Rauschband",
    25: "Ohne cited findet LDA dieselben Rechtsgebiete. Der Klassenbezug bleibt fast null, die Themenanteile helfen etwas mehr."
        + K + "- Themen = Rechtsgebiete\n- nicht Zitierrollen",
    "X": "Alle Kennzahlen mit und ohne cited, Test retrospektiv. Jeder Makro-F1 steigt, die Basis bleibt gleich."
         + K + "- links mit, rechts ohne cited\n- Reihenfolge der Modelle unverändert",
    31: "cited ist eine Häufigkeitsklasse, kein eigenes Sprachmuster: ohne sie werden alle Modelle besser, die Befunde bleiben. "
        "Nur die alpha-Wahl bei word2vec ändert sich."
        + K + "- cited = Häufigkeit\n- Befunde stabil\n- eine Entscheidung kippt",
}

PICTURES = {28: "O2_ngramme.png", 27: "O1_split.png", 15: "O3_alpha_netz.png",
            16: "O4_ueberanpassung.png", 17: "O5_vergleich.png", 20: "O6_alpha_word2vec.png"}
