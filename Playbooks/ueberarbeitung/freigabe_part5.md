FREIGABE: ja

# Schlussprüfung Part 5 (Fable, nach Sonnet und Opus)

Geprüft: `results/Part5_Classification_NeuralNetworks.ipynb` (30 Zellen), `results/Part5_Vorabpruefung.ipynb` (nur Diff), `results/files/part5_decisions.json`, Akzeptanzkriterien S4 aus `Phase2_Playbook.md`.

## Ausgangslage

Sonnet und Opus haben abgegeben, während ihr Lauf noch lief. Dieser Lauf (`logs/S4_part5.log`, Start 02:24) wurde nicht fertig: kein Python-Prozess mehr, Log endet nach dem Kernel-Start, kein Commit für Part 5. Das Notebook hatte neuen Code, aber alte Outputs (Z10 zeigte noch `J(W) = 1.03`, Z29 war nie gelaufen, `part5_decisions.json` ohne `results`). Der Volllauf wurde deshalb in der Schlussprüfung nachgeholt.

## Ergebnis je Prüfpunkt

| Prüfpunkt | Ergebnis |
|---|---|
| Notebook lief fehlerfrei | ja. Ein kompletter Neulauf (`logs/S4_fable_lauf.log`, 02:29 bis 03:35, exit 0). `execution_count` 1 bis 13 lückenlos, kein Fehler-Output, keine Code-Zelle ohne Output. Vorher: Preflight als Skript und Rauchtest auf einer Kopie (`max_iter=2`, Entscheidungsdatei ins Scratchpad umgelenkt, 34 s, exit 0) |
| Lab-Aufgaben mit sichtbarem Output | ja. L1 Wortliste Z3 (1000 Wörter, Überschneidung 916). L2 Binärvektoren Z5 (13 306 / 1 659 / 1 665 × 1000, 7,90 % Einsen). L3 Netz Z8 (1000-128-64-128-7, 145 607 Parameter, Softmax) und Z10 (Vorwärtsdurchlauf von Hand). L4 Training und Test Z12 (5 Seeds), Z13 (Seed 42, je Klasse, Confusion Matrix), Vergleich mit Naive Bayes Z16. L5 Netzgrößen Z19, Z20 |
| Vorgänger-Ergebnisse aus Datei | ja. Z1 liest `part4_decisions.json` (`P4`), `assert` auf Klassen und Splitgrößen. Z16 prüft neu berechnete Naive-Bayes-Werte gegen `P4["test"]` (Toleranz 1e-4). Eigene Vorab-Entscheidungen kommen aus `part5_decisions.json` (`DEC`) |
| Nur eigene Daten | ja. Einzige Quelle `legal_text_classification.csv`. Block (a) mit dem Folienbeispiel in Z10 ist gelöscht. Akzeptanz 1: `grep -n "0.6, 0.4\|1\.03" results/Part5_Classification*` (Punkt wörtlich) ist leer. Das Muster des Playbooks ohne Backslash trifft eine Zeile, aber nur zufällig: Ziffern in `0.2772565312032068` (Z29, Test-Makro-F1), weil der Punkt dort jedes Zeichen bedeutet. Z9 zitiert Folie 30/31 nur |
| Zahlen Notebook = `part5_decisions.json` | ja. `results` gegen die Outputs von Z3, Z5, Z8, Z12, Z13, Z16, Z19, Z20 verglichen: stimmt. Alte Schlüssel als geladene Werte gegen HEAD verglichen: unverändert, neu ist nur `results` |
| Akzeptanz 2 (±0,005) | Alle Kennzahlen identisch mit dem alten Stand: Test-Mittel 0,4058 / 0,2773, Seed 42 0,4156 / 0,2797, 128/64 auf Test 0,433 / 0,295, 145 607 Parameter. Zellweise gegen HEAD: Z1, Z12, Z13, Z20, Z23, Z26 textgleich, Z3 und Z8 nur neue Zusätze und Laufzeit, Z19 nur die Sekunden-Spalte |
| Preflight Wortliste | `per_class_top_words` liefert dieselbe Liste in derselben Reihenfolge wie die alte Inline-Schleife. Darum sind die Seed-Ergebnisse unverändert |
| Akzeptanz 4 (Vorab-Notebook) | Diff ist genau eine Markdown-Zeile in Z0 („Seed-Standardfehler“ → „Seed-Standardabweichung“). `execution_count` und Outputs unberührt |
| Markdown-Zahlen | Z6, Z14, Z17, Z21, Z24, Z27, Z28 gegen die Outputs geprüft. Z24: 143 / 35 / 58 Epochen und Std 0,020 stimmen mit Vorab Z23 |
| `pytest tests/` | 21 grün |

## In der Schlussprüfung ergänzt oder korrigiert

1. **Volllauf nachgeholt** (siehe Ausgangslage). Damit sind die neuen Outputs von Z3 (916), Z5 (8,10 % global), Z10 (ln 7), Z16 (Zeile „Naive Bayes (Pro-Klasse-Liste)“) und Z29 (Übergabe) erst entstanden.
2. **Z21 (M):** „128/64 → 0,313“ war doppelt gerundet. Exakter Wert 0,31247, also 0,312. Korrigiert.
3. **Z17 (M):** Die neue Tabellenzeile wurde im Text nicht ausgewertet. Ergänzt: Naive Bayes auf der Pro-Klasse-Liste erreicht 0,318 / 0,228, die Wortliste erklärt den Abstand zum Netz also nicht.
4. **Z9 (M):** Ergänzt, dass die Val-Kreuzentropie 2,243 über dem Rate-Wert ln 7 = 1,946 liegt und warum (sehr sichere falsche Vorhersagen).
5. **`logs/S4_zellen.md` fehlte** (Phase2_Playbook Zeile 7). Angelegt: Z0 bis Z28 behalten ihren Index, neu ist Z29.

Punkte 2 bis 4 sind Klasse M und wurden nach dem Lauf gemacht. Kein zweiter Lauf nötig.

## Hinweise (kein Freigabehindernis)

- `logs/S4_part5.log` ist das Fragment des abgebrochenen ersten Laufs. Gültig ist `logs/S4_fable_lauf.log`.
- Der Rauchtest lief nicht über eine Umgebungsvariable, wie das Playbook vorschlägt, sondern auf einer Kopie des Notebooks. So blieb das Original ohne Rauchtest-Schalter.
- `test_128_64` ist `null`, falls die Größenstudie einmal das Lab-Netz wählt. Part 6 und 7 sollten den Schlüssel nur für Texte nutzen, nicht für `assert`.
- V9 bleibt offen eingeordnet (Z17), wie in Phase2_Playbook 1.4 festgelegt.
