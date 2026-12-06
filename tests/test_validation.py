"""Tests für nlp_utils.validation (Part 9). Nur synthetische Daten, keine Datensatztexte, keine erfundenen Annotationen in results/."""
import numpy as np
import pandas as pd
import pytest

import nlp_utils.validation as v
from nlp_utils.validation import (ROLES, agreement, annotation_status, check_folds, evaluate_annotation, fit_predict, fold_table,
                                  grouped_folds, merge_labels, paired_fold_deltas, part4_groups)


def _toy(n=140, seed=0):
    rng = np.random.default_rng(seed)
    y = np.array([ROLES[i % 7] for i in range(n)], dtype=object)
    lemma = [[y[i].split()[0], "court", f"w{rng.integers(0, 30)}"] for i in range(n)]
    groups = np.arange(n) // 7
    return y, lemma, groups


def test_groups_join_identical_texts_across_blocks():
    g = part4_groups(["a", "b", "a", "c"], {"a": 1, "b": 150, "c": 320}, block=100)
    assert g[0] == g[2] and g[0] != g[1] and g[1] != g[3]


def test_grouped_folds_disjoint_and_complete():
    _, _, groups = _toy()
    folds = grouped_folds(groups, 5)
    check_folds(folds, groups, len(groups))
    assert len(folds) == 5


def test_check_folds_detects_leak():
    groups = np.array([0, 0, 1, 1])
    with pytest.raises(AssertionError):
        check_folds([(np.array([0, 2]), np.array([1, 3])), (np.array([1, 3]), np.array([0, 2]))], groups, 4)


def test_fold_internal_vocab_ignores_eval_rows():
    # ein Wort, das nur in den Evaluationszeilen steht, darf das Ergebnis nicht verändern
    y, lemma, groups = _toy()
    a, b = grouped_folds(groups, 5)[0]
    p1 = fit_predict("Naive Bayes (P4)", a, b, y, lemma)
    bs = set(b.tolist())
    lemma2 = [l + (["evalonly"] * 50 if i in bs else []) for i, l in enumerate(lemma)]
    p2 = fit_predict("Naive Bayes (P4)", a, b, y, lemma2)
    assert (p1 == p2).all()


def test_scaler_fit_on_train_only(monkeypatch):
    y, lemma, groups = _toy()
    W = np.random.default_rng(1).normal(size=(len(y), 5))
    a, b = grouped_folds(groups, 5)[0]
    W[b] += 1000.0   # extreme Eval-Werte dürfen den Scaler nicht erreichen
    seen = {}

    class Spy(v.StandardScaler):
        def fit(self, X, *args, **kw):
            seen["rows"], seen["max"] = len(X), float(np.max(X))
            return super().fit(X, *args, **kw)
    monkeypatch.setattr(v, "StandardScaler", Spy)
    monkeypatch.setattr(v, "_mlp", lambda h, al, s: v.MLPClassifier((4,), max_iter=5, random_state=s))
    fit_predict("Netz w2v standardisiert (P8)", a, b, y, lemma, W)
    assert seen["rows"] == len(a) and seen["max"] < 100


def test_majority_and_deterministic_logreg():
    y, lemma, groups = _toy()
    a, b = grouped_folds(groups, 5)[1]
    assert len(set(fit_predict("Mehrheit", a, b, y, lemma))) == 1
    assert (fit_predict("A-FINAL", a, b, y, lemma) == fit_predict("A-FINAL", a, b, y, lemma)).all()


def test_fold_table_and_deltas_handle_missing_class():
    oof = pd.DataFrame({"modell": ["m1"] * 4 + ["m2"] * 4, "fold": [0, 0, 1, 1] * 2, "y": ["cited", "applied"] * 4,
                        "pred": ["cited", "applied", "cited", "cited"] + ["cited"] * 4})
    ft = fold_table(oof)
    assert set(ft.modell) == {"m1", "m2"} and ft.macro_f1.between(0, 1).all()
    assert paired_fold_deltas(ft, "m2").loc["m1", "folds_positiv"] >= 1


def test_merge_labels():
    assert list(merge_labels(["referred to", "cited", "applied"], {"referred to": "cited"})) == ["cited", "cited", "applied"]


def test_agreement_perfect():
    r = agreement(["cited", "applied"], ["cited", "applied"])
    assert r["uebereinstimmung"] == 1.0 and r["kappa"] == pytest.approx(1.0)


def _sheet(n, filled=True, role="cited"):
    d = {"item": range(n), "text": ["x"] * n}
    for r in ("A1", "A2"):
        d[f"rolle_{r}"] = [role] * n if filled else [np.nan] * n
        d[f"sicherheit_1bis5_{r}"] = [3] * n if filled else [np.nan] * n
        d[f"begruendung_{r}"] = [""] * n
        d[f"mehrdeutig_ja_nein_{r}"] = ["nein"] * n if filled else [np.nan] * n
    return pd.DataFrame(d)


def test_annotation_empty_template_refused():
    empty = _sheet(4, filled=False)
    assert annotation_status(empty)["vollstaendig"] is False
    key = pd.DataFrame({"item": range(4), "case_outcome": ["cited"] * 4})
    with pytest.raises(ValueError):
        evaluate_annotation(empty, empty, key)


def test_annotation_invalid_role_flagged():
    s = _sheet(3); s.loc[0, "rolle_A1"] = "zitiert"
    st = annotation_status(s)
    assert st["A1"]["ungueltig"] == ["zitiert"] and not st["vollstaendig"]


def test_annotation_full_synthetic():
    key = pd.DataFrame({"item": range(4), "case_outcome": ["cited", "cited", "applied", "applied"]})
    s = _sheet(4); s["rolle_A2"] = ["cited", "cited", "applied", "cited"]
    res = evaluate_annotation(s, s, key)
    assert res["ohne_zielfall"]["A1_vs_label"]["uebereinstimmung"] == 0.5
    assert res["mit_zielfall"]["zwischen_personen"]["uebereinstimmung"] == 0.75
