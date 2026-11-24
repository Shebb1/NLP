# Gesamtübersicht Parts 2 bis 7

Datensatz: Kaggle *legal-text-classification-dataset* (australische Gerichtsurteile, die andere Fälle zitieren). Text: `case_text`, Label: `case_outcome` (10 Klassen, in Part 4 bis 7 auf 7 reduziert).

**Quellen dieser Datei:** `Docs/Ue1`, `Ue4`, `Ue5`, `Ue6`, `Ue7` (jeweils „Erklärung“), `playbooks/Part2_…` und `Part3_…`, `results/part5_decisions.json`, `part6_decisions.json`, `part7_decisions.json`, `README.md`, `tests/*.py` (nur die Testnamen) und die gespeicherten Markdown-Zellen und Ausgaben der Notebooks in `results/` (inkl. Vorabprüfungen). Es wurde nichts neu ausgeführt, alle Zahlen stehen so in diesen Dateien.

**Folien:** Die Foliensätze (PDF) wurden nicht geöffnet. Foliennummern stammen aus den Notebook-Texten und Docs, die sie zitieren (Part 4 bis 7). Für Part 2 und Part 3 liegen keine Foliensätze vor und die Notebooks zitieren keine.

**Lücken, die hier offen bleiben (nicht erfunden):**
- Zu Part 3 gibt es kein `Docs/…`-Dokument, nur das Playbook und das Notebook (zwei Zellen, ohne Foliennummern).
- Eine Datei `PLAYBOOK.md` gibt es im Repo nicht, nur `playbooks/`. PR-Beschreibungen waren ohne `gh` nicht abrufbar.
- Die Docs heißen `Ue1`, `Ue4` … (Übungsnummer). `Ue1` behandelt den Inhalt von Part 2.

**Geklärt (vorher als Lücke geführt):** Die Duplikat-Zahlen 7 064 (Part 2) und 6 889 (Part 4) widersprechen sich nicht, siehe Abschnitt 10.

---

## Inhaltsverzeichnis

1. [Überblick: Wie die Parts zusammenhängen](#1-überblick-wie-die-parts-zusammenhängen)
2. [Part 2: Data loading und Preprocessing](#2-part-2-data-loading-und-preprocessing)
3. [Part 3: Unigram- und Bigram-Sprachmodelle](#3-part-3-unigram--und-bigram-sprachmodelle)
4. [Part 4: Classification I, Naive Bayes](#4-part-4-classification-i-naive-bayes)
5. [Part 5: Classification II, Neuronale Netze](#5-part-5-classification-ii-neuronale-netze)
6. [Part 6: Representations, word2vec](#6-part-6-representations-word2vec)
7. [Part 7: Topic Modeling mit LDA](#7-part-7-topic-modeling-mit-lda)
8. [Was für unseren Datensatz insgesamt relevant ist](#8-was-für-unseren-datensatz-insgesamt-relevant-ist)
9. [Gemeinsame Arbeitsregeln und Technik](#9-gemeinsame-arbeitsregeln-und-technik)
10. [Offene Punkte und Inkonsistenzen](#10-offene-punkte-und-inkonsistenzen)

---

## 1. Überblick: Wie die Parts zusammenhängen

| Part | Thema | Notebook (`results/`) | Code in `nlp_utils/` |
|---|---|---|---|
| 2 | Laden, Statistik, Preprocessing | `Part2_Data_loading_Preprocessing.ipynb` | `loading.py`, `preprocessing.py` |
| 3 | Unigram-/Bigram-Sprachmodell, Perplexität | `Ngram_Perplexitaet.ipynb` | keine `lm.py` vorhanden (nur im Playbook als Option erwähnt) |
| 4 | Naive Bayes | `Part4_Classification_NaiveBayes.ipynb` | `classification.py` |
| 5 | Neuronales Netz (MLP) auf Binärvektoren | `Part5_Vorabpruefung.ipynb`, `Part5_Classification_NeuralNetworks.ipynb` | `classification.py` |
| 6 | word2vec-Embeddings als Eingabe | `Part6_Vorabpruefung.ipynb`, `Part6_Representations.ipynb` | `embeddings.py` |
| 7 | LDA-Topic-Modeling | `Part7_Vorabpruefung.ipynb`, `Part7_TopicModeling.ipynb`, drei pyLDAvis-HTML | `topics.py` |

Roter Faden: Part 2 baut Daten und Tokenisierung. Part 3 nutzt sie für ein Sprachmodell. Part 4 bis 6 klassifizieren dieselben 7 Klassen mit demselben Split und werden auf der Testmenge verglichen. Part 7 ist unüberwacht und prüft, ob Topics die Klassen abbilden.

---

## 2. Part 2: Data loading und Preprocessing

Quellen: `Docs/Ue1_Erklaerung_DataLoadUndPreprosessing.md`, `playbooks/Part2_…_Playbook.md`.

### Aufgabe
Pandas, NLTK, spaCy installieren, Datensatz laden und erkunden, Statistiken berechnen, auf Text reduzieren, wiederverwendbare Lade-/Filterfunktionen schreiben. Preprocessing-Methoden aus der Vorlesung zusammenfassen, in NLTK/spaCy anwenden, den Einfluss der Reihenfolge testen, nützlich/schädlich analysieren, eine wiederverwendbare Preprocessing-Funktion schreiben.

### Vorlesungskonzepte (an der Stelle, wo sie gebraucht werden)
- **Whitespace-Normalisierung, Tokenisierung, Kleinschreibung, Satzzeichen-/Zahlenentfernung, Stoppwörter, Stemming, Lemmatisierung, POS/NER** (Abschnitt 7 des Notebooks, Tabelle mit Ziel, Funktionsweise, Beispiel). Anwendung in Abschnitt 8, Reihenfolge in Abschnitt 9.
- Das Playbook merkt an, die Methodenliste sei ein Standardkatalog und müsse gegen die Folien abgeglichen werden. Ob das geschehen ist, steht in den Quellen nicht.

### Durchgeführte Prüfungen und Ergebnisse

| Schritt | Was | Wieso nötig | Ergebnis |
|---|---|---|---|
| A2 Erkunden (Abschn. 2–3) | `shape`, `info`, `isna`, `duplicated`, `sample` | Rolle der Spalten und Datenqualität kennen | 24 985 Zeilen, 4 Spalten. Nur `case_text` hat Lücken (176 NaN, 0,7 %). 7 064 Texte kommen mehrfach vor, ca. 1 000 davon mit verschiedenen Labels (Label-Rauschen, Leakage-Gefahr). |
| A3 Statistik (Abschn. 4) | Label-Anteile, Textlängen, Vokabular | Auffälligkeiten bestimmen spätere Entscheidungen | `cited` 49 %, `referred to` 17,5 %, `applied`/`followed` je ca. 9–10 %, `related`/`affirmed`/`approved` je unter 0,5 % (ca. 110 Beispiele). Länge rechtsschief: Median 244 Wörter, Mittel 455, Maximum 22 466. 249 Texte über 20 000 Zeichen. 11,3 Mio. Tokens, 135 504 Wörter, 35 % davon nur einmal. Keine leeren Texte, kürzester hat 17 Wörter. |
| A4 Filtern (Abschn. 5) | `filter_text`: dropna, strip, Mindestlänge, drop_duplicates | Nur sauberer Text für das Preprocessing | 24 985 → 17 920 Texte. |
| B2 Pipeline Schritt für Schritt (Abschn. 8), 1 000 Texte | Tokens/Vokabular nach jedem Schritt | Wirkung jedes Schritts sehen | roh 549 143 Tokens / 20 124 Typen; ohne Satzzeichen 476 547; ohne Zahlen 447 792 / 14 385; ohne Stoppwörter 233 639 / 14 256; Porter-Stem 9 844 Typen; WordNet-Lemma 13 003; spaCy + Lemma 217 185 / 12 780. |
| B2 NER-Test | spaCy-NER auf Beispieltext | Eignung für Rechtstext | Fehler: `AC`/`ALR` als ORG, `LJ` als PERSON (Modell auf Nachrichten trainiert). |
| B3 Reihenfolge (a–e, Abschn. 9) | Fünf Experimente | Reihenfolge ist nicht egal | (a) Satzzeichen vor Tokenisierung: `U.S.` → `us`, `s. 12(b)` → `12b`, 2 Sätze → 1. (b) Lower vor NER/POS: `Court` verliert ORG (2 statt 3 Entitäten). (c) Stoppwörter nach dem Lemma: 2 632 Tokens mehr entfernt (214 422 gegen 211 790). (d) Stemming macht `authority` → `author`, `studi`, `appel`. (e) Zahlen vorher entfernt: Paragraphenverweise pro Text 2,1 → 0,0. |
| B5 Eigene Funktion, 200 Texte | `preprocess()` mit Varianten | Wiederverwendung in Part 3 bis 7 | nur Tokenisierung 105 148 Tokens / 8 309 Typen; Standard 47 272 / 6 222; ohne Zahlen 41 653 / 5 000; Stemming 47 272 / 5 376. |

### Entscheidungen und Begründung
- **Feste Reihenfolge:** Whitespace → spaCy-Tokenisierung → Filter (Stoppwörter über das Lemma, `NEGATIONS` bleiben) → Lemma oder Snowball-Stamm → ganz zuletzt lower. Begründung: B3 (a)–(e).
- **spaCy statt NLTK-Lemma:** NLTK-WordNet behandelt ohne POS alles als Nomen und ist schwächer.
- **Negationen behalten** (`not entitled`), weil Stoppwort-Entfernung sonst Sinn zerstört.
- **`lemmatize` und `stem` zugleich → `ValueError`.** Sonderfall: `12(b` + `)` wird wieder zu `12(b)`.
- **Zentrale Funktionen** in `nlp_utils/loading.py` und `preprocessing.py` (`load_dataset`, `describe_dataset`, `filter_text`, `preprocess`, `preprocess_series`, `vocab_stats`), Tests in `tests/test_preprocessing.py`.
- Transformer-Modelle bekämen nur Rohtext mit Whitespace-Normalisierung (Analyse B4).

### Bewusst nicht gemacht
- Keine Kürzung der Ausreißer (nur empfohlen), kein Entfernen der Label-Widersprüche in Part 2 (das passiert erst in Part 4).
- Keine Verarbeitung aller Texte mit spaCy in Abschnitt 8 (nur 1 000 Stichprobe, wegen Laufzeit).
- Das Playbook führt Diagramme und Vokabular-Statistik in Abschnitt 4 zunächst als ausgenommen, das Doc nennt sie später. Das Playbook wurde offenbar nicht nachgezogen.

---

## 3. Part 3: Unigram- und Bigram-Sprachmodelle

Quelle: `playbooks/Part3_Language_Models_Playbook.md` (abgeleitet aus `results/Ngram_Perplexitaet.ipynb`). Es gibt kein `Docs/…`-Dokument zu Part 3.

### Aufgabe
Unigram- und Bigram-Modell mit Log-Wahrscheinlichkeiten und Behandlung unbekannter N-Gramme implementieren, auf 80 % trainieren, hoch und niedrig wahrscheinliche N-Gramme erkunden, Perplexität auf den restlichen 20 % berechnen, bestes Modell benennen. Optional: Vergleich mit `nltk.lm` (laut Playbook **offen**).

### Vorlesungskonzepte
Weder Playbook noch Notebook nennen Folien, und der Foliensatz zu Sprachmodellen liegt nicht vor. Genutzt werden: Log-Raum statt Produkt (Underflow), Glättung (Add-k, lineare Interpolation), Perplexität `PP = exp(−1/N · Σ log P)`, OOV über `<UNK>`. Wo im Notebook was eingesetzt wird: Zählen und Vokabular (Zelle 1, Teil „Vokabular“), Glättungsvarianten und Perplexität (Zelle 1, Modell-Dict `models`), λ-Wahl (Held-out-Schleife), Top-/Seltene-N-Gramme (letzter Ausgabeblock). *Lücke: Folienbezug nicht dokumentiert.*

### Was das Notebook tatsächlich tut (Abweichungen vom Playbook)
- Das Notebook besteht aus **einer** Code-Zelle plus Einleitung. Die Bausteine des Playbooks (Klassen `UnigramLM` usw., Summe-gleich-1-Prüfungen, Train-Perplexität) sind dort **nicht** umgesetzt. Das Notebook nutzt Lambdas und `Counter`.
- Stichprobe: `filter_text(...).sample(3000, random_state=42)`, dann die **ersten 80 %** als Train (2 400) und die letzten 20 % als Test (600). Das Playbook beschreibt stattdessen eine Permutation mit `default_rng(42)`. Beides ist ein Zufallssplit über ganze Texte.
- Tokenisierung: spaCy mit abgeschaltetem Parser, NER und Lemmatizer, `remove_stopwords=False`, `lemmatize=False`.
- Vokabular: Wörter mit Häufigkeit über 1 plus `<UNK>` und `</s>`. 2,37 % `<UNK>` im Test.
- Beide Varianten (mit und ohne `<s>`/`</s>`) wurden komplett gerechnet. λ-Wahl auf den letzten 10 % der Trainingstexte, mit Markern ebenfalls λ = 0,7 (Held-out-PPL 183,0).
- Ergebnisse der Erkundung (Abschnitt 7 des Playbooks): Top-Unigramme `the` 0,082, `of` 0,042, `to` 0,032, `in` 0,025, `that` 0,020. Seltene Unigramme (Häufigkeit 2): `1255`, `ideals`, `ventures`, `wmc`, `extinguishes`. Sichere Bigramme (Kontext mindestens 200 Vorkommen): `pursuant to` 1,00, `accordance with` 1,00, `relation to` 0,99, `native title` 0,99, `relating to` 0,99. Nach `the` folgen `tribunal` 0,032, `applicant` 0,026, `court` 0,025, `appellant` 0,014, `act` 0,012.
- Tabelle mit Markern: Unigram MLE 720,9; Add-1 722,4; Bigram MLE ∞; Add-1 966,6; Add-0,01 220,6; interpoliert 158,4.

### Durchgeführte Prüfungen und Ergebnisse
Grundlage: 3 000 Texte, 80/20-Split über ganze Texte (2 400 / 600), 1,07 Mio. Trainingstokens, V = 16 014, 15,4 % der Test-Bigramme im Training ungesehen.

| Modell | Perplexität Test |
|---|---|
| Unigram MLE / Add-1 | 721,7 / 723,2 |
| Bigram MLE (ohne Glättung) | ∞ |
| Bigram Add-1 | 964,5 |
| Bigram Add-0,01 | 219,7 |
| **Bigram interpoliert, λ = 0,7** | **157,9** |

Held-out-Kurve für λ (ohne Marker): 0,5 → 198,7; 0,6 → 188,0; 0,7 → 182,4; 0,8 → 182,8; 0,9 → 194,7; 0,95 → 214,7.

### Entscheidungen und Begründung

| # | Entscheidung | Begründung |
|---|---|---|
| E1 | Lineare Interpolation `λ·P_MLE(w\|v) + (1−λ)·P_Add-1(w)`, λ = 0,7 auf Held-out aus dem Training gewählt | Ohne Glättung ist PP = ∞ (15,4 % ungesehene Bigramme). Add-1 ist mit 964,5 schlechter als das Unigram, weil bei V = 16 014 zu viel Masse an Ungesehenes geht. Der Test-Teil blieb für die Wahl unberührt. |
| E2 | Ein Marker-Paar `<s>`/`</s>` pro Text, satzweise nur optional | 158,4 mit Markern, 157,9 ohne (Unigram 720,9 vs. 721,7), also vernachlässigbar. Satzmarker stolpern über Abkürzungen (`s.`, `v.`, `U.S.`). |
| E3 | `lower=True, remove_punct=True, remove_stopwords=False, lemmatize=False` | Funktionswörter und feste Wendungen (`pursuant to` 1,00, `accordance with` 1,00) sind der Inhalt; sonst nicht mit Standardwerten vergleichbar. Bewusst anders als Part 2. |
| E4 | `MIN_COUNT = 2` (Häufigkeit 1 → `<UNK>`) | V = 16 014 bei nur 2,37 % `<UNK>` im Test. Mehr `<UNK>` würde die PP künstlich senken. |

Fazit: Das interpolierte Bigram ist mit 157,9 klar besser als das Unigram (721,7).

### Bewusst nicht gemacht / offen
- Satzweise Marker (nur optional, Nutzen nicht belegt).
- Vergleich mit `nltk.lm` (Abschnitt 10 des Playbooks, Status „offen“).
- Auslagerung nach `nlp_utils/lm.py` mit Tests ist im Playbook nur als optionale Idee beschrieben. `nlp_utils/` enthält keine `lm.py` und `tests/` keine LM-Tests.
- Nur 3 000 Texte statt des ganzen Datensatzes (im Notebook als Laufzeitkompromiss vermerkt).
- Playbook-Prüfpunkte (Summe der Wahrscheinlichkeiten gleich 1, Train-PP kleiner als Test-PP) stehen nicht im Notebook. Ob sie anderswo gelaufen sind, ist aus den Quellen nicht ersichtlich.

---

## 4. Part 4: Classification I, Naive Bayes

Quelle: `Docs/Ue4_Erklaerung_Classification_NaiveBayes.md`. Grundlage laut Doc: Vorlesung *4. Classification I*, Zusammenfassung *Klassifikation im NLP*, Lab-Folie *Tasks for today*.

### Aufgabe
Naive Bayes für die Klassifikation des Falltyps. Alle Entscheidungen auf der Validierungsmenge, Test nur einmal am Ende. Maß: Makro-F1 (unbalancierte Klassen, Folie 61/62).

### Vorlesungskonzepte an der Stelle
- **Naive Bayes nach Folie 50**, von Hand umgesetzt (scikit-learn war noch nicht im Projekt): Prior `P(c) = N_c/N` → OOV verwerfen (Folie 46) → Laplace-Likelihood `(count(w,c)+1)/(Σ count + |V|)` → `argmax P(c)·Π p(w_i|c)` in Log-Form (Folie 53).
- **Selbsttest** mit dem Beispiel Folie 44–48: `P(−)P(S|−) = 6,1e−5`, `P(+)P(S|+) = 3,2e−5`.
- **Bewertung „Is this a good model?“** (Folie 66), Accuracy vs. Makro-F1 (Folie 61/62, „F measure: Better for unbalanced data!“).
- **Bag-of-Words-Features** (`featurize` zählt Vorkommen, Folie 37/38), **Glättung** (Folie 47), **Log gegen kleine Zahlen** (Folie 53), **OOV verwerfen** (Folie 46/50, Schritt 2).
- **Vorlesungsregel** „nur auf Train trainieren, auf Test evaluieren“ ist der Grund für P2 (Duplikate dürfen nicht in beiden Mengen liegen).

### Durchgeführte Prüfungen

| Prüfung | Frage / Wieso nötig | Ergebnis | Entscheidung |
|---|---|---|---|
| P1 | Sind die Labels da? | `case_outcome`: 0 NaN, 10 Klassen. `case_text`: 176 NaN | Spalte direkt als Label |
| P2 | Duplikate und Widersprüche (Leakage-Gefahr) | 6 889 doppelte Texte, 1 014 mit mehr als einem Label | Widersprüche raus, übrige Duplikate auf ein Exemplar → **16 906 Texte**; kein Text in Train und Test |
| P3 | Reicht ein Zufallssplit? | größte Abweichung eines Klassenanteils zu Train 1,31 Prozentpunkte (`cited`) | Zufallssplit 80/10/10, Seed 42 |
| P4 | Alle 10 Klassen? | `affirmed`, `approved`, `related` haben 14, 9, 8 Val-Beispiele, Precision 0,05–0,16 | diese 3 weglassen (Lab: „only use part of them“) → **7 Klassen** |
| P5 | Top-1000 global oder pro Klasse? | Makro-F1 global 0,245, pro Klasse 0,241; Listen teilen 916 von 1000 Wörtern | **global**, aus Train |
| P6 | Wörter außerhalb der 1000 | 30,1 % der Tokens OOV; verwerfen 0,245, `<UNK>`-Feature 0,242 | **verwerfen** (Folie 46) |
| P7 | Leere Samples | 0 in Train/Val/Test | keine Sonderbehandlung (sonst Prior `cited`) |
| P8 | Log oder Produkt? | Produkt: 42,7 % der Dokumente für alle Klassen 0 (Underflow), Makro-F1 0,183 statt 0,245 | **Log** (Folie 53) |
| P9 | Laplace oder keine Glättung? | ohne Glättung bei jedem Dokument −∞ bei mindestens einer Klasse; Accuracy 0,464, Makro-F1 0,091 | **Laplace +1** |

### Test-Ergebnis
- Naive Bayes: Accuracy 0,312, Makro-P 0,224, Makro-R 0,240, **Makro-F1 0,223** (Mikro-Werte = Accuracy, da ein Label je Instanz).
- „Immer `cited`“: Accuracy 0,447, Makro-F1 0,088.
- Einordnung: Accuracy schlechter als die Mehrheitsklasse, Makro-F1 aber 2,5-mal so hoch. Das Modell erkennt kleine Klassen teilweise, verliert dafür bei `cited` (Recall 0,42).
- Häufigste Verwechslungen: `cited` → `referred to` (124), `referred to` → `cited` (83), `cited` → `applied` (83).

### Manuelle Analyse
Entscheidend sind Themenwörter (`discovery`, `patent`, `tribunal`), nicht Hinweise auf die Zitierart. Die Top-Wörter sind in allen Klassen fast gleich (`not`, `v`, `court`). Das begrenzt das Ergebnis.

### Bewusst nicht gemacht
- Kein scikit-learn-Naive-Bayes (von Hand nach Folie 50).
- Kein `<UNK>`-Feature, keine Sonderbehandlung leerer Samples, kein stratifizierter Split (P3 zeigte keinen Bedarf).
- Die 3 seltenen Klassen wurden weggelassen, nicht behandelt.

---

## 5. Part 5: Classification II, Neuronale Netze

Quelle: `Docs/Ue5_Erklaerung_Classification_NeuralNetworks.md`, `results/part5_decisions.json`. Grundlage: Vorlesung *5. Classification II: Neural Networks*, Zusammenfassung *Neuronale Netze*, Lab-Folie *Tasks for today*.

### Aufgabe
Häufigste Wörter aus Part 4 wiederverwenden, Binärvektoren (Folie 54), `MLPClassifier` 128/64/128, Training und Vergleich mit Naive Bayes auf denselben Splits, optional andere Netzgrößen. Regel: Eine Abweichung vom Lab-Standard wird nur übernommen, wenn sie den Seed-Rauschpegel (Std 0,0145 Makro-F1) übersteigt.

### Vorlesungskonzepte an der Stelle
- **Binärvektoren** (Folie 54), **Softmax** und Mehrklassen-Ausgabe, **Kreuzentropie** (Beispiel Folie 30/31, `J(W) = 1,03` nachgerechnet), Vorwärtsdurchlauf von Hand gegen `predict_proba` geprüft, Parameterzahl 145 607 stimmt mit scikit-learn.
- **Task 4 (Folie 39):** Lernrate zu klein/zu groß, Startgewichte 0 bzw. 0,1 (Symmetrie).
- Weitere Folienbezüge aus den Notebooks: Ausgabeschicht Sigmoid bei binär, Softmax bei mehreren Klassen (Folie 21); Struktur Input – versteckte Schichten – Output (Folie 15, Aufgabe 6); Gewichts-Initialisierung (Folie 23/39, V4); Backpropagation und Mini-Batch-Gradientenabstieg (Folie 24–46, 40, V5); Aktivierungen Sigmoid/tanh/ReLU (Folie 8, 18–20, V6); Lernrate (Folie 33–39, V7); Überanpassung = hohe Varianz (Folie 59) und Gegenmaßnahmen Daten, Regularisierung, Dropout, Augmentation (Folie 60, V8).
- Aktivierungsfunktionen, Lernrate, Regularisierung (alpha), Überanpassung.

### Durchgeführte Prüfungen

| Prüfung | Frage / Wieso nötig | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Stimmt der Projektstand? | keine gemeinsamen Texte in Train/Val/Test; NB reproduziert Part 4 (Test 0,312 / 0,223) | Splits und 7 Klassen aus Part 4 |
| V2 | Binärvektoren plausibel? | 8,1 % Einsen, 81 Wörter je Dokument, keine leeren Vektoren | keine Skalierung |
| V3 | Ein-/Ausgabe | 1 000 Eingänge, 7 Ausgänge Softmax, 145 607 Parameter, 13 306 Beispiele | Architektur 1000-128-64-128-7 |
| V4 | Seed-Streuung | Val-Makro-F1 0,264–0,295, Std 0,0145 | Mittel über Seeds, Std als Schwelle |
| V5 | Überanpassung? | Train-Accuracy 0,999; Val-Verlust ab Epoche 2 am niedrigsten, dann steigend (1,48 → 4,77) | starke Überanpassung; kein Early Stopping (nicht in den Unterlagen), `max_iter` 200 |
| V6 | Aktivierung | ReLU 0,278, tanh 0,268, Sigmoid 0,284 (+0,006, im Rauschen, dreimal so langsam) | **ReLU** |
| V7 | Lernrate | 0,0001: 0,266 (143 Epochen); 0,001: 0,278; 0,01: 0,262 | **0,001** |
| V8 | alpha | 0,0001: 0,278; 0,01: 0,282; 0,1: 0,296; 1,0: 0,300 | **alpha = 1,0** (Vorsprung 0,023 > Rauschen); bester Wert liegt am Rand des geprüften Bereichs |
| V9 | Wortliste global/pro Klasse | 0,278 vs. 0,295 (Vorsprung 0,017, knapp über 0,0145) | **pro Klasse**, knappste Entscheidung; Abweichung von Part 4 |

Grenze: V6–V9 wurden einzeln entschieden. Alpha 1,0 plus Pro-Klasse-Liste ergeben auf Val 0,298, nicht die Summe der Einzelgewinne.

Haupt-Notebook, Aufgabe 6 (Netzgröße, 2 Seeds auf Val): 32: 0,287; 128/64: 0,313; Lab 128/64/128: 0,284; 256/128/256: 0,298. Entscheidung: 128/64 schlägt das Lab-Netz um 0,029 (> 0,0145). Bestätigung auf Test (5 Seeds): 0,295 gegen 0,277. Referenz für Aufgabe 4 und 5 bleibt das Lab-Netz 128/64/128, 128/64 wird zusätzlich genannt.

Task 4 aus der Vorlesung: Zu kleine Lernrate: 143 statt 35 Epochen, schlechterer F1. Zu große: größte Streuung. Alle Startgewichte 0: nur `cited` (Val-Makro-F1 0,090). Alle 0,1: identische Neuronen je Schicht.

### Test-Ergebnis

| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Netz 128/64/128 (5 Seeds) | 0,406 ± 0,011 | 0,293 | 0,270 | 0,277 ± 0,014 |
| Netz 128/64 (5 Seeds) | 0,433 ± 0,010 | – | – | 0,295 ± 0,010 |

- Das Netz ist beim Makro-F1 in 6 von 7 Klassen besser als Naive Bayes (`distinguished` gleich), erreicht aber die Mehrheitsklassen-Accuracy nicht.
- Überanpassung: Train 0,998 gegen Test 0,41 trotz alpha 1,0. Nur 30,5 % der Vorhersagen haben p > 0,9, davon 59 % richtig (schlecht kalibriert).
- Der Vergleich mit Naive Bayes ist kein reiner Modellvergleich (Binärvektoren und Pro-Klasse-Liste gegen Zählvektoren und globale Liste).
- Verwechslungen: `referred to` → `cited` (133), `cited` → `referred to` (92), `applied` → `cited` (82).

### Bewusst nicht gemacht
- Kein Early Stopping (nicht in den Unterlagen). Kein alpha über 1,0 geprüft (Randwert). Keine Skalierung der Binärvektoren.

---

## 6. Part 6: Representations, word2vec

Quelle: `Docs/Ue6_Erklaerung_Representations.md`, `results/part6_decisions.json`. Grundlage: Vorlesung *6. Representations*, Zusammenfassung *Repräsentationen und Embeddings für Textdaten*, Lab-Folie *Tasks for today*.

### Aufgabe
gensim installieren, `word2vec-google-news-300` laden, Ähnlichkeiten testen, im Part-5-Netz die Binärvektoren durch den **Mittelwert der Wort-Embeddings** ersetzen (Eingabe 1000 → 300, 56 007 statt 145 607 Parameter), Vergleich mit Mehrheitsklasse, Naive Bayes und Part-5-Netz. Standard ist das Part-5-Netz unverändert; Abweichung nur über dem Rauschpegel (Std 0,0119) oder wenn der Standard nicht funktioniert.

### Vorlesungskonzepte an der Stelle
- **One-hot vs. dichte Vektoren:** Die 10 häufigsten Datensatzwörter sind in One-hot orthogonal (Kosinus 0, Folie 15).
- **Embedding-Größe** 3 Mio. × 300 (Folie 50), **Kosinus-Ähnlichkeit** (Folie 21), **Skip-Gram/CBOW** (Folie 53/62), vortrainierte statt eigene Embeddings (Vorlesungsrat, Folie 77/78), **Eingabe schrumpft von 1000 auf 300 Neuronen** unabhängig von der Vokabulargröße (Folie 61), **Klassen als Summe ihrer Dokumentvektoren** (Folie 27–28, 36–37), **statische Embeddings kennen keine OOV-Wörter** (Folie 68; V3). Alpha aus Vorlesung 5, Folie 60 (V6).
- **Wortähnlichkeit** (`similarity`, `most_similar`), **Vektorrechnung / Analogien** (Folie 64/65), **OOV** (Folie 68), **Klassen-Mittelwerte und Kosinus** (Folie 28/37).
- Regel: In den Aufgaben stehen nur Daten aus unserem Datensatz. Folienbeispiele zeigen nur, welche Art von Prüfung sinnvoll ist.

### Durchgeführte Prüfungen

| Prüfung | Frage / Wieso nötig | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Projektstand | Part-5-Netz reproduziert (Val 0,4473 / Makro-F1 0,3159) | Splits, 7 Klassen, Netz übernehmen |
| V2 | Wie sieht das Embedding aus? | 3 Mio. Einträge × 300, unterscheidet Groß/Klein, nicht lemmatisiert | laden wie im Lab |
| V3 | Welche Tokens findet word2vec? | Part-4-Tokens (A, Lemma klein): 83,5 % der Vorkommen; Originalformen (B): 88,4 %; kein Dokument ohne Treffer; es fehlen vor allem Zahlen und Kürzel (`hca`, `fca`) | beide brauchbar, Wahl in V8 |
| V4 | Mittelwert oder Matrix? | Mittelwert: 300 Werte, etwa −0,3 bis +0,3 | **Mittelwert**, OOV überspringen; Matrix passt nicht in `MLPClassifier`; keine Skalierung |
| V5 | Läuft das Part-5-Netz unverändert? | mit alpha 1,0 nur `cited` (Makro-F1 0,090, alle Seeds) | **Nein**, alpha neu wählen |
| V6 | Welches alpha? | 0,0001: 0,260; 0,01: 0,259; 0,1: 0,251; 1,0: 0,090 | **alpha = 0,0001** (auch sklearn-Standard); `max_iter` 200, kein Early Stopping |
| V7 | Seed-Streuung | Val 0,259, Std 0,0119 (5 Seeds) | Schwelle für V8 |
| V8 | Token-Quelle | A 0,260, B 0,274 (Vorsprung 0,0147) | **Originalformen (B)**, knappste Entscheidung |

Grenzen: Nur 3 Seeds je Variante in V6/V8, die Unterschiede sind klein. Mit alpha 0,0001 endet das Training meist an `max_iter = 200`.

### Test-Ergebnis

| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Netz Binärvektoren (Part 5) | 0,406 | 0,293 | 0,270 | 0,277 |
| Netz word2vec (5 Seeds) | 0,383 ± 0,018 | 0,261 | 0,260 | 0,259 ± 0,013 |

- word2vec schlägt Naive Bayes, liegt aber 0,018 unter dem Part-5-Netz (Makro-F1-Differenz 0,277 − 0,259).
- Die Netze irren verschieden: 247 Beispiele löst nur word2vec, 351 nur Part 5. Train-Accuracy 0,97.

### Wortähnlichkeiten (Aufgabe 2)
*Court/Tribunal* 0,66, *applicant/application* 0,56, *case/evidence* 0,42. Singular/Plural-Rechnung: 5 von 6 Treffern auf Platz 1 (z. B. *cases − case + Tribunal → Tribunals*). OOV: Fundstellen-Kürzel (`NSWLR`, `ATPR`), Fallnamen (`GPEL`), britische Schreibweisen (`favour`, `offence`). Nachbarn von `most_similar` enthalten Plural, Tippfehler und fremde Rechtsgebiete.

### Manuelle Analyse
Der Mittelwert über ca. 100 Wörter verwischt die Bedeutung. Die Klassen-Mittelwerte sind fast identisch (Kosinus > 0,99): Embeddings erfassen das Thema, nicht die Zitierart. Fehlende Wörter sind Zahlen, Paragraphen, Fallnamen, also gerade die zitatspezifischen Teile.

### Bewusst nicht gemacht
- Keine Matrix-Eingabe, keine Skalierung, kein Early Stopping.
- Die Quellen nennen nur das vortrainierte Google-News-Modell, kein eigenes word2vec auf dem Datensatz.

---

## 7. Part 7: Topic Modeling mit LDA

Quelle: `Docs/Ue7_Erklaerung_TopicModeling.md`, `results/part7_decisions.json`. Grundlage: Vorlesung *7. Topic modeling*, Zusammenfassung *Topic Modeling und LDA*, Lab-Folie *Tasks for today*. Nur `case_text` als Daten.

### Aufgabe
LDA mit gensim (K = 15, 20 Durchläufe, `alpha="auto"`), pyLDAvis-Karte, Topics interpretieren und mit den 7 Klassen vergleichen, verschiedene K (7, 15, 30, je 3 Seeds). Unüberwacht: Anpassung auf Train, Val als Held-out, Test unbenutzt. Rauschpegel (5 Seeds): c_v 0,0226, Val-Bound 0,0102. Eine Variante ersetzt den Standard nur, wenn sie ihn um mehr als diesen Pegel schlägt.

### Vorlesungskonzepte an der Stelle
- Folienbezüge aus den Notebooks (Vorlesung 7, Folien 1–99): Topic-Wort-Verteilung je Topic (Folie 21) und Themenverteilung je Dokument (Folie 22) in Aufgabe 1; Dirichlet-Priors `alpha`/`eta` (Folie 36–38) und „die Ziele stehen im Konflikt“ (Folie 45) in V6; Variational Inference / online Training (Folie 65) in V5; Alternativen wie NMF (Folie 68–72) in V9; Kohärenz misst, was wir lesen (Folie 92) in V7; pyLDAvis/LDAvis (Folie 93) in V10 und Aufgabe 2; „ob ein Topic gut ist, lässt sich nicht an einer Zahl ablesen“ (Folie 85) in Aufgabe 3a.
- Weitere Begriffe: Kohärenzmaße c_v, c_npmi, u_mass, Held-out-Bound, Lift (p(w|Topic)/p(w), entspricht kleinem λ in pyLDAvis).

### Durchgeführte Prüfungen

| Prüfung | Frage / Wieso nötig | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Was steckt in den Tokens? | 11 % Nicht-Wörter, 10 % Tokens unter 3 Zeichen, 2 % Fundstellen-Kürzel (32 Kürzel, aus dem Datensatz abgeleitet) | Bereinigung prüfen |
| V2 | Rauschpegel | c_v ± 0,0226, Bound ± 0,0102 | Schwellen für alle Regeln |
| V3 | Welche Tokens? | c_v gleich (0,445 / 0,450 / 0,447), Rauschwörter in Top-10: 13,7 % / 6,7 % / 0 % | **C**: nur Buchstaben-Tokens ab 3 Zeichen, ohne Fundstellen-Kürzel |
| V4 | Wörterbuch-Filter | `no_above=0.3` 0,469 gegen 0,447, unter Rauschpegel; `no_below=5` ergibt NaN | `no_below=20`, `no_above=0.5` (5 307 Wörter) |
| V5 | Durchläufe | Bound −7,566 (1) bis −7,385 (20); 5 und 10 liegen mehr als den Rauschpegel zurück | `passes=20` |
| V6 | alpha, eta | kein Vorteil über dem Rauschpegel | `alpha="auto"`, `eta` symmetrisch |
| V7 | Welches Maß? | c_v steigt bis K=30, c_npmi Maximum bei K=15, u_mass und Bound bevorzugen kleine K | c_v Hauptmaß, andere als Gegenprobe |
| V8 | Welches K? | c_v: 0,354 (K=2) bis 0,492 (K=30), Rauschband K=15–30 | **K=15** (kleinstes im Band), Vergleich K=7 und K=30 |
| V9 | LDA oder NMF? | NMF 0,472, LDA 0,481 | LDA |
| V10 | Läuft pyLDAvis? | `pcoa` scheitert (komplexe Zahlen), `mmds` und `tsne` laufen | `mds="mmds"` |

### Ergebnisse (Haupt-Notebook)
- **15 Topics:** c_v 0,481 ± 0,020 (3 Seeds), Held-out-Bound −7,481. Gut lesbar: Insolvenz/Gesellschaftsrecht (c_v 0,66), Migration, Beweisprivileg, Native Title, Steuer. Schwach: Vertrags-/Gesetzesauslegung (0,35), gemischte Verfahrens-Topics.
- **Stabilität:** mittlerer Kosinus zugeordneter Topics zwischen Seeds 0,71–0,73, 8 von 15 Topics stabil.
- **Klassen:** NMI 0,007 (Train) und 0,021 (Val), gemischte Klassen 0,0016 und 0,013. Logistische Regression auf Themenanteilen: Makro-F1 0,154 gegen Mehrheitsklasse 0,090.
- **Verschiedene K:** c_v 0,437 / 0,481 / 0,492 für K=7/15/30, Held-out-Bound −7,368 / −7,481 / −7,615. Die Topics bei K=7 sind bei K=15 alle wiederzufinden, K=30 spaltet 10 der 15 weiter auf.

### Ergänzende Zahlen aus den Notebooks
- **Korpus (V1):** Train 13 306 Dokumente, 3,04 Mio. Tokens (Ø 228, Median 145, längstes 11 811). Unter den 30 häufigsten Tokens stehen Formalien (`v`, `s`, `j`, `no`, `pty`, `ltd`, `mr`, `clr`, `hca`, `fca`). Nach der Bereinigung: 5 307 Wörter, 2,18 Mio. Tokens (Ø 164), kein leeres Dokument. Wörterbuch ohne Bereinigung 6 522 Wörter.
- **V2:** c_v-Mittel 0,456 über 5 Seeds, einzelne Seeds 0,428 bis 0,476. u_mass streut um 0,044.
- **V4:** `no_below=5` gibt 12 366 Wörter, c_v nicht berechenbar (Ursache nicht untersucht). Übrige c_v: `nb50` 0,440, `na0.8` 0,440, Standard 0,447, `na0.3` 0,469.
- **V5:** c_v je Durchläufen 1/3/5/10/20: 0,397 / 0,436 / 0,447 / 0,456 / 0,465; Zeit von 10 auf 20 Durchläufe 110 → 175 s. Regel schließt 5 und 10 aus (Bound 0,039 bzw. 0,014 zurück, Schwelle 0,0102).
- **V6:** c_v symmetrisch 0,462, asymmetrisch 0,460, `auto` 0,465, `auto` mit `eta="auto"` 0,465. Topics je Dokument (Anteil über 0,1) in allen Varianten 2,6, Überlappung 0,03–0,036.
- **V7 (Signal-Rausch):** c_v 7,7, c_npmi 5,7, u_mass 15,7, Bound 47,9. u_mass von −1,09 (K=2) auf −1,84 (K=30), Bound maximal bei K=3 bis 5.
- **V8:** c_v K=2/3/5/7/10/15/20/30: 0,354 / 0,395 / 0,401 / 0,437 / 0,465 / 0,481 / 0,487 / 0,492. Zuwachs 15 → 30 nur +0,011.
- **V9:** NMF 18 s, LDA 246 s (5 Durchläufe, parallele Last). Beide ohne Rauschwörter. `pyLDAvis.gensim_models` erwartet ein `LdaModel`.
- **V10:** `mmds` 10 s, `tsne` 5 s, HTML 205 KB. Fehler bei `pcoa`: `complex128 is not JSON serializable`, Ursache nicht untersucht.
- **Haupt-Notebook:** Held-out-Bound −7,481 ± 0,002, Topic-Überlappung (Jaccard) 0,024. Größte Topics: Migration 16 % des Korpus, Kosten/Verfahrensermessen 13 %, Vertragsauslegung 10 %; Native Title und Steuer je 3 %. Topics lesbar nach c_v: Insolvenz 0,662, Migration 0,604, Beweisprivileg 0,573, Native Title 0,571, Steuer 0,566, Rechtsmittel 0,555, Marken/Patent 0,503. Schwach: Vertragsauslegung 0,35, gemischtes Strafzahlung-/Konkurs-Topic 0,40, Prozesswörter 0,41. Lift-Wörter sind teils Eigennamen (`dunstan`, `schweppes`, `yawuru`).
- **Klassenvergleich:** In jedem dominanten Topic ist `cited` die häufigste Klasse (41–51 % gegen 45 % im Korpus). Auffällig: `discussed` im Steuer-Topic 13 % gegen 5 % (326 Dokumente), `followed` im Beweisprivileg-Topic 13 % gegen 10 %, `referred to` in zwei Verfahrens-Topics 24–25 % gegen 18 %.
- **K-Vergleich:** u_mass −1,43 / −1,59 / −1,84 (K=7/15/30), Topic-Überlappung 0,044 / 0,024 / 0,020, Topics je Dokument 2,4 / 2,8 / 3,1, NMI (Seed 0) 0,004 / 0,007 / 0,009. K=7 liefert Verfahren 22 %, Migration 20 %, Steuer/öffentliches Recht 17 %, Wettbewerb/Marken 16 %, Vertrag/Gesellschaft 12 %, Beweis 9 %, Native Title 5 %.

### Bewusst nicht gemacht
- Neuronale Verfahren und BERTopic nicht ausprobiert. Kohärenz nur auf einer Stichprobe von 3 000 Dokumenten. Test-Menge nicht verwendet. Topic-Namen sind Deutung.

---

## 8. Was für unseren Datensatz insgesamt relevant ist

### Kernerkenntnisse
1. **Die Aufgabe ist schwer und die Eingaben tragen wenig Signal.** Das Label `case_outcome` sagt, *wie* ein Fall zitiert wird. Wortbasierte Merkmale bilden das Thema ab (Rechtsgebiet), nicht die Zitierrolle. Das zeigt sich in Part 4 (Top-Wörter in allen Klassen fast gleich), Part 6 (Klassen-Mittelwerte Kosinus > 0,99) und Part 7 (NMI 0,007 bzw. 0,021).
2. **Unbalanciert:** `cited` ca. 49 % in den Rohdaten (Part 2), Mehrheitsklassen-Accuracy 0,447 nach der Bereinigung (Part 4 bis 6). Deshalb zählt Makro-F1, die Accuracy allein täuscht.
3. **Datenqualität:** Duplikate und widersprüchliche Labels (Part 2, 4) müssen vor dem Split behandelt werden, sonst gibt es Leakage.
4. **Seltene Klassen** (`affirmed`, `approved`, `related`, je unter 0,5 %) lassen sich nicht lernen und wurden ab Part 4 weggelassen.
5. **Fundstellen-Kürzel, Zahlen und Fallnamen** sind für Vorverarbeitung und Embeddings ein wiederkehrendes Problem (Part 2 NER-Fehler, Part 6 OOV, Part 7 Rauschwörter 13,7 % → 0 %).
6. **Überanpassung** ist bei den Netzen stark (Train 0,97–0,999, Test ca. 0,38–0,43), auch mit Regularisierung.

### Vergleich der Klassifikatoren (Test, 7 Klassen)

| Modell | Accuracy | Makro-F1 |
|---|---|---|
| immer `cited` | 0,447 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,223 |
| Netz 128/64/128, Binärvektoren (Part 5) | 0,406 | 0,277 |
| Netz 128/64, Binärvektoren (Part 5) | 0,433 | 0,295 |
| Netz 128/64/128, word2vec-Mittel (Part 6) | 0,383 | 0,259 |
| LDA-Themenanteile + logistische Regression (Part 7, Val) | – | 0,154 (Mehrheitsklasse 0,090) |

Hinweis: Part 7 steht auf der Validierungsmenge, die anderen Zeilen auf Test. Die Zahlen sind daher nicht direkt vergleichbar. Netzwerkzahlen sind Mittel über 5 Seeds, die Streuung (ca. 0,01–0,02) ist ähnlich groß wie viele Unterschiede.

### Zusammenhänge zwischen den Parts
- **Daten und Tokens:** Part 2 liefert `filter_text` und `preprocess_series`; Part 3, 4, 6 und 7 bauen darauf auf. Part 4 nutzt Lemma, klein, ohne Stoppwörter als Basis. Part 3 nutzt bewusst Vollformen, Part 6 B Originalformen, Part 7 C bereinigt die Part-4-Tokens weiter.
- **Splits und Klassen:** Der 80/10/10-Split (Seed 42) und die 7 Klassen aus Part 4 gelten unverändert in Part 5, 6 und 7 (V1-Prüfungen reproduzieren Part 4 bzw. 5 zuerst).
- **Wortlisten:** global (Part 4), pro Klasse (Part 5 und 6, `per_class_top_words`).
- **Regularisierung:** alpha 1,0 hilft mit Binärvektoren (Part 5), zerstört das Netz mit word2vec (Part 6, alpha 0,0001). Eine Entscheidung ist also nicht von der Eingabe losgelöst.
- **Methodik:** Part 5 bis 7 verwenden dieselbe Regel: Seed-Rauschpegel messen, nur größere Unterschiede werden Entscheidungen.
- **Aussage der Reihe:** Bessere Repräsentationen (Binär → word2vec) und unüberwachte Themen verbessern die Klassifikation kaum. Part 7 und Part 6 selbst deuten darauf hin, dass das Problem im Label liegt, nicht in der Modellkomplexität (Interpretation der Docs, kein separat getesteter Beleg).

### Praktische Empfehlungen, die sich aus den Quellen ergeben
- Für die Klassifikation: Makro-F1 melden, Seeds mitteln, Testmenge nur am Ende.
- Für Exploration und Suche: LDA mit K=7 (Überblick) oder K=15 (Standard), Topic-Karten in `results/Part7_pyLDAvis_K*.html`.
- Nicht zur Vorhersage der Zitierrolle (so ausdrücklich in Part 7).

---

## 9. Gemeinsame Arbeitsregeln und Technik

- **Nur eigene Daten:** Beispiele aus Folien werden nie als Daten in den Lab-Notebooks verwendet (ab Part 6 explizit festgehalten).
- **Entscheidungen** liegen in `results/partN_decisions.json`; das Haupt-Notebook liest die Datei, die das Vorab-Notebook schreibt (Part 5, 6, 7). Reihenfolge: erst Vorab-, dann Haupt-Notebook.
- **Laufzeiten (laut Docs):** Part 6 Vorab ca. 2,5 h, Haupt ca. 45 min; Part 7 Vorab ca. 1 h, Haupt ca. 15 min.
- **Neue Abhängigkeiten:** scikit-learn (Part 5), gensim (Part 6, Embedding 1,6 GB, ca. 3,6 GB Arbeitsspeicher), pyldavis (Part 7), jeweils in `environment.yml` und `pyproject.toml`.
- **Windows-Hinweis:** MATLAB im PATH stört die MKL-Bibliothek der conda-Umgebung (Absturz bei der ersten Matrixmultiplikation). Außerhalb von PyCharm die conda-Umgebung aktivieren und MATLAB aus dem PATH nehmen.
- **Daten** liegen unter `data/legal-text-classification/` und sind nicht im Repo.
- **Unit-Tests in `tests/`** (nur Namen gelesen, nicht ausgeführt): `test_loading.py` (`filter_text` als Series und mit Label, `describe_dataset`, lokales Laden); `test_preprocessing.py` (Standard lemmatisiert, klein und behält Negation; alles aus = reine Tokenisierung; Zahlen entfernen und Stemming; `lemmatize` und `stem` schließen sich aus; Series gleich Einzelaufruf mit Index; Paragraphenverweis `12(b)` bleibt zusammen); `test_classification.py` (Binärmatrix und OOV, Top-Wörter nach Häufigkeit, Naive-Bayes-Vorlesungsbeispiel, Makro/Mikro-Auswertung); `test_embeddings.py` (Dokumentvektor als Mittelwert, OOV übersprungen, leeres Dokument gleich Nullvektor; Pro-Klasse-Wortliste im Wechsel); `test_topics.py` (Fundstellen-Kürzel nur über Schwelle, Token-Varianten, Korpusaufbau mit Wörterbuch-Wiederverwendung, LDA trennt zwei Wortgruppen und Dokumentzeilen summieren zu 1). Zu Part 3 gibt es keinen Test.

---

## 10. Offene Punkte und Inkonsistenzen

- **Duplikat-Zahlen (geklärt, kein Widerspruch):** Part 4 (Zelle P2) zählt nach dem Entfernen der NaN-Zeilen: 24 809 Texte, davon 6 889 Duplikate, also 24 809 − 6 889 = 17 920 eindeutige Texte. Part 2 nennt 7 064 (`describe_dataset`, vor dem NaN-Entfernen). Die Differenz 7 064 − 6 889 = 175 entspricht den 176 NaN-Zeilen, von denen 175 als Duplikat „des“ NaN-Werts zählen. Das ist meine Rechnung, das Part-2-Notebook sagt es nicht ausdrücklich. Die 17 920 eindeutigen Texte stimmen in beiden Parts überein. Part 4 entfernt zusätzlich die 1 014 Texte mit mehr als einem Label (Part 2 nannte „rund 1 000“): 17 920 − 1 014 = 16 906.
- **Part 3** hat kein Docs-Dokument und keinen Vorab-Teil. Der `nltk.lm`-Vergleich ist offen, im Notebook fehlt er.
- **Folienbezug** fehlt für Part 2 und 3 (keine Foliensätze im Repo oder in den Uploads).
- **PDF-Folien** der Parts 4 bis 7 liegen als Uploads vor, wurden aber nicht selbst gelesen. Die genannten Foliennummern stammen aus den Notebook-Texten und wurden nicht gegen die PDFs geprüft.
- **Part-7-Vergleich zu den Klassifikatoren** nutzt Val statt Test (siehe Tabelle in Abschnitt 8).
- **Randwerte:** Part 5 alpha = 1,0 liegt am Rand des geprüften Bereichs; Part 6 V8 (Vorsprung 0,0147 bei Rauschen 0,0119) und Part 5 V9 sind knappe Entscheidungen.
