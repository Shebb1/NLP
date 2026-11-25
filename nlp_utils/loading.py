"""Wiederverwendbare Lade- und Filterfunktionen für das Legal-Text-Classification-Dataset (Part 2, Abschnitte 5-6)."""
from __future__ import annotations

import json
import math
import pathlib

import pandas as pd

DATASET = "amohankumar/legal-text-classification-dataset"


def _data_path(dataset: str, data_dir: str | pathlib.Path | None) -> pathlib.Path:
    """Lokaler Ordner, falls angegeben, sonst kagglehub-Download (gecacht)."""
    if data_dir is not None:
        return pathlib.Path(data_dir)
    import kagglehub

    return pathlib.Path(kagglehub.dataset_download(dataset))


def list_files(dataset: str = DATASET, data_dir: str | pathlib.Path | None = None) -> list[str]:
    """Gibt die Dateinamen des Datensatzes zurück (lokal via ``data_dir`` oder kagglehub-Cache)."""
    return sorted(p.name for p in _data_path(dataset, data_dir).iterdir())


def load_dataset(
    file_name: str, dataset: str = DATASET, data_dir: str | pathlib.Path | None = None, **read_kwargs
) -> pd.DataFrame:
    """Lädt eine CSV-Datei des Kaggle-Datensatzes als DataFrame (lokal via ``data_dir`` oder kagglehub-Cache).

    Bei Encoding-Fehlern ``encoding="latin-1"`` über ``read_kwargs`` übergeben.
    """
    return pd.read_csv(_data_path(dataset, data_dir) / file_name, **read_kwargs)


def describe_dataset(df: pd.DataFrame, text_col: str, label_col: str | None = None) -> None:
    """Gibt Shape, NaN, Duplikate, Label-Verteilung und Textlängen-Statistik aus."""
    print("Shape:", df.shape)
    print("Fehlende Werte:\n", df.isna().sum().to_string())
    print("Duplikate (ganze Zeilen):", df.duplicated().sum())
    print("Duplikate (nur Text):", df[text_col].duplicated().sum())
    if label_col is not None:
        counts = df[label_col].value_counts(dropna=False)
        print("Label-Verteilung:\n", pd.DataFrame({"n": counts, "anteil": (counts / counts.sum()).round(4)}).to_string())
    text = df[text_col].dropna().astype("string")
    lengths = pd.DataFrame({"n_chars": text.str.len(), "n_words": text.str.split().str.len()})
    print("Textlängen:\n", lengths.describe().to_string())


def filter_text(
    df: pd.DataFrame,
    text_col: str,
    drop_duplicates: bool = True,
    min_chars: int = 1,
    label_col: str | None = None,
) -> pd.Series | pd.DataFrame:
    """Reduziert den DataFrame auf die bereinigte Textspalte.

    Entfernt NaN, trimmt Whitespace, verwirft Texte kürzer als ``min_chars`` und optional
    Duplikate. Index bleibt erhalten (Zeilen lassen sich zu ``df`` zurückverfolgen).
    Mit ``label_col`` wird stattdessen ein DataFrame ``[text_col, label_col]`` zurückgegeben,
    damit Texte und Labels zeilengleich bleiben.
    """
    s = df[text_col].dropna().astype("string").str.strip()
    s = s[s.str.len() >= min_chars]
    if drop_duplicates:
        s = s.drop_duplicates()
    if label_col is None:
        return s
    return pd.concat([s, df.loc[s.index, label_col]], axis=1)


def _nan_to_none(x):
    if isinstance(x, float) and math.isnan(x):
        return None
    if isinstance(x, dict):
        return {k: _nan_to_none(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_nan_to_none(v) for v in x]
    return x


def update_decisions(path: str | pathlib.Path, **entries) -> dict:
    """Ergänzt/ersetzt Schlüssel in einer ``partX_decisions.json`` (vorhandene Schlüssel bleiben); ``NaN`` wird ``null``."""
    path = pathlib.Path(path)
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    data = _nan_to_none({**data, **entries})   # auch ein altes NaN in vorhandenen Schlüsseln wird null
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1, allow_nan=False), encoding="utf-8")
    return data
