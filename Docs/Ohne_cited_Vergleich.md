# Mit und ohne cited: was sich ändert und was bleibt

Quelle aller Zahlen „ohne cited“: `results/Nachrechnung_ohne_cited.ipynb`, gespeichert in `results/files/ohne_cited_kennzahlen.json`.
Zahlen „mit cited“: Notebooks Part 4 bis 8. Gleicher Split (Seed 42), cited-Texte nur entfernt: jeder übrige Text liegt im selben Teil wie vorher.
Entscheidungen fallen auf Validierung, Testwerte sind retrospektiv. Unterschiede zählen nur über dem Seed-Rauschen.

**Wichtig:** Makro‑F1 über 7 Klassen (mit) und über 6 Klassen (ohne) ist nicht 1:1 vergleichbar. Deshalb stehen unten auch die F1 je Klasse und die Mehrheits-Basis.

## Kurzfassung

- Jeder Makro‑F1 steigt um 0,05 bis 0,07. Die Reihenfolge der Modelle bleibt gleich.
- Eine einzige Entscheidung kippt: alpha bei word2vec (0,0001 → 0,1).
- Bei den übrigen Entscheidungen bleibt die Wahl dieselbe. Beim Netz-alpha wird nur die Begründung schwächer.
- Unverändert sind die Befunde: Überanpassung, Split-Leck, und dass die Themen Rechtsgebiete sind, keine Zitierrollen.
- Deutung: cited ist eine Häufigkeitsklasse, kein eigenes Sprachmuster.

## Daten

| | mit cited | ohne cited |
|---|---|---|
| Klassen | 7 | 6 |
| Texte Train / Val / Test | 13 306 / 1 659 / 1 665 | 7 329 / 890 / 920 |
| Größte Klasse (Train) | cited 44,9 % | referred to 33,2 % |
| Mehrheit, Test-Accuracy | 0,447 | 0,333 |
| Mehrheit, Test-Makro‑F1 | 0,088 | 0,083 |

cited macht 48,9 % der Rohdaten aus.

## Ergebnisse je Teil

| Teil | Kennzahl | mit | ohne | Entscheidung |
|---|---|---|---|---|
| Naive Bayes (Part 4) | Test-Makro‑F1 | 0,223 | 0,271 | gleich (Log + Laplace) |
| | Test-Accuracy | 0,312 | 0,319 | |
| | Val-Makro‑F1 | 0,245 | 0,284 | |
| Netz binär (Part 5) | Seed-Rauschen (Std) | 0,0145 | 0,012 | |
| | bestes alpha, Vorsprung | 1,0, +0,023 | 0,1, +0,003 (im Rauschen) | **bleibt 1,0**, Begründung schwächer |
| | Test-Makro‑F1 128/64/128 | 0,277 | 0,347 | |
| | Test-Makro‑F1 128/64 | 0,295 | 0,340 | |
| | Train- / Test-Accuracy | 0,998 / 0,406 | 0,996 / 0,399 | Überanpassung bleibt |
| word2vec (Part 6) | gewähltes alpha (Val) | 0,0001 (0,272) | 0,1 (0,344) | **kippt** |
| | alpha 1,0 | nur cited, 0,090 | 93 % referred to, 0,102 | Kollaps in beiden Fällen |
| | Test-Makro‑F1 | 0,259 | 0,307 | |
| | Kosinus der Klassen-Mittelwerte | 0,995–0,9995 | 0,995–0,999 | gleich |
| LDA (Part 7) | NMI Train / Val | 0,007 / 0,021 | 0,010 / 0,034 | Klassenbezug bleibt fast null |
| | LogReg auf Themenanteilen (Val) | 0,154 | 0,210 | |
| | Themen | Rechtsgebiete | dieselben Rechtsgebiete | |
| LogReg (Part 8) | Val R0 → 1–3-Gramme | 0,271 → 0,395 | 0,314 → 0,430 | gleich (C = 10) |
| | Gewichtung balanced (Val) | ≤ 0,002 Unterschied | 0,409, also −0,022 | gleich: keine Gewichtung |
| | Test-Makro‑F1 1–3-Gramme | 0,353 | 0,403 | |
| | Test-Accuracy | 0,490 | 0,463 | beide über Mehrheit |
| | Gruppierte CV R0 → final | 0,206 → 0,235 | 0,254 → 0,284 | Vorsprung in allen 5 Folds |
| Split (Part 8) | zufällig → gruppiert | 0,306 → 0,194 | 0,380 → 0,256 | Leck bleibt (−0,112 / −0,124) |

## F1 je Klasse (Naive Bayes, Test)

| Klasse | mit | ohne |
|---|---|---|
| applied | 0,207 | 0,279 |
| considered | 0,172 | 0,255 |
| discussed | 0,107 | 0,137 |
| distinguished | 0,147 | 0,221 |
| followed | 0,159 | 0,259 |
| referred to | 0,280 | 0,475 |
| cited | 0,493 | – |

Alle sechs verbleibenden Klassen gewinnen. referred to gewinnt am meisten. Mit cited war die häufigste Verwechslung cited → referred to (124 Fälle), ohne cited ist es applied → referred to (55).

## Nicht nachgerechnet

- Preprocessing-Varianten, Early Stopping, Kontextfenster und Fall-Titel (Part 8, E2 und E4 bis E7) sind nur mit cited gemessen.
- Die K-Wahl bei LDA (K = 15) ist nur mit cited gemessen und ohne cited übernommen.
- Das Sprachmodell (Part 3) und die Vorverarbeitung (Part 2) nutzen keine Labels und sind daher unabhängig von cited.

## Präsentation

`results/Abschlusspraesentation_1F.pptx` hat 32 Folien. Abschnitt 07 ist aufgelöst: N-Gramme und Nulleffekte stehen unter 02, der Split unter 03. Jede Ergebnisfolie zeigt mit → ohne. Die Folie 30 fasst alle Paare zusammen.
