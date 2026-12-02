"""Gemeinsamer Projektstand für die Klassifikations-Notebooks (Part 4 Naive Bayes, Part 5 Neuronale Netze).

Die Funktionen bilden Split, Klassenfilter, Features und Naive Bayes aus
``results/Part4_Classification_NaiveBayes.ipynb`` nach (dort per Gegenprobe geprüft), damit Part 5 exakt dieselben Splits und Klassen nutzt und die Ergebnisse vergleichbar bleiben.
"""
from __future__ import annotations

import pathlib
import pickle
from collections import Counter

import numpy as np
import pandas as pd

from .loading import filter_text, load_dataset
from .preprocessing import preprocess_series

TEXT_COL, LABEL_COL = "case_text", "case_outcome"
N_FEATURES = 1000


def load_part4_splits(data_dir, seed: int = 42, min_val_support: int = 30, drop_labels=()):
    """Train/Val/Test (80/10/10, Seed 42) mit Part-4-Bereinigung und den 7 Klassen mit >= 30 Val-Beispielen.

    P2: Widersprüche raus, Duplikate auf ein Exemplar. P4: seltene Klassen weglassen. Tokens aus Part-2-Preprocessing
    (Cache ``tokens_part4.pkl`` im Datenordner). Gibt ``(tr, va, te, keep)`` zurück.
    ``drop_labels`` (Part 4a, z. B. ``("cited",)``) entfernt diese Klassen erst nach der Split-Zuordnung:
    alle übrigen Texte landen damit im selben Split wie in Part 4.
    """
    data_dir = pathlib.Path(data_dir)
    df = load_dataset("legal_text_classification.csv", data_dir=data_dir)
    d = filter_text(df, TEXT_COL, drop_duplicates=False, label_col=LABEL_COL)
    n_lab = d.groupby(TEXT_COL)[LABEL_COL].nunique()
    data = d[~d[TEXT_COL].isin(n_lab[n_lab > 1].index)].drop_duplicates(TEXT_COL).reset_index(drop=True)

    perm = np.random.default_rng(seed).permutation(len(data))
    n_tr, n_va = int(0.8 * len(data)), int(0.1 * len(data))
    split = np.empty(len(data), dtype=object)
    split[perm[:n_tr]], split[perm[n_tr:n_tr + n_va]], split[perm[n_tr + n_va:]] = "train", "val", "test"
    data["split"] = split

    cache = data_dir / "tokens_part4.pkl"
    if cache.exists() and pickle.loads(cache.read_bytes())[0] == len(data):
        data["tokens"] = pickle.loads(cache.read_bytes())[1]
    else:
        data["tokens"] = preprocess_series(data[TEXT_COL], n_process=4, batch_size=32).tolist()
        cache.write_bytes(pickle.dumps((len(data), data["tokens"].tolist())))

    tr, va, te = (data[data.split == s].reset_index(drop=True) for s in ("train", "val", "test"))
    vc = va[LABEL_COL].value_counts()
    keep = sorted(c for c in vc[vc >= min_val_support].index if c not in set(drop_labels))
    tr, va, te = (x[x[LABEL_COL].isin(keep)].reset_index(drop=True) for x in (tr, va, te))
    return tr, va, te, keep


def top_words(token_lists, n: int = N_FEATURES) -> list[str]:
    return [w for w, _ in Counter(w for t in token_lists for w in t).most_common(n)]


def per_class_top_words(token_lists, labels, classes, n: int = N_FEATURES, depth: int = 5000) -> list[str]:
    """Pro-Klasse-Wortliste aus Part 5 (V9): reihum je Klasse das nächsthäufigste neue Wort, bis ``n`` Wörter."""
    labels = np.asarray(labels)
    lists = list(token_lists)
    rank = {c: top_words([t for t, l in zip(lists, labels) if l == c], depth) for c in classes}
    out, seen, r = [], set(), 0
    while len(out) < n and any(r < len(rank[c]) for c in classes):
        for c in classes:
            if r < len(rank[c]) and rank[c][r] not in seen and len(out) < n:
                out.append(rank[c][r]); seen.add(rank[c][r])
        r += 1
    return out


def count_matrix(token_lists, vocab) -> np.ndarray:
    """Dokument-Term-Zählmatrix (Bag-of-Words); OOV-Wörter werden verworfen (P6)."""
    idx = {w: i for i, w in enumerate(vocab)}
    X = np.zeros((len(token_lists), len(vocab)), dtype=np.float32)
    for r, toks in enumerate(token_lists):
        for w in toks:
            j = idx.get(w)
            if j is not None:
                X[r, j] += 1
    return X


def binary_matrix(token_lists, vocab) -> np.ndarray:
    """Binärvektoren: Dimension i = 1, wenn Wort i im Sample vorkommt (Folie 54)."""
    return (count_matrix(token_lists, vocab) > 0).astype(np.float32)


def train_nb(X, y, smoothing: float = 1.0) -> dict:
    """Naive Bayes nach Folie 50: Prior N_c/N, Laplace-Likelihood (count+1)/(sum count + |V|)."""
    classes = np.array(sorted(set(y)))
    y = np.asarray(y)
    prior = np.array([(y == c).mean() for c in classes])
    counts = np.vstack([X[y == c].sum(0) for c in classes])
    lik = (counts + smoothing) / (counts.sum(1, keepdims=True) + smoothing * X.shape[1])
    return {"classes": classes, "prior": prior, "lik": lik}


def predict_nb(m: dict, X) -> np.ndarray:
    """argmax_c log P(c) + sum_i log p(w_i|c) (Folie 53)."""
    return m["classes"][(np.log(m["prior"]) + X @ np.log(m["lik"]).T).argmax(1)]


def evaluate(y_true, y_pred, classes):
    """Accuracy, Precision/Recall/F1 je Klasse, Makro- und Mikro-Mittel, Confusion Matrix (Folien 59-64, Part 4)."""
    k = {c: i for i, c in enumerate(classes)}
    cm = np.zeros((len(classes), len(classes)), dtype=int)
    for t, p in zip(y_true, y_pred):
        cm[k[t], k[p]] += 1
    tp = np.diag(cm)
    fp, fn = cm.sum(0) - tp, cm.sum(1) - tp
    prec = np.divide(tp, tp + fp, out=np.zeros(len(tp)), where=(tp + fp) > 0)
    rec = np.divide(tp, tp + fn, out=np.zeros(len(tp)), where=(tp + fn) > 0)
    f1 = np.divide(2 * prec * rec, prec + rec, out=np.zeros(len(tp)), where=(prec + rec) > 0)
    per = pd.DataFrame({"precision": prec, "recall": rec, "f1": f1, "support": cm.sum(1)}, index=classes)
    mp, mr = tp.sum() / max((tp + fp).sum(), 1), tp.sum() / max((tp + fn).sum(), 1)
    summ = {"accuracy": tp.sum() / cm.sum(), "macro_p": prec.mean(), "macro_r": rec.mean(), "macro_f1": f1.mean(),
            "micro_p": mp, "micro_r": mr, "micro_f1": 2 * mp * mr / (mp + mr) if mp + mr else 0.0}
    return summ, per, pd.DataFrame(cm, index=classes, columns=classes)
