# NLP

Jupyter-Projekt für NLP mit Python 3.12, spaCy, NLTK, pandas und matplotlib.

## Voraussetzungen

- [Git](https://git-scm.com/downloads)
- [Miniconda oder Anaconda](https://docs.conda.io/en/latest/miniconda.html) (empfohlen)
- Optional: [PyCharm](https://www.jetbrains.com/pycharm/) (`.idea/` ist im Repo)

## Setup (Conda, empfohlen)

1. Repo klonen und hineinwechseln:
   ```
   git clone <REPO-URL>
   cd NLP
   ```
2. Umgebung erstellen (installiert Python 3.12, JupyterLab, pandas, matplotlib, nltk, spaCy und das englische spaCy-Modell `en_core_web_sm`):
   ```
   conda env create -f environment.yml
   ```
3. Umgebung aktivieren:
   ```
   conda activate nlp
   ```
4. Ordner für Daten und Modelle anlegen (sind in `.gitignore`, also nicht im Repo):
   ```
   mkdir data models
   ```
5. JupyterLab starten und `Start.ipynb` öffnen:
   ```
   jupyter lab
   ```

Update nach Änderungen an `environment.yml`:
```
conda env update -f environment.yml --prune
```

## Alternative: pip + venv

Nur nötig, wenn Conda nicht verfügbar ist. Python 3.12 oder neuer wird benötigt.

```
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # Linux/macOS
pip install -e .
python -m spacy download en_core_web_sm
```

## NLTK-Daten

NLTK lädt Korpora nicht automatisch. Bei Fehlern wie `LookupError: Resource punkt not found` einmalig nachladen:

```python
import nltk
nltk.download("punkt_tab")
nltk.download("stopwords")
```

## PyCharm

1. `File > Settings > Project > Python Interpreter > Add Interpreter > Conda Environment`
2. Bestehende Umgebung `nlp` auswählen.

## Projektstruktur

| Pfad | Inhalt |
|---|---|
| `results/` | Ergebnis-Notebooks (z. B. `Part2_Data_loading_Preprocessing.ipynb`) |
| `results/Part8_*.ipynb`, `results/part8/` | Part 8: retrospektive Evaluation (eigene Untersuchung), Tabellen, Vorhersagen, Abbildungen; Bericht in `Docs/Part8_Retrospektive_Evaluation.md` |
| `results/files/` | Von den Notebooks erzeugte Dateien (JSON-Entscheidungen, HTML-Karten) |
| `environment.yml` | Conda-Umgebung |
| `pyproject.toml` | Python-Abhängigkeiten (pip) |
| `data/`, `models/` | lokal, nicht in Git |

## Setup prüfen

```
python -c "import spacy, nltk, pandas; spacy.load('en_core_web_sm'); print('OK')"
```
