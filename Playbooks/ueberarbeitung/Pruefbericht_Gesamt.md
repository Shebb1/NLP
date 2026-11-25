# Prüfbericht Gesamt (Gegenprüfung Fable, Phase 1 / P1.3)

Stand: 2026-11-25, Branch `Überarbeitung` @ fd3d3bb. Nur gelesen, nichts ausgeführt, nichts außer dieser Datei und `Phase2_Playbook.md` geschrieben.

Grundlage: `pruefbericht_part2..7.md`, `pruefbericht_gesamtdokumente.md` (jeweils Sonnet, von Opus überarbeitet). Gegenprüfung an der Fundstelle per python auf dem Notebook-JSON (Quelltext, `execution_count`, Outputs aller 9 Notebooks), `Docs/*.md`, `Playbooks/praesentation/stufe3_slides.json`, `build_pptx.py`, `nlp_utils/`, `tests/`, `results/files/*.json` und den sieben `_Lab.pdf` (pypdf). Zellnummern sind 0-basierte Zellindizes im `.ipynb`.

## 0. Kurzurteil

1. **Zahlen:** Keine Zahlenabweichung zwischen Notebook-Outputs und Docs/Folien gefunden (Stichproben bestätigt). Ausnahme ist Part 2: Die Hälfte der Zahlen hat gar keinen Output.
2. **Vier Ursachen erklären fast alle kritischen Befunde** (Abschnitt 1). Die sieben Berichte führen sie teils mehrfach und mit verschiedenen Schweregraden; hier steht jede Ursache einmal mit einer Schwere.
3. **Die Kette trägt technisch** (gleicher Split, gleiche Tokens über `load_part4_splits`), aber **nicht über Dateien**: Von fünf Pflicht-Übergaben des Playbooks existieren zwei (`part5_decisions.json` → Part 6 gelesen; `part6_decisions.json` existiert, wird von Part 7 nicht gelesen).
4. **Teuer wird Phase 2 nur, wenn `nlp_utils/preprocessing.py` oder ein Vorab-Notebook angefasst wird.** Kein kritischer Befund verlangt das.

## 1. Querschnittsbefunde (Ursachen, je eine Schwere)

| ID | Ursache | Schwere | Betrifft | An der Fundstelle geprüft |
|---|---|---|---|---|
| Q1 | **Folienbeispiele als Rechendaten** | kritisch | Part 4, Part 5, Gesamtübersicht | `Part4:Z11` `_toy_tr` = 5 Filmkritiken, `assert` gegen 3.2e-5/6.1e-5. `Part5:Z10` `p=[0.6,0.4,0.2,0.2]`, `assert … == 1.03`. Als Leistung beschrieben in `Ue4:15`, `Gesamtuebersicht:147` und `:190`, während `:377` die Regel behauptet. In Folien-JSON und Prüfungsfragen kommt keines der Beispiele vor (grep `1,03`, `6,1e`, `boring`: keine Treffer). |
| Q2 | **Übergaben nicht als Datei** | kritisch | alle Parts, Gesamtdokumente | `results/files/` enthält nur `part5/6/7_decisions.json` und drei HTML. `part2/3/4_decisions.json` fehlen. Keine Datei enthält Test-Ergebnisse. Literale: `Part5_Vorab:Z3` (`assert` 0.312/0.223), `Part5:Z15` (Markdown), `Part6:Z15` (`[0.4058, 0.2928, 0.2705, 0.2773]`), `Part7:Z18` (Markdown „0,22 und 0,28“), `build_pptx.py` `charts()` (alle Diagrammwerte). |
| Q3 | **Docs folgen nicht dem Schema** Aufgabe → Lösungsmöglichkeiten (Vorlesung) → Bedeutung → Wahl mit Notebook-Zahl | kritisch | Ue1, Ue4, Ue5, Ue6, Ue7, Gesamtübersicht; Part 3 hat kein Doc | Überschriften aller Docs gelesen: Ue1 nach Schritten A1–B5, Ue4 „Implementierung/Entscheidungen/Test-Ergebnis“, Ue5–Ue7 „Umsetzung/Entscheidungen der Vorab-Prüfungen/Ergebnis“. Kein Doc nennt die Alternativen der Vorlesung, keines erklärt die Fachbegriffe. |
| Q4 | **Part 2 ohne Outputs** | kritisch | Part 2, Folie 3–5, Fragen 3/4, Gesamtübersicht §2, Ue1 | 11 von 16 Code-Zellen ohne Output und ohne `execution_count`: Z14, Z17–Z21, Z24–Z27, Z31. Z11 hat einen Text-Output, aber `execution_count = None` (veralteter Output, keine Diagramme). Die Zahlen in Z22, Z28, Z32 stehen nur als Markdown. |

Zwei weitere kritische Einzelbefunde ohne gemeinsame Ursache: Part 3 beantwortet „Which model is better?“ nicht (E2), Folie 6 zeigt und spricht eine falsche Lücke („kein Folienbezug“) aus (E1).

## 2. Lab-Aufgaben und sichtbarer Output (aus den `_Lab.pdf`, nachgelesen)

`Playbooks/ueberarbeitung/aufgaben_je_part.md` (Playbook P1.0) existiert nicht. Die Liste steht deshalb hier.

| Part | Lab-Aufgabe (knapp) | Zelle | Output sichtbar? |
|---|---|---|---|
| 2 | L1 pandas, NLTK, spaCy installieren | Z2 | ja |
| 2 | L2 Datensatz laden und erkunden | Z4, Z6 | ja |
| 2 | L3 Statistiken („consider what would be interesting“) | Z9, Z11 | **teilweise**: Diagramme, Vokabular, kürzeste Texte fehlen (Z11) |
| 2 | L4 auf Text filtern | Z14 | **nein** |
| 2 | L5 wiederverwendbare Lade-/Filterfunktion | Z4, Z14 | **nein** (nur Aufruf, Z14 ohne Output) |
| 2 | L6 Methoden der Vorlesung rekapitulieren | Z15 (Markdown) | ja, aber Platzhaltertext „gegen die Vorlesungsfolien abgleichen“ steht noch drin |
| 2 | L7 in NLTK/spaCy Schritt für Schritt anwenden | Z17–Z21 | **nein** |
| 2 | L8 Reihenfolge | Z24–Z27 | **nein** |
| 2 | L9 Analyse nützlich/schädlich | Z29 (Markdown) | Text ja, stützt sich auf Z17–Z27 ohne Output |
| 2 | L10 wiederverwendbare Preprocessing-Funktion | Z31 | **nein** |
| 3 | L1 Unigram/Bigram, Log, ungesehene N-Gramme | Z1 | ja |
| 3 | L2 Training auf 80 % | Z1 | ja (2 400/600 von 3 000) |
| 3 | L3 N-Gramme mit hoher **und niedriger** Wahrscheinlichkeit | Z1 | **teilweise**: „niedrig“ nur 5 Unigramme mit c=2, keine Bigramme, keine Auswertung |
| 3 | L4 Perplexität auf 20 %, „Which model is better?“ | Z1 | Zahlen ja, **Antwort nein** |
| 3 | L5 optional `nltk.lm` | – | nein (optional) |
| 4 | A1 Labels, A2 Top-1000, A3 NB mit OOV/leeren Samples, A4 Split/Maße/manuelle Analyse | Z3, Z13/15, Z17, Z11/19/21, Z7, Z27, Z28, Z30 | ja, alle (Execution 1–16 lückenlos) |
| 5 | L1 Wörter wiederverwenden, L2 Binärvektoren, L3 Netz 128/64/128, L4 Train/Test/Vergleich, L5 optional Größen | Z3, Z5, Z8/Z10, Z12–Z16, Z19–Z20 | ja, alle (Execution 1–12 lückenlos) |
| 6 | 1 gensim, 2 Ähnlichkeiten, 3 Netz mit Embeddings, 4 Vergleich + Beispiele | Z3, Z5–Z8, Z11–Z12, Z15–Z22 | ja, alle |
| 7 | 1 LDA, 2 pyLDAvis, 3 Interpretation, 4 verschiedene K | Z3–Z6, Z9–Z10, Z13–Z17, Z20–Z23 | ja, alle. Teil „where would you use it“ steht erst in Z25, nicht bei der Aufgabe |

Fazit: Ohne sichtbaren Output sind nur Part 2 (L3 teilweise, L4, L5, L7, L8, L10) und Part 3 (L3 teilweise, L4 Antwort). Part 4 bis 7 sind vollständig. Das deckt sich mit den Einzelberichten, nichts übersehen.

## 3. Befunde je Ebene und Part

Schwere: kritisch = Regelbruch, Lab-Aufgabe nicht nachweisbar oder Pflichtkriterium unerfüllt; mittel = Lücke oder Inkonsistenz, die die Bewertung beeinflusst; gering = Politur. Status: B = bestätigt, K = Schwere korrigiert, N = neu.

### E1 Quelle und Daten

| Part | Befund | Fundstelle | Schwere | Status |
|---|---|---|---|---|
| alle | Geladen wird nur `legal_text_classification.csv` (`case_text`, `case_outcome`). Kein Fremddatensatz. | Import-Zellen aller Notebooks, `load_part4_splits` | ok | B |
| 2 | Eigene konstruierte Sätze statt Textstellen aus `case_text` („Smith v. Jones“, „Apple v Commonwealth“, „The appellants were not entitled“) | `Part2:Z24, Z25, Z31` | **mittel** | K (war gering): Regel lautet „einzig unser Datensatz“. Beim ohnehin nötigen Neulauf billig zu beheben. |
| 2 | Platzhalter „gegen die Vorlesungsfolien abgleichen“ steht im Notebook; Encoding (Folie 73) und Task-specific (Folie 78) fehlen in der Methodenliste | `Part2:Z15` | mittel | B |
| 2 | Quellen und KI-Nutzung nicht im Notebook genannt (Lab-Folie 9 „Cite your sources“) | `Part2:Z0` | mittel | B, siehe N9 |
| 2 | Eigene Ergänzungen (Whitespace, Negationsliste, `12(b)`) nicht als solche markiert | `Part2:Z15, Z29` | gering | B |
| 3 | Add-k und lineare Interpolation stehen nicht auf den Folien (dort Laplace, Backoff); nicht als eigene Ergänzung markiert, Backoff nicht begründet abgewählt | `Ngram:Z1` | mittel | B (Code gelesen) |
| 3 | 3 000 von 17 920 Texten; Kommentar „statt 25k Texte“ nennt falsche Grundgesamtheit, Reduktion nicht als Entscheidung begründet | `Ngram:Z1` Zeile `N = 3000` | mittel | B. Lab-Folie 9 erlaubt eine dokumentierte Reduktion, es fehlt nur die Dokumentation. |
| 3 | „Foliensätze liegen nicht vor“ ist falsch, `02 - Language modeling` liegt vor | `Gesamtuebersicht:7, 94, 391` | mittel | B |
| 4 | Folienbeispiel als Daten im Notebook (Q1) | `Part4:Z11` | kritisch | B |
| 4 | Folienbeispiel im Unit-Test | `tests/test_classification.py:17–23` | gering | K: kein Lab-Notebook, aber dieselbe Regel; mit eigenem Mini-Beispiel ersetzen |
| 4 | Falsche Begründung „scikit-learn nicht im Projekt“ | `Ue4:9`, **zusätzlich `Gesamtuebersicht:146`** | mittel | B, Fundstelle ergänzt |
| 4 | Schwelle 30, Mehrheitsklassen-Baseline, P2 nicht als eigene Ergänzung markiert | `Ue4`, `Part4:Z13` | gering | B |
| 5 | Folienbeispiel als Daten im Notebook (Q1) | `Part5:Z10` | kritisch | B |
| 5 | V9 (Pro-Klasse-Liste) für die Endkonfiguration nicht belegt: entschieden bei alpha 0,0001, final alpha 1,0 mit Val 0,298 gegen global 0,3005 | `Part5_Vorab:Z26–Z30`, `Part5:Z12` | mittel | B (Outputs gelesen: V9 0,2948 gegen 0,2779 bei alpha 0,0001; V8 global alpha 1,0: 0,3005; `Part5:Z12` Pro-Klasse alpha 1,0: Val 0,2982, Std 0,0206) |
| 5 | `pick`-Regel, Adam, Kalibrierungsanalyse nicht als eigene Ergänzung markiert | `Part5:Z8, Z23, Z26` | gering | B |
| 6 | Wörter der Aufgabe 2 stammen aus Train, keine Folienbeispiele | `Part6:Z5–Z8` | ok | B (Code gelesen) |
| 6 | doc2vec, fastText, GloVe (Folien 71–73) bleiben unerwähnt, obwohl sie die gefundenen Probleme adressieren | `Part6:Z24`, `Ue6` | mittel | B |
| 6 | „3 Mio. × 300 (Folie 50)“: die 3 Mio. kommen aus `api.info` | `Gesamtuebersicht:243` | gering | B |
| 7 | c_v, c_npmi, u_mass, Val-Bound, NMI, Jaccard, ungarische Zuordnung nicht aus den Folien; c_v mit „Folie 92“ belegt, die nur „Coherence“ nennt | `Part7_Vorab:Z29`, `Part7:Z13, Z17` | mittel | B, Folieninhalt nicht nachprüfbar (Folien sind Bilder) |
| 7 | „Lab verlangt `LdaModel`“: Lab sagt „e.g. via the class LdaModel“ | `Part7:Z25`, Lab-PDF S. 2 | gering | B (Lab-Text gelesen) |
| Gesamt | Folie 6: Fußzeile „Lücke: kein Folienbezug“ und Notiz „Offen gesagt: Für Part 3 fehlt uns ein Folienbezug“ | `stufe3_slides.json` Folie 6 (`source`, `notes`) | kritisch | B |
| Gesamt | Regelwiderspruch Folienbeispiele (Q1) | `Gesamtuebersicht:147, 190` gegen `:377` | kritisch | B, löst sich mit Q1 |

### E2 Aufgabenerfüllung und Aufbau

| Part | Befund | Fundstelle | Schwere | Status |
|---|---|---|---|---|
| 2 | Keine Outputs für L4, L5, L7, L8, L10, Diagramme fehlen (Q4) | `Part2:Z11, Z14, Z17–Z21, Z24–Z27, Z31` | kritisch | B |
| 2 | 17 920, 1 014, 249 werden in Part 2 nirgends berechnet | `Part2:Z7, Z10` | mittel | B |
| 2 | Experiment (e) ist zirkulär (Ziffern löschen, dann `\d+` suchen) | `Part2:Z27` | gering | B |
| 2 | Vergleich NLTK gegen spaCy mischt Stopplisten, Stichproben (1 000 gegen 200) und Stemmer | `Part2:Z22, Z32` | gering | B |
| 2 | `filter_text`-Default verliert das Label des Duplikats | `nlp_utils/loading.py` | mittel | B. Kein Codeumbau nötig, nur Warnung und zweiter Aufruf in Part 2. |
| 2 → alle | Keine `part2_decisions.json`; Dateipfad, Spalten, Seed, Pipeline-Varianten stehen in jedem Notebook als Literal | `results/files/` | Teil von Q2 | B |
| 3 | „Which model is better?“ unbeantwortet | `Ngram:Z0, Z1` (kein „besser“/„better“) | kritisch | B |
| 3 | L3 „low probabilities“ nur teilweise | `Ngram:Z1` Block `if marker:` | mittel | B |
| 3 | Ganze Aufgabe in einer Code-Zelle, keine Auswertungszellen | `Ngram` (2 Zellen) | mittel | B |
| 3 | Headline ohne Marker (157,9/721,7), eigene Entscheidung mit Marker (158,4/720,9); 15,4 % stammt aus dem Marker-Lauf | `Ngram:Z1` Tabelle, `Part3_Playbook` E2 | mittel | B (Output gelesen) |
| 3 | Sanity-Checks fehlen; Interpolation verliert bei ungesehenem Kontext die Masse λ (`c[h] else 0`); `</s>` im Vokabular auch ohne Marker | `Ngram:Z1` `interp`, `vocab` | mittel | B (Code gelesen) |
| 3 | Kein `part3_decisions.json`, kein Lesen aus Part 2 | `results/files/` | Teil von Q2 | B |
| 4 | Kein `part4_decisions.json` | `results/files/` | Teil von Q2 | **K**: siehe „verworfen“ V1 |
| 4 | NB-Code doppelt (Notebook Z11 lokal, `nlp_utils/classification.py` ohne `oov`/`smoothing`/`use_log`); Notebook importiert das Modul nicht | `Part4:Z1, Z11`, `classification.py:89–103` | mittel | B (Import-Zelle gelesen) |
| 4 | Token-Cache nur über `len(data)` validiert | `Part4:Z9`, `classification.py:44–48` | mittel | B |
| 4 | P7 leere Samples: Zweig läuft nie, keine Demonstration; P9 „fast nur `cited`“ ohne Vorhersageverteilung; P8 „zufällig“ ist deterministisch | `Part4:Z21, Z25, Z26` | gering | B (Z21 Output gelesen) |
| 4 → 5 | NB-Vergleichswert auf globaler Liste, Netz auf Pro-Klasse-Liste, Text sagt „gleiche Features-Quelle“ | `Part5:Z15` | mittel | B |
| 5 | Referenz 0,312/0,223 als Literal | `Part5_Vorab:Z3`, `Part5:Z15` | Teil von Q2 | B |
| 5 | Pro-Klasse-Liste inline statt `per_class_top_words` | `Part5:Z3` | gering | B |
| 5 | 8,1 % Einsen (globale Liste, V2) als Zahl des trainierten Netzes, das 7,9 % hat | `Ue5:22`, `Gesamtuebersicht:200`, `Pruefungsfragen:36` | **mittel** | K: einheitlich mittel (Gesamtbericht hatte gering). Die Zahl beschreibt in Frage 8 das falsche Modell. |
| 5 | „6 von 7 Klassen besser“ ist Seed 42, steht neben 5-Seed-Mitteln | `Part5:Z16–Z17` | gering | B |
| 5 | Lernraten-Aussage widerspricht der eigenen Rauschregel | `Part5:Z24` | gering | B |
| 6 | Part-5-Mittel hartkodiert | `Part6:Z15` | Teil von Q2 | B |
| 6 | Haupt-Notebook setzt `tokens_part6_orig.pkl` ohne Prüfung voraus | `Part6:Z5, Z11` | mittel | B. Die Datei liegt nur im Haupt-Checkout unter `data/`, nicht im Repo. |
| 6 | Vergleich unfair getunt (Part 5: 4 Größen, Part 6: nur alpha und Token-Quelle), nicht als Einschränkung genannt | `Part6:Z24`, `Ue6` | mittel | B |
| 6 | Manuelle Analyse bespricht kein einzelnes Beispiel | `Part6:Z19–Z20` | mittel | B |
| 6 | Zentroid-Kosinus 0,995 als Erklärung überzogen, Vergleichsgröße „fremder Zentroid“ fehlt | `Part6:Z22–Z23` | mittel | B |
| 6 → 7 | „Embeddings erfassen das Thema“ als Befund, ist Deutung; Part 7 und Frage 9 bauen darauf | `Part6:Z24`, `Ue7:36`, Frage 9 | mittel | B |
| 7 | Rauschwort-Kennzahl zirkulär; `amp` (HTML-Rest) in Topic 8 und in K=30 | `Part7:Z3` (`NOISE`), Topic-Tabelle Z4 | mittel | B (`amp` im Output gefunden) |
| 7 | „anderer Split“ ist falsch, es ist Val gegen Test auf demselben Split | `Part7:Z18` | gering | B |
| 7 | Vergleichszahlen 0,22/0,28 im Markdown | `Part7:Z18` | Teil von Q2 | B |
| 7 | Karte aus Aufgabe 2 nicht inhaltlich ausgewertet | `Part7:Z11` | mittel | B |
| 7 | V9-Zeitvergleich falsch zugeordnet (246 s ist `passes=20`) | `Part7_Vorab:Z32`, `Gesamtuebersicht` §7 | gering | B (laut Opus verifiziert) |
| 7 | Ergebnisse nicht als Datei | `results/files/` | Teil von Q2 | B |
| Gesamt | Folie 4 mischt NLTK- und spaCy-Pipeline in einem Diagramm | `build_pptx.py` G2, Folie 4 | mittel | B (`charts()` gelesen) |
| Gesamt | Folie 5 Notiz „Nur Part 3 weicht ab“ ist falsch (Part 6 Originalformen, Part 7 Variante C) | `stufe3_slides.json` Folie 5 | mittel | B |
| Gesamt | „Bestes Modell 128/64“ stärker als der Beleg (Differenz 0,018 bei Std 0,010–0,014) | Folie 11, 16, G5 | mittel | B |
| Gesamt | Folie 10 zeigt word2vec-Balken vor Einführung von word2vec | G10 | **gering** | K (war mittel): reine Reihenfolge, ein Satz in der Notiz genügt |
| Gesamt | Pfade `results/partN_decisions.json`, `results/Part7_pyLDAvis_K*.html` falsch | `Gesamtuebersicht:5, 378`, §8 | gering | B |
| Gesamt | Sprechtext zu kurz für 20 Minuten | Notizen | **gering** | K (war mittel): beruht auf einer Tempo-Annahme des Prüfers, die Notizen halten die Playbook-Vorgabe (60–120 Wörter) ein. Lösung ist ein Probevortrag, kein Umschreiben. |
| Gesamt | Fußzeilen verweisen auf interne Dokumente statt Notebook-Zelle und Vorlesungsfolie | alle `source`-Felder | mittel | B |
| Gesamt | Alle Zahlen handgepflegt | `build_pptx.py`, Docs | Teil von Q2 | B |

### E3 Docs

| Part | Befund | Fundstelle | Schwere | Status |
|---|---|---|---|---|
| alle | Schema fehlt (Q3) | Ue1, Ue4–Ue7, Gesamtübersicht | kritisch | B (einmal gezählt, nicht siebenmal) |
| alle | Fachbegriffe ohne Erklärung | alle Docs | mittel | B, wird mit dem Schritt „Bedeutung“ aus Q3 erledigt |
| 2 | Doc-Zahlen B2, B3, B5 stützen sich nur auf Markdown-Zellen | `Ue1:5` | Teil von Q4 | B |
| 2 | „Mediane ähnlich“ bei Faktor 2 | `Ue1` A3, `Part2:Z12` | gering | B |
| 3 | Kein Doc | `Docs/` | Teil von Q3 | B |
| 3 | Status „erledigt“ im Part-3-Playbook überschätzt den Stand | `Part3_Language_Models_Playbook.md` | gering | B |
| 4 | A2 und A4 nur indirekt, Splitgrößen nach Klassenfilter fehlen | `Ue4` | mittel | B |
| 4 | „6 889 doppelte Texte“ sind überzählige Zeilen, „1 014 Texte“ sind verschiedene Texte | `Ue4`, Folie 3, Frage 3 | gering | B |
| 5 | Nummerierung Doc (Aufgabe 1–5) gegen Notebook (1–6) | `Ue5` | gering | B |
| 6 | „rund 100 Wörter“ gegen Median 120/127 | `Ue6`, `Part6:Z20`, Frage 9 | gering | B |
| 6 | Manuelle Analyse im Doc ohne konkretes Beispiel | `Ue6:49ff` | mittel | B |
| 7 | „Bound fällt ab K ≈ 5“ gegen Vorab „ab K=10“ | `Ue7`, `Part7:Z24`, `Part7_Vorab` | gering | B |
| Gesamt | Kopf der Gesamtübersicht behauptet „Foliensätze nicht geöffnet“ | `Gesamtuebersicht:7` | mittel | B |
| Gesamt | Fragenliste deckt die wahrscheinlichen Nachfragen nicht (Interpolation statt Backoff, 3 000 Texte, 128/64) | `Pruefungsfragen` | gering | B |

## 4. Abhängigkeitsmatrix der Parts

Zeile = liefert, Spalte = nutzt. Zelle: **Ist** / *Soll (Phase 2)*. „Code“ = neu berechnet über `nlp_utils`, „Literal“ = Zahl im Quelltext oder Markdown, „Datei“ = aus `results/files/` gelesen, „–“ = keine Abhängigkeit.

| liefert ↓ / nutzt → | Part 3 | Part 4 | Part 5 | Part 6 | Part 7 | Docs, Folien, Fragen |
|---|---|---|---|---|---|---|
| **Part 2** (Laden, Bereinigungszahlen, `preprocess`-Varianten, Seed) | **Code** (`filter_text`, `preprocess_series`), Optionen und Seed **Literal** / *`part2_decisions.json` lesen (Variante „lm“, Seed)* | **Code**, Defaults implizit, Cache nur über Länge / *Datei lesen, Hash von `preprocessing.py` prüfen* | über Part 4 | **Code** (`lemmatize=False, lower=False`), Cache ohne Prüfung / *Datei lesen (Variante „orig“), Existenzprüfung* | über Part 4; `amp`-Rest unbehandelt / *in Part 2 gezählt, in Part 7 benannt* | **Literal aus Markdown ohne Output** / *aus Datei* |
| **Part 3** (OOV 2,37 %, `MIN_COUNT`, Glättung, PPL) | – | **nichts** / *Datei lesen, P6 und P9 verweisen darauf* | – | – | – | **Literal** / *aus Datei* |
| **Part 4** (Split, 7 Klassen, NB-Metriken, Vokabularwahl) | – | – | **Code** (`load_part4_splits`, `train_nb`) plus **Literal** (Vorab Z3, Z15) / *Datei lesen, neu berechnete Werte dagegen prüfen* | **Code** / *Datei lesen, prüfen* | Split **Code**, 0,22 **Literal** / *Datei* | **Literal** / *aus Datei* |
| **Part 5** (Netz-Setup, Test-Ergebnisse) | – | – | – | Setup **Datei** (gut), Seed-42-Netz **Code**, 5-Seed-Mittel **Literal** / *Ergebnisse aus Datei* | 0,28 **Literal** / *Datei* | **Literal** / *aus Datei* |
| **Part 6** (word2vec-Ergebnis, Deutung „Thema“) | – | – | – | – | **nur Text** („passt zu Part 6“) / *Text bleibt, als Parallele formuliert; kein Datenfluss nötig* | **Literal** / *aus Datei* |
| **Part 7** (Topics, K, NMI) | – | – | – | – | – | **Literal** / *aus Datei* |
| **Vorab → Haupt** (Part 5, 6, 7) | – | – | **Datei** (gut) | **Datei** (gut) | **Datei** (gut, aber `NaN` im JSON) | – |

Folgen für die Reihenfolge:
- **Wurzel ist `nlp_utils/preprocessing.py`.** Jede Änderung dort macht `tokens_part4.pkl` und `tokens_part6_orig.pkl` ungültig und erzwingt Neuläufe von Part 4 bis 7 inklusive der Vorab-Notebooks (Part 6 Vorab allein ca. 2,5 h). Kein kritischer Befund verlangt eine Änderung dort.
- **Der Split gehört Part 4, nicht Part 2.** Das alte Playbook (Abschnitt 2) verlangt „Part 2 → alle: fester Split (Indizes)“. Der Split setzt aber die Label-Bereinigung P2 voraus, die inhaltlich Part 4 ist und in `load_part4_splits` liegt. Part 2 liefert Seed und Bereinigungszahlen, Part 4 die Splitgrößen.
- **Vorab-Notebooks schreiben die `partX_decisions.json`.** Ein Haupt-Notebook, das Ergebnisse ergänzt, muss lesen, ergänzen, schreiben. Reihenfolge immer Vorab, dann Haupt.
- **Part 6 → Part 7 hat keinen Datenfluss.** Die Pflicht-Übergabe „beste Repräsentation“ aus dem alten Playbook hat in Part 7 keinen Abnehmer (LDA arbeitet auf Wortzählungen). Kein Mangel, im Playbook streichen.

## 5. Liste bestätigt / verworfen / neu

### Bestätigt (an der Fundstelle nachgeprüft)

Alle kritischen Befunde:
1. Part 2 ohne Outputs (Z14, Z17–Z21, Z24–Z27, Z31), Diagramme in Z11 fehlen. Kritisch.
2. Part 3 „Which model is better?“ ohne Antwort. Kritisch.
3. Part 4 Folienbeispiel `_toy_tr` in Z11. Kritisch.
4. Part 5 Folienbeispiel Kreuzentropie in Z10. Kritisch.
5. Docs ohne Schema (Ue1, Ue4, Ue5, Ue6, Ue7, Gesamtübersicht), Part 3 ohne Doc. Kritisch, als ein Befund.
6. Folie 6 „Lücke: kein Folienbezug“ in Fußzeile und Notiz. Kritisch.
7. Gesamtübersicht widerspricht sich bei der Folienbeispiel-Regel (Z. 147, 190 gegen 377). Kritisch, Folge von 3 und 4.
8. `part2/3/4_decisions.json` fehlen, Ergebnisse von Part 5/6/7 nicht persistiert. Kritisch als Ursache Q2.

Stichproben der übrigen (alle bestätigt): `N = 3000` und Kommentar „25k“; Marker-Tabelle 157,9/158,4 und 15,4 % nur im Marker-Lauf; `interp` verliert Masse bei `c[h] == 0`; `Part4:Z1` importiert `nlp_utils.classification` nicht; `Part4:Z21` 0 leere Samples; `Part5:Z15` „gleiche Features-Quelle“; `Part5:Z3` Inline-Liste; `Part6:Z15` Literal-Liste; `Part6:Z5/Z11` Cache ohne Prüfung; `Part7:Z18` „anderer Split“; `amp` in Topic 8; `Ue4:9` „scikit-learn nicht im Projekt“; Folie 5 Notiz; `charts()` nur Literale; Pfade `results/partN_decisions.json`; alle Lab-Aufgaben-Wortlaute.

### Verworfen oder korrigiert

| Nr. | Aussage im Einzelbericht | Urteil |
|---|---|---|
| V1 | Part 4: „Part 5 und 6 hartkodieren die NB-Zahlen“, kritisch | **Teilweise verworfen.** `Part5:Z16` und `Part6:Z15` berechnen Naive Bayes aus Code neu (`train_nb(count_matrix(...V_GLOBAL))`). Literale sind nur das `assert` in `Part5_Vorab:Z3`, der Markdown-Satz in `Part5:Z15` und die Part-5-Mittel in `Part6:Z15`. Bei einer Änderung in Part 4 schlägt das `assert` an, die Tabelle bleibt nicht „still falsch“. Die fehlende Datei bleibt als Ursache Q2 kritisch, der Einzelfall ist mittel. |
| V2 | Part 4/5 uneinig über die Schwere derselben Übergabe (kritisch gegen mittel) | Vereinheitlicht: Ursache Q2 kritisch, Einzelfundstellen mittel. |
| V3 | Gesamtdokumente: Sprechtext zu kurz, mittel | Auf gering gesenkt. Beruht auf einer Tempo-Annahme, die Notizen erfüllen die Vorgabe des Präsentations-Playbooks. |
| V4 | Gesamtdokumente: Folie 10 word2vec-Balken, mittel | Auf gering gesenkt. |
| V5 | Part 5: 8,1 % gegen 7,9 % mittel, Gesamtdokumente gering | Vereinheitlicht auf mittel. |
| V6 | Part 2: konstruierte Sätze, gering | Auf mittel gehoben (Regel „nur unser Datensatz“). |
| V7 | Part 4 (Opus): Folienbeispiel in `tests/` unter „kritisch“ mitgeführt | Getrennt: Notebook kritisch, Test gering. |
| V8 | Part 2 (Opus): Cache-Schlüssel mit Parameter-Hash „vorher entscheiden“ | Als Maßnahme verworfen. Ein neues Cache-Format macht beide Caches ungültig und kostet zwei Tokenisierungsläufe. Ein Hash-Vergleich von `preprocessing.py` in `part2_decisions.json` erkennt veraltete Caches ohne Neuberechnung. |
| V9 | Part 2/7 (Opus): `amp`/`pty`/`ltd` im Part-2-Preprocessing entscheiden | Als Preprocessing-Änderung verworfen (würde die ganze Kette neu auslösen). Stattdessen zählen (Part 2), benennen (Part 7) und die Aussage „kein Rauschwort mehr“ abschwächen. |
| V10 | Opus-Kette: „Part 5 V9 klären“ als Blocker für Part 6 | Als Neulauf verworfen. V9 neu zu entscheiden heißt Part-5-Vorab, Part-5-Haupt, Part-6-Vorab und Part-6-Haupt neu (über 5 h) für einen Unterschied von 0,002 im Rauschen. Lösung: offen dokumentieren. |
| V11 | gitStatus-Schnappschuss „Current branch: HEAD“ | Kein Befund. `git branch` zeigt `* Überarbeitung`, `origin/Überarbeitung` existiert. |

### Neu (von den Einzelberichten übersehen)

| Nr. | Befund | Fundstelle | Schwere |
|---|---|---|---|
| N1 | **Es gibt einen siebten Foliensatz mit Lab: `07 - Ethics` (`10-Ethics_Lab.pdf`, drei Aufgaben: ethische Risiken, GDPR/EU AI Act, ethische Chancen).** Dafür gibt es kein Notebook, kein Doc, keine Folie. Liegt außerhalb des Auftrags Part 2 bis 7. | Folienordner | offen, **Entscheidung User** |
| N2 | `part7_decisions.json` enthält ein nacktes `NaN` (`V4_c_v.nb5/na0.5`). Python liest es, strenges JSON nicht. | `results/files/part7_decisions.json` | gering |
| N3 | `Part2:Z11` hat einen Output, aber `execution_count = None`: Der Output stammt von einer älteren Fassung der Zelle. Das Notebook ist in einem gemischten Zustand (Z2–Z9 ausgeführt 1–4, Rest nie). | `Part2:Z11` | Teil von Q4 |
| N4 | Der Worktree hat keinen `data`-Ordner (ignoriert, Junction fehlt). CSV und beide Token-Caches liegen nur in `C:\Users\Shebb\PycharmProjects\NLP\data\legal-text-classification\`. Ohne Junction läuft kein Notebook. | Worktree-Wurzel | Voraussetzung Phase 2 |
| N5 | `Ueberarbeitung_Playbook.md` widerspricht sich bei der Rollenfolge: Regel 6 sagt Sonnet → Opus → Fable (Vorgabe User), P2.0 sagt „Opus plant, Sonnet führt aus, Fable prüft“, P2.1 hat keinen Opus-Schritt. Maßgeblich ist die Vorgabe des Users. | `Ueberarbeitung_Playbook.md:13, 75, 79` | mittel (Prozess) |
| N6 | `aufgaben_je_part.md` (P1.0) fehlt, `logs/` ist leer. | `Playbooks/ueberarbeitung/` | gering, durch Abschnitt 2 ersetzt |
| N7 | Part-3-Notebook: Der Kommentar trägt ein Werkzeug-Kürzel („`# ponytail:` Stichprobe statt 25k Texte“). Dateiname `Ngram_Perplexitaet.ipynb` fällt aus dem Muster `PartN_…`. | `Ngram:Z1` | gering |
| N8 | Doc-Namen: `Ue1` behandelt Part 2, `Ue4` bis `Ue7` Part 4 bis 7. Ein Leser sucht Part 2 unter `Ue2`. | `Docs/` | gering (nicht umbenennen, im Kopf des Docs erklären) |
| N9 | Die Handreichung zur KI-Nutzung im Folienordner verlangt: „Es sollte klar gekennzeichnet werden, welche Teile LLM-generiert sind“ und Klärung mit den Lehrenden. In keinem Notebook und keinem Doc steht ein Hinweis. | `handreichung_ki_nutzung.pdf` | offen, **Entscheidung User** |
| N10 | Die falsche scikit-learn-Begründung steht auch in der Gesamtübersicht („scikit-learn war noch nicht im Projekt“). | `Gesamtuebersicht:146` | mittel (zu E1 Part 4) |
| N11 | `Part7:Z23` Kommentar „HTML-Dateien in results/“, gespeichert wird nach `files/`. | `Part7:Z23` | gering |
| N12 | Das alte Playbook verlangt den Split aus Part 2 und eine Übergabe Part 6 → 7. Beides passt nicht zum Code (siehe Abschnitt 4). | `Ueberarbeitung_Playbook.md` Abschnitt 2 | mittel (Prozess) |

## 6. Zählung nach Entdoppelung

| Schwere | Anzahl | Was |
|---|---|---|
| kritisch | 6 | Q1 Folienbeispiele, Q2 Übergabedateien, Q3 Doc-Schema, Q4 Part-2-Outputs, Part 3 Fazit, Folie 6 |
| mittel | ca. 30 | siehe Tabellen |
| gering | ca. 30 | siehe Tabellen |
| offen für User | 2 | N1 Ethics-Lab, N9 KI-Kennzeichnung |

**Prüfpunkt A ist erfüllt:** Der Gesamtbericht liegt vor. Phase 2 folgt `Phase2_Playbook.md`.
