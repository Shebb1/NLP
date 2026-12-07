"""Part 9 (abschließende Validierung): gruppierte Folds, Modellvergleich auf identischen Folds, Annotationsauswertung.

Alle datenabhängigen Schritte (Vokabular, Wortliste pro Klasse, IDF, StandardScaler) laufen in ``fit_predict`` nur auf dem
Trainingsteil des jeweiligen Folds. Hyperparameter sind fest (die in Part 4 bis 8 auf Val gewählten Werte), es wird
innerhalb der Folds nichts gesucht.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import scipy.sparse as sp
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import cohen_kappa_score, confusion_matrix
from sklearn.model_selection import GroupKFold
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

from .classification import count_matrix, per_class_top_words, predict_nb, top_words, train_nb
from .part8 import citation_groups, containment, metrics

ROLES = ("applied", "cited", "considered", "discussed", "distinguished", "followed", "referred to")


# ---------------------------------------------------------------- Gruppen und Folds
def part4_groups(texts, first_n: dict, block: int = 100) -> np.ndarray:
    """Gruppen wie in Part 8, Zelle 23: kleinste ``case_id``-Nummer je Text, Blöcke à ``block``, Union über identische Texte."""
    texts = list(texts)
    return citation_groups(np.array([first_n[t] for t in texts]), texts, block)


def grouped_folds(groups, k: int = 5) -> list[tuple[np.ndarray, np.ndarray]]:
    """``GroupKFold(k)`` (deterministisch, wie Part 8). Keine Gruppe liegt in Train und Evaluation zugleich."""
    idx = np.arange(len(groups))
    return [(a, b) for a, b in GroupKFold(k).split(idx, groups=groups)]


def check_folds(folds, groups, n: int) -> None:
    """Prüft: jede Zeile genau einmal evaluiert, keine Gruppe auf beiden Seiten eines Folds."""
    groups = np.asarray(groups)
    seen = np.concatenate([b for _, b in folds])
    assert len(seen) == n and len(np.unique(seen)) == n, "Evaluationsteile decken nicht jede Zeile genau einmal ab"
    for a, b in folds:
        assert not set(groups[a]) & set(groups[b]), "Gruppe in Train und Evaluation"


def fold_overlap(folds, token_lists, n: int = 12) -> pd.DataFrame:
    """Containment (Part 8, E1) je Fold: Anteil der 12-Wort-Abschnitte jedes Evaluationstextes, die im Train-Teil vorkommen."""
    rows = []
    for f, (a, b) in enumerate(folds):
        c = containment([token_lists[i] for i in a], [token_lists[i] for i in b], n)
        rows.append({"fold": f, "eval_texte": len(b), "anteil_ge_50": float((c >= 0.5).mean()),
                     "anteil_ge_80": float((c >= 0.8).mean()), "median": float(np.median(c))})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- Modelle mit fester Konfiguration
def _ident(x):
    return x


def _bow(a_docs, b_docs, weight: str, ngram=(1, 1), min_df: int = 1):
    kw = dict(analyzer="word", tokenizer=_ident, preprocessor=_ident, token_pattern=None, lowercase=False,
              ngram_range=ngram, min_df=min_df)
    vec = TfidfVectorizer(sublinear_tf=True, **kw) if weight == "tfidf" else CountVectorizer(binary=weight == "binaer", **kw)
    return vec.fit_transform(a_docs), vec.transform(b_docs)


def _mlp(hidden, alpha, seed):
    # Part 5/6: relu, adam, lr 0.001, max_iter 200, early_stopping aus (sklearn-Standard) -> kein interner Zufalls-Split
    return MLPClassifier(hidden, activation="relu", alpha=alpha, learning_rate_init=0.001, max_iter=200, random_state=seed)


MODELS = ("Mehrheit", "Naive Bayes (P4)", "Netz binär 128/64/128 (P5)", "Netz binär 128/64 (P5)", "Netz w2v roh (P6)",
          "Netz w2v standardisiert (P8)", "R0 LogReg binär Top-1000", "LogReg TF-IDF 1–3-Gramme", "A-FINAL")


def fit_predict(name: str, a, b, y, lemma, w2v=None, seed: int = 0, classes=ROLES) -> np.ndarray:
    """Trainiert Modell ``name`` auf den Zeilen ``a`` und sagt die Zeilen ``b`` vorher.

    ``lemma``: Token-Listen (Part 2, Lemma); ``w2v``: Matrix der Dokument-Mittelwerte (Part 6, Originalformen).
    Alles, was aus Daten gelernt wird, sieht nur ``a``.
    """
    y = np.asarray(y, dtype=object)
    La, Lb = [lemma[i] for i in a], [lemma[i] for i in b]
    if name == "Mehrheit":
        return np.full(len(b), pd.Series(y[a]).value_counts().idxmax(), dtype=object)
    if name == "Naive Bayes (P4)":
        V = top_words(La)
        return predict_nb(train_nb(count_matrix(La, V), y[a]), count_matrix(Lb, V))
    if name.startswith("Netz binär"):
        V = per_class_top_words(La, y[a], classes)   # nutzt Labels -> nur im Train-Fold
        Xa, Xb = ((count_matrix(L, V) > 0).astype(np.float32) for L in (La, Lb))
        hidden = (128, 64, 128) if "128/64/128" in name else (128, 64)
        return _mlp(hidden, 1.0, seed).fit(Xa, y[a]).predict(Xb)
    if name == "Netz w2v roh (P6)":
        return _mlp((128, 64, 128), 1e-4, seed).fit(w2v[a], y[a]).predict(w2v[b])
    if name == "Netz w2v standardisiert (P8)":
        sc = StandardScaler().fit(w2v[a])   # Mittel und Streuung nur aus dem Train-Fold
        return _mlp((128, 64, 128), 1.0, seed).fit(sc.transform(w2v[a]), y[a]).predict(sc.transform(w2v[b]))
    if name == "R0 LogReg binär Top-1000":
        V = top_words(La)
        Xa, Xb = (sp.csr_matrix(count_matrix(L, V) > 0, dtype=np.float32) for L in (La, Lb))
        return LogisticRegression(C=10, max_iter=3000).fit(Xa, y[a]).predict(Xb)
    if name == "LogReg TF-IDF 1–3-Gramme":
        Xa, Xb = _bow(La, Lb, "tfidf", (1, 3), min_df=2)
        return LogisticRegression(C=10, max_iter=3000).fit(Xa, y[a]).predict(Xb)
    if name == "A-FINAL":
        Xa, Xb = _bow(La, Lb, "binaer", (1, 3), min_df=2)
        return LogisticRegression(C=10, max_iter=3000).fit(Xa, y[a]).predict(Xb)
    raise ValueError(name)


# ---------------------------------------------------------------- Auswertung der Out-of-Fold-Vorhersagen
def fold_table(oof: pd.DataFrame, classes=ROLES) -> pd.DataFrame:
    """Metriken je (Modell, Fold) aus einer Tabelle mit Spalten ``modell, fold, y, pred``."""
    rows = [{"modell": m, "fold": f, **metrics(g.y.values, g.pred.values, list(classes))}
            for (m, f), g in oof.groupby(["modell", "fold"], sort=False)]
    return pd.DataFrame(rows)


def paired_fold_deltas(ft: pd.DataFrame, ref: str, col: str = "macro_f1") -> pd.DataFrame:
    """Differenz je Fold gegen ``ref``: Mittel, Min, Max, Anzahl positiver Folds. Kein Signifikanztest (Folds überlappen im Train)."""
    piv = ft.pivot(index="fold", columns="modell", values=col)
    d = piv.sub(piv[ref], axis=0).drop(columns=ref)
    return pd.DataFrame({"delta_mittel": d.mean(), "delta_min": d.min(), "delta_max": d.max(), "folds_positiv": (d > 0).sum()})


def merge_labels(labels, mapping: dict) -> np.ndarray:
    """Diagnose ohne Neutraining: Klassen in wahren und vorhergesagten Labels zusammenfassen (z. B. referred to -> cited)."""
    return np.array([mapping.get(x, x) for x in labels], dtype=object)


# ---------------------------------------------------------------- Menschliche Gegenprüfung (Part 8, E9)
def _filled(col: pd.Series) -> pd.Series:
    return col.notna() & (col.astype(str).str.strip() != "")


def annotation_status(df: pd.DataFrame, raters=("A1", "A2")) -> dict:
    """Wie viele Rollen je Person ausgefüllt sind und ob sie gültig sind. Leere Vorlagen ergeben ``vollstaendig = False``."""
    out = {}
    for r in raters:
        col = df[f"rolle_{r}"]
        f = _filled(col)
        invalid = sorted(set(col[f].astype(str).str.strip()) - set(ROLES))
        out[r] = {"ausgefuellt": int(f.sum()), "von": len(df), "ungueltig": invalid}
    out["vollstaendig"] = all(out[r]["ausgefuellt"] == len(df) and not out[r]["ungueltig"] for r in raters)
    return out


def agreement(a, b, labels=ROLES) -> dict:
    """Prozentuale Übereinstimmung und Cohen's Kappa (zwei Bewertende oder Person gegen Datensatzlabel)."""
    a, b = np.asarray(a, dtype=object), np.asarray(b, dtype=object)
    kappa = cohen_kappa_score(a, b, labels=list(labels)) if len(set(a) | set(b)) > 1 else float("nan")
    return {"n": len(a), "uebereinstimmung": float(np.mean(a == b)), "kappa": float(kappa)}


def evaluate_annotation(cond1: pd.DataFrame, cond2: pd.DataFrame, key: pd.DataFrame, raters=("A1", "A2")) -> dict:
    """Komplette Auswertung beider Bedingungen. Bricht ab, wenn eine Vorlage nicht vollständig ausgefüllt ist."""
    res = {}
    for name, df in (("ohne_zielfall", cond1), ("mit_zielfall", cond2)):
        st = annotation_status(df, raters)
        if not st["vollstaendig"]:
            raise ValueError(f"Bedingung {name} nicht vollständig annotiert: {st}")
        d = df.merge(key[["item", "case_outcome"]], on="item", validate="one_to_one")
        r1, r2 = (d[f"rolle_{r}"].astype(str).str.strip() for r in raters)
        per = {"zwischen_personen": agreement(r1, r2)}
        for r, col in zip(raters, (r1, r2)):
            per[f"{r}_vs_label"] = agreement(col, d.case_outcome)
            per[f"{r}_konfusion"] = confusion_matrix(d.case_outcome, col, labels=list(ROLES)).tolist()
            per[f"{r}_sicherheit_mittel"] = float(pd.to_numeric(d[f"sicherheit_1bis5_{r}"], errors="coerce").mean())
            per[f"{r}_mehrdeutig_anteil"] = float(d[f"mehrdeutig_ja_nein_{r}"].astype(str).str.lower().str.startswith("j").mean())
        same = (r1 == r2).values
        per["personen_einig_je_klasse"] = {c: float(same[(d.case_outcome == c).values].mean()) for c in ROLES if (d.case_outcome == c).any()}
        per["label_verteilung"] = d.case_outcome.value_counts().to_dict()
        res[name] = per
    return res
