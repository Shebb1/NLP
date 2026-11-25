FREIGABE: ja

# Schlussprüfung Part 3 (Fable, nach Sonnet 978b8a3 und Opus 9a55df5)

Geprüft: `results/Ngram_Perplexitaet.ipynb` (11 Zellen), `results/files/part3_decisions.json`, `logs/S2_zellen.md`, `logs/S2_abweichungen.md`, Folien `3-LanguageModeling` (Seiten 47 bis 49, 55 bis 58, 60, 62, 66), `3-LanguageModeling_Lab` (Seite 2), `12-IntroductionPreproc_Lab` (Seite 9), nur gelesen.

## Ergebnis je Prüfpunkt

| Prüfpunkt | Ergebnis |
|---|---|
| Notebook lief fehlerfrei | ja. Neu ausgeführt (Log `logs/S2_fable_lauf.log`, exit 0, 1 min 37 s), `execution_count` 1 bis 6 lückenlos, kein Fehler-Output, alle `assert` der Kontrollzelle bestanden |
| Lab-Aufgaben mit sichtbarem Output | ja. L1 Zelle 3 (Auswertung 4), L2 Zelle 1 (Auswertung 2), L3 Zelle 5 (fünf Tabellen hoch/niedrig/ungesehen, Auswertung 6), L4 Zelle 7 (Perplexitätstabelle beider Marker-Varianten), Antwort auf „Which model is better?“ in Zelle 8 mit 156,9 gegen 720,9. L5 (`nltk.lm`) ist optional und laut Playbook zurückgestellt |
| Vorgänger-Ergebnisse aus Datei gelesen | ja. Zelle 1 liest `files/part2_decisions.json`: Spalte, Seed, spaCy-Modell, Optionen der Variante `lm`; der Pool wird per `assert` gegen `counts.unique_texts` (17 920) geprüft. Der Dateiname wird aus dem Ordner ermittelt. `DATA_DIR` ist ein Literal, dieselbe Zeile wie in Part 2 |
| Nur eigene Daten | ja. Einzige Quelle ist `case_text`. Alle N-Gramme in den Tabellen stammen aus dem Korpus; die Folienbeispiele (`bavarian`, `sun`/`rain`) kommen nicht vor |
| Zahlen Notebook = `part3_decisions.json` | ja. Der Output von Zelle 10 ist als JSON identisch mit der Datei (programmatisch verglichen). Die Zahlen der Markdown-Zellen 2, 4, 6, 8 stimmen mit den Outputs überein (2,37 %, V 16 014, 15,4 %, 156,9/720,9, 156,4/721,7, 966,6, 220,6, Held-out 181,1/180,8, Train 64,8) |
| Kontrollen (Akzeptanz 3) | Summe P = 1,000000 für `the` (gesehen) und `</s>` (ungesehen), Add-1 und Interpolation; Train 64,8 < Test 156,9; λ = 0 ergibt 722,399 = Unigram Add-1 |
| Zusatzkontrolle | Stichprobe ohne Duplikate, kein Text zugleich in Train und Test (Wegwerf-Kopie) |
| Folienverweise | Seiten 47 (Laplace), 48 (Backoff, Kneser-Ney), 49 (Log-Raum), 55 (Train/Test), 56 bis 58 und 60 (Perplexität, Branching Factor), 62 bis 66 (Modellvergleich) in der PDF nachgeschlagen, stimmen |
| `nlp_utils/`, `data/`, Tests | seit Part-2-Freigabe unverändert; `pytest tests`: 21 grün |

## Akzeptanz 4 (einzige wörtliche Abweichung)

Bigram interpoliert ohne Marker ist 156,4 statt 157,9, also 1,5 statt höchstens 0,1 Abweichung. Nachgerechnet: Bei festem λ = 0,7 liefert die korrigierte `interp` 157,94 (ohne Marker) und 158,44 (mit Marker), also die alten Werte. Die Abweichung entsteht nur, weil die Held-out-Auswahl nach der vorgeschriebenen Korrektur λ = 0,8 statt 0,7 wählt (180,2 gegen 180,5). Sonst hat sich an der Logik nichts geändert, die übrigen Zeilen (721,7 / 964,5 / 219,7) sind identisch. Das Playbook lässt diesen Fall zu („es gilt der Wert aus dem Lauf in S2“). Dokumentiert in `logs/S2_abweichungen.md`. Kein Freigabehindernis.

## In der Schlussprüfung korrigiert (nur bestehende Zellen, Zellnummern unverändert)

1. **„Lab-Folie 9“:** Das Lab zu Part 3 hat nur zwei Seiten. Die Erlaubnis zur dokumentierten Reduktion steht auf Folie 9 („Project tips“) von `12-IntroductionPreproc_Lab`. Der Foliensatz ist jetzt im Kommentar von Zelle 1, in Zelle 2 und in `begruendung` (Zelle 10 und JSON) genannt. Der Diff der JSON besteht nur aus diesem Satz, alle Kennzahlen sind nach dem Neulauf identisch.
2. `logs/S2_abweichungen.md` um die Nachrechnung zu Akzeptanz 4 ergänzt.

## Verbleibende Hinweise (kein Freigabehindernis)

- Folie 6 der Präsentation und die Gesamtübersicht nennen noch 158,4 und λ = 0,7. Sie müssen auf 156,9 / 720,9 und λ = 0,8 (S9, S10).
- Zelle 0 gibt die Lab-Aufgaben sinngemäß auf Deutsch wieder, nicht im englischen Wortlaut wie Part 2. Nur „Which model is better?“ ist wörtlich zitiert.
- L5 (`nltk.lm`) ist nicht umgesetzt; laut Playbook nur, falls nach S12 Zeit bleibt.
- Das Vokabular wird aus dem ganzen Trainingsteil gebaut, also auch aus dem Held-out-Zehntel für λ. Der Testteil ist davon nicht berührt.
- λ = 0,7 und 0,8 liegen auf dem Held-out-Teil nur 0,3 Punkte auseinander. Die Wahl ist nicht stabil gegen kleine Änderungen; die Aussage „Bigram interpoliert klar besser als Unigram“ hängt davon nicht ab.
