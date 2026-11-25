# S4 Zuordnung Part 5: alt (Stand fd3d3bb) -> neu

Alt 29 Zellen (Z0 bis Z28), neu 30 Zellen (Z0 bis Z29). Es wurde nichts eingefügt oder geteilt vor dem Ende: **Z0 bis Z28 behalten ihren Index.** Neu ist nur Z29. Nachgezählt gegen `git show 46b9f2a:results/Part5_Classification_NeuralNetworks.ipynb` (dort identisch mit fd3d3bb).

| neu | alt | Inhalt | Art | Änderung in S4 |
|---|---|---|---|---|
| 0–28 | 0–28 | unverändert im Index | – | Inhalt geändert in Z1, Z3, Z5, Z10, Z16 (Code) und Z9, Z14, Z15, Z17, Z21, Z24, Z28 (Markdown) |
| 1 | 1 | Imports, `P4` lesen, `assert` Splitgrößen und Klassen gegen `P4` | T | Übergabe Part 4 → 5 |
| 3 | 3 | `per_class_top_words` statt Inline-Schleife, Überschneidung mit der globalen Liste | T | Liste identisch inkl. Reihenfolge (Preflight), 916 jetzt im Output |
| 5 | 5 | Binärvektoren, zusätzlich Anteil Einsen der globalen Liste | T | 7,90 % (trainiert) gegen 8,10 % (global) |
| 10 | 10 | Vorwärtsdurchlauf von Hand; Block (a) mit dem Folienbeispiel gelöscht, Maßstab ln 7 | T | kein Folienbeispiel mehr |
| 16 | 16 | Naive Bayes: `assert` gegen `P4["test"]`, Zeile „Naive Bayes (Pro-Klasse-Liste)“ | T | Literal ersetzt, Vergleich auf gleicher Wortliste |
| 29 | – | `update_decisions("files/part5_decisions.json", results=…)` | T | neu |

Vorab-Notebook `Part5_Vorabpruefung.ipynb`: nur Z0 (Markdown), „Seed-Standardfehler“ → „Seed-Standardabweichung“. Kein Neulauf.
