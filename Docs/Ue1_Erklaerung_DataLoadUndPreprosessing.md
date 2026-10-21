# Part 2 erklärt: Data loading & Preprocessing

Notebook: `results/Part2_Data_loading_Preprocessing.ipynb` · Hilfsfunktionen: `nlp_utils/loading.py`, `nlp_utils/preprocessing.py`
Datensatz: Kaggle *legal-text-classification-dataset* (australische Gerichtsurteile, die andere Fälle zitieren).

> Hinweis: Die Zahlen stammen aus den „Ergebnis“-Markdown-Zellen des Notebooks.

---

## Teil A: Data loading

### A1. pandas, NLTK, spaCy installieren (Abschnitt 1, Zelle 2)
- Installation über `environment.yml` / `pyproject.toml`; im Notebook nur Import und Versionsausgabe.
- `nltk.download("punkt_tab" | "stopwords" | "wordnet")` lädt Tokenizer-Modell, Stoppwortliste und WordNet (für den Lemmatizer).
- `spacy.load("en_core_web_sm")` lädt das kleine englische spaCy-Modell (Tokenizer, POS, Lemma, NER).
- **Warum:** NLTK und spaCy brauchen diese Zusatzdaten, sonst schlagen `word_tokenize`, `stopwords` usw. fehl.

### A2. Datensatz mit pandas laden und erkunden (Abschnitte 2–3, Zellen 4–7)
- `list_files()` zeigt die Dateien im Datensatzordner; `load_dataset("legal_text_classification.csv")` ist ein Wrapper um `pd.read_csv`. Ist `data_dir=None`, wird über `kagglehub` heruntergeladen.
- Erkunden mit `df.shape`, `df.info()`, `df.isna().sum()`, `df.duplicated().sum()`, `df.sample(5)`.
- **Ergebnisse:**
  - 24 985 Zeilen, 4 Spalten: `case_id`, `case_outcome` (Label, 10 Klassen), `case_title`, `case_text`.
  - Nur `case_text` hat Lücken: 176 NaN (ca. 0,7 %).
  - Ganze Zeilen sind nie doppelt, aber 7 064 Texte kommen mehrfach vor. Ohne NaN und Duplikate bleiben 17 920 eindeutige Texte.
  - Rund 1 000 dieser Texte haben verschiedene Labels. Das ist Label-Rauschen, und bei einem späteren Train/Test-Split droht Leakage.

### A3. Statistiken berechnen (Abschnitt 4, Zellen 9–12)
- `value_counts(normalize=True)` liefert die Label-Anteile.
- Neue Spalten `n_chars = str.len()` und `n_words = str.split().str.len()`, dazu `describe()` und `groupby(label)["n_words"].describe()`.
- `describe_dataset()` (aus nlp_utils) bündelt das. Dazu kommen Plots (Balken, Histogramm, Boxplot) und ein Vokabularzähler mit `collections.Counter`.
- **Ergebnisse und warum sie interessant sind:**
  - Stark unbalanciert: `cited` 49 %, `referred to` 17,5 %, `applied`/`followed` je ca. 9–10 %, `related`/`affirmed`/`approved` je < 0,5 % (ca. 110 Beispiele). Ein Modell, das immer „cited“ sagt, hätte schon 49 % Accuracy. Deshalb später Macro-F1 und stratifizierter Split.
  - Länge rechtsschief: Median 244 Wörter, Mittelwert 455, Maximum 22 466 Wörter (133 561 Zeichen). 249 Texte haben über 20 000 Zeichen. Die Ausreißer sollte man kürzen.
  - Pro Label sind die Mediane ähnlich, `discussed`/`considered`/`applied` etwas länger (416/342/329 gegen ca. 215). Die Länge ist also nur ein schwaches Signal.
  - Vokabular: 11,3 Mio. Tokens, 135 504 verschiedene Wörter, 35 % davon kommen nur einmal vor (Namen, Zahlen, Aktenzeichen). Die häufigsten Wörter sind `the`, `of`, `to`.
  - Es gibt keine leeren Texte; der kürzeste hat 17 Wörter.

### A4. Auf Text reduzieren (Abschnitt 5, Zelle 14)
- `filter_text(df, "case_text")`: `dropna()`, dann `str.strip()`, dann Mindestlänge (`min_chars`), dann `drop_duplicates()`. Ergebnis ist eine Series mit dem Originalindex, man kann also zu `df` zurückspringen.
- Optional `label_col=...` gibt Text und Label gemeinsam zurück.
- Ergebnis: 24 985 → 17 920 Texte; `assert` prüft, dass keine NaN übrig sind.

### A5. Wiederverwendbare Lade- und Filterfunktionen (Abschnitt 6)
- Liegen in `nlp_utils/loading.py`: `list_files`, `load_dataset`, `describe_dataset`, `filter_text`. Eine Hilfsfunktion `_data_path` entscheidet zwischen lokalem Ordner und kagglehub.
- **Warum ausgelagert:** In späteren Labs reicht `from nlp_utils import load_dataset, filter_text`, man muss nichts kopieren.

---

## Teil B: Preprocessing

### B1. Methoden aus der Vorlesung (Abschnitt 7, Zelle 15)
Die Tabelle listet: Whitespace-Normalisierung, Tokenisierung, Kleinschreibung, Satzzeichen- und Zahlenentfernung, Stoppwörter, Stemming, Lemmatisierung, POS/NER, jeweils mit Ziel, Funktionsweise und Beispiel (z. B. `appellants → appel` beim Stemming, `was → be` beim Lemma).

### B2. In NLTK/spaCy finden und Schritt für Schritt anwenden (Abschnitt 8, Zellen 17–22)
- Zufallsstichprobe von 1 000 Texten (`sample(random_state=42)`), weil spaCy auf allen Texten zu langsam wäre.
- **NLTK-Pipeline (Zelle 18):** ein Dict `STEPS`, in dem jeder Schritt auf dem vorigen aufbaut: `word_tokenize`, `lower`, Satzzeichen weg (`isalnum`), Zahlen weg (`isdigit`), Stoppwörter weg (`stopwords.words("english")`). Danach wahlweise `PorterStemmer` oder `WordNetLemmatizer`. Für jeden Schritt werden Tokens und Vokabular gezählt.
- **spaCy (Zelle 20):** Token-Attribute `is_punct`, `is_space`, `like_num`, `is_stop`, `lemma_`, mit `nlp.pipe` im Batch und abgeschaltetem Parser/NER für mehr Tempo.
- **POS/NER (Zelle 21):** `t.pos_` und `doc.ents` am Beispieltext.
- **Ergebnisse (1 000 Texte):**

| Schritt | Tokens | Vokabular |
|---|---|---|
| roh | 549 143 | 20 124 |
| lower | – | 18 132 |
| ohne Satzzeichen | 476 547 (−13 %) | 18 098 |
| ohne Zahlen | 447 792 | 14 385 (−21 %) |
| ohne Stoppwörter | 233 639 (−48 %) | 14 256 |
| Porter-Stem | – | 9 844 |
| WordNet-Lemma | – | 13 003 |
| spaCy + Lemma | 217 185 | 12 780 |

  Was man daran sieht: Stoppwörter halbieren die Tokenzahl, ändern das Vokabular aber kaum, weil es nur ca. 130 Typen sind. Zahlen sind viele seltene Typen. Stemming verkleinert das Vokabular am stärksten. WordNet behandelt ohne POS-Angabe alles als Nomen und ist deshalb schwächer als spaCy. NER-Fehler: `AC`/`ALR` werden als ORG erkannt, `LJ` als PERSON, weil das Modell auf Nachrichten trainiert ist und juristische Zitierkürzel nicht kennt.

### B3. Wie die Reihenfolge das Ergebnis beeinflusst (Abschnitt 9, Zellen 24–28)
Fünf Experimente:
- **(a) Satzzeichen vor oder nach der Tokenisierung:** Vorher entfernt wird `U.S.` zu `us`, `s. 12(b)` zu `12b`, und aus 2 Sätzen wird 1.
- **(b) Kleinschreibung vor NER/POS:** `Court` verliert das Label ORG (2 statt 3 Entitäten), `Commonwealth` wird NOUN statt PROPN.
- **(c) Stoppwörter vor oder nach dem Lemma:** Nach dem Lemma geprüft fallen 2 632 Tokens mehr weg (214 422 gegen 211 790), z. B. `said` → `say`.
- **(d) Stemming vs. Lemma:** Stemming liefert unlesbare Stämme wie `studi` und `appel` und macht aus `authority` den Stamm `author`.
- **(e) Zahlen vor der Mustererkennung entfernen:** Paragraphenverweise pro Text fallen von 2,1 auf 0,0.
- **Folgerung:** erst auf dem Originaltext tokenisieren, dann filtern, dann normalisieren, ganz am Ende kleinschreiben.

### B4. Analyse: wo nützlich, wo schädlich (Abschnitt 10, Zelle 29)
Kurz: Whitespace-Normalisierung hilft immer. Kleinschreibung, Satzzeichen- und Zahlenentfernung helfen bei Bag-of-Words/TF-IDF, schaden aber bei NER, Abkürzungen und Zitaten (`[2001] FCA 12`). Stoppwörter zu entfernen hilft TF-IDF, schadet aber bei Negationen (`not entitled`), deshalb bleiben die erhalten. Stemming ist schnell, aber unlesbar. Lemmatisierung ist lesbar, aber langsam. Transformer-Modelle (BERT) bekommen den Rohtext und nur eine Whitespace-Normalisierung.

### B5. Wiederverwendbare Preprocessing-Methode (Abschnitt 11, Zellen 31–32)
- `nlp_utils/preprocessing.py`:
  - `preprocess(text, lower, remove_punct, remove_numbers, remove_stopwords, keep_negations, lemmatize, stem, min_len)` gibt eine Tokenliste zurück.
  - `preprocess_series(...)` macht dasselbe schnell für viele Texte über `nlp.pipe`.
  - `vocab_stats(...)` zählt Tokens und Vokabular.
- Die Reihenfolge ist fest und folgt aus B3: Whitespace → spaCy-Tokenisierung → Filter (Stoppwörter über das Lemma, `NEGATIONS` bleiben) → Lemma bzw. Snowball-Stamm → lower. Sonderfall: `12(b` + `)` wird wieder zu `12(b)` zusammengesetzt. `lemmatize` und `stem` gleichzeitig führt zu einem `ValueError`. Dazu gibt es Tests in `tests/test_preprocessing.py`.
- **Ergebnisse (200 Texte):** nur Tokenisierung 105 148 Tokens / 8 309 Typen; Standard 47 272 / 6 222; ohne Zahlen 41 653 / 5 000; Stemming 47 272 / 5 376.

---
**Kernaussage zum Erklären:** Der Datensatz ist unbalanciert, voller Duplikate und hat sehr lange Texte. Preprocessing verkleinert das Vokabular stark, aber jede Methode zerstört auch Information. Deshalb wurde die Reihenfolge empirisch begründet und in eine konfigurierbare Funktion gegossen.

---

## Anhang: Was machen pandas, NLTK und spaCy, und warum installieren?

- **pandas:** Bibliothek für Tabellen (DataFrames). Damit wird die CSV geladen (`pd.read_csv`), NaN und Duplikate werden gefunden, Statistiken berechnet (`value_counts`, `describe`) und die Daten auf die Textspalte gefiltert. Grundlage für den ganzen Teil Data loading.
- **NLTK:** klassische NLP-Bibliothek mit einzelnen Werkzeugen: Tokenizer (`word_tokenize`, `sent_tokenize`), englische Stoppwortliste, Porter- und Snowball-Stemmer, WordNet-Lemmatizer. Damit wurden die Preprocessing-Schritte einzeln ausgeführt und verglichen.
- **spaCy:** moderne NLP-Bibliothek mit trainiertem Sprachmodell (`en_core_web_sm`). Ein Aufruf `nlp(text)` liefert Tokens, Lemmata, Wortarten (POS), Eigennamen (NER) und Merkmale wie `is_stop` oder `like_num`. Die Lemmatisierung ist genauer als bei NLTK, weil spaCy die Wortart berücksichtigt (`was` → `be`). Deshalb basiert `preprocess()` auf spaCy.

**Warum installieren:** Keine der drei gehört zur Standardbibliothek von Python. Außerdem brauchen sie Zusatzdaten: NLTK die Pakete `punkt_tab`, `stopwords` und `wordnet` (über `nltk.download`), spaCy das Modell `en_core_web_sm`. Fehlt etwas, bricht das Notebook in den ersten Zellen ab.
