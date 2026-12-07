"""Part 9, Rechenlauf: alle Modelle auf denselben 5 gruppierten Folds (Train+Val von Part 4), Out-of-Fold-Vorhersagen.

Aufruf aus ``results/``:  python Part9_lauf.py
Ergebnisse: ``part9/oof/<modell>__fold<k>.csv`` (Checkpoint je Modell und Fold), ``part9/folds.csv``, ``part9/laufzeiten.csv``.
Vorhandene Checkpoints werden übersprungen. Ausgewertet wird in ``Part9_Abschliessende_Validierung.ipynb``.
"""
import sys; sys.path.insert(0, "..")
import pathlib, pickle, time, warnings

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning

from nlp_utils.classification import LABEL_COL, TEXT_COL, load_part4_splits
from nlp_utils.part8 import load_pairs, metrics
from nlp_utils.validation import MODELS, ROLES, check_folds, fit_predict, grouped_folds, part4_groups

warnings.filterwarnings("ignore", category=ConvergenceWarning)
DATA_DIR = pathlib.Path("../data/legal-text-classification")
OUT = pathlib.Path("part9"); (OUT / "oof").mkdir(parents=True, exist_ok=True)
SEED = 0   # ein Seed je Fold für die Netze; die Seed-Streuung (0,01 bis 0,02) ist aus Part 5, 6 und 8 bekannt


def prepare():
    tr, va, te, C7 = load_part4_splits(DATA_DIR)
    assert tuple(C7) == ROLES
    TV = pd.concat([tr, va]).reset_index(drop=True)
    first_n = load_pairs(DATA_DIR, C7).groupby(TEXT_COL).n.min().to_dict()
    missing = [t for t in TV[TEXT_COL] if t not in first_n]
    assert not missing, f"{len(missing)} Texte ohne case_id-Zuordnung"
    groups = part4_groups(TV[TEXT_COL], first_n, 100)
    folds = grouped_folds(groups, 5)
    check_folds(folds, groups, len(TV))
    return tr, va, TV, first_n, groups, folds


def w2v_matrix(n_tr, n_va):
    cache = DATA_DIR / "part9_w2v_trval.npy"   # Datenordner, nicht im Repo
    if cache.exists():
        return np.load(cache)
    import gensim.downloader as api
    from nlp_utils.embeddings import doc_vectors
    orig = pickle.loads((DATA_DIR / "tokens_part6_orig.pkl").read_bytes())[1]
    X, _ = doc_vectors(orig[:n_tr + n_va], api.load("word2vec-google-news-300"))
    np.save(cache, X)
    return X


def oof_path(name, f):
    return OUT / "oof" / f"{name.replace('/', '-')}__fold{f}.csv"


if __name__ == "__main__":
    tr, va, TV, _, groups, folds = prepare()
    y, lemma = TV[LABEL_COL].values, TV.tokens.tolist()
    fold_of = np.empty(len(TV), int)
    for f, (_, b) in enumerate(folds):
        fold_of[b] = f
    pd.DataFrame({"zeile": np.arange(len(TV)), "gruppe": groups, "fold": fold_of, "label": y}).to_csv(OUT / "folds.csv", index=False)
    W = w2v_matrix(len(tr), len(va))
    assert len(W) == len(TV)
    first = ["Mehrheit", "R0 LogReg binär Top-1000", "A-FINAL"]
    times = []
    for name in first + [m for m in MODELS if m not in first]:
        for f, (a, b) in enumerate(folds):
            if oof_path(name, f).exists():
                continue
            t = time.time()
            p = fit_predict(name, a, b, y, lemma, W, seed=SEED)
            sek = time.time() - t
            pd.DataFrame({"zeile": b, "y": y[b], "pred": p}).to_csv(oof_path(name, f), index=False)
            times.append({"modell": name, "fold": f, "sek": round(sek, 1), "train_zeilen": len(a)})
            prev = pd.read_csv(OUT / "laufzeiten.csv") if (OUT / "laufzeiten.csv").exists() else pd.DataFrame()
            pd.concat([prev, pd.DataFrame(times[-1:])]).to_csv(OUT / "laufzeiten.csv", index=False)
            print(f"{name:32s} fold {f}: Makro-F1 {metrics(y[b], p, list(ROLES))['macro_f1']:.4f}  ({sek:.0f} s)", flush=True)
        if name == "A-FINAL":   # Gate: dieselben Folds wie Part 8, also dieselben Werte; sonst abbrechen
            ref = pd.read_csv("part8/cv_gruppiert_R0_vs_final.csv")
            for m, mine_name in (("R0", "R0 LogReg binär Top-1000"), ("A-FINAL", "A-FINAL")):
                mine = []
                for f in range(5):
                    d = pd.read_csv(oof_path(mine_name, f))
                    mine.append(metrics(d.y.values, d.pred.values, list(ROLES))["macro_f1"])
                old = ref[ref.modell == m].sort_values("fold").macro_f1.values
                assert np.allclose(mine, old, atol=1e-6), (m, mine, old.tolist())
            print("Gate bestanden: R0 und A-FINAL reproduzieren Part 8 je Fold.", flush=True)
    print("fertig", flush=True)
