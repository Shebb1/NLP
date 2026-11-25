# Pruefbericht Part 2: Data loading und Preprocessing

Geprueft (nur gelesen, nichts ausgefuehrt ausser Pandas-Zaehlungen auf der CSV zur Gegenpruefung):
- Notebook `results/Part2_Data_loading_Preprocessing.ipynb` (Zellnummern 0-basiert, wie im Doc)
- Doc `Docs/Ue1_Erklaerung_DataLoadUndPreprosessing.md`
- Module `nlp_utils/loading.py`, `nlp_utils/preprocessing.py`, `tests/test_preprocessing.py`
- Folien `01 - Intro`: `12-IntroductionPreproc.pdf` (Vorlesung, Folien 62-91 = Preprocessing), `12-IntroductionPreproc_Lab.pdf`, `2-Preprocessing_Summary.pdf`

Gegenpruefung der Datenzahlen auf `data/legal-text-classification/legal_text_classification.csv`: 24 985 Zeilen, 176 NaN, 0 ganze Duplikate, 7 064 doppelte Texte, 17 920 eindeutige Texte, 1 014 Texte mit >1 Label, 249 Texte >20 000 Zeichen, Median 244 / Mittel 454,9 / Max 22 466 Woerter, 11 285 857 Tokens, 135 504 Typen, 47 580 Hapax, kuerzester Text 17 Woerter, Label-Mediane (discussed 416,5 / considered 342 / applied 329 / cited 218 / referred to 214). Alle stimmen mit den Ergebnis-Zellen und dem Doc ueberein. Die spaCy/NLTK-Zahlen (Abschnitte 8, 9, 11) konnten nicht gegengeprueft werden (nichts ausgefuehrt, keine gespeicherten Outputs, siehe Befund E2-1).

## Lab-Aufgaben

Quelle `12-IntroductionPreproc_Lab.pdf`, Folien 2, 16, 17 (plus Projekttipps Folien 8-9). Gefordert ist jeweils ein Ergebnis im Notebook; "Output" unten ist die Ableitung aus Aufgabe plus Grading-Kriterien (Folie `Labs`: Completeness, Reflection, Visualization, Referencing, Technical Implementation, Documentation).

Folie 2 "Tasks for today - Introduction" (organisatorisch):
- L0a Find a group (3 students); L0b Pick a topic (Folie 5: "Legal Texts - Legal Text Classification"); L0c Download dataset and familiarize; L0d Decide Jupyter or Marimo; L0e Start setup (Versionierung, Kommunikation).
- Gefordert: Entscheidung dokumentiert (Thema, Tool). Im Notebook nur der Datensatzlink in Zelle 0; Jupyter-Wahl nicht begruendet.

Folie 16 "Tasks for today, part 2: Data loading":
- L1 Install pandas, NLTK, SpaCy. Output: Installation/Import nachweisbar.
- L2 Load your dataset into a notebook with pandas and explore it. Output: geladener DataFrame, Struktur sichtbar.
- L3 Calculate statistics on your data with pandas (consider what would be interesting to know). Output: Kennzahlen mit Begruendung, was interessant ist.
- L4 Filter it down to text only. Output: reine Textspalte (bereinigt).
- L5 Write re-usable loading and filtering functions. Output: wiederverwendbare Funktionen.

Folie 17 "Tasks for today, part 2: Preprocessing":
- L6 Recap the preprocessing methods from the lecture. Output: Methodenuebersicht aus der Vorlesung.
- L7 Look for them in NLTK/SpaCy and apply them step by step to your dataset. Output: je Methode NLTK-/spaCy-Aufruf und sichtbares Ergebnis auf den Daten.
- L8 Consider how the order affects results. Output: Reihenfolge-Vergleich mit sichtbaren Ergebnissen.
- L9 Analyze results; discuss where each method would be useful and where it would be detrimental. Output: Analyse je Methode, nuetzlich/schaedlich.
- L10 Write a preprocessing method to re-use in future labs. Output: wiederverwendbare Preprocessing-Funktion.

Projekttipps (Folien 8-9), als Grading-Kriterien relevant: Daten dokumentiert reduzieren; "obvious preprocessing" (leere Zeilen, Encodings) und jeden Schritt dokumentieren; Struktur introduction -> preprocessing -> reflections; Code kommentieren (Warum, nicht nur Was); Quellen im Notebook zitieren; alle Imports/Setup oben (reproduzierbar).

Zuordnung L1-L10 zu Notebook: L1 Zelle 2; L2 Zellen 4, 6; L3 Zellen 9, 11; L4 Zelle 14; L5 `nlp_utils/loading.py` (Notebook ruft nur auf); L6 Zelle 15; L7 Zellen 17-21; L8 Zellen 24-27; L9 Zelle 29; L10 `nlp_utils/preprocessing.py`, Zelle 31.

Sichtbarer Output im Notebook (gespeicherte Outputs): L1, L2 vorhanden. L3 teilweise (Zelle 9 und `describe_dataset` aus Zelle 11 vorhanden; Diagramm und Vokabular-Ausgabe aus Zelle 11 fehlen). L4, L7, L8, L10 ohne jeden gespeicherten Output (Zellen 14, 17-21, 24-27, 31 haben `outputs = []`, `execution_count = null`).

## Befunde

Schwere: kritisch = Lab-Aufgabe nicht nachweisbar oder Aussage nicht belegbar; mittel = Luecke/Inkonsistenz, die Bewertung beeinflusst; gering = Politur.

| Ebene | Befund | Fundstelle (Datei:Zelle/Zeile) | Schwere | Abhaengigkeit (Part ...) |
|---|---|---|---|---|
| E2 | Die gesamte Preprocessing-Haelfte hat keine gespeicherten Outputs: Zellen 14, 17, 18, 19, 20, 21, 24, 25, 26, 27, 31 sind ohne Ausgabe und ohne `execution_count`. L4, L7, L8, L10 haben damit keinen sichtbaren Output. Die Zahlen in den Ergebnis-Zellen 22, 28, 32 (549 143 Tokens, 20 124 Typen, 2 632 Tokens Differenz, 105 148 / 47 272 / 41 653 usw.) stehen nur als Markdown, nicht belegt durch Output. Nicht nachpruefbar. | `results/Part2_Data_loading_Preprocessing.ipynb`: Zellen 14, 17-21, 24-27, 31 (Outputs) und 22, 28, 32 (Zahlen) | kritisch | Wird von Part 3, 4, 6, 7 als Referenz fuer `preprocess` genutzt |
| E2 | Zelle 11 (Statistik/Diagramme): Der Output enthaelt nur den `describe_dataset`-Text. Die drei Diagramme (Balken, Histogramm, Boxplot) und die Ausgaben "Tokens/Vokabular/hapax/Haeufigste" und "10 kuerzeste Texte" fehlen, obwohl Zelle 12 sie interpretiert ("Das Balkendiagramm zeigt...", "11,3 Mio. Tokens"). Lab-Kriterium "Visualization" wirkt unerfuellt. | Notebook Zelle 11 (Outputs) vs. Zelle 12 | kritisch | - |
| E2 | Zelle 7 behauptet "Nach NaN- und Duplikat-Entfernung bleiben 17 920" und "rund 1 000 Texte mit verschiedenen Labels", Zelle 10 "249 Texte ueber 20 000 Zeichen". Keine dieser drei Zahlen wird in einer Part-2-Zelle berechnet. 17 920 haette Zelle 14 ausgegeben (Output fehlt); 1 014 und 249 werden nirgends gezaehlt (1 014 steht nur in Part 4 Zelle 5). Die Zahlen sind korrekt (von mir gegengeprueft), aber nicht aus Part 2 ableitbar. | Notebook Zellen 7, 10, 14 | mittel | Part 4 (Zelle 5 berechnet 1 014, 16 906) |
| E2 | Aufgabe L5/L10 ("Write re-usable functions"): Notebook zeigt nur Aufrufe (Zelle 4, 14, 31), nie den Funktionskoerper. Wer nur das Notebook liest, sieht nicht, was `filter_text`/`preprocess` tun (Zelle 30 beschreibt nur in Prosa). Keine Demonstration von `filter_text(label_col=...)` oder `describe_dataset` mit Fehlerfaellen. | Notebook Zellen 13-14, 30-31; `nlp_utils/loading.py`, `nlp_utils/preprocessing.py` | mittel | Part 3, 4, 6, 7 importieren dieselben Funktionen |
| E2 | Experiment (e) in Zelle 27 ist zirkulaer: Zahlen werden per `\d`-Regex entfernt und danach wird ein Muster gesucht, das `\d+` verlangt; "0,0 statt 2,1" ist dadurch zwingend, ohne Daten-Erkenntnis. Die Aussage "Zahlen muessen nach der Mustererkennung entfernt werden" ist richtig, aber das Experiment beweist sie nicht. | Notebook Zelle 27 (Code) und Zelle 28 (e); Doc B3 (e) | gering | Part 4 (Entscheidung Zahlen behalten) |
| E2 | Zahlen innerhalb Part 2 nicht durchgaengig vergleichbar: Abschnitt 8 auf 1 000 Texten (`corpus`), Abschnitt 11 auf `corpus.head(200)`; spaCy-vs-WordNet-Vergleich (12 780 vs 13 003) hat unterschiedliche Stopwortlisten (326 vs 198) und Tokenisierung. Zelle 22 nennt das "fast dasselbe Bild", die Token-Zahlen weichen aber um 7 % ab (217 185 vs 233 639). Prozentangaben mischen Basen (Zahlen "6 %" bezogen auf 476 547, Satzzeichen "13 %" auf 549 143). Abschnitt 8 nutzt Porter, die Funktion Snowball (9 844 vs 5 376 Typen sind verschiedene Stichproben und verschiedene Stemmer). | Notebook Zelle 22, Zelle 32; Doc B2-Tabelle, B5 | gering | Part 4 (nutzt Default: Lemma) |
| E1 | Platzhaltertext aus dem Gerueest steht noch sichtbar im Notebook: "Standardkatalog, gegen die Vorlesungsfolien abgleichen". Der Abgleich ist im Notebook nicht dokumentiert (Gesamtuebersicht: "Folienbezug fehlt fuer Part 2"). Abgleich jetzt gemacht (siehe unten): Alle Kernmethoden der Folien sind abgedeckt, es fehlen Encoding und die "Task-specific"-Liste (URLs, @user, #hashtag, RT, Emoji, Tippfehler). | Notebook Zelle 15; `Docs/Gesamtuebersicht_Parts.md` Zeile ~391 | mittel | - |
| E1 | Encoding (Folie 73, Summary 3.2) ist als Methode nicht behandelt: nur der Kommentar "bei Encoding-Fehlern encoding='latin-1'" in Zelle 4 und ein Satz im Playbook. Es fehlt ein Befund ("CSV liest als UTF-8 ohne Fehler, Sichtpruefung auf Sonderzeichen"). Folien/Summary verlangen "initiale Sichtpruefung". | Notebook Zellen 4, 6, 15; Folie 73; Summary 3.2 | mittel | - |
| E1 | "Task-specific preprocessing" (Folie 78: URLs, @user, #hashtag, RT, Emoji, Tippfehler) wird nicht angesprochen, auch nicht als "bei Rechtstexten nicht relevant". Fuer Rechtstexte wuerden die Entsprechungen (Fundstellen `[2001] FCA 12`, `s 12(b)`, Eigennamen) genannt (Zelle 29), aber ohne Bezug zu dieser Folie. Zahlen-Ersetzung durch Platzhalter `NUM` (Summary 6.4) und "Ersetzen/Transformieren" (6.3) werden nicht als Alternative zum Loeschen erwaehnt. | Notebook Zellen 15, 29; Folie 78; Summary 6.3, 6.4 | gering | Part 6 (OOV bei Zahlen/Kuerzeln) |
| E1 | Methoden ausserhalb der Folien, nur teilweise begruendet: (i) Whitespace-Normalisierung (nicht auf den Folien; Begruendung "viele Umbrueche" in Zelle 29 ohne Zahl), (ii) Negationsliste inkl. `without`, `neither` (Folien/Summary nennen nur "not"), (iii) Paragraphenverweis-Zusammensetzung `12(b)`, (iv) Snowball neben Porter. (i)-(iii) sind plausibel und im Doc begruendet, aber nicht als "nicht aus der Vorlesung" gekennzeichnet. Makro-F1/stratifizierter Split (Zellen 10) greifen auf spaetere Vorlesungen vor. | Notebook Zellen 10, 15, 29; `nlp_utils/preprocessing.py` (NEGATIONS, `_tokens_from_doc`) | gering | Part 4 (Makro-F1, Split) |
| E1 | Datensatzregel eingehalten: Alle Daten stammen aus `legal_text_classification.csv`; keine Folienbeispiele (Scrooge-Satz, Penelope, Auto-CSV, JSON-Beispiel) als Daten. Zellen 24, 25, 31 nutzen jedoch eigene konstruierte Saetze ("The Court held that the U.S. decision in Smith v. Jones ...", "Apple v Commonwealth", "The appellants were not entitled ...") statt Textstellen aus `case_text`. Das ist keine Folienquelle, aber auch nicht "unser Datensatz". | Notebook Zellen 24, 25, 31 | gering | - |
| E1 | Quellenangabe: Projekttipp (Folie 9) und Grading-Kriterium "Referencing & Sources" verlangen Zitate (Tutorials, Papers, Code) im Notebook. Part 2 nennt nur den Kaggle-Link. NLTK/spaCy-Dokumentation, Penn-Treebank-/OntoNotes-Hinweis zu `en_core_web_sm` (Begruendung der NER-Fehler) und KI-Nutzung (Folie 11-13, GenAI-Policy) fehlen. | Notebook Zelle 0 und gesamt | mittel | alle Parts |
| E2 | Jupyter-vs.-Marimo-Entscheidung, Themenwahl und Gruppen-Setup (Folie 2) sind nirgends begruendet oder erwaehnt. Aufgabe organisatorisch, aber Teil der Tasks. | Notebook Zelle 0 | gering | - |
| E2 | Reproduzierbarkeit: Imports verteilt (Zellen 2, 4, 11, 17, 31) statt "all imports and setup at the top" (Folie 9). `DATA_DIR` zeigt auf lokalen Ordner `../data/...` (Junction); Download-Code (`kagglehub`) existiert, wird im Notebook nicht vorgefuehrt. | Notebook Zellen 2, 4, 11, 17, 31 | gering | alle Parts (gleiches Muster) |
| E3 | Doc folgt nicht dem geforderten Muster "Aufgabe -> Loesungsmoeglichkeiten aus der Vorlesung -> Bedeutung -> gewaehlte Loesung mit Notebook-Zahl". Es beschreibt Schritte (Was/Warum/Ergebnis). Es fehlen: Aufgaben im Wortlaut der Folie, die Alternativen aus der Vorlesung je Aufgabe (z. B. Stoppwoerter entfernen vs. behalten laut Summary 5.2; Stemming vs. Lemma laut 4.2; Lowercase-Vor-/Nachteile 6.2; Zahlen loeschen vs. `NUM` 6.4; Encoding Unicode/UTF-8), und die Bedeutung fuer Anfaenger (was ist ein Token, Lemma, Stoppwort) erscheint nur im Anhang zu den drei Bibliotheken. Vorlesung/Folien werden im Doc nicht erwaehnt. | `Docs/Ue1_Erklaerung_DataLoadUndPreprosessing.md`: Teil A (A1-A5), Teil B (B1-B5) | kritisch | - |
| E3 | Doc-Zahlen stammen laut Hinweis aus den Markdown-Zellen, nicht aus Outputs ("Die Zahlen stammen aus den Ergebnis-Markdown-Zellen"). Fuer A2/A3 stimmen sie mit Outputs und CSV; fuer B2, B3, B5 gibt es im Notebook keinen Output, der sie stuetzt (siehe E2-1). "Zahlen = Notebook" ist damit nur formal, nicht belegt, erfuellt. | Doc Zeile 5; B2-Tabelle, B3, B5 | kritisch | - |
| E3 | Doc A3 sagt "Pro Label sind die Mediane aehnlich" und nennt im selben Absatz 416/342/329 gegen ca. 215 (Faktor ~2). Widerspruch in der Formulierung; gleiche Aussage in Zelle 12 ("Mediane fast aller Labels aehnlich"). Zahlen selbst stimmen. | Doc A3, 3. Spiegelstrich; Notebook Zelle 12 | gering | - |
| E3 | Doc B2: Tabelle ist nicht vollstaendig (lower: Tokens fehlen "-", Porter/WordNet/Lemma ohne Tokenzahl; "ohne Satzzeichen 18 098" ist das Vokabular nach lower). Der Satz "spaCy ist genauer als NLTK" im Anhang stuetzt sich nur auf `was -> be` (Zelle 27/28 (d)), nicht auf eine Messung. | Doc B2-Tabelle, Anhang spaCy | gering | - |
| E3 | Doc ist inhaltlich verstaendlich und knapp, Zellen-Verweise (Zelle 2, 4-7, 9-12 ...) stimmen mit den 0-basierten Indizes. Positiv: Begruendung der festen Reihenfolge (B3), Kernaussage-Absatz, Anhang "Was machen pandas, NLTK, spaCy". Die Docs-Struktur A/B (Data loading, Preprocessing) passt zu den Lab-Folien 16/17. | Doc gesamt | gering (Lob) | - |
| E2 | `filter_text` Default `drop_duplicates=True` behaelt das erste Vorkommen und verliert damit das Label; bei Duplikaten mit verschiedenem Label (1 014 Texte) ist das willkuerlich. Part 2 weist darauf hin (Zelle 7), loest es aber nicht; Part 4 muss `drop_duplicates=False` plus `label_col` setzen. Die Funktion ist korrekt, aber der Default kann in einem Part ohne diese Kenntnis zu Leakage/Label-Rauschen fuehren (Part 3 nutzt ihn, dort ohne Labels unkritisch). | `nlp_utils/loading.py` `filter_text`; Notebook Zelle 14 | mittel | Part 3 (Default), Part 4 (Override) |
| E2 | Token-Caches in Part 4/6 (`tokens_part4.pkl`, `tokens_part6_orig.pkl`) pruefen nur die Textanzahl, nicht Parameter oder Version von `preprocess`. Aenderungen an `nlp_utils/preprocessing.py` (z. B. Ueberarbeitung von Part 2) wuerden stale Tokens erzeugen. | `results/Part4_Classification_NaiveBayes.ipynb` Zelle 9; `results/Part6_Vorabpruefung.ipynb` Zelle 9 | mittel | Part 4, Part 6 |

### Abgleich Folien gegen Notebook-Methodentabelle (Zelle 15)

| Methode laut Vorlesung/Summary | in Zelle 15 | angewendet (Zelle) |
|---|---|---|
| Encoding (Folie 73, Summary 3.2) | nein | nein (nur Kommentar Zelle 4) |
| Stoppwoerter (Folien 74-75, Summary 5) | ja | 18, 20, 26, 31 |
| Tokenisierung (Folie 76, Summary 4.1) | ja | 17, 18, 20, 24 |
| Stemming/Lemmatisierung (Folie 77, Summary 4.2) | ja | 18, 20, 27 |
| Satzzeichen (Summary 6.1) | ja | 18, 20, 24 |
| Gross-/Kleinschreibung (Summary 6.2) | ja | 18, 25 |
| Sonderzeichen, @user, #hashtag, URLs, Emoji (Folie 78, Summary 6.3) | nein | nein |
| Zahlen (Summary 6.4) | ja (nur Loeschen) | 18, 20, 27 |
| Tippfehler (Folie 78) | nein | nein |
| ueber Folien hinaus: Whitespace-Normalisierung, POS/NER (POS/NER sind in der Intro-Sektion "Tasks in NLP", Folien 45, 47) | ja | 17-21, 25 |

## Uebergaben an Folge-Parts (Ist/Soll)

| Uebergabe | Ist | Soll |
|---|---|---|
| Datenquelle und Spalten | `data/legal-text-classification/legal_text_classification.csv`, `TEXT_COL="case_text"`, `LABEL_COL="case_outcome"` werden in Part 2 (Zelle 4, 9) und in Part 3, 4 per Zeichenkette erneut gesetzt; Part 2 definiert keine gemeinsame Konstante ausser `DATASET`. | Part 2 nennt Datei/Spalten einmal als Referenz; Folge-Parts bleiben bei denselben Namen. Keine Aenderung der CSV. |
| Datenmenge nach Bereinigung | Part 2: 24 985 -> 17 920 (nur NaN und Textduplikate, Label des ersten Vorkommens bleibt); "rund 1 000" Label-Konflikte. Part 4: 24 809 ohne NaN, 6 889 Duplikate, 1 014 Konflikte, 16 906 nach Bereinigung (Splits 13 524/1 690/1 692). | Part 2 berechnet die 1 014 exakt in einer Zelle (Output sichtbar) und verweist ausdruecklich auf Part 4 fuer die Konflikt-Bereinigung. Zahlen 7 064 (Part 2, inkl. 175 NaN-"Duplikate") und 6 889 (Part 4) im Part-2-Text erklaeren. |
| `filter_text` | Default `drop_duplicates=True`, Rueckgabe Series ohne Label. Part 3: Default, `.sample(3000, random_state=42)`. Part 4: `drop_duplicates=False, label_col=...`. | Part 2 zeigt in einer Zelle beide Aufrufe (ohne Label, mit `label_col`) und warnt vor dem Default bei Klassifikation. Funktionsname/Signatur unveraendert lassen. |
| `preprocess_series` Standard | Defaults: lower, ohne Satzzeichen, ohne Stoppwoerter (Negationen bleiben), Lemma, Zahlen behalten. Part 4 nutzt die Defaults (`tokens_part4.pkl`). Part 3: `remove_stopwords=False, lemmatize=False`. Part 6: `lemmatize=False, lower=False` (`tokens_part6_orig.pkl`). Part 7 bereinigt die Part-4-Tokens weiter. | Part 2 dokumentiert die Varianten mit sichtbaren Zahlen (aus Output), die spaeter gebraucht werden: Standard, "nur Tokenisierung", Originalformen. Parameternamen und Defaults in `nlp_utils/preprocessing.py` nicht aendern (Tests `tests/test_preprocessing.py`). |
| Zahlen aus Part 2 | Nur Markdown-Zahlen (keine Outputs). | Outputs fuer Zellen 14, 17-21, 24-27, 31 und Diagramme Zelle 11 neu erzeugen, Markdown-Zahlen und Doc-Zahlen daran abgleichen. Falls sich Zahlen aendern (z. B. durch anderes N oder Modellversion), Doc B2/B3/B5, `Docs/Gesamtuebersicht_Parts.md` Abschnitt 2 und `Docs/Pruefungsfragen_Praesentation.md` (2,1 -> 0,0, `Court` verliert ORG) mitziehen. |
| Token-Caches | `tokens_part4.pkl` (Stand 28.10.), `tokens_part6_orig.pkl` (Stand 19.11.), Schluessel nur Laenge. Letzte Aenderung an `preprocessing.py` war 14.10. (vor beiden Caches), also aktuell konsistent. | Wird `preprocessing.py` im Zuge der Ueberarbeitung geaendert, Caches loeschen/neu erzeugen oder Schluessel um Parameter und Version erweitern. |
| Entscheidungen zu Zahlen und Stoppwoertern | Part 2: Zahlen standardmaessig behalten, Negationen behalten; Part 4 ff. uebernehmen. Zellen 29/Doc B4 begruenden "nuetzlich/schaedlich" qualitativ. | Begruendung in Part 2 mit gemessener Zahl belegen (Zellen 18-20), nicht nur Prosa, damit Part 4 (Entscheidung Lemma/Standard) darauf verweisen kann. |
| Gesamtuebersicht | `Docs/Gesamtuebersicht_Parts.md` Abschnitt 2 und Zeile ~7/391 sagen "Folienbezug fehlt fuer Part 2". | Nach Ueberarbeitung auf Folien `12-IntroductionPreproc*.pdf` und `2-Preprocessing_Summary.pdf` verweisen. |

## Opus-Ueberarbeitung (nach Sonnet, vor Fable)
Verifikation: Fundstellen per python (Notebook-JSON inkl. Outputs, Docs, pptx, Folien-PDF per pypdf) nachgeprueft, nichts ausgefuehrt.

- Verifiziert: Code-Zellen ohne Output exakt 14, 17-21, 24-27, 31; Zelle 11 hat nur einen Text-Output, keine Bilder. Kein Befund gestrichen.
- Schweregrade bestaetigt (kritisch: fehlende Outputs, fehlende Diagramme, Doc-Schema, Doc-Zahlen ohne Beleg).
- Ergaenzt (Reihenfolge der Uebergaben): Part-2-Neulauf ist Wurzel der Kette; vorher entscheiden (a) HTML-Entities/`amp` (Part 7), (b) `filter_text`-Default, (c) Cache-Schluessel mit Parameter-Hash (Part 4/6). Sonst laufen Part 4-7 zweimal neu.
- Ergaenzt: "Folienbezug fehlt" fuer Part 2 steht in Gesamtuebersicht Z. 7 und wird bis Praesentation durchgereicht; Korrektur gemeinsam mit Gesamtdokumente-Befund 1.
