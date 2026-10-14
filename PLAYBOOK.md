# Playbook: Textklassifikation mit dem Legal-Text-Dataset

Schritt-für-Schritt-Ablauf für die Modul-Aufgaben in `Start.ipynb`.
Datensatz: [amohankumar/legal-text-classification-dataset](https://www.kaggle.com/datasets/amohankumar/legal-text-classification-dataset) (Kaggle).

> **Hinweis:** Im Repo stehen keine konkreten Aufgabenstellungen (nur leere `Start.ipynb` und `sample.ipynb`).
> Dieses Playbook ist daher ein generischer Ablauf für NLP-Textklassifikation. Sobald die Aufgaben vorliegen,
> unter "Aufgabenmapping" eintragen, welcher Schritt welche Aufgabe abdeckt.

## 0. Setup

1. Umgebung wie in `README.md`: `conda env create -f environment.yml && conda activate nlp`, dann `mkdir data models`.
2. Zusätzliche Pakete (nicht in `environment.yml`): `pip install "kagglehub[pandas-datasets]" scikit-learn`
   (für Embeddings/Transformer optional `sentence-transformers` oder `transformers torch`). Danach `environment.yml`/`pyproject.toml` ergänzen.
3. NLTK-Daten: `nltk.download("punkt_tab")`, `nltk.download("stopwords")`.
4. Kaggle-Zugang: Der Datensatz ist öffentlich; kagglehub braucht je nach Version evtl. `KAGGLE_USERNAME`/`KAGGLE_KEY` oder `kaggle login`. Keine Zugangsdaten ins Repo committen.

## 1. Daten laden

```python
import kagglehub, pandas as pd, pathlib
path = kagglehub.dataset_download("amohankumar/legal-text-classification-dataset")
print(path, list(pathlib.Path(path).iterdir()))   # Dateinamen prüfen
df = pd.read_csv(pathlib.Path(path) / "<datei>.csv")  # Dateiname aus der Ausgabe einsetzen
df.head()
```

Alternativ `kagglehub.load_dataset(KaggleDatasetAdapter.PANDAS, "amohankumar/legal-text-classification-dataset", "<datei>.csv")`.
Daten landen im kagglehub-Cache; Kopien nur nach `data/` (ist in `.gitignore`).
**Offen, beim ersten Lauf prüfen:** Dateiname, Spaltennamen (Text- und Label-Spalte), Encoding.

## 2. Explorative Datenanalyse (EDA)

- `df.shape`, `df.info()`, `df.isna().sum()`, Duplikate (`df.duplicated().sum()`).
- Klassenverteilung (`value_counts`, Balkendiagramm) und Klassenungleichgewicht bewerten.
- Textlängen (Zeichen/Wörter) pro Klasse, Histogramm/Boxplot.
- Häufigste Wörter/Bigramme pro Klasse; je Klasse 3 Beispieltexte lesen.
- Auffälligkeiten dokumentieren (Leerstrings, Sonderzeichen, extrem lange Texte).

## 3. Preprocessing

- Bereinigen: NaN/Duplikate entfernen, Whitespace normalisieren, Kleinschreibung.
- Tokenisierung, Stopwörter (NLTK), Lemmatisierung (spaCy `en_core_web_sm`, Daten sind englisch).
- Als Funktion kapseln und auf eine neue Spalte `text_clean` anwenden. Rohtext behalten, um Varianten (mit/ohne Stopwörter) zu vergleichen.
- Split **vor** dem Fitten von Vektorisierern: `train_test_split(..., stratify=y, random_state=42)`, ggf. zusätzlich Validation-Set.

## 4. Baseline

- `DummyClassifier(strategy="most_frequent")` als Untergrenze.
- TF-IDF (`TfidfVectorizer`, uni-/bigramme) + Logistic Regression oder Naive Bayes in einer `Pipeline`.
- Metriken: Accuracy, Macro-F1, Precision/Recall pro Klasse, Confusion Matrix.

## 5. Weitere Modelle

- Lineare Modelle: LinearSVC, Logistic Regression (Hyperparameter per `GridSearchCV`/Cross-Validation).
- Baumbasiert: Random Forest (auf TF-IDF, ggf. mit `max_features`).
- Optional: Sentence-Embeddings (z. B. `all-MiniLM-L6-v2`) + Logistic Regression; Fine-Tuning eines kleinen Transformers (z. B. `distilbert-base-uncased`, `legal-bert`) falls Rechenzeit vorhanden.
- Bei Klassenungleichgewicht: `class_weight="balanced"` oder Resampling, Macro-F1 als Leitmetrik.

## 6. Evaluation und Fehleranalyse

- Alle Modelle auf demselben Testset vergleichen (Tabelle: Modell, Accuracy, Macro-F1, Trainingszeit).
- Confusion Matrix des besten Modells; häufig verwechselte Klassen benennen.
- 10–20 Fehlklassifikationen manuell lesen, Ursachen notieren (mehrdeutige Texte, Label-Rauschen, Länge).
- Wichtigste Features pro Klasse (Koeffizienten) für Interpretierbarkeit.
- Testset nur einmal am Ende für die finale Bewertung benutzen.

## 7. Ergebnisse sichern

- Bestes Modell in `models/` speichern (`joblib.dump`), nicht committen.
- Notebook von oben nach unten neu ausführen (Restart & Run All), `random_state` überall fixieren.
- Kurzes Fazit: Vorgehen, Ergebnisse, Grenzen, nächste Schritte.

## Aufgabenmapping (noch auszufüllen)

| Aufgabe | Abschnitt | Status |
|---|---|---|
| _(Aufgabentext eintragen)_ | | offen |
