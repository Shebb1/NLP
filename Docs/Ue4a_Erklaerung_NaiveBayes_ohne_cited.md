# Part 4a: Naive Bayes ohne die Klasse `cited`

Notebook: `results/Part4a_Classification_NaiveBayes_ohne_cited.ipynb`

**Was:** Exakt die Part-4-Pipeline (Bereinigung, Split 80/10/10 Seed 42, Top-1000-Wörter, Naive Bayes mit Log und Laplace +1, gleiche Metriken), nur wird `cited` in der Bereinigung entfernt. Das geschieht nach der Split-Zuordnung (`load_part4_splits(..., drop_labels=("cited",))`), damit jeder übrige Text im selben Split liegt wie in Part 4. Der Test `test_part4a_drop_cited_keeps_split` prüft genau das.

**Warum:** Die Gruppe vermutet, dass `cited` (~45 %) dominiert, weil in juristischen Texten grundsätzlich zitiert wird.

## Ergebnis

**Kennzahlen (Test, gleiche Pipeline):**

| | Accuracy | Makro-F1 | Mehrheitsklasse (Acc / Makro-F1) |
|---|---|---|---|
| Part 4, 7 Klassen mit `cited` | 0,312 | 0,223 | `cited` 0,447 / 0,088 |
| Part 4a, 6 Klassen ohne `cited` | 0,318 | 0,271 | `referred to` 0,333 / 0,083 |

- Ohne `cited` steigt der Makro-F1 um knapp 5 Punkte (Val: 0,245 → 0,284). Jede der sechs übrigen Klassen gewinnt an F1, am stärksten `referred to` (0,28 → 0,47) und `applied` (0,21 → 0,28). Grund: Im Part-4-Modell wurden viele Texte dieser Klassen als `cited` vorhergesagt; diese Fehler gibt es nicht mehr.
- Die Accuracy steigt kaum (0,312 → 0,318) und bleibt knapp unter „immer `referred to`“ (0,333). Die Aufgabe wird ohne `cited` also nicht grundsätzlich leichter, es fällt nur eine große Fehlerquelle weg.
- Achtung beim Vergleich: 6 statt 7 Klassen und eine andere Verteilung. Der Makro-F1 ist deshalb nicht 1:1 vergleichbar, die Per-Klasse-Werte schon (gleiche Testtexte je Klasse).

**Einordnung der Hypothese:**
- **E1:** Das Modell ohne `cited` verteilt die `cited`-Testtexte fast genauso auf die sechs Klassen wie die echten übrigen Testtexte (z. B. `referred to` 42 % vs. 33 %, `applied` 16,5 % vs. 16,3 %). `cited`-Texte sehen für Naive Bayes also aus wie ein Querschnitt der anderen Klassen, mit leichter Nähe zu `referred to`.
- **E2:** Binär `cited` gegen alle anderen erreicht nur Accuracy 0,573 gegen 0,553 für „immer `andere`“. Die beiden Gruppen lassen sich mit den Top-1000-Wörtern kaum trennen.
- **E3:** 936 der Top-1000-Wörter (94 der Top-100) sind bei `cited` und den übrigen Klassen gleich. Die Wörter mit dem größten Unterschied sind Fallthemen (`plant`, `loan`, `fund` bzw. `estoppel`, `waiver`, `privilege`), keine Zitier-Signale. `gpel` ist ein Eigenname aus wenigen Fällen.

**Fazit:** Die Daten stützen die Hypothese: `cited` ist die neutrale Standard-Zitierform und hat keinen eigenen Wortschatz. Die Klasse dominiert durch ihre Häufigkeit (45 % von Train) und den Prior, nicht durch unterscheidbare Sprache. Entfernt man sie, werden die übrigen Klassen besser erkannt, aber die Grenze aus Part 4 bleibt: Die häufigsten Wörter beschreiben das Thema des Falls, nicht die Art des Zitats.
