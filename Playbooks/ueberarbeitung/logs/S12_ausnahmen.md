# S12 Ausnahmen des Konsistenzlaufs (`check_zahlen.py`)

Das Skript meldet nur Zahlen, die in keiner `results/files/part*_decisions.json` und in keinem Notebook-Output stehen. Die Tokens in Backticks unten gelten als begründet und werden unterdrückt.

| Zahl | Wo | Begründung |
|---|---|---|
| `0,481` | Ue7, Gesamtübersicht, Folie 15 | c_v-Mittel über 3 Seeds. Der Output zeigt 0,4805 (4 Stellen), die JSON 0,4804967; die Notebooks (Part 7 Z7, Z25) runden auf 0,481. Streng gerundet wäre es 0,480. Der Wert ist in allen Dokumenten einheitlich 0,481 wie in den Notebooks. Eine Korrektur gehört in Part 7 (Markdown) und ist nicht Teil dieses Schritts. |
| `16 630` | Folie 7 (Notiz) | Summe der Splitgrößen nach Klassenfilter 13 306 + 1 659 + 1 665 (`part4_decisions.json`, `split_sizes.nach_klassenfilter`). |
| `1 180`, `31 000`, `700 000` | `build_pptx.charts()` | Achsengrenzen (`xmax`) der Balkendiagramme, keine Messwerte. |

Nicht mehr gemeldet, weil behoben: 0,091 → 0,090 (Val-Makro-F1 ohne Glättung, JSON 0,0905; das Notebook schreibt 0,090), Vorzeichen bei Held-out-Bound und V5-Bound (−7,368 usw., das Skript vergleicht Beträge), „6 300“ (Satzzusammenhang „Part 6 300 gemittelte Werte“, Formulierung geändert).

Altwerte, die nirgends mehr stehen dürfen (Negativ-grep über `Docs/*.md` und `stufe3_slides.json`): 157,9 · 158,4 · λ = 0,7 · „2 statt 3“ · „U.S.“ · „rund 100“ · „Lücke: kein Folienbezug“ · „anderer Split“ · „kein Rauschwort“ · „nicht im Projekt“ · 1,03 · 6,1e. Ergebnis: keine Treffer. 13,7 % steht nur noch als V3-Messwert in Ue7 und der Gesamtübersicht (Rauschwörter in den Top-10 ohne Bereinigung), nicht mehr als Folienaussage.

## Nachtrag Schlussprüfung (Fable)

Das Skript erkennt Rundungsfälle nicht, weil es eine Zahl schon durchlässt, wenn sie zu irgendeiner der 1 765 Quellzahlen passt. Drei Stellen sind deshalb von Hand entschieden, jeweils nach der Regel „Docs schreiben, was das Notebook schreibt“:

| Zahl | Wo | Entscheidung |
|---|---|---|
| 0,240 (vorher 0,241) | Ue4 Aufgabe 2, Gesamtübersicht §4 (A2, P5) | Val-Makro-F1 der Pro-Klasse-Liste, JSON 0,2405. Part 4 Zelle 18 schreibt 0,240, so stand es schon als Hinweis in freigabe_part4.md. Korrigiert. |
| 0,481 | Ue7, Gesamtübersicht, Folien 14/15, G8 | bleibt, siehe oben (Part 7 Zellen 7 und 24). |
| 0,009 | Ue7 Aufgabe 4, K-Tabelle, NMI bei K = 30 | bleibt. JSON 0,0084882, Output 0,0085, Part 7 Zelle 24 schreibt 0,009. Streng gerundet wäre es 0,008. Korrektur gehört wie bei 0,481 in Part 7 (Markdown). |
