# Gesamtübersicht Parts 2 bis 7

Datensatz: Kaggle *legal-text-classification-dataset* (australische Gerichtsurteile, die andere Fälle zitieren). Text: `case_text`, Label: `case_outcome` (10 Klassen, in Part 4 bis 7 auf 7 reduziert). Einzige Datenquelle der Reihe.

**Quellen dieser Datei:** `Docs/Ue1`, `Ue3`, `Ue4`, `Ue5`, `Ue6`, `Ue7` (je Part), die Entscheidungsdateien `results/files/part2_decisions.json` bis `part7_decisions.json`, die gespeicherten Notebook-Outputs in `results/` (inklusive Vorabprüfungen) und `README.md`. Grundlage sind die Foliensätze 01 bis 06 (Einführung/Preprocessing, Language Modeling, Naive Bayes, Neuronale Netze, Representations, Topic Modeling) mit je Vorlesung, Lab und Summary. Die Lab-Aufgaben wurden im Lab-PDF nachgelesen; die Foliennummern der Vorlesung stammen aus den Notebook-Texten und dem Phase-2-Playbook und wurden in der Schlussprüfung im Text der Vorlesungs-PDFs nachgeschlagen (rund 100 zitierte Seiten aus allen sechs Foliensätzen, Liste in `Playbooks/ueberarbeitung/freigabe_docs.md`), ohne Abweichung. **Zählweise:** „Vorlesung n“ meint die Nummer auf der Titelfolie und im Dateinamen: 1 und 2 stehen gemeinsam in `12-IntroductionPreproc.pdf` (Teil 2, Preprocessing, ab Folie 62), 3 = `3-LanguageModeling`, 4 = `4-Classification1`, 5 = `5-Classification2`, 6 = `6-Representations`, 7 = `7-TopicModeling`. Die Ordner sind dagegen von 01 bis 06 nummeriert.

**Aufbau jedes Parts in dieser Datei:** Aufgabe (Lab) → Lösungsmöglichkeiten aus der Vorlesung → Bedeutung → unsere Wahl mit Zahl. Die Ausführung steht im jeweiligen `UeX`-Doc, die Zellnummern im Notebook.

**Doc-Namen:** `Ue1` behandelt Part 2 (die Doc-Nummern zählen Übungen, nicht Parts); `Ue3` Part 3; `Ue4` bis `Ue7` Part 4 bis 7.

---

## Inhaltsverzeichnis

1. [Überblick und Abhängigkeitskette](#1-überblick-und-abhängigkeitskette)
2. [Part 2: Data loading und Preprocessing](#2-part-2-data-loading-und-preprocessing)
3. [Part 3: Unigram- und Bigram-Sprachmodelle](#3-part-3-unigram--und-bigram-sprachmodelle)
4. [Part 4: Classification I, Naive Bayes](#4-part-4-classification-i-naive-bayes)
5. [Part 5: Classification II, Neuronale Netze](#5-part-5-classification-ii-neuronale-netze)
6. [Part 6: Representations, word2vec](#6-part-6-representations-word2vec)
7. [Part 7: Topic Modeling mit LDA](#7-part-7-topic-modeling-mit-lda)
8. [Was für unseren Datensatz insgesamt relevant ist](#8-was-für-unseren-datensatz-insgesamt-relevant-ist)
9. [Gemeinsame Arbeitsregeln und Technik](#9-gemeinsame-arbeitsregeln-und-technik)
10. [Offene Punkte](#10-offene-punkte)

---

## 1. Überblick und Abhängigkeitskette

| Part | Thema | Notebook (`results/`) | Doc | Code in `nlp_utils/` |
|---|---|---|---|---|
| 2 | Laden, Statistik, Preprocessing | `Part2_Data_loading_Preprocessing.ipynb` | `Ue1` | `loading.py`, `preprocessing.py` |
| 3 | Unigram-/Bigram-Sprachmodell, Perplexität | `Ngram_Perplexitaet.ipynb` | `Ue3` | kein eigenes Modul |
| 4 | Naive Bayes | `Part4_Classification_NaiveBayes.ipynb` | `Ue4` | `classification.py` |
| 5 | Neuronales Netz auf Binärvektoren | `Part5_Vorabpruefung.ipynb`, `Part5_Classification_NeuralNetworks.ipynb` | `Ue5` | `classification.py` |
| 6 | word2vec-Embeddings als Eingabe | `Part6_Vorabpruefung.ipynb`, `Part6_Representations.ipynb` | `Ue6` | `embeddings.py` |
| 7 | LDA-Topic-Modeling | `Part7_Vorabpruefung.ipynb`, `Part7_TopicModeling.ipynb`, drei pyLDAvis-HTML in `results/files/` | `Ue7` | `topics.py` |

Roter Faden: Part 2 baut Daten und Tokenisierung. Part 3 nutzt sie für ein Sprachmodell. Part 4 bis 6 klassifizieren dieselben 7 Klassen mit demselben Split und werden auf der Testmenge verglichen. Part 7 ist unüberwacht und prüft, ob Topics die Klassen abbilden.

**Abhängigkeitskette (wer liefert was als Datei, nicht als Literal):**

| Datei | geschrieben von | gelesen von | Inhalt |
|---|---|---|---|
| `part2_decisions.json` | Part 2 | Part 3, 4, 6, 7 | Seed 42, Zählungen (24 985 / 176 / 17 920 / 1 014 / 249, `amp` in 3 713 Texten), Preprocessing-Defaults und drei Varianten (`standard`, `lm`, `orig`), SHA-256 von `preprocessing.py` |
| `part3_decisions.json` | Part 3 | Part 4 | λ = 0,8, Perplexitäten, OOV 2,37 %, Headline 720,9 / 156,9 |
| `part4_decisions.json` | Part 4 | Part 5, 6, 7 | 7 Klassen, Splitgrößen 13 306 / 1 659 / 1 665, Val-Entscheidungen, Test-Kennzahlen, Konfusionsmatrix |
| `part5_decisions.json` | Part 5 Vorab, ergänzt Part 5 | Part 6, 7 | Netz-Setup, Rauschpegel, `results` (Test-Mittel 0,406 / 0,277, 128/64 0,433 / 0,295, 7,9 % Einsen) |
| `part6_decisions.json` | Part 6 Vorab, ergänzt Part 6 | Part 7 (nur Vergleichszahl) | word2vec-Setup, alpha 0,0001, `results` (Test 0,383 / 0,259) |
| `part7_decisions.json` | Part 7 Vorab, ergänzt Part 7 | Docs, Folien | LDA-Setup, `results` (15 Topics, c_v 0,481, NMI, K-Tabelle) |

Der **Split gehört Part 4** (`load_part4_splits`), nicht Part 2: Er setzt die Label-Bereinigung voraus. Part 6 → Part 7 hat keinen Datenfluss (LDA arbeitet auf Wortzählungen). Wurzel der Kette ist `nlp_utils/preprocessing.py`; sein Hash steht in `part2_decisions.json`, Part 4 prüft ihn.

---

## 2. Part 2: Data loading und Preprocessing

Quelle: `Docs/Ue1_…`, Lab `12-IntroductionPreproc_Lab` (Folien 2, 16, 17), Vorlesung `12-IntroductionPreproc` (Folien 62 bis 91), `2-Preprocessing_Summary`.

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| L1 pandas, NLTK, spaCy installieren | nur Installation verlangt | NLTK = Werkzeuge (Tokenizer, Stoppwörter, Stemmer), spaCy = Sprachmodell mit Lemma, POS, NER | `environment.yml`; spaCy `en_core_web_sm` 3.8.0 |
| L2 laden und erkunden | Kodierung prüfen (Folie 73) | Form, Lücken, Duplikate ansehen | 24 985 Zeilen, 176 NaN; kein U+FFFD; 5 772 Zeilen mit `&amp;` (3 713 eindeutige Texte) |
| L3 Statistiken | frei wählbar | jede Zahl steuert eine Entscheidung | `cited` 49 %; Median 244 Wörter, Maximum 22 466; 249 Texte über 20 000 Zeichen; 135 504 Wörter, 35 % nur einmal; 17 920 eindeutige Texte, 1 014 mit mehreren Labels |
| L4 auf Text filtern | NaN, Duplikate, Mindestlänge | Für Klassifikation brauchen Text und Label dieselbe Zeile | `filter_text`: 24 985 → 17 920; mit `label_col`: 24 985 → 24 809 |
| L5 wiederverwendbare Funktionen | Kopie oder Modul | Modul wird einmal getestet | `nlp_utils/loading.py` |
| L6 Methoden der Vorlesung | Encoding (73), Stoppwörter (74/75), Tokenisierung (76), Stemming/Lemma (77), Task-specific (78), Zahlen löschen oder `NUM` (Summary 6.4) | jede Methode spart Vokabular und kostet Information | alle angewendet außer Task-specific (Rechtstexte ohne `@user`); eigene Ergänzungen: Whitespace, Negationsliste, `12(b)`, Snowball |
| L7 in NLTK/spaCy anwenden | NLTK-Kette oder spaCy-Attribute | spaCy kennt die Wortart | 1 000 Texte: 549 143 → 233 639 Tokens (NLTK), spaCy mit Lemma 217 185 / 12 780 Typen; Stoppwortlisten 198 gegen 326 |
| L8 Reihenfolge | Schritt vor oder nach Schritt | zu frühes Löschen zerstört Information | (a) Text 17031: `p.` → `p`, 2 Sätze → 1; (b) Text 17412: 5 → 3 Entitäten; (c) 2 632 Tokens mehr; (d) `was` → `wa`; (e) 2,12 → 0,0 (per Konstruktion) |
| L9 nützlich/schädlich | – | Preprocessing hängt am Zweck | Tabelle im Notebook; Transformer bekommen Rohtext |
| L10 wiederverwendbare Funktion | feste Pipeline oder Schalter | spätere Parts brauchen Varianten | `preprocess`; 200 Texte: 105 148 → 47 272 Tokens, Vokabular 8 309 → 6 222 |

**Prüfungen und Ergebnisse (Zellen 7, 10, 15, 20 bis 22, 33):**

| Schritt | Was | Ergebnis |
|---|---|---|
| Encoding (Z7) | `&amp;`, `&#`, U+FFFD zählen | 5 772 / 1 152 / 0 Zeilen |
| Statistik (Z10, Z12) | Labels, Längen, Vokabular | `cited` 48,9 %, `referred to` 17,5 %; Median 244 Wörter; 11,3 Mio. Tokens, 135 504 Wörter, 35 % nur einmal |
| Filter (Z15) | `filter_text` | 24 985 → 17 920 |
| NLTK-Kette (Z20, 1 000 Texte) | Tokens / Vokabular | roh 549 143 / 20 124; ohne Zahlen 447 792 / 14 385; ohne Stoppwörter 233 639 / 14 256; Porter 9 844; WordNet 13 003 |
| spaCy (Z22) | Tokens / Vokabular | ohne Stoppwörter 217 185 / 15 005; mit Lemma 217 185 / 12 780 |
| NER (Z23) | Eignung für Rechtstext | `AC`, `ALR` als ORG, `LJ` als PERSON (Modell auf Nachrichten trainiert) |
| `preprocess` (Z33, 200 Texte) | Varianten | 105 148 / 8 309; Standard 47 272 / 6 222; ohne Zahlen 41 653 / 5 000; Stemming 47 272 / 5 376 |

**Zählweise der Duplikate:** 7 064 überzählige Zeilen im Rohdatensatz (inklusive NaN-Zeilen, `describe_dataset`), 6 889 ohne NaN (24 809 − 17 920, Part 4), 1 014 *verschiedene* Texte mit Label-Konflikt. Die Einheiten sind verschieden, es gibt keinen Widerspruch.

**Feste Reihenfolge der Funktion:** Whitespace → spaCy-Tokenisierung → Filter (Stoppwörter über das Lemma, `NEGATIONS` bleiben) → Lemma oder Snowball-Stamm → ganz zuletzt klein. Begründung: Aufgabe L8. `lemmatize` und `stem` zugleich → `ValueError`. Tests: `tests/test_preprocessing.py`.

**Bewusst nicht gemacht:** keine Kürzung der Ausreißer, kein Entfernen der Label-Widersprüche in Part 2 (das ist Part 4), spaCy nur auf 1 000 Texten statt allen (Laufzeit), `amp` und `pty` nicht aus dem Preprocessing entfernt (hätte die ganze Kette neu ausgelöst).

---

## 3. Part 3: Unigram- und Bigram-Sprachmodelle

Quelle: `Docs/Ue3_…`, Vorlesung *3. Language Modeling* (Ordner `02 - Language modeling`; Folien 47, 48, 49, 55, 56 bis 58, 60, 62 bis 66).

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| L1 Unigram/Bigram, Log, Ungesehenes | MLE, Laplace (47), Backoff/Kneser-Ney (48), Log-Raum (49) | ohne Glättung hat Ungesehenes P = 0 und PP = ∞ | Log-Raum; MLE, Add-1, Add-0,01, **Interpolation** (eigene Ergänzung, löst dasselbe wie Backoff mit einem Parameter); Backoff nicht umgesetzt |
| L2 Training auf 80 % | Train/Test trennen (55) | sonst misst man Auswendiglernen | 3 000 von 17 920 Texten (Laufzeit, Lab-Folie 9 erlaubt es), 2 400 / 600; V = 16 014; OOV 2,37 % |
| L3 hohe und niedrige Wahrscheinlichkeit | – | zeigt, was das Modell sicher weiß | `pursuant to` 1,00, `native title` 0,993; niedrig: Zahlen und Fragmente; ungesehen 15,4 % der Test-Bigramme |
| L4 Perplexität, „Which model is better?“ | intrinsisch gegen extrinsisch (56 bis 58, 60, 62 bis 66) | PP 157 heißt: effektive Wahl aus 157 Wörtern | **Bigram interpoliert 156,9 gegen Unigram 720,9** (mit Marker; ohne 156,4 / 721,7), λ = 0,8 auf Held-out; Add-1 966,6, Add-0,01 220,6 |
| L5 `nltk.lm` (optional) | – | Gegenprobe | nicht umgesetzt |

Held-out-Kurve λ (mit Marker): 0,5 → 198,1; 0,6 → 187,0; 0,7 → 181,1; 0,8 → 180,8; 0,9 → 191,5; 0,95 → 209,9.
**Kontrollen** (Zelle 9): Summe P über das Vokabular = 1 (gesehener und ungesehener Kontext), Train-PP 64,8 < Test-PP 156,9, λ = 0 ergibt Unigram Add-1.
**Entscheidungen:** Variante `lm` aus Part 2 (Stoppwörter und Vollformen bleiben, weil `pursuant to` der Inhalt ist); Headline mit Satzmarkern `<s>`/`</s>` (Vorlesung), die Tabelle zeigt beide; `MIN_COUNT = 2`; λ nicht auf dem Test gewählt.
**Eigene Ergänzungen (nicht auf den Folien):** Add-k und lineare Interpolation. **Bewusst nicht gemacht:** Backoff (Folie 48), Kneser-Ney, `nltk.lm`. Kein Unit-Test (die Kontrollen stehen im Notebook).

---

## 4. Part 4: Classification I, Naive Bayes

Quelle: `Docs/Ue4_…`, Vorlesung *4. Classification I* (Folien 37/38, 46, 47, 50, 53, 59 bis 66), Lab A1 bis A4. Alle Entscheidungen auf Val, Test einmal.

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| A1 Labels, ggf. nur ein Teil | alle Klassen oder Teil (Lab); nur auf Train trainieren | seltene Klassen haben zu wenig Val-Beispiele, Duplikate in Train und Test sind Leakage | 6 889 überzählige Zeilen, 1 014 Texte mit mehreren Labels entfernt → 16 906 Texte; Split 80/10/10 Seed 42; 3 Klassen weg (14 / 9 / 8 Val-Beispiele), **7 Klassen**, 13 306 / 1 659 / 1 665 |
| A2 Top-1000-Wörter | global oder pro Klasse | Features des Bag-of-Words (37/38) | **global**: Makro-F1 0,245 gegen 0,240; 916 von 1 000 Wörtern gleich |
| A3 Naive Bayes, OOV, leere Samples | die vier Schritte der Folie 50; verwerfen oder `<UNK>` (46); Laplace (47); Log (53) | Produkt unterläuft auf 0, ohne Glättung hat Ungesehenes −∞ | verwerfen (30,1 % OOV, 0,245 gegen 0,242); 0 leere Samples (Prior `cited` vorgeführt); Log (Produkt 0,183, 42,7 % Underflow); Laplace +1 (ohne: 0,090) |
| A4 Test, Maße, Analyse | Accuracy, Precision, Recall, F1, Makro/Mikro (59 bis 64), „Is this a good model?“ (66) | Accuracy täuscht bei Unbalance | Accuracy 0,312, **Makro-F1 0,223**; „immer `cited`“ 0,447 / 0,088; Verwechslung `cited` → `referred to` 124 |

**Durchgeführte Prüfungen (Val):**

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| P1 | Sind die Labels da? | `case_outcome`: 0 NaN, 10 Klassen; `case_text`: 176 NaN | Spalte direkt als Label |
| P2 | Duplikate, Widersprüche (Leakage) | 6 889 überzählige Zeilen, 1 014 Texte mit mehr als einem Label | Widersprüche raus, Rest auf ein Exemplar → 16 906 Texte |
| P3 | Reicht ein Zufallssplit? | größte Abweichung eines Klassenanteils 1,31 Prozentpunkte (`cited`) | Zufallssplit 80/10/10, Seed 42 |
| P4 | Alle 10 Klassen? | `affirmed`, `approved`, `related`: 14, 9, 8 Val-Beispiele, Precision 0,05 bis 0,16 | weglassen → 7 Klassen |
| P5 | Top-1000 global oder pro Klasse? | Makro-F1 0,245 gegen 0,240; 916 von 1 000 gleich | global |
| P6 | Wörter außerhalb der 1 000 | 30,1 % OOV; verwerfen 0,245, `<UNK>` 0,242 | verwerfen |
| P7 | Leere Samples | 0 in Train, Val, Test; Prior-Fall mit leerer Liste vorgeführt (`cited`) | keine Sonderbehandlung |
| P8 | Log oder Produkt? | Produkt: 42,7 % Underflow, Makro-F1 0,183 | Log |
| P9 | Laplace oder keine Glättung? | ohne: für alle Dokumente `cited`, Accuracy 0,464, Makro-F1 0,090 | Laplace +1 |

Von Hand umgesetzt, weil Folie 50 die vier Schritte vorgibt und sie so sichtbar werden. Die Formeln prüft `tests/test_classification.py` (`test_naive_bayes_hand_example`) an einem eigenen Mini-Beispiel.
**Manuelle Analyse:** An 8 Beispielen entscheiden Themenwörter (`fair`, `reasonable`, `bias` für `applied`); ein oft wiederholtes Wort trägt viel zur Summe bei. Die Top-Wörter sind in allen Klassen fast gleich (`not`, `v`, `court`): Das begrenzt das Ergebnis.
**Eigene Ergänzung:** Schwelle 30 Val-Beispiele, Mehrheitsklassen-Baseline, Prüfung P2. **Bewusst nicht gemacht:** kein scikit-learn-Naive-Bayes, kein `<UNK>`-Feature, kein stratifizierter Split (P3 zeigte keinen Bedarf).

---

## 5. Part 5: Classification II, Neuronale Netze

Quelle: `Docs/Ue5_…`, `part5_decisions.json`, Vorlesung *5. Classification II* (Folien 8, 15, 18 bis 21, 24 bis 46, 33 bis 40, 53, 54, 56, 59, 60), Lab L1 bis L5. Regel: Eine Abweichung vom Lab-Standard zählt nur, wenn sie den Seed-Rauschpegel (Std 0,0145 Makro-F1, V4) übersteigt.

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| L1 Wörter wiederverwenden | global oder pro Klasse | Eingabedimensionen | **Pro-Klasse-Liste** (V9, 916 von 1 000 gleich zur globalen) |
| L2 Binärvektoren | One-hot, Bag-of-Words, Binär (53, 54, 56) | „Wort kommt vor“, Häufigkeit geht verloren | 13 306 / 1 659 / 1 665 × 1 000; **7,9 % Einsen** (8,1 % nur für die globale Liste) |
| L3 Netz 128/64/128 | Sigmoid, tanh, ReLU (18 bis 20); Softmax bei mehreren Klassen (21); Batch/Mini-Batch/stochastisch (40) | 1 000 Eingänge, 7 Ausgänge | ReLU, Softmax, Adam, Mini-Batch; **145 607 Parameter**; alpha 1,0 |
| L4 Train, Test, Vergleich | Maße wie Part 4 | Mittel über Seeds | Test (5 Seeds): Accuracy 0,406 ± 0,011, **Makro-F1 0,277 ± 0,014**; Naive Bayes 0,312 / 0,223 |
| L5 andere Größen (optional) | – | mehr Kapazität, mehr Auswendiglernen | 128/64 Val 0,312 gegen Lab 0,284; Test **0,295 ± 0,010**; Lab-Netz bleibt Referenz |

**Vorab-Prüfungen (Val):**

| Prüfung | Ergebnis | Entscheidung |
|---|---|---|
| V1 | keine gemeinsamen Texte; NB reproduziert Part 4 | Splits aus Part 4 |
| V4 | Seed-Streuung 0,264 bis 0,295, Std 0,0145 | Schwelle |
| V5 | Train-Accuracy 0,999; Val-Verlust ab Epoche 2 am niedrigsten (1,48 → 4,77) | starke Überanpassung; Dropout und Augmentation gibt es in scikit-learn nicht, Early Stopping nicht in den Unterlagen |
| V6 | ReLU 0,278, tanh 0,268, Sigmoid 0,284 (im Rauschen) | ReLU |
| V7 | Lernrate 0,0001: 0,266 (143 Epochen), 0,001: 0,278, 0,01: 0,262 | 0,001 |
| V8 | alpha 0,0001 / 0,01 / 0,1 / 1,0: 0,278 / 0,282 / 0,296 / 0,300 | **alpha = 1,0** (Rand des geprüften Bereichs) |
| V9 | Wortliste: global 0,278 gegen pro Klasse 0,295 (bei alpha 0,0001) | pro Klasse |

**V9 offen eingeordnet:** Bei alpha 1,0 ist kein Vorteil der Pro-Klasse-Liste messbar (0,2982 gegen 0,3005); die Liste bleibt, weil das Lab sie erlaubt und Part 6 darauf aufbaut.
**Test-Ergebnis:** Seed 42: höherer F1 als Naive Bayes in 6 von 7 Klassen (`distinguished` gleich). Train-Accuracy 0,998 gegen Test 0,41. Nur 30,5 % der Vorhersagen haben p > 0,9, davon sind 59 % richtig (schlecht kalibriert). Verwechslungen: `referred to` → `cited` 133, `cited` → `referred to` 92, `applied` → `cited` 82. Der Vergleich mit Naive Bayes ist kein reiner Modellvergleich (Binärvektoren und Pro-Klasse-Liste gegen Zählvektoren und globale Liste); Naive Bayes auf der Pro-Klasse-Liste liegt bei Makro-F1 0,228.
**Task 4 der Vorlesung (Folie 39):** zu kleine Lernrate 143 statt 35 Epochen, F1-Unterschiede im Rauschen; alle Startgewichte 0: nur `cited` (0,090); alle 0,1: identische Neuronen (Symmetrie).
**Bewusst nicht gemacht:** kein Early Stopping, kein alpha über 1,0 geprüft, keine Skalierung der Binärvektoren.

---

## 6. Part 6: Representations, word2vec

Quelle: `Docs/Ue6_…`, `part6_decisions.json`, Vorlesung *6. Representations* (Folien 9 bis 38, 21, 27/28, 36/37, 53, 61, 62, 64/65, 68, 71 bis 73, 75, 77/78), Lab Aufgaben 1 bis 4. Standard ist das Part-5-Netz unverändert; Abweichung nur über dem Rauschpegel (Std 0,0119, V7) oder wenn der Standard nicht funktioniert.

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| 1 gensim | selbst trainieren (Skip-Gram/CBOW, 53, 62) oder vortrainiert (77/78) | vortrainiert braucht keinen Riesenkorpus | gensim 4.4.0, `word2vec-google-news-300` |
| 2 Wortähnlichkeiten | `similarity`, `most_similar`, Vektorrechnung (64/65), OOV (68) | ähnliche Wörter liegen nah | One-hot Kosinus 0; *Court*/*Tribunal* 0,66, *applicant*/*application* 0,56; Rechnung 5 von 6; `NSWLR`, `favour` ohne Vektor |
| 3 Netz mit Embeddings | Mittelwert oder Matrix; nachtrainieren (75, 77/78) | feste Eingabelänge nötig | **Mittelwert**, 300 statt 1 000 Eingänge (61), **56 007** Parameter; alpha 0,0001 (alpha 1,0 → nur `cited`, 0,090); Originalformen |
| 4 Vergleich und Beispiele | Klassen als Summe der Dokumentvektoren (27/28, 36/37) | Kosinus der Klassen-Mittelwerte | Test (5 Seeds) 0,383 ± 0,018 / **0,259 ± 0,013**; nur word2vec richtig 247, nur Part 5 richtig 351 |

**Vorab-Prüfungen (Val):**

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Projektstand | Part-5-Netz reproduziert (Val 0,4473 / Makro-F1 0,3159) | Splits, Klassen, Netz übernehmen |
| V2 | Wie sieht das Embedding aus? | 3 Mio. Einträge × 300, Groß/Klein unterschieden, nicht lemmatisiert | laden wie im Lab |
| V3 | Welche Tokens findet word2vec? | A (Lemma, klein) 83,5 %, B (Originalformen) 88,4 % der Vorkommen; es fehlen Zahlen und Kürzel (`hca`, `fca`) | Wahl in V8 |
| V4 | Mittelwert oder Matrix? | Mittelwert: 300 Werte, etwa −0,3 bis +0,3 | Mittelwert, OOV überspringen |
| V5 | Part-5-Netz unverändert? | mit alpha 1,0 nur `cited` (0,090) | alpha neu wählen |
| V6 | alpha | 0,0001: 0,260 · 0,01: 0,259 · 0,1: 0,251 · 1,0: 0,090 | 0,0001 |
| V7 | Seed-Streuung | Std 0,0119 (5 Seeds) | Schwelle für V8 |
| V8 | Token-Quelle | A 0,260, B 0,274 (Vorsprung 0,0147) | B, knappste Entscheidung |
**Test-Ergebnis:** word2vec liegt über Naive Bayes (0,223), aber 0,018 unter dem Part-5-Netz (0,277), mehr als eine Seed-Std. Train-Accuracy 0,97.
**Manuelle Analyse:** Test 1108 (`applied`): der Mittelwert über viele inhaltliche Wörter trifft die Klasse, das Part-5-Netz nicht. Test 124 (`cited`): 18 Tokens, Fallnamen sind OOV, das Zitiermuster „See, for example“ geht im Mittelwert verloren. Median 127 Wörter je Dokument; Klassen-Mittelwerte Kosinus 0,995 bis 0,9995; Dokument zu eigenem Mittelwert 0,869 gegen fremdem 0,867.
**Deutung als Hypothese:** Der Mittelwert der Wort-Embeddings erfasst vor allem das Thema, nicht die Zitierart; Part 7 prüft das (NMI). Einschränkung: Das Part-5-Netz ist stärker getunt als das word2vec-Netz. Nicht getestete Alternativen: fastText gegen OOV (72), doc2vec statt Mittelwert (73), GloVe (71).
**Zahlenquelle für „3 Mio.“:** `api.info` meldet 3 000 000 Einträge, kein Folienwert.
**Bewusst nicht gemacht:** keine Matrix-Eingabe, keine Skalierung, kein Early Stopping, kein eigenes word2vec auf dem Datensatz.

---

## 7. Part 7: Topic Modeling mit LDA

Quelle: `Docs/Ue7_…`, `part7_decisions.json`, Vorlesung *7. Topic modeling* (Folien 21, 22, 36 bis 38, 45, 46 bis 65, 68 bis 82, 84/85, 85 bis 92, 93), Lab Aufgaben 1 bis 4. Unüberwacht: Anpassung auf Train, Val als Held-out, Test unbenutzt. Rauschpegel (5 Seeds): c_v 0,0226, Val-Bound 0,0102.

| Aufgabe | Möglichkeiten (Vorlesung) | Bedeutung | Wahl und Zahl |
|---|---|---|---|
| 1 Topic-Modell | LDA, LSI/SVD, NMF, Clustering, BERTopic (68 bis 82); Gibbs gegen Variational Inference (46 bis 65) | Topics sind Wortverteilungen, Dokumente Mischungen | LDA (`LdaModel`, K = 15, 20 Durchläufe, `alpha="auto"`); 5 307 Wörter; **c_v 0,481 ± 0,020** |
| 2 pyLDAvis | LDAvis (93) | Kreise = Topics, Nähe = ähnliche Wörter | `mds="mmds"`; Karten K = 7, 15, 30 in `results/files/` |
| 3 Interpretation | Top-Wörter lesen (85), Coherence (85 bis 92) | Lesbarkeit zählt mehr als eine Zahl | lesbar: Insolvenz 0,662, Migration 0,604; schwach: Vertragsauslegung 0,354; **NMI 0,007 / 0,021**; logistische Regression auf Themenanteilen 0,154 gegen 0,090 (Val) |
| 4 verschiedene K | – | kein „richtiges“ K | c_v 0,437 / 0,481 / 0,492 für K = 7 / 15 / 30; Bound −7,368 / −7,481 / −7,615 |

**Vorab-Prüfungen:**

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Was steckt in den Tokens? | 11 % Nicht-Wörter, 10 % Kurztokens, 2 % Fundstellen-Kürzel (32) | Bereinigung prüfen |
| V2 | Rauschpegel | c_v ± 0,0226, Val-Bound ± 0,0102 | Schwellen |
| V3 | Welche Tokens? | c_v gleich (0,445 / 0,450 / 0,447); Rauschwörter in den Top-10 13,7 % / 6,7 % / 0 %; Wörterbuch 6 522 → 5 307 | Variante C |
| V4 | Wörterbuch-Filter | `no_above=0.3` 0,469 gegen 0,447 (im Rauschen); `no_below=5` ergibt NaN | `no_below=20`, `no_above=0.5` |
| V5 | Durchläufe | Bound −7,566 (1) bis −7,385 (20) | `passes=20` |
| V6 | alpha, eta | kein Vorteil über dem Rauschpegel | `alpha="auto"` |
| V7 | Maß | c_v steigt bis K = 30, c_npmi Maximum bei K = 15 | c_v Hauptmaß |
| V8 | K | c_v 0,354 (K = 2) bis 0,492 (K = 30), Band K = 15 bis 30 | K = 15 |
| V9 | LDA oder NMF? | NMF 0,472, LDA 0,481 (LDA 20 Durchläufe 246 s, NMF 5 Durchläufe 18 s, nicht vergleichbar) | LDA |
| V10 | pyLDAvis | `pcoa` scheitert, `mmds` läuft | `mmds` |

**Korpus (V1, Haupt-Notebook):** nach der Bereinigung 5 307 Wörter, 2,18 Mio. Tokens (Ø 164 je Dokument), kein leeres Dokument; Topic-Überlappung (Jaccard) 0,024; Topics je Dokument 2,8; K-Tabelle: u_mass −1,43 / −1,59 / −1,84 für K = 7 / 15 / 30.
**Rauschwörter 0 %** gilt per Konstruktion (die Bereinigung entfernt genau diese Wörter) und ist eine Kontrolle, kein Qualitätsmaß. Echte Reste in den Topics: `amp` (HTML-Rest, laut Part 2 in 3 713 Texten, Topic 8) und `pty`.
**Stabilität:** Kosinus zugeordneter Topics zwischen Seeds 0,71 bis 0,73, 8 von 15 Topics stabil. **Klassen:** In jedem dominanten Topic ist `cited` die häufigste Klasse (41 bis 51 % gegen 45 %); `discussed` im Steuer-Topic 13 % gegen 5 %. **Karte:** Wettbewerb (6) und Marken (13) sowie Migration (1) und Beweisprivileg (10) liegen nah, Rechtsmittel (0), Schadensersatz (8) und Native Title (9) abseits.
**K:** c_v steigt mit K, der Held-out-Bound hat sein Maximum bei K = 3 bis 5, liegt bis K = 7 im Rauschen und fällt ab K = 10 ab; K = 15 ist das kleinste K im Rauschband, K = 7 reicht für einen Überblick. Von K = 15 zu K = 30 spalten sich 10 der 15 Topics auf.
**Eigene Ergänzung:** c_v, u_mass, Held-out-Bound, Jaccard und NMI stammen aus gensim und scikit-learn (Folie 92 nennt Coherence nur allgemein). **Bewusst nicht gemacht:** neuronale Verfahren und BERTopic, Kohärenz nur auf einer Stichprobe von 3 000 Dokumenten, Test unbenutzt, Topic-Namen sind Deutung.

---

## 8. Was für unseren Datensatz insgesamt relevant ist

### Kernerkenntnisse
1. **Die Aufgabe ist schwer und die Eingaben tragen wenig Signal.** Das Label sagt, *wie* ein Fall zitiert wird. Wortbasierte Merkmale bilden das Thema ab (Rechtsgebiet), nicht die Zitierrolle: Part 4 (Top-Wörter in allen Klassen fast gleich), Part 6 (Klassen-Mittelwerte Kosinus 0,995 bis 0,9995, als Hypothese), Part 7 (NMI 0,007 bzw. 0,021).
2. **Unbalanciert:** `cited` 49 % in den Rohdaten (Part 2), „immer `cited`“ hat nach der Bereinigung Accuracy 0,447. Deshalb zählt Makro-F1.
3. **Datenqualität:** Duplikate und widersprüchliche Labels (Part 2, 4) müssen vor dem Split behandelt werden (Leakage).
4. **Seltene Klassen** (`affirmed`, `approved`, `related`, je unter 0,5 %) wurden ab Part 4 weggelassen.
5. **Fundstellen-Kürzel, Zahlen und Fallnamen** sind für Preprocessing und Embeddings ein wiederkehrendes Problem (Part 2 NER-Fehler, Part 6 OOV, Part 7 Reste wie `amp`).
6. **Überanpassung** ist bei den Netzen stark (Train 0,97 bis 0,998, Test 0,38 bis 0,43).

### Vergleich der Klassifikatoren (Test, 7 Klassen)

| Modell | Accuracy | Makro-F1 |
|---|---|---|
| immer `cited` | 0,447 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,223 |
| Netz 128/64/128, Binärvektoren (Part 5) | 0,406 | 0,277 |
| Netz 128/64, Binärvektoren (Part 5) | 0,433 | 0,295 |
| Netz 128/64/128, word2vec-Mittel (Part 6) | 0,383 | 0,259 |
| LDA-Themenanteile + logistische Regression (Part 7, Val) | – | 0,154 (Mehrheitsklasse 0,090) |

Hinweis: Part 7 steht auf Val, die anderen Zeilen auf Test. Netzwerkzahlen sind Mittel über 5 Seeds, die Streuung (ca. 0,01 bis 0,02) ist ähnlich groß wie viele Unterschiede. Das Netz 128/64 hat den höchsten Makro-F1, sein Abstand zum Lab-Netz liegt aber im Rauschen.

### Zusammenhänge zwischen den Parts
- **Daten und Tokens:** Part 2 liefert `filter_text` und `preprocess_series`. Part 4 nutzt Lemma, klein, ohne Stoppwörter. Part 3 (Vollformen), Part 6 (Originalformen) und Part 7 (zusätzliche Bereinigung) weichen bewusst ab.
- **Splits und Klassen:** 80/10/10 (Seed 42) und die 7 Klassen aus Part 4 gelten in Part 5, 6, 7.
- **Wortlisten:** global (Part 4), pro Klasse (Part 5 und 6).
- **Regularisierung:** alpha 1,0 hilft mit Binärvektoren (Part 5), zerstört das Netz mit word2vec (Part 6, alpha 0,0001): Eine Einstellung hängt an der Eingabe.
- **Methodik:** Part 5 bis 7 messen zuerst den Seed-Rauschpegel; nur größere Unterschiede werden Entscheidungen.
- **Aussage der Reihe:** Bessere Repräsentationen und unüberwachte Themen verbessern die Klassifikation kaum. Unsere Deutung, nicht separat getestet: Das Problem liegt eher im Label als in der Modellkomplexität.

### Praktische Empfehlungen
- Klassifikation: Makro-F1 melden, Seeds mitteln, Testmenge nur am Ende.
- Exploration und Suche: LDA mit K = 7 (Überblick) oder K = 15, Karten in `results/files/Part7_pyLDAvis_K*.html`. Nicht zur Vorhersage der Zitierrolle.

---

## 9. Gemeinsame Arbeitsregeln und Technik

- **Nur eigene Daten:** Beispiele aus Folien werden nie als Daten in Notebooks und Tests verwendet; die Folien werden nur zitiert.
- **Entscheidungen** liegen in `results/files/partN_decisions.json` (Part 2 bis 7). Haupt-Notebooks lesen die Datei des Vorgängers; Part 5 bis 7 lesen zuerst die Datei ihres Vorab-Notebooks. Reihenfolge: erst Vorab-, dann Haupt-Notebook.
- **Laufzeiten:** Part 5 Haupt ca. 60 bis 75 min; Part 6 Vorab ca. 2,5 h, Haupt ca. 45 min; Part 7 Vorab ca. 1 h, Haupt ca. 15 min.
- **Abhängigkeiten:** scikit-learn (Part 5), gensim (Part 6, Embedding 1,6 GB, ca. 3,6 GB Arbeitsspeicher), pyldavis (Part 7), jeweils in `environment.yml` und `pyproject.toml`.
- **Windows-Hinweis:** MATLAB im PATH stört die MKL-Bibliothek der conda-Umgebung (Absturz bei der ersten Matrixmultiplikation). Außerhalb von PyCharm die conda-Umgebung aktivieren und MATLAB aus dem PATH nehmen.
- **Daten** liegen unter `data/legal-text-classification/` (nicht im Repo, `.gitignore`).
- **Unit-Tests in `tests/`:** `test_loading.py` (`filter_text`, `describe_dataset`, lokales Laden, `update_decisions`), `test_preprocessing.py` (Standard, Negation, Stemming, `12(b)`), `test_classification.py` (Binärmatrix, Top-Wörter, `test_naive_bayes_hand_example` mit eigenem Mini-Beispiel, Makro/Mikro), `test_embeddings.py`, `test_topics.py`. Zu Part 3 gibt es keinen Test.

---

## 10. Offene Punkte

- **`nltk.lm`-Vergleich** (Part 3, L5, optional) nicht umgesetzt.
- **V9 (Pro-Klasse-Liste, Part 5)** wurde bei alpha 0,0001 entschieden und nicht bei alpha 1,0 erneut; offen dokumentiert, Neuentscheidung würde über 5 Stunden kosten.
- **Ethics-Lab** (Foliensatz `07 - Ethics`, drei Aufgaben): kein Notebook, kein Doc. Entscheidung beim User.
- **KI-Kennzeichnung:** Die Handreichung zur KI-Nutzung verlangt, LLM-generierte Teile zu kennzeichnen; in Notebooks und Docs steht dazu bisher nichts. Entscheidung beim User.
- **Randwerte:** Part 5 alpha = 1,0 liegt am Rand des geprüften Bereichs; Part 6 V8 (Vorsprung 0,0147 bei Rauschen 0,0119) und Part 5 V9 sind knappe Entscheidungen.
- **Part-7-Vergleich zu den Klassifikatoren** nutzt Val statt Test.


---

## 11. Part 8: Retrospektive Evaluation (eigene Untersuchung)

Keine Lab-Aufgabe. Plan (vorher committet): `Docs/Part8_Versuchsplan.md`; Bericht: `Docs/Part8_Retrospektive_Evaluation.md`; Prüfungsfragen und Folienvorschläge: `Docs/Part8_Pruefungsfragen_und_Antworten.md`; Notebooks `results/Part8_*.ipynb`; Zahlen in `results/files/part8_decisions.json` und `results/part8/`; Code `nlp_utils/part8.py`, Tests `tests/test_part8.py`. Die Ergebnisse von Part 2 bis 7 oben bleiben unverändert; Part 8 ordnet sie neu ein.

| Befund | Zahl |
|---|---|
| Reproduktion Naive Bayes / Netz Seed 42 | exakt (0,312 / 0,223; 0,416 / 0,280) |
| „Label-Konflikte“: verschiedene zitierte Fälle | 1 011 von 1 014; 0 Paare mit zwei Labels |
| Zielfall im Text gefunden | 99,8 % |
| Leakage im Part-4-Split (Test-Texte mit ≥ 50 % überlappenden 12-Wort-Abschnitten) | 33,6 % |
| gleiche Pipeline, zufällige gegen gruppierte CV | 0,306 gegen 0,194 Makro-F1 |
| A-FINAL (LogReg, Lemma 1–3-Gramme, alle Wörter), Test retrospektiv | 0,353 / Accuracy 0,490 |
| A-FINAL gegen R0, gruppierte CV | 0,235 gegen 0,206 (alle 5 Folds positiv) |
| Kontextfenster ±50 gegen ganzen Text (Zitierpaare, Val) | 0,238 gegen 0,271 |
| ohne Effekt | Preprocessing, Klassengewichtung, Early Stopping, LDA als Zusatz |
| word2vec standardisiert, alpha 1 (Val) | 0,302 statt Kollaps 0,090 |
| nicht ausgeführt | Transformer (keine GPU), menschliche Annotation (Vorlage bereit) |
