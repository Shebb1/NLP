"""Stellt die Abschlusspräsentation auf die gruppierte Basis aus Part 9 um (mit und ohne cited bleibt erhalten).

Eingabe: results/Abschlusspraesentation_1F.pptx (Stand nach PR 27/28, 33 Folien, Part-9-Folie an Position 31 ohne Design).
Ausgabe: dieselbe Datei. Die lose Part-9-Folie wird durch eine Folie im Deck-Design ersetzt und an den Anfang des Fazits gestellt.
Zahlen: results/part9/ergebnisse_gesamt.csv, paarvergleiche.csv, diagnose_ohne_cited_gruppiert.csv,
gruppierung_empfindlichkeit.csv; Zufallssplit-Werte aus Docs/Ohne_cited_Vergleich.md.
Aufruf (Repo-Wurzel): python Playbooks/praesentation_editorial/charts_part9.py &&
                      python Playbooks/praesentation_editorial/umbau_part9.py
"""
import sys
from pathlib import Path

from pptx import Presentation
from pptx.opc.packuri import PackURI

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from umbau_ohne_cited import set_text, named, duplicate, reorder, progress, replace_picture  # noqa: E402
import inhalte_ohne_cited as C  # noqa: E402

PPTX = HERE.parents[1] / "results/Abschlusspraesentation_1F.pptx"


def tr(anlass, titel, bisher, jetzt, sprecher):
    return C.transition(anlass, titel, bisher, jetzt, sprecher)


K = "\n\nKURZ ERKLÄRT\n"

TEXTS = {
    1: {"Titel": "Fair geprüft: A‑FINAL bleibt vorn,\nmit 0,235 statt 0,353",
        ("Titelzeile", 2): "Kaggle Legal Text Classification · Parts 2 bis 9, gruppiert, mit und ohne cited · 9. Dezember"},
    3: {"Stichpunkte": "Text: case_text, Label: case_outcome (Zitierrolle)\n10 Klassen, ab Part 4 auf 7 reduziert\n"
                       "cited ist mit 49 % die häufigste Klasse, ohne cited bleiben 6\n"
                       "Hauptmaß: Makro‑F1 in gruppierter 5‑facher CV, mit (7) und ohne cited (6)"},
    7: tr("ABSCHNITT 02 · SPRACHMODELLE", "Sprachmodelle und N‑Gramme:\nwas Wortfolgen leisten",
          "16 906 Texte; cited ist 49 % davon", "Perplexität, dann N‑Gramme im Klassifikator, gruppiert geprüft", "Rrecaj"),
    9: {"Titel": "N‑Gramme helfen, auch fair geprüft: 0,206 → 0,235",
        "Quelle": "QUELLE   Part 9, Abschnitte 3 und 5 (results/part9/); Part 8, E3 (Wahl auf Val); Test retrospektiv",
        "Stichpunkte": "Gruppiert: R0 0,206 → A‑FINAL 0,235, +0,029, in 5/5 Folds\n"
                       "Ohne cited gruppiert: 0,237 → 0,291\n"
                       "Gleiche Wahl in beiden Fällen: 1–3‑Gramme, C = 10, keine Gewichtung\n"
                       "Zufallssplit, Test: 0,353 (mit), 0,403 (ohne), zu optimistisch"},
    10: {"Titel": "Vieles bringt nichts, TF‑IDF und Gewichtung schaden sogar",
         "Quelle": "QUELLE   Part 8, E2, E4 bis E7 (mit cited); Nachrechnung ohne cited (Gewichtung); Part 9, Abschnitt 3 (TF‑IDF)",
         ("Kennzahl", 3): "−0,020", ("Kennzahl Text", 3): "TF‑IDF 1–3‑Gramme gegen binär, gruppiert, 5/5 Folds"},
    11: tr("ABSCHNITT 03 · KLASSIFIKATION & SPLIT", "Klassifikation: Verraten\ndie Wörter die Zitierrolle?",
           "N‑Gramme: gruppiert 0,235, ohne cited 0,291", "Naive Bayes von Hand, dann die Frage nach dem Split", "Tahir-Sukumar"),
    12: {"Titel": "Unser Aufbau: 7 oder 6 Klassen, Makro‑F1, gruppiert geprüft",
         ("Stichpunkte", 1): "Wahl nur auf Validierung\nHauptmaß: gruppierte 5‑fache CV, 253 Gruppen\nTest nur retrospektiv"},
    13: {"Stichpunkte": "Die 1 000 häufigsten Wörter aus Train (global)\nProdukt statt Log: Underflow, Val 0,183 statt 0,245\n"
                        "Ohne Glättung: Val nur 0,090\nGruppiert: 0,193 (mit), 0,235 (ohne cited)"},
    14: {"Titel": "Ohne cited gewinnt Naive Bayes in allen sechs Klassen, auch gruppiert",
         "Quelle": "QUELLE   Part 9, Abschnitt 5 (diagnose_ohne_cited_gruppiert.csv); Part 4, Zellen 27 bis 31 (Test, retrospektiv)",
         "Stichpunkte": "Gruppiert: Makro‑F1 0,193 → 0,235\nreferred to: F1 0,25 → 0,44, applied 0,17 → 0,24\n"
                        "Zufallssplit (Test): 0,223 → 0,271\nTop‑Wörter in allen Klassen weiter fast gleich: not, v, court",
         "Kennzahl": "0,235", "Kennzahl Text": "Makro‑F1 gruppiert ohne cited (mit: 0,193; Mehrheit 0,083)"},
    15: {"Titel": "Der Zufallssplit täuscht: deshalb prüfen wir gruppiert",
         "Quelle": "QUELLE   Part 8, E1; Nachrechnung ohne cited, Abschnitt 7; Part 9, Abschnitt 6 (Blockgrößen)",
         "Stichpunkte": "Derselbe Absatz zitiert verschiedene Fälle: Texte gleichen sich\n"
                        "Zufällig 0,306 → gruppiert 0,194 (mit), 0,380 → 0,256 (ohne)\n"
                        "Blöcke 20 / 100 / 300: A‑FINAL 0,264 / 0,235 / 0,229, Rangfolge hält\n"
                        "Ab hier: alle Modelle auf denselben gruppierten Folds (Part 9)"},
    16: tr("ABSCHNITT 04 · NEURONALE NETZE", "Neuronale Netze: Hilft ein\nlernfähigeres Modell?",
           "Naive Bayes gruppiert 0,193 (ohne cited 0,235)", "Netz auf Binärvektoren, Tuning nur über dem Seed-Rauschen", "Tahir-Sukumar"),
    19: {"Stichpunkte": "Gruppiert: 0,213 (128/64/128), 0,227 (128/64)\n128/64 gegen 128/64/128: +0,013, unter 0,015, nicht belastbar\n"
                        "Zufallssplit: Train‑Accuracy 0,998, Test 0,41\ncited weg ändert die Lücke nicht"},
    20: {"Titel": "Gruppiert schlägt das Netz Naive Bayes, aber nicht belastbar R0",
         "Quelle": "QUELLE   Part 9, Abschnitt 3 (ergebnisse_gesamt.csv, paarvergleiche.csv); GroupKFold(5), 7 Klassen",
         "Stichpunkte": "Netz gegen Naive Bayes: +0,022, 4/5 Folds, belastbar\nNetz gegen R0: +0,009, 3/5 Folds, nicht belastbar\n"
                        "A‑FINAL gegen Netz: +0,020, 5/5 Folds\nAlle Modelle klar über der Mehrheit (0,089)"},
    21: tr("ABSCHNITT 05 · REPRÄSENTATIONEN", "Repräsentationen: Hilft eine\ndichtere Eingabe?",
           "Netz gruppiert 0,213, Vorsprung vor R0 nicht belastbar", "Binär, TF‑IDF und word2vec auf denselben Folds", "Dimitriadis"),
    22: {"Quelle": "QUELLE   Part 9, Abschnitt 3; Part 5, Zelle 16; Part 6, Zelle 15; Part 8, E3, E7",
         ("Stichpunkte", 0): "Gruppiert: A‑FINAL 0,235, Netz 0,213\nZufallssplit, Netz: 0,277 → 0,347\nBeste Konfiguration mit und ohne cited",
         ("Karte Titel", 1): "Kein Vorteil",
         ("Stichpunkte", 1): "1 000 Wörter: Val 0,255 gegen binär 0,263\n1–3‑Gramme gruppiert: 0,215 gegen 0,235\n−0,020 in 5/5 Folds: belastbar schlechter",
         ("Stichpunkte", 2): "Mittelwert der Wortvektoren je Text\nGruppiert: 0,183 roh, 0,189 standardisiert\nalpha‑Wahl ändert sich ohne cited"},
    23: {"Stichpunkte": "alpha 1,0 kollabiert: mit cited nur cited (0,090), ohne 93 % referred to\n"
                        "Mit cited: alpha 0,0001 vorn (Val 0,272)\nOhne cited: alpha 0,1 vorn (0,344 gegen 0,314, über Rauschen 0,012)\n"
                        "Gruppiert: Standardisieren +0,006 gegen roh, nicht belastbar"},
    24: {"Titel": "word2vec: gruppiert gleichauf mit Naive Bayes, klar hinter binär",
         "Quelle": "QUELLE   Part 9, Abschnitt 3 (paarvergleiche.csv); Part 6, Zellen 15 bis 17, 22 bis 24",
         "Stichpunkte": "Gruppiert: w2v 0,183 / 0,189, Naive Bayes 0,193, Netz binär 0,213\n"
                        "w2v roh gegen Naive Bayes: −0,009, nicht belastbar\n"
                        "Zufallssplit ohne cited: 0,307 / 0,271 / 0,347, gleiche Lücke zu binär\n"
                        "Klassen‑Mittelwerte fast gleich, Kosinus über 0,99",
         "Kennzahl": "−0,025", "Kennzahl Text": "w2v standardisiert gegen Netz binär, gruppiert, in 0/5 Folds besser"},
    25: tr("ABSCHNITT 06 · TOPIC MODELING", "Topic Modeling: Was steckt\nohne Labels in den Texten?",
           "word2vec gruppiert 0,189; Kosinus der Klassen über 0,99", "LDA mit 15 Themen, auf beiden Korpora", "Dimitriadis"),
    29: tr("ABSCHNITT 07 · FAZIT", "Fazit: Was hält bei\nfairer Prüfung?",
           "LDA findet Rechtsgebiete, auch ohne cited", "Alle 9 Modelle gruppiert, mit und ohne cited, Gesamtbild", "Dimitriadis"),
    "P": {"Titel": "Alle 9 Modelle auf denselben Folds: A‑FINAL gewinnt 5 von 5",
          "Quelle": "QUELLE   Part 9, Abschnitte 3 und 4 (paarvergleiche.csv); Cluster‑Bootstrap über Gruppen, 1 000 Ziehungen",
          "Stichpunkte": "A‑FINAL 0,235 ± 0,010: belastbar vor allen anderen\nBelastbar = Δ ≥ 0,015 und Intervall ohne 0\n"
                         "Nicht belastbar: Netz gegen R0, w2v std. gegen roh\nVorverarbeitung nur im Train‑Fold gelernt\n"
                         "▶ Demo: Modellvergleich und Folds\n▶ Demo: LDA‑Themenzahl K"},
    30: {"Titel": "Ohne cited steigt jeder Makro‑F1, auch gruppiert; die Reihenfolge bleibt",
         "Quelle": "QUELLE   Part 9, Abschnitte 3 bis 5 (results/part9/); Docs/Ohne_cited_Vergleich.md (Zufallssplit)",
         ("Kennzahl", 0): "0,193 → 0,235", ("Kennzahl Text", 0): "Naive Bayes, gruppiert, mit → ohne cited",
         ("Kennzahl", 1): "0,206 → 0,237", ("Kennzahl Text", 1): "R0 LogReg binär Top‑1000, gruppiert",
         ("Kennzahl", 2): "0,235 → 0,291", ("Kennzahl Text", 2): "A‑FINAL 1–3‑Gramme, gruppiert",
         ("Kennzahl", 3): "0,353 → 0,235", ("Kennzahl Text", 3): "A‑FINAL: Zufallssplit‑Test → gruppiert (mit)",
         ("Kennzahl", 4): "+0,02", ("Kennzahl Text", 4): "cited und referred to zusammen gewertet: Rangfolge gleich",
         ("Kennzahl", 5): "0,089 → 0,083", ("Kennzahl Text", 5): "Mehrheitsklasse gruppiert: Basis fast gleich"},
    32: {"Titel": "Gesamtfazit: A‑FINAL bleibt vorn, cited ist Häufigkeit",
         "Quelle": "QUELLE   Part 9, Abschnitte 3 bis 7; Docs/Part9_Abschliessende_Validierung.md; Docs/Ohne_cited_Vergleich.md",
         "Stichpunkte": "Gruppiert sinken alle Werte, A‑FINAL bleibt belastbar vorn (5/5 Folds)\n"
                        "Nicht belastbar: Netz vor R0; TF‑IDF bringt keinen Vorteil\n"
                        "Ohne cited gruppiert +0,03 bis +0,06, Rangfolge gleich\n"
                        "Gelernt: nach Urteil gruppieren, Rauschen messen, Makro‑F1 melden",
         "Kennzahl": "0,235", "Kennzahl Text": "Makro‑F1 A‑FINAL gruppiert (Zufallssplit 0,353; ohne cited 0,291)"},
    33: {("Kennzahl", 0): "0,353 → 0,235", ("Kennzahl Text", 0): "A‑FINAL: Zufallssplit → gruppiert",
         ("Kennzahl", 1): "5 / 5", ("Kennzahl Text", 1): "Folds, in denen A‑FINAL vorn liegt",
         ("Kennzahl", 2): "0,235 → 0,291", ("Kennzahl Text", 2): "A‑FINAL gruppiert, mit → ohne cited"},
}

NOTES = {
    1: "Begrüßung. 20 Minuten, danach 10 Minuten Fragen. Roter Faden: Wir sagen vorher, wie ein Urteil einen anderen Fall zitiert. "
       "Unsere Basis sind die Ergebnisse aus Part 9: alle Modelle auf denselben, nach Urteil gruppierten Folds. Bestes Modell ist A-FINAL, "
       "logistische Regression mit 1- bis 3-Grammen, mit 0,235 Makro-F1. Der frühere Wert 0,353 stammt aus dem Zufallssplit und war zu optimistisch. "
       "Zweiter Faden: Wir rechnen mit und ohne die Klasse cited." + K +
       "• Datensatz: Ausschnitte aus australischen Urteilen, Label = Zitierrolle (cited, applied, followed …).\n"
       "• Gruppiert = Texte aus demselben Urteil nie gleichzeitig in Training und Test.\n• Parts 2 bis 7 Labs, Part 8 und 9 eigene Nachprüfung.",
    2: "Überblick über sieben Abschnitte. Alle Ergebniszahlen zeigen wir gruppiert, den Zufallssplit nur noch zum Vergleich. "
       "Und jede Ergebnisfolie zeigt mit und ohne cited." + K + "• Reihenfolge folgt der Pipeline.\n• Hauptzahl immer: gruppierte 5-fache CV.",
    3: "Unsere Aufgabe: Zitierrolle aus dem Urteilstext. cited ist fast die Hälfte der Daten, deshalb rechnen wir alles zweimal: "
       "mit cited (7 Klassen) und ohne cited (6 Klassen). Hauptmaß ist Makro-F1 in gruppierter 5-facher Kreuzvalidierung." + K +
       "- cited = 49 % der Texte\n- Makro-F1, weil Accuracy die große Klasse belohnt\n- gruppiert, weil sich Texte desselben Urteils gleichen",
    7: "Überleitung zu Abschnitt 02. Sprecher: Rrecaj. Erst das Sprachmodell, dann die N-Gramme im Klassifikator; dort sehen wir zum ersten Mal die gruppierte Zahl." + K +
       "• Sprachmodell = Wahrscheinlichkeit des nächsten Wortes.",
    9: "Logistische Regression mit allen Wörtern und 1- bis 3-Grammen ist unser bestes Modell, A-FINAL. Gruppiert gemessen: 0,235 gegen 0,206 "
       "für die Basis R0 mit 1 000 binären Wörtern, Vorsprung 0,029, in allen fünf Folds. Ohne cited: 0,291 gegen 0,237. Die Wahl, C = 10 und keine "
       "Gewichtung, ist in beiden Fällen dieselbe. Der Test im Zufallssplit lag bei 0,353; das war zu optimistisch, wie wir gleich in Abschnitt 03 zeigen." + K +
       "- N-Gramme helfen auch fair geprüft\n- Grafik: mit (Sand) und ohne cited (Terrakotta), gruppiert",
    10: "Viele Ideen bringen nichts. Klassengewichtung schadet ohne cited sogar um 0,022. Neu aus Part 9: TF-IDF mit denselben 1- bis 3-Grammen "
        "liegt gruppiert 0,020 unter binär, in allen fünf Folds. Die übrigen Karten sind aus Part 8 mit cited." + K +
        "- Nulleffekte sind auch Ergebnisse\n- TF-IDF: kein Vorteil",
    11: "Überleitung zu Abschnitt 03. Sprecher: Tahir-Sukumar. Bisher: N-Gramme gruppiert 0,235. Jetzt: Naive Bayes von Hand und die Frage, wie fair unser Split ist." + K +
        "• Klassifikation = aus dem Text die Zitierrolle vorhersagen.",
    12: "Spielregeln: Entscheidungen nur auf der Validierung. Hauptmaß ist die gruppierte 5-fache CV über 253 Gruppen; Testwerte sind nur noch retrospektiv. "
        "Mehrheitsklasse mit cited ist cited, ohne cited referred to; die Basis bleibt fast gleich." + K + "- Makro-F1 von 7 und 6 Klassen nicht 1:1 vergleichbar",
    13: "Log-Form und Laplace bleiben Pflicht, sonst Underflow bzw. Nullwahrscheinlichkeiten. Gruppiert erreicht Naive Bayes 0,193, ohne cited 0,235." + K + "- Log statt Produkt\n- Laplace-Glättung",
    14: "Ohne cited steigt Naive Bayes auch gruppiert in jeder der sechs Klassen, am stärksten referred to (0,25 auf 0,44). Im Zufallssplit war es 0,223 auf 0,271, "
        "die Richtung ist also dieselbe." + K + "- cited hat vor allem referred to geschluckt",
    15: "Hier kommt der Wendepunkt. Derselbe Absatz steht oft mehrfach im Datensatz, weil er mehrere Fälle zitiert. Zufällig gemischt landen fast gleiche Texte "
        "in Training und Test. Nach Urteil gruppiert fällt der Wert von 0,306 auf 0,194, ohne cited genauso. Mit kleineren oder größeren Gruppen bleibt die Rangfolge. "
        "Deshalb haben wir in Part 9 alle Modelle auf denselben gruppierten Folds neu gerechnet; das ist ab jetzt unsere Basis." + K +
        "- gruppiert ist ehrlicher\n- cited weg heilt das Leck nicht",
    16: "Überleitung zu Abschnitt 04. Sprecher: Tahir-Sukumar. Bisher: Naive Bayes gruppiert 0,193. Frage: Bringt ein Netz mehr?" + K + "• Netz kann komplexere Zusammenhänge lernen.",
    19: "Gruppiert erreicht das Lab-Netz 128/64/128 0,213, das kleinere 128/64 0,227. Der Unterschied ist unter unserer Schwelle von 0,015, also nicht belastbar. "
        "Die Überanpassung bleibt: im Zufallssplit Train 0,998, Test 0,41." + K + "- Netz lernt Train fast auswendig",
    20: "Alle neun Modelle auf denselben gruppierten Folds. Das Netz schlägt Naive Bayes belastbar, plus 0,022. Gegen die einfache logistische Regression R0 "
        "sind es nur 0,009, nur in 3 von 5 Folds; das ist nicht belastbar. Das Netz ist also nicht klar besser als ein lineares Modell." + K +
        "- Terrakotta = A-FINAL, Fehlerbalken = Streuung über die Folds",
    21: "Überleitung zu Abschnitt 05. Sprecher: Dimitriadis. Bisher: Netz gruppiert 0,213. Frage: Hilft eine dichtere Eingabe?" + K + "• binär, TF-IDF, word2vec",
    22: "Drei Repräsentationen. Binär bleibt vorn, gruppiert A-FINAL 0,235. TF-IDF bringt keinen Vorteil, gruppiert sogar belastbar 0,020 schlechter. "
        "word2vec-Mittelwerte erreichen gruppiert nur 0,183 roh bzw. 0,189 standardisiert." + K + "- binär gewinnt",
    23: "Bei word2vec kollabiert alpha 1,0 in beiden Fällen zur Mehrheitsklasse. Mit cited gewann 0,0001, ohne cited 0,1: die einzige Entscheidung, die cited umdreht. "
        "Part 9: Standardisieren behebt zwar den Kollaps, ist gruppiert aber nur 0,006 besser als roh, nicht belastbar." + K + "- starke Regularisierung = Mehrheit raten",
    24: "Gruppiert liegt word2vec gleichauf mit Naive Bayes und klar hinter den Binärvektoren: standardisiert gegen Netz binär minus 0,025, in keinem Fold besser. "
        "Die Klassen-Mittelwerte sind fast identisch; Embeddings erfassen das Rechtsgebiet, nicht die Zitierrolle." + K + "- Mittelwert verwischt die Rolle",
    25: "Überleitung zu Abschnitt 06. Sprecher: Dimitriadis. Jetzt ohne Labels: Welche Themen findet LDA?" + K + "• LDA braucht keine Labels, daher kein gruppierter Vergleich.",
    29: "Überleitung zum Fazit. Sprecher: Dimitriadis. Zuerst der gruppierte Gesamtvergleich, dann mit und ohne cited, dann das Gesamtbild." + K + "• Fazit = was bei fairer Prüfung hält.",
    "P": "Part 9 beantwortet die offene Frage aus Part 8: Hält die Rangfolge, wenn alle Modelle auf denselben gruppierten Folds gemessen werden? "
         "Die Grafik zeigt die Paarvergleiche mit 95-%-Intervall. Terrakotta ist belastbar: Unterschied mindestens 0,015 und Intervall ohne null. "
         "A-FINAL gewinnt gegen alle, in 5 von 5 Folds. Netz gegen R0 und w2v standardisiert gegen roh sind nicht belastbar. "
         "Vokabular, Wortlisten, IDF und Scaler werden nur im Trainingsfold gelernt. Kein t-Test, weil sich die Folds Trainingsdaten teilen. "
         "Die Demos öffnen sich offline im Browser, danach mit Alt+Tab zurück." + K +
         "- Belastbar = Δ ≥ 0,015 und Intervall ohne 0\n- rechts: in wie vielen Folds besser",
    30: "Mit und ohne cited, jetzt gruppiert: Naive Bayes 0,193 auf 0,235, R0 0,206 auf 0,237, A-FINAL 0,235 auf 0,291. Die Reihenfolge bleibt. "
        "Werten wir cited und referred to zusammen, steigen alle um etwa 0,02, die Rangfolge bleibt auch dann. Netze und word2vec haben wir ohne cited "
        "nur im Zufallssplit gerechnet, deshalb stehen sie hier nicht." + K + "- links mit, rechts ohne cited\n- 6 und 7 Klassen nicht 1:1 vergleichbar",
    32: "Gesamtbild: Fair gemessen sinken alle Werte, A-FINAL bleibt aber belastbar vorn. Das Netz ist nicht belastbar besser als die einfache LogReg, "
        "TF-IDF bringt keinen Vorteil. cited ist eine Häufigkeitsklasse: ohne sie steigen alle Modelle, die Befunde bleiben. "
        "Grenzen: keine neue unabhängige Testmenge, Gruppen nur angenähert, menschliche Gegenprüfung vorbereitet, aber nicht durchgeführt." + K +
        "- 0,235 ist die ehrliche Zahl\n- cited = Häufigkeit",
    33: "Dank und Überleitung zu den Fragen. Antworten zu typischen Fragen in Docs/Pruefungsfragen_Praesentation.md." + K +
        "• Drei Zahlen: 0,353 → 0,235 durch fairen Split; A-FINAL 5/5 Folds; ohne cited 0,291.",
}

TOC = [
    ("01", "DATEN & VORVERARBEITUNG", "cited ist 49 % der Daten: der Ausgangspunkt  ·  Rrecaj", "01–06"),
    ("02", "SPRACHMODELLE & N-GRAMME", "Perplexität, N-Gramme gruppiert 0,206 → 0,235  ·  Rrecaj", "07–10"),
    ("03", "KLASSIFIKATION & SPLIT", "Naive Bayes 0,193; warum wir gruppiert prüfen  ·  Tahir-Sukumar", "11–15"),
    ("04", "NEURONALE NETZE", "Netz 0,213: vor Naive Bayes, nicht vor R0  ·  Tahir-Sukumar", "16–20"),
    ("05", "REPRÄSENTATIONEN", "TF-IDF ohne Vorteil, word2vec 0,189  ·  Dimitriadis", "21–24"),
    ("06", "TOPIC MODELING", "LDA findet Rechtsgebiete  ·  Dimitriadis", "25–28"),
    ("07", "FAZIT", "Alle 9 Modelle gruppiert, mit und ohne cited  ·  Dimitriadis", "29–33"),
]

PICTURES = {9: "Q2_mit_ohne_gruppiert.png", 20: "Q1_gruppiert_alle.png", "P": "Q3_paarvergleiche.png"}
LINKS = {"▶ Demo: Modellvergleich und Folds": "demos/modellvergleich.html", "▶ Demo: LDA‑Themenzahl K": "demos/lda_themenzahl.html"}

SEC = [0] * 6 + [1] * 4 + [2] * 5 + [3] * 5 + [4] * 4 + [5] * 4   # Folien 1–28
ORDER = [(i, SEC[i - 1]) for i in range(1, 29)] + [(29, 6), ("P", 6), (30, 6), (32, 6), (33, 6)]
TRANSITIONS = {7, 11, 16, 21, 25, 29}


def main():
    prs = Presentation(str(PPTX))
    old = list(prs.slides)
    assert len(old) == 33 and "Part 9" in old[30].shapes[0].text_frame.text, "unerwarteter Ausgangsstand"
    # neue Part-9-Folie im Deck-Design: Kopie von Folie 20 (Stichpunkte + Grafik), Bild separat
    src = old[19]
    p9 = duplicate(prs, src)
    g = named(src, "Grafik")[0]
    pic = p9.shapes.add_picture(str(HERE / "grafiken" / PICTURES["P"]), g.left, g.top, g.width, g.height)
    pic.name = "Grafik"
    # alte, ungestaltete Part-9-Folie entfernen
    lst = prs.slides._sldIdLst
    rid = lst[30].rId
    prs.part.drop_rel(rid)
    lst.remove(lst[30])
    slides = {i: old[i - 1] for i in range(1, 34) if i != 31}
    slides["P"] = p9
    seq = [slides[o] for o, _ in ORDER]
    reorder(prs, seq)
    units = [sum(1 for o, s in ORDER if s == i and o not in TRANSITIONS) for i in range(7)]
    n = len(seq)
    for pos, ((o, sec), slide) in enumerate(zip(ORDER, seq), 1):
        before = sum(1 for oo, ss in ORDER[:pos - 1] if ss == sec and oo not in TRANSITIONS)
        progress(slide, units, sec, max(1, before + (0 if o in TRANSITIONS else 1)))
        num, label, chip_w = C.SECTIONS[sec]
        for s in named(slide, "Seitenzähler"):
            set_text(s, f"{pos:02d} / {n}")
        for s in named(slide, "Abschnitt"):
            set_text(s, f"{num}  {label}"); s.width = chip_w
        for key, text in TEXTS.get(o, {}).items():
            name, idx = key if isinstance(key, tuple) else (key, 0)
            set_text(named(slide, name)[idx], text)
        if o in NOTES:
            slide.notes_slide.notes_text_frame.text = NOTES[o]
        if o in PICTURES and o != "P":
            replace_picture(slide, HERE / "grafiken" / PICTURES[o])
    for p in named(p9, "Stichpunkte")[0].text_frame.paragraphs:
        if p.text in LINKS:
            p.runs[0].hyperlink.address = LINKS[p.text]
    C.TOC[:] = TOC
    C.toc(seq[1], set_text, named)
    sp = [pt for pt in prs.part.package.iter_parts() if str(pt.partname).startswith("/ppt/slides/slide")]
    for i, pt in enumerate(sp):
        pt.partname = PackURI(f"/ppt/slides/slide{i + 1}.xml")
    prs.save(str(PPTX))
    print("Folien:", n)


if __name__ == "__main__":
    main()
