# Playbook: Part 2 – Data loading (Legal-Text-Classification-Dataset)

Schritt-für-Schritt-Ablauf für die Aufgaben von Part 2, bearbeitet in `Start.ipynb`.
Datensatz: [amohankumar/legal-text-classification-dataset](https://www.kaggle.com/datasets/amohankumar/legal-text-classification-dataset) (Kaggle).

## Aufgaben und Abschnitte

| Aufgabe | Abschnitt | Status |
|---|---|---|
| Install pandas, NLTK, SpaCy | 1 | offen |
| Load your dataset into a notebook with pandas and explore it | 2, 3 | offen |
| Calculate statistics on your data with pandas | 4 | offen |
| Filter it down to text only | 5 | offen |
| Write re-usable loading and filtering functions | 6 | offen |

## 1. Installation

Das Repo bringt pandas, NLTK und spaCy schon mit (`environment.yml`, `pyproject.toml`).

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

## Ausblick (spätere Parts, falls Klassifikation folgt)

Tokenisierung, Stopwörter, Lemmatisierung (spaCy), Train/Test-Split mit `stratify`, TF-IDF-Baseline, weitere Modelle, Evaluation (Macro-F1, Confusion Matrix). Das braucht zusätzlich `scikit-learn`.
