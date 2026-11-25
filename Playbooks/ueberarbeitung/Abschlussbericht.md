# Abschlussbericht Überarbeitung

Stand: 2026-11-25. Branch `Überarbeitung`. **Nichts in master geändert, nichts gemergt, kein PR.**

## Kurz gesagt

Alle Parts (2 bis 7) und die Gesamtdokumente (Docs, Gesamtübersicht, Präsentation, Prüfungsfragen) sind überarbeitet und von der Schlussprüfung freigegeben (`freigabe_part2.md` bis `freigabe_part7.md`, `freigabe_docs.md`, jeweils `FREIGABE: ja`). Die Kennzahlen haben sich **nicht** verändert. Die Arbeit betraf vor allem Aufbau, Nachvollziehbarkeit, Folienbezug und Zahlen, die jetzt aus Dateien statt aus Literalen kommen. Zwei Punkte musst du selbst entscheiden: N1 (Ethics-Lab) und N9 (KI-Kennzeichnung).

## 1. Status je Part, alte und neue Kennzahlen

Vergleich mit `git diff origin/master` der Decisions-Dateien und Notebooks. Für Part 2 bis 4 gab es auf master noch keine Decisions-Datei; die alten Werte stammen aus den Notebook-Outputs, die Freigaben bestätigen den Gleichstand nach dem Neulauf.

| Part | Status | Kennzahl | alt (master) | neu | Was sich geändert hat |
|---|---|---|---|---|---|
| 2 Preprocessing | freigegeben | 24 985 Zeilen, 17 920 eindeutige Texte, Preprocessing-Hash `4dabaf42…` | gleich | gleich | neue `part2_decisions.json`; neu nur der Block `sample.stopwords` (NLTK 198, spaCy 326) |
| 3 N-Gramme | freigegeben | Perplexität Unigram / Bigram interpoliert (mit Markern) | 720,9 / 156,9 | 720,9 / 156,9 | neue `part3_decisions.json`; Foliensatz der Reduktion richtig benannt (Folie 9 von `12-IntroductionPreproc_Lab`) |
| 4 Naive Bayes | freigegeben | Test-Accuracy / Makro-F1 | 0,3117 / 0,2234 | 0,3117 / 0,2234 | neue `part4_decisions.json`; „0,091“ → 0,090 (doppelt gerundet), pro Klasse 0,240 |
| 5 Neuronales Netz | freigegeben | Test 5 Seeds Accuracy / Makro-F1 | 0,4058 / 0,2773 | 0,4058 / 0,2773 | JSON um `results` ergänzt; Folienbeispiel (`J(W) = 1,03`) entfernt; Notebook neu ausgeführt |
| 6 Embeddings | freigegeben | Test 5 Seeds Accuracy / Makro-F1 | 0,3834 / 0,2587 | 0,3834 / 0,2587 | JSON um `results` ergänzt; Vorgänger-Werte werden aus Dateien gelesen und per `assert` geprüft |
| 7 Topic Modeling | freigegeben | c_v (K = 15), NMI, Makro-F1 | 0,4805 | 0,4805 ± 0,0201; NMI 0,0069 / 0,0214; F1 0,154 / 0,090 | JSON um `results` ergänzt, `NaN` → `null` (strenges JSON); pyLDAvis-HTMLs neu erzeugt |
| Docs, Übersicht, Folien, Fragen | freigegeben | – | – | – | Schema Aufgabe/Möglichkeiten/Bedeutung/Wahl, Zahlen aus den JSON, Vorlesungsnummern vereinheitlicht, neue Fragen 11 bis 13, `check_zahlen.py` als Konsistenzprüfung |

Zusätzlich: `nlp_utils/loading.py` und Tests ergänzt; `nlp_utils/preprocessing.py` unverändert; `pytest`: 21 von 21 grün (laut Freigaben).

## 2. Entscheidungen und Begründung

Die Belege stehen in `results/files/partN_decisions.json`.

- **Part 3:** Variante `lm` (Vollformen, Stoppwörter bleiben), weil ein Sprachmodell den Satzbau modelliert. 3 000 von 17 920 Texten wegen der spaCy-Laufzeit; die Folien erlauben eine dokumentierte Reduktion. λ = 0,8 auf Held-out gewählt, nicht auf Test.
- **Part 4:** 7 Klassen (mindestens 30 Val-Beispiele), globale Top-1000-Liste, OOV verwerfen, Log-Raum, Add-1. Jede Wahl per Val-Vergleich belegt.
- **Part 5:** Netz 128/64/128, ReLU, alpha 1,0, Pro-Klasse-Wortliste. **V9** bleibt bewusst offen eingeordnet: bei alpha 1,0 kein messbarer Vorteil der Pro-Klasse-Liste (0,2982 gegen 0,3005), beibehalten, weil das Lab sie erlaubt und Part 6 darauf aufbaut. Neu entscheiden kostet über 5 Stunden Rechenzeit.
- **Part 6:** word2vec-Mittelwert auf Originalformen (Variante B, Val 0,2742 gegen 0,2595), alpha 0,0001, weil alpha 1,0 das Netz kollabieren lässt.
- **Part 7:** LDA, K = 15, Tokenquelle C (ohne Fundstellen-Kürzel), no_below 20, no_above 0,5, alpha auto. LDA knapp vor NMF (c_v 0,4805 gegen 0,4719).
- **Docs:** Foliennummern an den PDFs nachgeschlagen; Vorlesungen nach Titelfolie gezählt (Language Modeling = Vorlesung 3). Verbleibende Zahlen, die `check_zahlen.py` meldet, sind in `logs/S12_ausnahmen.md` begründet.

## 3. Offene Punkte: was du tun musst

1. **N1 Ethics-Lab (`07 - Ethics`):** entscheiden, ob es bearbeitet wird. Bewusst nicht angefasst.
2. **N9 KI-Kennzeichnung:** entscheiden, ob und wie die Abgabe die KI-Nutzung kennzeichnet.
3. **Part 6, Foliennummern 61 und 68:** nicht an der PDF geprüft (siehe `freigabe_part6.md`). Bitte kurz in der Vorlesungs-PDF nachsehen.
4. **Optional:** Part 3 L5 (`nltk.lm`) ist nicht umgesetzt; V9 (siehe oben) ist nur dokumentiert.
5. **Branch prüfen und selbst mergen:** Diff `origin/master..Überarbeitung` durchsehen (vor allem `results/Abschlusspraesentation_1F.pptx`), dann selbst in master übernehmen.

## 4. Commits des Branches (`git log --oneline origin/master..HEAD`)

```
a3c416b Überarbeitung Schlussprüfung Docs: Frage 10 an Folie 85 angeglichen, freigabe_docs.md ergänzt (Folie 68 als Bild, Folie 14)
e6cea44 Überarbeitung S8 bis S12: Schlussprüfung Docs (0,240, Vorlesungsnummern, Zitat Folie 85, freigabe_docs.md)
7607260 WIP: Pause während Docs-Überarbeitung (Opus)
e039335 Überarbeitung S9 bis S11: Nachbesserung (Prüftabellen zurück, unbelegte Folienangaben entfernt, Labels, Notizen gekürzt)
806d07b Überarbeitung S12: Konsistenzlauf (check_zahlen.py, 0,090 statt 0,091, Ausnahmen begründet)
c21df07 Überarbeitung S11: Prüfungsfragen (Zahlen, Folien, neue Fragen 11 bis 13)
8361096 Überarbeitung S10: Präsentation (Folientexte, Quellen, G2 und G3 aus den JSON)
9640888 Überarbeitung S9: Gesamtübersicht (Kette, Schema je Part, Zahlen aus den JSON)
1352b88 Überarbeitung S8: Docs je Part nach Schema Aufgabe, Möglichkeiten, Bedeutung, Wahl (neu Ue3)
d8af11c Überarbeitung Part 7: Schlusspruefung
76f65a3 Überarbeitung Part 7: Ueberarbeitung
055486e Überarbeitung Part 7: Ausfuehrung
3636ac1 Überarbeitung Part 6: Schlusspruefung (Freigabe praezisiert)
a1dcf8e Überarbeitung Part 6: Schlusspruefung
d14ff55 Überarbeitung Part 6: Ueberarbeitung
40639f7 Überarbeitung Part 5: Schlusspruefung (Freigabe praezisiert)
3f7d019 Überarbeitung Part 5: Schlusspruefung
46b9f2a Überarbeitung Part 4: Schlusspruefung
0ae9231 Überarbeitung Part 4: Ueberarbeitung
4bbdef0 Überarbeitung Part 4: Ausfuehrung
c9c1e76 Überarbeitung Part 3: Schlusspruefung
9a55df5 Überarbeitung Part 3: Ueberarbeitung
978b8a3 Überarbeitung Part 3: Ausfuehrung
7fc416e Überarbeitung Part 2: Schlusspruefung
752c58d Überarbeitung Part 2: Ueberarbeitung
324fc0c Überarbeitung Part 2: Ausfuehrung
e023ae4 Phase 1: Pruefberichte, Gesamtbericht, Phase-2-Playbook
fd3d3bb Playbook: Reihenfolge Sonnet -> Opus -> Fable
fb927fd Playbook: Folienquelle eingetragen
d72373b Playbook fuer naechtliche Gesamtueberarbeitung (nur Plan)
(plus dieser Commit: Abschlussbericht)
```

## 5. Hinweis

Nichts in master. Alle Änderungen liegen nur auf dem Branch `Überarbeitung`. `data/` ist unverändert.
