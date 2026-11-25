FREIGABE: ja

# Schlussprüfung Part 2 (Fable, nach Sonnet 324fc0c und Opus 752c58d)

Geprüft: `results/Part2_Data_loading_Preprocessing.ipynb` (37 Zellen), `results/files/part2_decisions.json`, Folien `12-IntroductionPreproc`, `12-IntroductionPreproc_Lab`, `2-Preprocessing_Summary` (nur gelesen).

## Ergebnis je Prüfpunkt

| Prüfpunkt | Ergebnis |
|---|---|
| Notebook lief fehlerfrei | ja. Neu ausgeführt (Log `logs/S1_fable_lauf.log`, exit 0), `execution_count` 1 bis 18 lückenlos, kein Fehler-Output, Zelle 12 enthält die Figure mit drei Diagrammen |
| Lab-Aufgaben L1 bis L10 mit sichtbarem Output | ja. L1 Zelle 2; L2 Zellen 4, 6; L3 Zellen 10, 12; L4, L5 Zelle 15 (beide Aufrufe, Funktionskörper); L6 Zelle 17; L7 Zellen 19 bis 23; L8 Zellen 26 bis 29; L9 Zelle 31 (Tabelle, Zahlen aus 20 bis 29); L10 Zelle 33 (Funktionskörper, zwei Sätze aus `case_text`, Variantentabelle) |
| Vorgänger-Ergebnisse aus Datei gelesen | entfällt: Part 2 ist die Wurzel der Kette. Es schreibt `part2_decisions.json` (Zelle 36) für Part 3, 4, 6, 7 |
| Nur eigene Daten | ja. Einzige Quelle ist `legal_text_classification.csv`. Die Beispielsätze in Zellen 26, 27, 33 werden aus `case_text` gesucht (Text-Index im Output: 17031, 17412, 17412, 16585). Die Einzelwörter in Zelle 29 (`studies`, `was` …) und `didn't` in Zelle 17 stehen nicht als Beispiele auf den Folien (Volltextsuche in den drei PDFs) |
| Zahlen Notebook = `part2_decisions.json` | ja. Jeder Zahlenwert der JSON steht in einem Output des Notebooks; `counts` = 24 985 / 176 / 0 / 17 920 / 1 014 / 249, `&amp;` 3 713 (Zeilen 5 772), `&#` 858 (Zeilen 1 152) |
| `nlp_utils/preprocessing.py` unverändert | ja. `git diff origin/master` leer; Hash (CRLF zu LF normalisiert) = `4dabaf42…ad8e`, nachgerechnet |
| Tests | `pytest tests`: 21 grün |

## In der Schlussprüfung korrigiert (nur bestehende Zellen, Zellnummern unverändert)

1. **Imports:** Der Bericht „alle Imports oben“ stimmte nicht. Zelle 12 importierte `matplotlib`/`collections` erneut, Zelle 36 `json`. Jetzt steht alles in Zelle 2.
2. **Stopplisten 198 gegen 326:** Die Zahlen standen in Zelle 17 und 24, aber in keinem Output. Zelle 22 druckt sie jetzt; neu in der JSON unter `sample.stopwords`.
3. **Zahlen ohne Output:** Zelle 19 druckt die Stichprobengröße (1 000) und den Index des Beispieltexts, Zelle 26 die Tokenzahlen (57 / 57), Zelle 28 die Differenz (2 632), Zelle 29 den Mittelwert mit zwei Stellen (2,12, wie in der JSON; Zelle 30 nennt „2,12 (gerundet 2,1)“).
4. **Text-Index in Zelle 33:** Beide gesuchten Sätze (Negation, `Section 30(3)`) geben jetzt ihren Text-Index aus, wie im Playbook verlangt.
5. **Zelle 18 (Markdown):** „Stichprobe von 5 Texten“ und „alle ~25 000“ waren falsch; jetzt „ein Beispieltext“ und „1000 der 17 920 eindeutigen Texte“.

Alle bisherigen Kennzahlen sind nach dem Neulauf identisch. Der Diff der JSON besteht nur aus dem neuen Block `sample.stopwords`. Keine `S1_abweichungen.md` nötig.

## Verbleibende Hinweise (kein Freigabehindernis)

- Gerundete oder abgeleitete Angaben in den Markdown-Zellen stehen nicht wörtlich im Output, lassen sich aber direkt nachrechnen: 0,7 % (176 / 24 985), 49 %, 17,5 %, Mittelwert 455 (454,9), Median 416 (416,5), 11,3 Mio. (11 285 857), ca. 2 000, ca. 130, 13 %, 6 %, 21 %, 48 %, 7 %.
- Die Aussage in Zelle 34, dass Verweise bei `remove_numbers=True` wegfallen, hat keinen eigenen Output (nur Tests).
- Experiment (a) vergleicht ein Fenster aus zwei aufeinanderfolgenden Sätzen; „aus 2 Sätzen wird 1“ bezieht sich auf dieses Fenster.

## Für die folgenden Schritte

- Part 4 muss den Hash genauso bilden: `sha256(bytes.replace(b"\r\n", b"\n"))`.
- Part 4 und Part 7 verwenden die Werte für eindeutige Texte (`texts_with_amp` = 3 713).
- Offene Entscheidungen des Users: N1 (Ethics-Lab) und N9 (KI-Kennzeichnung).
