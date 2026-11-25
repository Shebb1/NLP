FREIGABE: ja

# Schlussprüfung Part 7 (Fable, nach Sonnet und Opus)

Geprüft: `results/Part7_TopicModeling.ipynb` (27 Zellen, Stand Commit 76f65a3 plus die Korrektur unten), `results/files/part7_decisions.json`, `results/Part7_Vorabpruefung.ipynb` (nur Diff), die drei pyLDAvis-HTMLs, Lab-Folie *Tasks for today* (`7-TopicModeling_Lab.pdf`, gelesen), Akzeptanzkriterien S6 aus `Phase2_Playbook.md`.

## Korrektur in der Schlussprüfung

Ein sachlicher Fehler im Markdown (Z7 und Z25), sonst nichts geändert:

- Das Notebook nannte `mr` als „echten Rest in den Top-Wörtern“ mit „3206 Train-Dokumente im Wörterbuch“. Das stimmt nicht. `mr` steht in 3206 Train-Dokumenten der Part-4-Tokens, hat aber nur zwei Buchstaben und fällt deshalb mit den Kurztokens von Variante C weg. Es steht weder im Wörterbuch (5307 Wörter) noch in einem Topic. Nachgerechnet mit `apply_variant` und `build_corpus` auf dem Train-Set.
- Z7 sagt jetzt: Reste in den Top-Wörtern sind `amp` und `pty`. `mr` (Kurztoken) und `ltd` (`no_above=0.5`) stehen in den Part-4-Tokens, aber nicht in den Topics. Die zwei Zahlen 3206 und 6666 habe ich gestrichen, weil kein Output des Notebooks sie zeigt. Z25 nennt nur noch `amp` und `pty`.
- Die Änderung ist Klasse M (nur Markdown). Laut Playbook gibt es dafür keinen Neulauf, die Outputs bleiben gültig. Maßgeblich ist der vollständige Lauf von Sonnet (`logs/S6_part7.log`).
- Der Fehler kommt aus der Vorgabe: `Phase2_Playbook.md` (S6, Zeile Z4/Z7/Z25) und `pruefbericht_part7.md` (E2) führen `mr` und `ltd` als Reste in den Topics. Für S8 bis S10 (Docs, Gesamtübersicht, Folien) gilt: nur `amp` und `pty` nennen.

## Prüfpunkte

| Punkt | Ergebnis | Beleg |
|---|---|---|
| Notebook lief fehlerfrei | ja | `execution_count` 1 bis 15 lückenlos, 0 Error-Outputs, keine Code-Zelle ohne Output. Das Log endet mit `Writing 629601 bytes to Part7_TopicModeling.ipynb`. Die `KeyError`-Tracebacks im Log stammen vom joblib-`resource_tracker` beim Aufräumen der Worker, nicht aus einer Zelle |
| Lab-Aufgabe 1 (Topic-Modell mit gensim, Vorverarbeitung) | sichtbar | Z3 bis Z6: Wörterbuch 5307 Wörter, 3 Modelle K=15, Topic-Tabelle mit c_v je Topic, Stabilität, Beispieldokumente; Auswertung Z7 |
| Lab-Aufgabe 2 (pyLDAvis, `gensim_models`) | sichtbar | Z9 (interaktive Darstellung, HTML gespeichert), Z10 (statische Karte); Auswertung Z11 |
| Lab-Aufgabe 3 (Topics deuten, Klassen, Datensatz, Einsatz) | sichtbar | Z13 (Wörter und Beispiel je Topic), Z16 (Klassenanteile, Heatmap), Z17 (NMI, Makro-F1); Antworten Z14, Z18 und Z19 (3c direkt bei der Aufgabe) |
| Lab-Aufgabe 4 (verschiedene Themenzahlen) | sichtbar | Z20 bis Z23: K=7, 15, 30 je 3 Seeds, Topic-Listen, Kosinus-Vergleich, Karten; Auswertung Z24 |
| Lab-Wortlaut | stimmt | Die Folie sagt „e.g. via the class LdaModel“. Z0 und Z25 geben das richtig wieder |
| Vorgänger-Ergebnisse aus Datei | ja | Z1 liest `part2/4/5/6_decisions.json`, `assert` auf Splitgrößen und Klassen lief durch. Die Vergleichszahlen 0,223 / 0,277 / 0,259 und die `amp`-Zahl 3713 kommen aus den Dateien |
| Nur eigene Daten | ja | Splits und Tokens über `load_part4_splits`, Beispiele aus dem Train-Set, Kürzel-Liste aus dem Datensatz berechnet. Keine Folienbeispiele als Daten. Testmenge nicht benutzt |
| Akzeptanz 1: strenges JSON | ja | `parse_constant=lambda c: 1/0` läuft durch. Alle alten Schlüssel gleich dem Stand vor S6 (nur `NaN` → `null` in `evidence.V4_c_v`), neu nur `results` |
| Akzeptanz 2: Kennzahlen ±0,005 | ja | c_v 0,4805 ± 0,0201; NMI 0,0069 / 0,0214; F1 0,154 / 0,090 |
| Akzeptanz 3: Formulierungen | ja | „anderer Split“ und „kein Rauschwort“ kommen nicht vor |
| Akzeptanz 4: Vorab-Notebook | ja | Diff gegen 3636ac1: nur Markdown-Zelle Z32 |
| Akzeptanz 5: Outputs, 3c, HTML | ja | siehe oben; drei HTML-Karten vom Lauf (07:13 und 07:21 Uhr) |
| Zahlen Notebook = JSON | ja | Topic-Tabelle Z4, Seeds Z3, Stabilität Z5, NMI und F1 Z17, K-Tabelle Z20 stimmen mit `results` überein |
| Zahlen im Markdown = Outputs | ja (nach der Korrektur) | Z7, Z11, Z14, Z18, Z19, Z24, Z25 einzeln gegen die Outputs gelesen |
| Kartenauswertung Z11 | stimmt | Aus den MDS-Koordinaten in `Part7_pyLDAvis_K15.html` nachgerechnet: die sechs nächsten Paare sind 6–13, 1–10, 3–9, 5–6, 1–4, 11–12, wie im Text. Am weitesten abseits liegen 0 und 8, auf Platz drei gleichauf 9 und 12 |
| Tests | grün | `pytest tests/`: 22 von 22 |

## Hinweise (kein Freigabe-Hindernis)

- `nlp_utils/loading.py` wurde in S6 geändert (eine Zeile: `update_decisions` wandelt auch ein altes `NaN` in vorhandenen Schlüsseln in `null`). Das Playbook erlaubt Änderungen an `nlp_utils` sonst nur in Abschnitt 1.5. Die Änderung war nötig, weil der Lauf sonst an `evidence.V4_c_v` abbricht, sie ändert nichts an Dateien ohne `NaN`, und ein Test deckt sie ab.
- Die K=15-Zeile in Z20 wird neu gemessen und weicht in der vierten Nachkommastelle von Z3 ab (Topics je Dokument 2,8476 gegen 2,8464). Gerundet sind die Werte gleich.
- Z24 und Z25 nennen das Maximum des Held-out-Bounds bei K = 3 bis 5. Diese Zahl steht im Vorab-Notebook (Auswertung V7), nicht in einem Output des Haupt-Notebooks, das nur K = 7, 15, 30 trainiert.
- Z1 druckt `DEC` ohne `results`, weil die Datei zu Beginn des Laufs den Schlüssel noch nicht hatte. Bei einem weiteren Lauf wäre der Ausdruck länger, die Zahlen blieben gleich.
- Die Foliennummern der Vorlesung im Text (21, 22, 65, 84/85, 92, 93 u. a.) habe ich nicht an der Vorlesungs-PDF nachgelesen. Selbst gelesen habe ich nur die Lab-Folie.
- Offen und nicht Teil dieses Auftrags: S7 (`check_kette.py`) und S8 bis S10 (Docs, Gesamtübersicht, Folien nennen noch den alten Stand).
