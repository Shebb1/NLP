# Phase-2-Playbook: Überarbeitung Part 2 bis 7, Docs, Präsentation

Stand: 2026-11-25. Grundlage: `Pruefbericht_Gesamt.md` (Befund-IDs Q1–Q4, N1–N12, V1–V11 von dort). Branch `Überarbeitung`. Die harten Regeln aus `Ueberarbeitung_Playbook.md` Abschnitt 0, 5 und 6 gelten weiter. Wo dieses Playbook davon abweicht, steht es ausdrücklich da (Abschnitt 1.4).

**Prinzip:** die kleinste Änderung, die das Kriterium erfüllt. Was nicht in diesem Playbook steht, wird nicht angefasst.

**Zellnummern:** Alle `Z`-Angaben sind 0-basierte Zellindizes im Stand fd3d3bb. S1, S2, S3 fügen Zellen ein oder teilen sie. Sonnet schreibt deshalb je Notebook eine Zuordnung alt → neu nach `logs/Sx_zellen.md`. Docs (S8), Gesamtübersicht (S9), Folien-Quellzeilen (S10) und Fragen (S11) nennen die **neuen** Indizes.

## 1. Rahmen

### 1.1 Rollen je Schritt (Vorgabe User)

Jeder Schritt S0 bis S12 läuft dreistufig, in dieser Reihenfolge:

1. **Sonnet führt aus:** Änderungen laut Tabelle, Tests, Notebook-Lauf, Entscheidungsdatei.
2. **Opus überarbeitet:** liest den Diff und die neuen Outputs, korrigiert Fehler, schärft die Auswertungstexte, gleicht Markdown-Zahlen mit den Outputs ab.
3. **Fable prüft zum Schluss und ergänzt:** arbeitet die Akzeptanzkriterien des Schritts ab, ergänzt Fehlendes, gibt frei oder weist zurück.

Erst nach der Fable-Freigabe: ein Commit `Überarbeitung <Schritt>: …`, Push, nächster Schritt. Die Formulierungen „Opus plant, Sonnet führt aus“ in `Ueberarbeitung_Playbook.md` P2.0/P2.1 gelten nicht (N5).

### 1.2 Änderungsklassen

| Klasse | Bedeutung | Folge |
|---|---|---|
| **M** | nur Markdown-Zelle oder `.md`-Datei | kein Neulauf, `execution_count` bleibt gültig |
| **C** | Code-Zelle in einem billigen Notebook (unter 20 min) | Notebook komplett neu ausführen |
| **T** | Code-Zelle in einem teuren Notebook (Part 5 Haupt, Part 6 Haupt) | genau ein kompletter Neulauf, alle C-Änderungen des Parts vorher bündeln |

### 1.3 Eingefroren (nicht ändern, sonst läuft die ganze Kette neu)

| Was | Warum | Kontrolle |
|---|---|---|
| `nlp_utils/preprocessing.py` (Defaults von `preprocess_series`, Stopp- und Negationslisten) | macht `tokens_part4.pkl` und `tokens_part6_orig.pkl` ungültig, erzwingt Part 4 bis 7 inklusive Vorab (über 6 h) | `git diff origin/master -- nlp_utils/preprocessing.py` ist leer; SHA-256 der Datei steht in `part2_decisions.json` und wird in Part 4 geprüft |
| Seed 42, Split und Klassenfilter in `load_part4_splits` | Part 5, 6, 7 hängen daran | Splitgrößen 13 306 / 1 659 / 1 665 in `part4_decisions.json`, `assert` in Part 5, 6, 7 |
| Code der Vorab-Notebooks `Part5_Vorabpruefung`, `Part6_Vorabpruefung`, `Part7_Vorabpruefung` | Neulauf kostet ca. 2 h, 2,5 h, 1 h; ihre Entscheidungen werden nicht neu getroffen | `execution_count` und Outputs unverändert; erlaubt sind nur Klasse-M-Korrekturen |
| Schlüsselnamen der vorhandenen `part5/6/7_decisions.json` | Haupt-Notebooks lesen sie | nur neue Schlüssel ergänzen (`results`), nichts umbenennen |

### 1.4 Entscheidungen mit Default und Auslöser

| Frage | Default (ohne Rückfrage) | Wird nur neu aufgemacht, wenn |
|---|---|---|
| Split aus Part 2 (altes Playbook) oder aus Part 4? | Bleibt in Part 4 (`load_part4_splits`). Part 2 liefert Seed und Bereinigungszahlen. Grund: Der Split setzt die Label-Bereinigung voraus, die Part-4-Stoff ist. | nie |
| Übergabe Part 6 → Part 7 | Entfällt. LDA arbeitet auf Wortzählungen, es gibt keinen Abnehmer. Part 7 verweist textlich auf Part 6. | nie |
| Part 3: Headline mit oder ohne Satzmarker | **Mit Marker** (bisher Bigram interpoliert 158,4, Unigram 720,9; es gilt der Wert aus dem Lauf in S2, die Korrektur in Z2 kann ihn leicht verschieben). Entspricht der eigenen Entscheidung und der Vorlesung (`<s>`, `</s>`). Die Tabelle zeigt weiter beide. | nie |
| Part 3: 3 000 Texte oder alle 17 920 | 3 000 bleiben. Begründung ins Notebook: spaCy-Laufzeit, Lab-Folie 9 erlaubt dokumentierte Reduktion. | wenn der Lauf mit 3 000 unter 5 min bleibt und nach S12 Zeit übrig ist: optionaler Lauf mit allen Texten als zweite Tabellenzeile |
| Part 5: V9 (Pro-Klasse-Liste) neu entscheiden | Nein. Offen dokumentieren: V9 wurde bei alpha 0,0001 entschieden (0,2948 gegen 0,2779). Bei alpha 1,0 kein messbarer Vorteil: Pro-Klasse 0,2982 (`Part5:Z12`, 5 Seeds, Std 0,0206) gegen global 0,3005 (V8, 3 Seeds), beibehalten, weil das Lab „optional: per class“ erlaubt und Part 6 darauf aufbaut. | nie in dieser Nacht (kostet über 5 h) |
| `amp`, `pty`, `ltd` im Preprocessing entfernen | Nein. In Part 2 zählen, in Part 7 benennen, Aussage „kein Rauschwort mehr“ abschwächen. | nie in dieser Nacht |
| Cache-Schlüssel mit Parameter-Hash | Nein. Hash-Vergleich über `part2_decisions.json` genügt. | wenn `preprocessing.py` doch geändert werden muss |
| Diagrammwerte in `build_pptx.py` aus JSON lesen | Nein, Literale bleiben. Das Konsistenzskript (S12) prüft sie gegen die JSON-Dateien. | wenn sich Zahlen ein zweites Mal ändern |
| Dateinamen `Ngram_Perplexitaet.ipynb`, `Ue1_…` | bleiben (Verweise in README, Docs, Folien). Zuordnung steht im Kopf des Docs. | nie |
| N1 Ethics-Lab (`07 - Ethics`), N9 KI-Kennzeichnung | **Nicht bearbeiten.** Im Abschlussbericht als offene Entscheidung des Users melden. | User sagt es |

### 1.5 Eine gemeinsame Hilfsfunktion

Alle Parts schreiben ihre Datei über eine Funktion, damit Lesen-Ergänzen-Schreiben und das `NaN`-Problem (N2) an einer Stelle gelöst sind.

- Datei `nlp_utils/loading.py`, neu: `update_decisions(path, **entries) -> dict`. Liest die Datei, falls vorhanden, ergänzt oder ersetzt die übergebenen Schlüssel, wandelt `NaN` in `None`, schreibt mit `ensure_ascii=False, indent=1, allow_nan=False`, gibt das Ergebnis zurück. Export in `nlp_utils/__init__.py`.
- Test `tests/test_loading.py::test_update_decisions` (mit `tmp_path`): vorhandene Schlüssel bleiben, neuer Schlüssel kommt dazu, `float("nan")` wird `null`, zweiter Aufruf überschreibt nur den genannten Schlüssel.
- Gelesen wird schlicht mit `json.loads(pathlib.Path("files/partX_decisions.json").read_text(encoding="utf-8"))`, wie bisher in Part 5 bis 7.

## 2. Schritte

### S0 Vorbereitung (ca. 15 min)

| Was | Kriterium |
|---|---|
| Branch | `git branch --show-current` ergibt `Überarbeitung`, Arbeitsbaum sauber bis auf `Playbooks/ueberarbeitung/` |
| Daten-Junction im Worktree: `data` → `C:\Users\Shebb\PycharmProjects\NLP\data` (N4) | `data/legal-text-classification/` zeigt `legal_text_classification.csv`, `tokens_part4.pkl`, `tokens_part6_orig.pkl` |
| conda-Env `nlp` mit PATH-Fix gegen den MKL-Absturz (Regel 4) | Rauchtest: `python -c "import numpy as np; np.ones((500,500)) @ np.ones((500,500))"` läuft |
| `pytest tests/` | grün, Ausgangszustand im Log `logs/S0_pytest.txt` |
| `update_decisions` plus Test (1.5) | Test grün |
| Sicherung der alten Kennzahlen | `logs/S0_kennzahlen_alt.md`: die Tabelle „Zahlenabgleich“ aus `pruefbericht_gesamtdokumente.md` |

### S1 Part 2: Data loading und Preprocessing (ca. 45 min, Lauf ca. 10 min, Klasse C)

Datei `results/Part2_Data_loading_Preprocessing.ipynb`. Behebt Q4, Teil von Q2.

| Zelle | Was | Warum | Folienbezug |
|---|---|---|---|
| Z0 (M) | Kopf ergänzen: Lab-Aufgaben im Wortlaut (Folien 2, 16, 17), Thema und Werkzeug (Legal Text Classification, Jupyter), Quellen (Kaggle-Link, NLTK- und spaCy-Dokumentation) | Lab-Aufgabe L0, „Cite your sources“ | Lab 2, 9 |
| Z2 (C) | alle Imports aus Z4, Z11, Z17, Z31 nach oben ziehen | „all imports and setup at the top“ | Lab 9 |
| neu nach Z6 (C) | Encoding-Sichtprüfung: Anzahl Texte mit `&amp;`, `&#`, `\ufffd`; Ausgabe als drei Zahlen | Encoding fehlt als Methode; liefert die `amp`-Zahl für Part 7 | Vorlesung 73, Summary 3.2 |
| Z9 (C) | drei Zeilen ergänzen und ausgeben: eindeutige Texte ohne NaN (erwartet 17 920), Texte mit mehr als einem Label (1 014), Texte über 20 000 Zeichen (249) | Zahlen stehen in Z7, Z10 ohne Berechnung | Lab 16 (L3) |
| Z11 (C) | unverändert, nur neu ausführen | Diagramme und Vokabular fehlen im Output | Lab 16 (L3) |
| Z12 (M) | „Mediane ähnlich“ ersetzen durch die tatsächlichen Werte (416 / 342 / 329 gegen ca. 215) | Widerspruch | – |
| Z14 (C) | beide Aufrufe zeigen: `filter_text(df, TEXT_COL)` (24 985 → 17 920) und `filter_text(df, TEXT_COL, drop_duplicates=False, label_col=LABEL_COL)`; `print(inspect.getsource(filter_text))`; ein Satz Warnung zum Default bei Klassifikation | L4, L5 ohne Output, Funktionskörper nie sichtbar | Lab 16 (L4, L5) |
| Z15 (M) | Platzhalter „gegen die Vorlesungsfolien abgleichen“ ersetzen durch Tabelle Methode, Folie, Zelle. Ergänzen: Encoding (73), Task-specific (78: bei Rechtstexten Fundstellen und Paragraphen statt @user, #hashtag), `NUM`-Platzhalter als Alternative zum Löschen (Summary 6.4). Whitespace, Negationsliste, `12(b)` als „eigene Ergänzung, begründet durch …“ markieren | L6, Regel 3 | Vorlesung 73–78, Summary 4–6 |
| Z17–Z21 (C) | unverändert, nur neu ausführen | L7 ohne Output | Lab 17 |
| Z24, Z25, Z31 (C) | konstruierte Sätze durch Textstellen aus `case_text` ersetzen. Gesucht wird nicht irgendein Treffer, sondern **der erste Satz der Stichprobe, an dem der Effekt tatsächlich auftritt**: Z24 Satz mit Abkürzungspunkten (`r"\b[A-Z]\.[A-Z]\."`), dessen Tokenliste sich bei „Satzzeichen vor Tokenisierung“ ändert; Z25 Satz, in dem spaCy vor der Kleinschreibung eine Entität mehr findet als danach; Z31 Satz mit Negation (`not`), die die Funktion behält. Suche als kurze Schleife in der Zelle, Index des Texts mit ausgeben. Findet sich in 1 000 Texten kein Satz, Stichprobe auf 5 000 erweitern; findet sich auch dann keiner, anhalten und melden (nicht zum konstruierten Satz zurück) | Regel „nur unser Datensatz“ (V6); die Aussagen in Z28 tragen Folie 5, Frage 4 und Ue1 B3 | – |
| Z26, Z27 (C) | unverändert, nur neu ausführen | L8 ohne Output | Lab 17 |
| Z22, Z28, Z32 (M) | alle Zahlen aus den neuen Outputs übernehmen. In Z22 „fast dasselbe Bild“ streichen und den Unterschied der Stopplisten (198 gegen 326) nennen. In Z28 (e) als Kontrolle benennen („per Konstruktion 0“). In Z32 Stichprobengröße 200 nennen | Zahlen = Output | – |
| Z31 (C) | zusätzlich `print(inspect.getsource(preprocess))` | L10: Funktion sichtbar | Lab 17 (L10) |
| neu am Ende (C) | `update_decisions("files/part2_decisions.json", …)` mit dem Schema unten | Übergabe an Part 3, 4, 6, 7 | – |

`part2_decisions.json`: `dataset`, `text_col`, `label_col`, `seed` (42), `counts` (rows, nan, dup_rows, unique_texts, texts_multi_label, texts_over_20000_chars, texts_with_amp), `pipeline_default` (die acht Defaults von `preprocess_series`), `variants` (`standard: {}`, `lm: {remove_stopwords: false, lemmatize: false}`, `orig: {lemmatize: false, lower: false}`), `preprocessing_sha256`, `spacy_model` (Name und Version), `sample` (n_texts, Token- und Typzahlen je Schritt aus Z18/Z20), `order_experiments` (a bis e), `begruendung`.

Tests: `pytest tests/` grün (keine Codeänderung an `nlp_utils` außer 1.5).

Akzeptanz:
1. Jede Code-Zelle hat `execution_count` und Output, lückenlos 1 bis n, kein Fehler-Output.
2. Z11 enthält drei Diagramme. L1 bis L10 haben sichtbaren Output.
3. Jede Zahl in Z7, Z10, Z12, Z22, Z28, Z32 steht in einem Output desselben Notebooks.
4. `counts` in der JSON: 24 985 / 176 / 17 920 / 1 014 / 249.
5. Kein konstruierter Satz mehr; kein Platzhaltertext. Jedes Reihenfolge-Experiment (a) bis (e) zeigt seinen Effekt weiterhin im Output; Z28 beschreibt genau das, was der Output zeigt (auch wenn das Beispiel jetzt ein anderes Wort als `Court` oder `U.S.` ist).
6. `nlp_utils/preprocessing.py` unverändert.

Falls die neuen Stichprobenzahlen von den alten Markdown-Zahlen abweichen (andere Bibliotheksversion): neue Zahlen gelten, Liste der Abweichungen nach `logs/S1_abweichungen.md`, sie wird in S9 bis S11 abgearbeitet.

### S2 Part 3: Sprachmodelle (ca. 45 min, Lauf ca. 5 min, Klasse C)

Datei `results/Ngram_Perplexitaet.ipynb`. Behebt „Which model is better?“, L3, Teil von Q2. Die eine Code-Zelle wird in Zellen je Lab-Aufgabe zerlegt, die Logik bleibt.

| Zelle (neu) | Was | Warum | Folienbezug |
|---|---|---|---|
| Z0 (M) | Lab-Aufgaben L1–L5 im Wortlaut; Vorlesungskonzepte mit Folie; „eigene Ergänzung“: Add-k und lineare Interpolation (nicht auf den Folien), Backoff (Folie 48) nicht umgesetzt mit Begründung | Regel 3, falsche Aussage „kein Folienbezug“ | Vorlesung 47, 48, 49, 55, 56–58 |
| Z1 (C) Daten | `part2_decisions.json` lesen; Datei, Spalte, Seed und Variante `lm` daraus; `N = 3000` mit Begründung im Kommentar (Grundgesamtheit 17 920, nicht 25k; Werkzeug-Kürzel `ponytail:` entfernen, N7); Split 80/20; Ausgabe wie bisher | Übergabe Part 2 → 3 | Lab L2 |
| Z2 (C) Modelle | `seqs`, `build`, `ppl`, `models`, `interp` unverändert bis auf eine Zeile: bei ungesehenem Kontext (`c[h] == 0`) das volle Gewicht auf den Unigram-Term (sonst Summe der Wahrscheinlichkeiten = 1 − λ) | Korrektheit | Vorlesung 47, 49 |
| Z3 (C) L3 | Tabelle hoch: Top-10-Unigramme, Top-10-Bigramme mit Kontext ≥ 200. Tabelle niedrig: 10 seltenste Unigramme, 10 gesehene Bigramme mit kleinstem P(w\|h), 3 ungesehene Test-Bigramme mit geglätteter Wahrscheinlichkeit. Spalten: Häufigkeit, P, log P | L3 „high and low“ nur halb erfüllt | Lab L3 |
| Z4 (M) | Auswertung L3: was die Listen zeigen (Formeln wie `pursuant to`, seltene Eigennamen) | Auswertungszelle fehlt | – |
| Z5 (C) L4 | λ auf Held-out, Perplexitätstabelle (beide Marker-Varianten), Anteil ungesehener Test-Bigramme für beide Varianten | 15,4 % wurde nur im Marker-Lauf berechnet | Vorlesung 56–58 |
| Z6 (M) | **Antwort „Which model is better?“**: Bigram interpoliert ist besser als Unigram (Werte aus Z5, bisher 158,4 gegen 720,9), kleinere Perplexität = besser (Folien 62–66). Bedeutung: Auswahl aus effektiv ca. 158 statt ca. 721 Wörtern je Position (Folie 60). Add-1 schlechter als Unigram, weil zu viel Masse auf ungesehene Bigramme geht. Headline = Marker-Variante | kritischer Befund | Vorlesung 60, 62–66 |
| Z7 (C) Kontrollen | Summe P(w\|h) über das Vokabular für einen gesehenen und einen ungesehenen Kontext (erwartet 1), Train-Perplexität kleiner als Test-Perplexität, λ = 0 ergibt die Unigram-Add-1-Perplexität | fehlende Sanity-Checks | – |
| Z8 (C) | `update_decisions("files/part3_decisions.json", …)`: `n_texts`, `split`, `min_count`, `vocab_size`, `oov_rate_test`, `variant` („lm“), `marker` (true), `lambda`, `ppl` (alle Zeilen der Tabelle), `unseen_bigram_rate`, `headline` (Unigram, Bigram interpoliert), `eigene_ergaenzungen`, `begruendung` | Übergabe Part 3 → 4 | – |

Nicht gemacht: `nltk.lm` (L5 ist optional; nur wenn nach S12 Zeit bleibt, dann als Zeile „NLTK Laplace-Bigram“ neben Add-1).

Tests: `pytest tests/` grün.

Akzeptanz:
1. Jede Lab-Aufgabe L1–L4 hat eine Code-Zelle mit Output und eine Auswertungszelle.
2. Z6 enthält die Antwort mit beiden Zahlen.
3. Kontrolle Summe = 1 (Toleranz 1e-6) für beide Kontexte.
4. Zahlen der Marker=nein-Zeilen weichen höchstens in der ersten Nachkommastelle von 721,7 / 964,5 / 219,7 / 157,9 ab (Folge der korrigierten Zeile); jede Abweichung nach `logs/S2_abweichungen.md`.
5. Keine Literale für Datei, Spalte, Seed, Preprocessing-Optionen.

### S3 Part 4: Naive Bayes (ca. 40 min, Lauf ca. 10 min, Klasse C)

Datei `results/Part4_Classification_NaiveBayes.ipynb`, `tests/test_classification.py`. Behebt Q1 (Part 4), Teil von Q2.

| Zelle | Was | Warum | Folienbezug |
|---|---|---|---|
| Z1 (C) | `part2_decisions.json` und `part3_decisions.json` lesen; `assert sha256(preprocessing.py) == P2["preprocessing_sha256"]`; `SEED = P2["seed"]` | Übergabe, Cache-Schutz | – |
| Z5 (C) | Zahlen gegen `P2["counts"]` prüfen (1 014) | Kette sichtbar | – |
| Z11 (C) | Block „Selbsttest mit dem Vorlesungsbeispiel“ löschen (ab `# Selbsttest` bis `assert`). Ersatz: ein Satz „Die Formeln folgen Folie 50 und 53; die Rechnung wird in `tests/test_classification.py` mit einem eigenen Mini-Beispiel geprüft“ | Folienbeispiel als Daten | Vorlesung 50, 53 (nur zitiert) |
| Z19 (C) | eine Ausgabezeile: OOV in Part 3 (aus `P3["oov_rate_test"]`, volles Vokabular) gegen OOV hier (30,1 % bei 1 000 Features) | Bezug zu Part 3 fehlt | Vorlesung 46 |
| Z21 (C) | Demonstration leeres Sample: ein Val-Dokument mit leerer Tokenliste durch `predict_nb` schicken, Ausgabe der Klasse (erwartet `cited`, Prior) | P7 nie vorgeführt | Lab A3 |
| Z25 (C) | Vorhersageverteilung ohne Glättung ausgeben (`value_counts` der Vorhersagen) | Aussage „fast nur `cited`“ unbelegt | Vorlesung 47 |
| Z26 (M) | „zufällig (erste Klasse)“ ersetzen durch „immer die erste Klasse (`applied`), also willkürlich“ | sachlich falsch | – |
| neu vor dem Ende (C) | Gegenprobe Modul: `load_part4_splits` und `nlp_utils.classification.train_nb/predict_nb/evaluate` aufrufen, `assert` gleiche Splitgrößen und gleiche Test-Metriken wie das Notebook (Toleranz 1e-9) | doppelter Code, Drift-Risiko | – |
| neu am Ende (C) | `update_decisions("files/part4_decisions.json", …)`: `classes`, `min_val_support`, `split_sizes` (vor und nach Klassenfilter), `vocab` („global“), `val` (Makro-F1 global und pro Klasse, P6, P8, P9), `test` (accuracy, macro_p, macro_r, macro_f1, micro_f1), `test_per_class`, `confusion`, `majority` (accuracy, macro_f1), `begruendung` | Übergabe Part 4 → 5, 6, 7 | – |
| Z31 (M) | Verallgemeinerungen („oft“, „dominiert“) als Beobachtung an 8 Beispielen formulieren | zu starke Aussage | Lab A4 |

`tests/test_classification.py::test_naive_bayes_lecture_example` ersetzen durch `test_naive_bayes_hand_example` mit eigenem Mini-Beispiel: Train `(["a","a","b"], "x")`, `(["b","c"], "y")`, Vokabular `a, b, c`. Erwartet: `lik[x] = [3/6, 2/6, 1/6]`, `lik[y] = [1/5, 2/5, 2/5]`, Prior je 0,5; Vorhersage für `["a","b"]` ist `x` (0,0833 gegen 0,04).

Akzeptanz:
1. `grep -n "boring\|predictable" results/Part4* tests/` findet nichts.
2. Test-Metriken unverändert: Accuracy 0,3117, Makro-F1 0,2234, Mehrheitsklasse 0,4474 / 0,0883. Splitgrößen 13 306 / 1 659 / 1 665.
3. `part4_decisions.json` existiert, Werte = Notebook-Output.
4. `pytest tests/` grün.
5. Execution lückenlos, alle vier Lab-Aufgaben mit Output.

### S4 Part 5: Neuronale Netze (ca. 100 min, Lauf ca. 60–75 min, Klasse T)

Datei `results/Part5_Classification_NeuralNetworks.ipynb`. Vorab-Notebook: nur M. Behebt Q1 (Part 5), Teil von Q2. Alle Code-Änderungen zuerst, dann **ein** Lauf im Hintergrund (Log nach `logs/S4_part5.log`). Rauchtest vorher: `max_iter=5`, ein Seed, über eine Umgebungsvariable, danach zurücksetzen.

| Zelle | Was | Warum | Folienbezug |
|---|---|---|---|
| Z1 (T) | `part4_decisions.json` lesen (`P4`); `assert` Splitgrößen und Klassen gegen `P4` | Übergabe Part 4 → 5 | – |
| Z3 (T) | Inline-Schleife durch `per_class_top_words(tr["tokens"], y_tr, keep)` ersetzen; Überschneidung mit `V_GLOBAL` ausgeben (erwartet 916) | doppelte Logik; „916“ steht ohne Output im Text | Lab L1 |
| Z9 (M) | Formel der Kreuzentropie erklären, Folie 30/31 nur zitieren. Bedeutung: Raten bei 7 Klassen ergäbe ln 7 = 1,946 | Ersatz für das Folienbeispiel | Vorlesung 21, 30, 31 |
| Z10 (T) | Block (a) löschen (vier Zeilen: `p = …`, `L = …`, `print`, `assert … 1.03`). Block (b) bleibt | Folienbeispiel als Daten | – |
| Z14, Z17 (M) | „6 von 7 Klassen“ und F1 je Klasse mit „(Seed 42)“ kennzeichnen; Val-Streuung 0,021 als Val benennen. V9 offen einordnen (Text aus 1.4) | Seed-Mischung, V9 | – |
| Z15 (M) | „gleiche Features-Quelle“ ersetzen: Netz Pro-Klasse-Liste, Naive Bayes globale Liste (916 von 1 000 Wörtern gleich); Referenzzahlen „laut `part4_decisions.json`“ | falsche Aussage | Lab L4 |
| Z16 (T) | `assert` neu berechnete NB-Werte gegen `P4["test"]` (Toleranz 1e-4); eine zusätzliche Tabellenzeile „Naive Bayes (Pro-Klasse-Liste)“ | Literal ersetzen, Vergleich auf gleicher Wortliste | Lab L4 |
| Z24 (M) | Lernrate: „Epochenzahl klar verschieden (143 gegen 35, Vorab Z23), F1-Unterschiede im Rauschen“ | widerspricht eigener Regel | Vorlesung 39 |
| neu am Ende (T) | `update_decisions("files/part5_decisions.json", results={…})`: `ones_share` (7,9 %), `n_params`, `val_mean_5seeds`, `test_seed42`, `test_mean_5seeds`, `test_std_5seeds`, `test_per_class_seed42`, `sizes_val`, `test_128_64`, `train_acc`, `nb_per_class_vocab_test` | Übergabe Part 5 → 6, 7, Docs | – |
| Vorab Z0 (M) | „Seed-Standardfehler“ → „Standardabweichung“ | falscher Begriff | – |

Akzeptanz:
1. `grep -n "0.6, 0.4\|1.03" results/Part5_Classification*` findet nichts.
2. Kennzahlen innerhalb ±0,005 der alten Werte (Test-Mittel 0,406 / 0,277, 128/64: 0,433 / 0,295, Parameter 145 607). Größere Abweichung: Ursache klären, nicht weitermachen.
3. `part5_decisions.json`: alte Schlüssel unverändert, `results` vorhanden, Werte = Output.
4. Vorab-Notebook: nur Markdown im Diff.
5. Execution lückenlos, L1–L5 mit Output.

### S5 Part 6: Representations (ca. 80 min, Lauf ca. 45 min, Klasse T)

Datei `results/Part6_Representations.ipynb`. Vorab-Notebook unverändert.

| Zelle | Was | Warum | Folienbezug |
|---|---|---|---|
| Z1 (T) | `P4`, `P5` (inklusive `results`) und `P2` lesen; `assert` Splitgrößen; Variante `orig` aus `P2["variants"]` gegen `DEC["token_source_key"]` nennen | Übergaben | – |
| Z5, Z11 (T) | vor dem Laden: Existenz von `tokens_part6_orig.pkl` und Länge = `len(tr)+len(va)+len(te)` prüfen, sonst Abbruch mit „erst `Part6_Vorabpruefung.ipynb` ausführen“ | Cache ohne Prüfung | – |
| Z15 (T) | Literal `[0.4058, 0.2928, 0.2705, 0.2773]` ersetzen durch `P5["results"]["test_mean_5seeds"]`; `assert` Seed-42-Nachtraining gegen `P5["results"]["test_seed42"]` (Toleranz 0,005); NB gegen `P4["test"]` | hartkodierte Zahlen | Lab 4 |
| Z20 (M) | zwei der sechs Beispiele aus Z19 konkret besprechen (Test-ID, wahre Klasse, beide Vorhersagen, was am Text auffällt); „rund 100 Wörter“ → Median 127 (Vorab V4) | Analyse zu dünn | Lab 4 |
| Z22 (T) | eine Zeile: mittlerer Kosinus Dokument zu eigenem gegen Dokument zu fremden Zentroiden | Vergleichsgröße fehlt | Vorlesung 21 |
| Z23 (M) | „erklärt das Netz-Ergebnis“ → „passt zum Netz-Ergebnis“; Hinweis gemeinsamer Offset nicht zentrierter Mittelwerte | überzogen | – |
| Z24 (M) | „Embeddings erfassen das Thema, nicht die Zitierart“ als **Hypothese** kennzeichnen (Part 7 prüft sie). Einschränkung nennen: Part 5 stärker getunt als Part 6. Alternativen der Vorlesung nennen: fastText gegen OOV (72), doc2vec statt Mittelwert (73), GloVe (71). „3 Mio.“ mit `api.info` belegen, nicht mit Folie 50 | Deutung als Befund, fehlende Folienkonzepte | Vorlesung 50, 71–73, 75, 77 |
| neu am Ende (T) | `update_decisions("files/part6_decisions.json", results={…})`: `n_params`, `val_mean`, `test_seed42`, `test_mean_5seeds`, `test_std_5seeds`, `only_w2v_right` (247), `only_binary_right` (351), `centroid_cos_min_max`, `doc_own_vs_other_centroid`, `train_acc` | Übergabe | – |

Akzeptanz:
1. Kein Zahlen-Literal aus Part 4 oder 5 im Code (`grep -n "0\.4058\|0\.2773" results/Part6_Representations.ipynb` leer).
2. Kennzahlen innerhalb ±0,005 (Test 0,383 / 0,259, 247 / 351, 56 007 Parameter).
3. Deutung als Hypothese markiert.
4. `part6_decisions.json`: alte Schlüssel unverändert, `results` vorhanden.
5. Execution lückenlos, vier Lab-Aufgaben mit Output.

### S6 Part 7: Topic Modeling (ca. 45 min, Lauf ca. 15 min, Klasse C)

Datei `results/Part7_TopicModeling.ipynb`. Vorab-Notebook: nur M.

| Zelle | Was | Warum | Folienbezug |
|---|---|---|---|
| Z1 (C) | `P2`, `P4`, `P5`, `P6` lesen; `assert` Splitgrößen Train/Val; Vergleichszahlen ausgeben (NB Test-Makro-F1, Netz Test-Makro-F1, word2vec). `P6` nur für diese Vergleichszahl, ein Datenfluss Part 6 → 7 entsteht dadurch nicht | Literale in Z18 | – |
| Z4, Z7, Z25 (M) | Rauschwort-Anteil als Konstruktions-Kontrolle benennen („0 % per Definition“). Reste nennen: `amp` (HTML-Rest von `&amp;`, in Part 2 in n Texten gezählt), `pty`, `ltd`, `mr`. „kein Rauschwort mehr“ streichen | zirkuläre Kennzahl | Lab 1 |
| Z7 oder Z5 (M) | ein Satz, was c_v misst; „eigene Ergänzung“: Folie 92 nennt Coherence allgemein, c_v, NMI, Jaccard und Val-Bound kommen aus gensim und sklearn | Fremdmethoden | Vorlesung 85–92 |
| Z11 (M) | Karte auswerten: welche Topics liegen beieinander, welche abseits, Überlappungen (aus dem Bild in Z10) | Aufgabe 2 ohne inhaltliche Auswertung | Vorlesung 93, Lab 2 |
| Z18 (M) | „anderer Split“ → „gleicher Split, aber Val hier gegen Test dort“; Zahlen „laut `part4/5_decisions.json` (Ausgabe in Z1)“ | falsch, Literal | Lab 3 |
| Z19 (M) | Antwort auf „What does the approach tell you about your dataset and where would you use it?“ in zwei Sätzen direkt hier, Verweis auf Z25 bleibt | Antwort steht nicht bei der Aufgabe | Lab 3 |
| Z23 (C) | Kommentar „HTML-Dateien in results/“ → `results/files/` | N11 | – |
| Z24 (M) | Bound einheitlich: „Maximum bei K = 3 bis 5, bis K = 7 im Rauschen, fällt ab K = 10“ | drei verschiedene Aussagen | – |
| Z25 (M) | „weil das Lab LDA vorgibt“ → „das Lab nennt `LdaModel` als Beispiel“; Part 6 als Parallele, Part 7 liefert den Beleg (NMI) | Lab-Wortlaut | Lab 1 |
| neu am Ende (C) | `update_decisions("files/part7_decisions.json", results={…})`: `topics` (Wörter, Anteil, c_v je Topic), `c_v_mean_std`, `bound_va`, `nmi_train`, `nmi_val`, `f1_logreg_val`, `f1_majority_val`, `stability`, `k_table` | Übergabe; beseitigt nebenbei `NaN` (N2) | – |
| Vorab Z32 (M) | „246 s bei 5 Durchläufen“ → „LDA mit 20 Durchläufen 246 s, NMF mit 5 Durchläufen 18 s, Zeiten nicht direkt vergleichbar“ | falsche Zuordnung | – |

Akzeptanz:
1. `python -c "import json; json.loads(open('results/files/part7_decisions.json', encoding='utf-8').read(), parse_constant=lambda c: 1/0)"` läuft ohne Fehler.
2. c_v 0,481 ± 0,02, NMI 0,007 / 0,021, F1 0,154 / 0,090 innerhalb ±0,005.
3. Kein „anderer Split“, kein „kein Rauschwort“.
4. Vorab-Notebook: nur Markdown im Diff.
5. Vier Lab-Aufgaben mit Output, 3c bei der Aufgabe beantwortet, HTML-Karten in `results/files/` neu geschrieben.

### S7 Tests und Kettenprobe (ca. 10 min)

- `pytest tests/` grün.
- Skript `Playbooks/ueberarbeitung/check_kette.py` (ca. 20 Zeilen): prüft, dass `part2..7_decisions.json` existieren und strenges JSON sind, dass Splitgrößen und Klassen in Part 4, 5, 6, 7 gleich sind und dass jedes Haupt-Notebook die Datei seines Vorgängers im Quelltext liest (`part{n-1}_decisions.json` kommt in einer Code-Zelle vor; Part 7 liest Part 4 und 5, Part 6 nur als Vergleichszahl).
- Akzeptanz: Skript endet mit „OK“.

### S8 Docs je Part (ca. 120 min, Klasse M)

Dateien: `Docs/Ue1_…` (Part 2), **neu** `Docs/Ue3_Erklaerung_LanguageModels.md`, `Docs/Ue4_…`, `Ue5_…`, `Ue6_…`, `Ue7_…`. Behebt Q3. Die vorhandenen Inhalte werden umsortiert, nicht neu erfunden.

Schema je Lab-Aufgabe (Reihenfolge und Nummern wie im Lab-PDF und im Notebook):

```
### Aufgabe n: <Wortlaut aus dem Lab, deutsch>
**Lösungsmöglichkeiten aus der Vorlesung:** 2 bis 4 Optionen, je mit Folie
**Was das bedeutet:** die Begriffe in 1 bis 3 einfachen Sätzen
**Unsere Wahl und Ergebnis:** Entscheidung, Zahl, Fundstelle (Notebook-Zelle, Schlüssel in partX_decisions.json)
**Eigene Ergänzung:** nur wenn etwas nicht aus den Folien stammt, mit Begründung
```

Kopf jedes Docs: Notebook, Foliensatz, Entscheidungsdatei, was aus dem Vorgänger-Part übernommen wird. `Ue1` bekommt den Satz „Ue1 behandelt Part 2“.

Pflichtinhalt „Lösungsmöglichkeiten“ je Doc (aus den Prüfberichten):

| Doc | Optionen, die genannt werden müssen |
|---|---|
| Ue1 (Part 2) | Stoppwörter entfernen oder behalten (74–75, Summary 5); Stemming oder Lemmatisierung (77, Summary 4.2); Kleinschreibung ja oder nein (Summary 6.2); Zahlen löschen oder `NUM` (Summary 6.4); Encoding (73); Task-specific (78) |
| Ue3 (Part 3) | MLE, Laplace (47), Backoff und Kneser-Ney (48), Log-Raum (49), intrinsisch gegen extrinsisch, Train/Test (55), Perplexität (56–58, 60); Interpolation und Add-k als eigene Ergänzung |
| Ue4 (Part 4) | Bag-of-Words (37/38); OOV verwerfen oder `<UNK>` (46, 50); Laplace (47); Produkt oder Log (53); Accuracy, Precision, Recall, F1, Makro gegen Mikro (59–64). Satz „scikit-learn nicht im Projekt“ ersetzen durch „Folie 50 gibt die vier Schritte vor, von Hand werden sie sichtbar“. Selbsttest-Absatz streichen |
| Ue5 (Part 5) | One-hot, Bag-of-Words, Binärvektor (53, 54, 56); Sigmoid gegen Softmax (21); Batch, Mini-Batch, stochastisch (40); Abhilfen gegen Überanpassung (59/60) und warum Dropout und Augmentation nicht; 7,9 % Einsen für das trainierte Netz, 8,1 % nur für die globale Liste; „Nachgerechnet J(W) = 1,03“ streichen; V9 offen einordnen |
| Ue6 (Part 6) | One-hot und TF-IDF gegen Embeddings (9–38); Skip-Gram gegen CBOW (53, 62); word2vec, GloVe, fastText, doc2vec (71–73); Mittelwert gegen Matrix (Lab); vortrainiert gegen nachtrainiert (75, 77/78); zwei konkrete Beispiele; Deutung als Hypothese |
| Ue7 (Part 7) | LDA, LSI/SVD, NMF, Clustering, BERTopic (68–82); Gibbs gegen Variational Inference (46–65); Coherence gegen menschliche Beurteilung (85–92); LDAvis (93); Tabelle der 15 Topics |

Akzeptanz:
1. Jede Lab-Aufgabe aus `Pruefbericht_Gesamt.md` Abschnitt 2 hat einen Block mit allen vier Pflichtteilen.
2. Jede Zahl im Doc steht in der `partX_decisions.json` des Parts oder in einem Notebook-Output (Prüfung in S12).
3. Jeder Fachbegriff ist bei der ersten Nennung erklärt (Stichprobe Fable: Token, Lemma, Perplexität, Prior, Laplace, Makro-F1, Softmax, alpha, Embedding, Kosinus, Topic, c_v, NMI).
4. Kein Folienbeispiel wird als gerechnet beschrieben.

### S9 Gesamtübersicht (ca. 40 min, Klasse M)

Datei `Docs/Gesamtuebersicht_Parts.md`.

| Stelle | Änderung |
|---|---|
| Kopf (Z. 5–12) | Quellenpfade auf `results/files/partN_decisions.json` (Part 2 bis 7), Aussage „Foliensätze nicht geöffnet / liegen nicht vor“ streichen, Foliensätze 01 bis 06 nennen |
| neu nach dem Kopf | Abhängigkeitskette mit den sechs Übergabedateien (Tabelle aus `Pruefbericht_Gesamt.md` Abschnitt 4, Spalte „Soll“ als Ist) |
| §2 bis §7 | je Part eine kompakte Tabelle Aufgabe, Möglichkeiten (Vorlesung), Bedeutung, Wahl und Zahl (aus dem jeweiligen `UeX`), darunter die bestehende Prüfungstabelle |
| §3 (Z. 94 ff.) | Folien 47–49, 55–58, 60 eintragen, Headline Marker-Variante, Interpolation als eigene Ergänzung |
| §4 (Z. 146–147) | scikit-learn-Satz und Selbsttest streichen |
| §5 (Z. 190, 200) | Kreuzentropie-Beispiel streichen; 7,9 % / 8,1 % sauber zuordnen |
| §6 (Z. 243) | „3 Mio.“ mit `api.info` belegen |
| §7 | V9-Zeitangabe korrigieren, HTML-Pfad `results/files/` |
| §9 (Z. 377–378) | Regel bleibt, jetzt ohne Widerspruch; Pfad korrigieren |
| §10 (Z. 386–395) | erledigte Punkte streichen (Folienbezug, Part-3-Doc); offen bleiben: `nltk.lm`, V9, N1, N9 |

Akzeptanz: grep nach `Folienbezug fehlt`, `nicht im Projekt`, `1,03`, `6,1e`, `results/part` in der Datei findet nichts; Zahlen = JSON.

### S10 Präsentation (ca. 45 min)

Dateien `Playbooks/praesentation/stufe3_slides.json`, `build_pptx.py`, Ausgabe `results/Abschlusspraesentation_1F.pptx`. Rahmen bleibt: 17 Folien, 20 min, drei Vortragende, Zeitmarken, Sprechernotizen.

| Folie | Feld | Änderung |
|---|---|---|
| alle | `source` | auf „Notebook Part n, Zelle/Aufgabe; Vorlesung n, Folie m“ umstellen |
| 3 | `notes` | 7 064 gegen 6 889 in einem Satz erklären; Einheiten (überzählige Zeilen gegen verschiedene Texte) |
| 4 | `title`, G2, `notes` | G2 zeigt eine Pipeline (NLTK: roh, ohne Satzzeichen, ohne Zahlen, ohne Stoppwörter). spaCy mit Lemma als eigener Stichpunkt. Titel an die NLTK-Kette anpassen. Zahlen aus `part2_decisions.json` |
| 5 | `bullets` | an die neuen Beispiele aus S1 anpassen (Entität, Zahlen, Token-Differenz aus `part2_decisions.json`, Schlüssel `order_experiments`) |
| 5 | `notes` | Beispiele wie in den Stichpunkten; „Nur Part 3 weicht ab“ → „Part 3 (Vollformen), Part 6 (Originalformen) und Part 7 (zusätzliche Bereinigung) weichen bewusst ab“ |
| 6 | `bullets`, G3, `notes`, `source` | Marker-Zahlen aus `part3_decisions.json` (Schlüssel `headline`, `ppl`; bisher 158,4 / 720,9); „Offen gesagt: Für Part 3 fehlt uns ein Folienbezug“ streichen, stattdessen „Interpolation ist unsere Ergänzung zu Laplace (Folie 47)“; „Lücke: kein Folienbezug“ streichen |
| 7 | `notes` | „16 906 Texte … sieben Klassen“: 16 630 nach Klassenfilter nennen |
| 10 | `notes` | ein Satz zu den word2vec-Balken („kommt gleich in Part 6“); „trotz alpha 1,0“ nicht neben die Val-Kurve aus V5 stellen; „6 von 7 Klassen (Seed 42)“ |
| 11, 16 | `bullets`, `notes` | „Bestes Modell: Netz 128/64“ → „Höchster Makro-F1: Netz 128/64 (0,295), Abstand zum Lab-Netz im Rauschen“ |
| 12 | `notes` | Kurve gehört zur Token-Quelle A, das Endmodell nutzt B |
| 13 | `notes` | „247 / 351 (Seed 42)“; Rechtsgebiet-Satz als Deutung kennzeichnen |
| 14 | `bullets`, `notes` | „Rauschwörter 13,7 % → 0 %“ ersetzen durch ein Vorher-Nachher-Beispiel eines Topics; c_v in einem Halbsatz erklären |
| 15 | `notes` | c_v 0,481 ist das Mittel über 3 Seeds, die Balken sind Seed 0; NMI in einem Halbsatz erklären |

`build_pptx.py`: nur die Literale in `charts()` für G2 und G3 ändern (und weitere nur, wenn S1 bis S6 Zahlen verschoben haben). Aufruf wie im Dateikopf.

Akzeptanz:
1. `build_pptx.check(slides)` liefert eine leere Liste (max. 4 Stichpunkte, 12 Wörter je Stichpunkt, 45 Wörter je Folie, Titel max. 12 Wörter).
2. PPTX hat 17 Folien, 17 Notizen, Zeitmarken lückenlos 0:00 bis 20:00, Sprecherwechsel unverändert.
3. Kein „Lücke“, kein „fehlt uns ein Folienbezug“.
4. Jede Zahl auf Folien und in Notizen steht in einer `partX_decisions.json` (S12).
5. Fable sieht G2 und G3 als Bild an.

Hinweis für den Abschlussbericht (kein Umbau): Die Notizen haben ca. 1 430 Wörter. Ob das 20 Minuten trägt, zeigt nur ein Probevortrag.

### S11 Prüfungsfragen (ca. 25 min, Klasse M)

Datei `Docs/Pruefungsfragen_Praesentation.md`.

| Frage | Änderung |
|---|---|
| 3 | Einheiten trennen: 6 889 überzählige Zeilen, 1 014 verschiedene Texte mit Label-Konflikt |
| 3, 4 | Part-2-Zahlen aus `part2_decisions.json`; Frage 4 an die neuen Reihenfolge-Beispiele aus S1 anpassen |
| 5 | Marker-Zahlen; Folien 47 (Laplace), 56–58 (Perplexität) |
| 6 | Verweis „Folie 7“ statt „Folie 7 und 8“ |
| 8 | 7,9 % Einsen |
| 9 | „Embeddings erfassen das Thema“ als Hypothese, belegt durch Part 7 (NMI); Median 127 statt „rund 100“ |
| 10 | Rauschwörter-Aussage wie Folie 14; c_v und NMI in je einem Halbsatz |
| 1, 4, 8 | Vorlesungsfolie ergänzen |
| neu 11 | Warum Interpolation statt Backoff, warum kein `nltk.lm`? |
| neu 12 | Warum nur 3 000 Texte in Part 3? |
| neu 13 | Warum bleibt das Lab-Netz 128/64/128 das Hauptmodell, obwohl 128/64 höher liegt? Warum Pro-Klasse-Liste? |

Akzeptanz: Verweise „Folie n“ zeigen auf die richtige Folie der neuen PPTX; Zahlen = JSON.

### S12 Konsistenzlauf, Prüfpunkt C (ca. 20 min)

Skript `Playbooks/ueberarbeitung/check_zahlen.py` (ca. 40 Zeilen): sammelt alle Zahlen aus `results/files/part*_decisions.json` (auf 1 bis 4 Nachkommastellen gerundet, deutsches und englisches Format) und alle Zahlen aus den Notebook-Outputs; meldet jede Dezimalzahl in `Docs/*.md`, in `stufe3_slides.json` (Titel, Stichpunkte, Notizen) und in `charts()` von `build_pptx.py`, die dort nicht vorkommt.

Akzeptanz: Die Meldeliste ist leer oder jede verbleibende Zahl ist in `logs/S12_ausnahmen.md` begründet (Foliennummern, Zeitmarken, Rundungen). Danach `Abschlussbericht.md` nach `Ueberarbeitung_Playbook.md` Abschnitt 7, mit N1 und N9 als offene Entscheidungen des Users.

## 3. Laufzeit

| Schritt | Arbeit (Sonnet + Opus + Fable) | davon Rechenzeit |
|---|---|---|
| S0 Vorbereitung | 15 min | – |
| S1 Part 2 | 45 min | ca. 10 min |
| S2 Part 3 | 45 min | ca. 5 min |
| S3 Part 4 | 40 min | ca. 10 min |
| S4 Part 5 | 100 min | 60–75 min (232 s je Netz bei alpha 1,0) |
| S5 Part 6 | 80 min | ca. 45 min |
| S6 Part 7 | 45 min | ca. 15 min |
| S7 Kettenprobe | 10 min | – |
| S8 Docs | 120 min | – |
| S9 Gesamtübersicht | 40 min | – |
| S10 Präsentation | 45 min | – |
| S11 Prüfungsfragen | 25 min | – |
| S12 Konsistenz, Abschlussbericht | 35 min | – |
| **Summe** | **ca. 10,5 h** | ca. 2,5–3 h |

Während S4 und S5 im Hintergrund rechnen, darf Sonnet die Docs der bereits freigegebenen Parts (Ue1, Ue3, Ue4) aus S8 vorziehen. Das spart ca. 1 h.

## 4. Abbruchregeln (zusätzlich zu `Ueberarbeitung_Playbook.md` Abschnitt 6)

- SHA-256 von `preprocessing.py` weicht in S3 von `part2_decisions.json` ab: anhalten, Ursache klären. Nicht die Caches löschen.
- Kennzahl in S3 bis S6 außerhalb der Toleranz: anhalten, alten Stand per `git restore` zurückholen, Diff Zelle für Zelle prüfen. Keine Doc-Anpassung an eine unerklärte Zahl.
- Ein Vorab-Notebook hat nach einem Schritt Code- oder Output-Änderungen im Diff: zurücksetzen.
- Zeitbudget je Part 90 min Rechenzeit; S4 darf als einziger bis 120 min.

## 5. Bewusst nicht gemacht

| Was | Wann nachholen |
|---|---|
| Ethics-Lab (N1), KI-Kennzeichnung (N9) | wenn der User es entscheidet |
| V9 neu entscheiden, Vorab-Notebooks neu laufen lassen | wenn eine Entscheidung dort sachlich falsch wäre (bisher keine) |
| `amp`, `pty`, `ltd` im Preprocessing entfernen | bei einer späteren Vollüberarbeitung mit Zeit für die ganze Kette |
| NB-Code im Part-4-Notebook durch Modul-Import ersetzen | wenn die Gegenprobe-Zelle je anschlägt |
| Literal-`assert` 0.312/0.223 in `Part5_Vorabpruefung:Z3` und die übrigen Literale der Vorab-Notebooks | bleiben, weil der Vorab-Code eingefroren ist (1.3). Die Haupt-Notebooks prüfen dieselben Werte gegen die Dateien. Ersetzen, wenn ein Vorab-Notebook ohnehin neu läuft |
| `nltk.lm`-Vergleich (optional im Lab) | wenn nach S12 Zeit bleibt |
| Diagrammwerte aus JSON lesen, Dateien umbenennen | wenn Zahlen sich wiederholt ändern |
