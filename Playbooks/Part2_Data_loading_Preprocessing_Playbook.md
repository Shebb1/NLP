# Playbook: Part 2 – Data loading und Preprocessing (Legal-Text-Classification-Dataset)

Schritt-für-Schritt-Ablauf für die Aufgaben von Part 2 (Data loading, Preprocessing), bearbeitet im Notebook `../results/Part2_Data_loading_Preprocessing.ipynb` (Gerüst mit Code- und Ergebniszellen).
Datensatz: [amohankumar/legal-text-classification-dataset](https://www.kaggle.com/datasets/amohankumar/legal-text-classification-dataset) (Kaggle).

## Aufgaben und Abschnitte

| Aufgabe | Abschnitt | Status |
|---|---|---|
| Install pandas, NLTK, SpaCy | 1 | erledigt |
| Load your dataset into a notebook with pandas and explore it | 2, 3 | erledigt |
| Calculate statistics on your data with pandas | 4 | erledigt (ohne Diagramme und Vokabular-Statistik in Abschnitt 4) |
| Filter it down to text only | 5 | erledigt |
| Write re-usable loading and filtering functions | 6 | erledigt |
| Recap the preprocessing methods from the lecture | 7 | erledigt |
| Look for them in NLTK/SpaCy and apply them step by step | 8 | erledigt |
| Consider how the order affects results | 9 | erledigt |
| Analyze results; where useful, where detrimental | 10 | erledigt |
| Write a preprocessing method to re-use in future labs | 11 | erledigt |

## 1. Installation

Das Repo bringt pandas, NLTK und spaCy schon mit (`../environment.yml`, `pyproject.toml`).

```
conda env create -f environment.yml      # oder: conda env update -f environment.yml --prune
conda activate nlp
pip install "kagglehub[pandas-datasets]"  # für den Download; danach in environment.yml/pyproject.toml ergänzen
mkdir data models
```

In der ersten Notebook-Zelle prüfen:

```python
import pandas as pd, nltk, spacy
print(pd.__version__, nltk.__version__, spacy.__version__)
spacy.load("en_core_web_sm")          # englisches Modell vorhanden?
nltk.download("punkt_tab"); nltk.download("stopwords")
```

Kaggle-Zugang: Der Datensatz ist öffentlich. Falls kagglehub nach Zugangsdaten fragt, `KAGGLE_USERNAME`/`KAGGLE_KEY` setzen oder `kagglehub.login()` nutzen. Keine Zugangsdaten committen.

## 2. Datensatz laden

```python
import kagglehub, pathlib
path = pathlib.Path(kagglehub.dataset_download("amohankumar/legal-text-classification-dataset"))
print(path, [p.name for p in path.iterdir()])   # Dateinamen ablesen
df = pd.read_csv(path / "<datei>.csv")           # Dateiname einsetzen; bei Fehlern encoding="latin-1" probieren
```

Alternative: `kagglehub.load_dataset(KaggleDatasetAdapter.PANDAS, "amohankumar/legal-text-classification-dataset", "<datei>.csv")`.
Offen, beim ersten Lauf zu prüfen: Dateiname(n), Spaltennamen (Text vs. Label vs. IDs), Encoding.

## 3. Erste Exploration

- `df.head()`, `df.sample(5)`, `df.shape`, `df.dtypes`, `df.info()`
- `df.isna().sum()`, `df.duplicated().sum()`
- Pro Spalte: Rolle bestimmen (Text, Label, Metadaten). Ein paar Texte komplett lesen.

## 4. Statistiken (was ist interessant?)

- Fehlende Werte und Duplikate (ganze Zeilen und nur im Text).
- Label-Verteilung: `value_counts()`, `normalize=True`, Balkendiagramm; Klassenungleichgewicht benennen.
- Textlänge in Zeichen und Wörtern: `describe()`, Histogramm, Boxplot pro Label (`groupby`).
- Extreme: kürzeste und längste Texte, leere oder fast leere Texte.
- Vokabular: Anzahl unterschiedlicher Wörter (`str.split`), häufigste Wörter, Anteil Stopwörter.
- Auffälligkeiten (Sonderzeichen, Zeilenumbrüche, Nummern, Großschreibung) festhalten; sie bestimmen später das Preprocessing.

## 5. Auf Text reduzieren

- Nur die Text-Spalte behalten (plus Label, falls später klassifiziert wird, getrennt halten): `texts = df["<textspalte>"]`.
- Typ erzwingen: `astype("string")`, `dropna()`, leere Strings (`str.strip() == ""`) entfernen, optional Duplikate entfernen.
- Vorher/nachher Zeilenzahl ausgeben, damit nachvollziehbar bleibt, was entfernt wurde.

## 6. Wiederverwendbare Funktionen

Funktionen mit Docstring, ohne versteckte globale Variablen, zuerst im Notebook, danach optional nach `src/nlp_utils.py` auslagern (`from nlp_utils import ...`).

```python
def load_dataset(file_name: str, dataset: str = "amohankumar/legal-text-classification-dataset", **read_kwargs) -> pd.DataFrame:
    """Lädt den Kaggle-Datensatz (gecacht durch kagglehub) als DataFrame."""

def describe_dataset(df, text_col, label_col=None) -> None:
    """Gibt Shape, NaN, Duplikate, Label-Verteilung und Textlängen-Statistik aus."""

def filter_text(df, text_col, drop_duplicates=True, min_chars=1) -> pd.Series:
    """Gibt nur die bereinigte Textspalte zurück (kein NaN, keine leeren Texte)."""
```

Kurz testen (z. B. `assert filter_text(df, col).notna().all()`) und mit Restart & Run All prüfen, dass das Notebook von oben nach unten läuft.

## 7. Preprocessing: Methoden aus der Vorlesung zusammenfassen

Die Vorlesungsfolien sind nicht im Repo; die Liste unten ist ein Standardkatalog und muss gegen die Folien abgeglichen werden. Je Methode in einer Markdown-Zelle notieren: Ziel, Funktionsweise, Beispiel.

Typisch: Kleinschreibung, Entfernen von Satzzeichen/Zahlen/Sonderzeichen, Whitespace-Normalisierung, Tokenisierung (Wort/Satz), Stopwort-Entfernung, Stemming, Lemmatisierung, ggf. POS-Tagging und Named Entities als Filter.

## 8. Methoden in NLTK/spaCy finden und Schritt für Schritt anwenden

| Methode | NLTK | spaCy |
|---|---|---|
| Tokenisierung | `word_tokenize`, `sent_tokenize` | `nlp(text)` (Tokens), `doc.sents` |
| Stopwörter | `stopwords.words("english")` | `token.is_stop` |
| Satzzeichen/Zahlen | `str.isalpha`, Regex | `token.is_punct`, `token.like_num`, `token.is_alpha` |
| Stemming | `PorterStemmer`, `SnowballStemmer` | (nicht vorhanden) |
| Lemmatisierung | `WordNetLemmatizer` (braucht `wordnet`) | `token.lemma_` |
| POS / NER | `pos_tag` | `token.pos_`, `doc.ents` |

Vorgehen: eine kleine Stichprobe (z. B. 5 Texte) wählen und die Schritte einzeln anwenden. Nach jedem Schritt Beispieltext, Tokenzahl und Vokabulargröße über den ganzen Datensatz ausgeben (Tabelle "Schritt → Tokens → Vokabular"). `nlp.pipe(texts, disable=["parser", "ner"])` beschleunigt spaCy auf dem ganzen Datensatz.

## 9. Reihenfolge testen

Mindestens zwei Reihenfolgen vergleichen und die Unterschiede an konkreten Texten zeigen:

- Kleinschreibung vor/nach Tokenisierung und NER/POS (Großschreibung hilft Eigennamen und Satzanfängen).
- Satzzeichen entfernen vor Tokenisierung zerstört Satzgrenzen und Kürzel (`U.S.`, `Art. 5`, `§`).
- Stopwörter vor/nach Lemmatisierung (Formen wie `was`, `has` werden erst durch Lemma zu `be`, `have`).
- Stemming vs. Lemmatisierung (gleiches Ergebnis nicht garantiert, z. B. `studies` → `studi` / `study`).
- Zahlen und Paragraphen entfernen, bevor Muster wie `Section 12(b)` erkannt wurden.

## 10. Ergebnisse analysieren: nützlich oder schädlich?

Pro Methode kurz begründen, mit Beispielen aus dem Datensatz:

- Vorher/nachher: Tokenzahl, Vokabulargröße, häufigste Wörter, Textlängen.
- Nützlich: kleineres Vokabular und weniger Rauschen für Bag-of-Words/TF-IDF, Themenanalyse.
- Schädlich: Stopwort-Entfernung bei Negation (`not`, `no`), Satzzeichen/Zahlen entfernen bei juristischen Verweisen, Stemming bei Lesbarkeit, Kleinschreibung bei Eigennamen/Abkürzungen; bei Transformer-Modellen meist gar nicht vorverarbeiten.
- Fazit als kurze Tabelle "Methode | nützlich für | schädlich für".

## 11. Wiederverwendbare Preprocessing-Funktion

```python
def preprocess(text: str, *, lower=True, remove_punct=True, remove_numbers=False,
               remove_stopwords=True, lemmatize=True, nlp=None) -> list[str]:
    """Konfigurierbare Pipeline; feste, dokumentierte Reihenfolge; gibt Tokens zurück."""

def preprocess_series(texts: pd.Series, **kwargs) -> pd.Series:
    """Wendet preprocess effizient (nlp.pipe) auf eine Textspalte an."""
```

Optionen als Parameter statt hartkodiert, spaCy-Modell nur einmal laden, Docstring mit Reihenfolge, ein paar Tests (`assert`), und nach `src/nlp_utils.py` auslagern, damit künftige Labs es importieren können.

## Ausblick (spätere Parts, falls Klassifikation folgt)

Tokenisierung, Stopwörter, Lemmatisierung (spaCy), Train/Test-Split mit `stratify`, TF-IDF-Baseline, weitere Modelle, Evaluation (Macro-F1, Confusion Matrix). Das braucht zusätzlich `scikit-learn`.

## Ablage von Ergebnis-Notebooks

Notebooks mit Ergebnissen (ausgeführte Zellen, Ausgaben, Interpretationen) gehören künftig in den Ordner `../results`. `Start.ipynb` und Beispiel-Notebooks (`sample.ipynb`) bleiben im Projektstamm. Notebooks in `results/` laufen mit `results/` als Arbeitsverzeichnis: Datenpfade daher als `../data/...` angeben und die Projektwurzel für `nlp_utils` über `sys.path.insert(0, "..")` einbinden (oder einmalig `pip install -e .`).
