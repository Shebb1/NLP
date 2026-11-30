"""Part 8 (retrospektive Evaluation): Zitierpaar-Aufgabe, Zielfallsuche, gruppierter Split, Kontextfenster, Metriken."""
from __future__ import annotations

import html
import re

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score, precision_score, recall_score

from .loading import load_dataset

TEXT_COL, LABEL_COL, TITLE_COL = "case_text", "case_outcome", "case_title"
_TOK = re.compile(r"[a-z0-9]+")


def tokens(s: str) -> list[str]:
    """Einfacher Regex-Tokenizer: HTML-Entities auflösen, klein, nur Buchstaben/Ziffern."""
    return _TOK.findall(html.unescape(str(s)).lower())


def load_pairs(data_dir, classes) -> pd.DataFrame:
    """Alle Zeilen mit Text als Paar (Ausschnitt, zitierter Fall); nur ``classes``. Spalte ``n`` = Nummer aus ``case_id``."""
    df = load_dataset("legal_text_classification.csv", data_dir=data_dir)
    df = df.dropna(subset=[TEXT_COL]).copy()
    df[TEXT_COL] = df[TEXT_COL].str.strip()
    df["n"] = df.case_id.str[4:].astype(int)
    return df[df[LABEL_COL].isin(classes)].reset_index(drop=True)


def citation_groups(n, texts, block: int = 100) -> np.ndarray:
    """Gruppen-ID je Zeile: Blöcke aus ``block`` aufeinanderfolgenden case_id, verbunden über identische Texte (Union-Find)."""
    n = np.asarray(n)
    parent = {}

    def find(a):
        while parent.setdefault(a, a) != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    first = {}
    for b, t in zip(n // block, texts):
        if t in first:
            parent[find(b)] = find(first[t])
        else:
            first[t] = b
    roots = np.array([find(b) for b in n // block])
    return pd.factorize(roots)[0]


def group_split(groups, seed: int = 42, frac=(0.8, 0.1)) -> np.ndarray:
    """Weist ganze Gruppen zufällig zu Train/Val/Test zu (Anteile nach Zeilen, gerundet über die Gruppengrenzen)."""
    groups = np.asarray(groups)
    ids, sizes = np.unique(groups, return_counts=True)
    order = np.random.default_rng(seed).permutation(len(ids))
    cum = np.cumsum(sizes[order]) / sizes.sum()
    part = np.where(cum <= frac[0], "train", np.where(cum <= frac[0] + frac[1], "val", "test"))
    lookup = dict(zip(ids[order], part))
    return np.array([lookup[g] for g in groups], dtype=object)


def _find(seq, sub):
    """Alle Startpositionen der Teilfolge ``sub`` in ``seq``."""
    k = len(sub)
    if k == 0:
        return []
    return [i for i in range(len(seq) - k + 1) if seq[i] == sub[0] and seq[i:i + k] == sub]


def target_candidates(title: str) -> list[tuple[str, list[str]]]:
    """Suchmuster für den zitierten Fall, vom genauesten zum gröbsten: voller Titel, Name ohne Fundstelle, Teil vor ';', erste Partei, Fundstelle."""
    t = html.unescape(str(title))
    name = re.split(r"\s*[\[(]", t, maxsplit=1)[0]
    cands = [("titel", tokens(t)), ("name", tokens(name)), ("name_kurz", tokens(name.split(";")[0]))]
    party = re.split(r"\s+v\.?\s+", name.split(";")[0], maxsplit=1)[0]
    if len(tokens(party)) >= 2 or (len(tokens(party)) == 1 and len(party) >= 5):
        cands.append(("partei", tokens(party)))
    for cite in re.findall(r"\[\d{4}\]\s+\w+\s+\d+|\d+\s+[A-Za-z]{2,10}\s+\d+", t):
        cands.append(("fundstelle", tokens(cite)))
    return [(m, c) for m, c in cands if c]


def find_target(text_tokens: list[str], title: str):
    """Erste passende Fundstelle des Zielfalls: ``(start, ende, methode)`` in Token-Positionen oder ``None``."""
    for method, cand in target_candidates(title):
        hits = _find(text_tokens, cand)
        if hits:
            return hits[0], hits[0] + len(cand), method
    return None


def window(toks: list[str], start: int, end: int, k: int, replace: str | None = None) -> list[str]:
    """k Tokens links und rechts um [start, end); mit ``replace`` wird der Zielfall durch ein Platzhalter-Token ersetzt."""
    mid = [replace] if replace else toks[start:end]
    return toks[max(0, start - k):start] + mid + toks[end:end + k]


def random_window(toks: list[str], length: int, rng, avoid: tuple[int, int] | None = None, tries: int = 20) -> list[str]:
    """Zusammenhängender Ausschnitt gleicher Länge an zufälliger Stelle, möglichst ohne Überlappung mit ``avoid``."""
    if len(toks) <= length:
        return list(toks)
    for _ in range(tries):
        s = int(rng.integers(0, len(toks) - length + 1))
        if avoid is None or s + length <= avoid[0] or s >= avoid[1]:
            return toks[s:s + length]
    return toks[s:s + length]


def metrics(y_true, y_pred, classes) -> dict:
    """Makro-F1 (Primärmaß), Accuracy, Balanced Accuracy, Makro-Precision/-Recall, F1 je Klasse."""
    out = {"macro_f1": f1_score(y_true, y_pred, labels=classes, average="macro", zero_division=0),
           "accuracy": accuracy_score(y_true, y_pred),
           "balanced_acc": balanced_accuracy_score(y_true, y_pred),
           "macro_p": precision_score(y_true, y_pred, labels=classes, average="macro", zero_division=0),
           "macro_r": recall_score(y_true, y_pred, labels=classes, average="macro", zero_division=0)}
    for c, f in zip(classes, f1_score(y_true, y_pred, labels=classes, average=None, zero_division=0)):
        out[f"f1_{c}"] = f
    return out


def bootstrap_diff(y, p_new, p_ref, groups, classes, n: int = 1000, seed: int = 0) -> tuple[float, float, float]:
    """Gepaarter Cluster-Bootstrap der Makro-F1-Differenz (neu − Referenz), Gruppen werden als Ganzes gezogen.

    Gibt (Differenz auf den Originaldaten, 2,5-%-Quantil, 97,5-%-Quantil) zurück.
    """
    y, p_new, p_ref, groups = map(np.asarray, (y, p_new, p_ref, groups))
    ids, inv = np.unique(groups, return_inverse=True)
    members = [np.flatnonzero(inv == i) for i in range(len(ids))]
    rng = np.random.default_rng(seed)
    f = lambda idx, p: f1_score(y[idx], p[idx], labels=classes, average="macro", zero_division=0)
    diffs = []
    for _ in range(n):
        idx = np.concatenate([members[i] for i in rng.integers(0, len(ids), len(ids))])
        diffs.append(f(idx, p_new) - f(idx, p_ref))
    all_idx = np.arange(len(y))
    return f(all_idx, p_new) - f(all_idx, p_ref), *np.percentile(diffs, [2.5, 97.5])


def shingles(toks: list[str], n: int = 12) -> set:
    """Menge aller n-Wort-Abschnitte (Hash), für die Messung überlappender Textausschnitte."""
    return {hash(tuple(toks[i:i + n])) for i in range(len(toks) - n + 1)}


def containment(train_tokens, test_tokens, n: int = 12) -> np.ndarray:
    """Je Test-Dokument der Anteil seiner n-Wort-Abschnitte, die irgendwo im Train vorkommen (0 = neu, 1 = vollständig enthalten).

    Ein einzelner geteilter Abschnitt ist oft nur eine lange Fundstelle; erst ein hoher Anteil zeigt einen überlappenden Ausschnitt.
    """
    pool = set().union(*(shingles(t, n) for t in train_tokens))
    out = []
    for t in test_tokens:
        s = shingles(t, n)
        out.append(len(s & pool) / len(s) if s else 0.0)
    return np.array(out)
