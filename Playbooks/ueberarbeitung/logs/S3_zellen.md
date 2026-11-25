# S3 Zuordnung Part 4: alt (Stand fd3d3bb) -> neu

Alt 32 Zellen (Z0 bis Z31), neu 34 Zellen (Z0 bis Z33). Es wurde nichts eingefügt oder geteilt vor dem Ende: **Z0 bis Z31 behalten ihren Index.** Neu sind nur Z32 und Z33. Nachgezählt gegen `git show fd3d3bb:results/Part4_Classification_NaiveBayes.ipynb`.

| neu | alt | Inhalt | Art | Änderung in S3 |
|---|---|---|---|---|
| 0–31 | 0–31 | unverändert im Index | – | Inhalt geändert in Z1, Z5, Z9, Z11, Z19, Z21, Z25 (Code) und Z8, Z14, Z18, Z22, Z26, Z29, Z31 (Markdown) |
| 1 | 1 | Imports, `P2`/`P3` lesen, SHA-256-Prüfung, `SEED = P2["seed"]` | C | Übergabe Part 2/3 |
| 5 | 5 | P2 Duplikate, `assert` gegen `P2["counts"]` | C | Kette sichtbar |
| 9 | 9 | Token-Cache, Split, `SIZES_BEFORE` | C | Größen vor Klassenfilter merken |
| 11 | 11 | Naive Bayes, Selbsttest gestrichen | C | kein Folienbeispiel mehr |
| 19 | 19 | P6 OOV, Vergleich mit Part 3 | C | Zeile OOV 2,37 % gegen 30,11 % |
| 21 | 21 | P7 leere Samples, Demo mit leerer Tokenliste | C | Ergebnis `cited` |
| 25 | 25 | P9, Vorhersageverteilung ohne Glättung | C | 1 659 mal `cited` |
| 32 | – | Gegenprobe `nlp_utils.classification` (Splits, Vokabular, Test-Metriken, Toleranz 1e-9) | C | neu |
| 33 | – | `update_decisions("files/part4_decisions.json", …)` | C | neu |
