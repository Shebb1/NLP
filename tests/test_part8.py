import numpy as np

from nlp_utils.part8 import (bootstrap_diff, citation_groups, containment, find_target, group_split, metrics, random_window,
                             tokens, window)


def test_tokens_unescape_and_lower():
    assert tokens("Smith &amp; Co v Jones [2002] FCA 1") == ["smith", "co", "v", "jones", "2002", "fca", "1"]


def test_find_target_prefers_full_title_then_name():
    text = tokens("As held in Black v Lipovac [1998] FCA 699 the principle applies.")
    s, e, m = find_target(text, "Black v Lipovac [1998] FCA 699 ; (1998) 217 ALR 386")
    assert m == "name" and text[s:e] == ["black", "v", "lipovac"]
    assert find_target(tokens("nothing here"), "Black v Lipovac [1998] FCA 699") is None


def test_find_target_falls_back_to_citation():
    text = tokens("see (1992) 175 CLR 408 at 412")
    assert find_target(text, "Bushell v Repatriation Commission [1992] HCA 47 ; (1992) 175 CLR 408")[2] == "fundstelle"


def test_window_and_anonymisation():
    t = list("abcdefghij")
    assert window(t, 4, 6, 2) == list("cdefgh")
    assert window(t, 4, 6, 2, replace="X") == ["c", "d", "X", "g", "h"]
    w = random_window(t, 3, np.random.default_rng(0), avoid=(4, 6))
    assert len(w) == 3 and "e" not in w and "f" not in w


def test_groups_join_blocks_with_same_text_and_split_keeps_texts_together():
    n = np.array([1, 2, 150, 151, 300])
    texts = ["a", "b", "a", "c", "d"]          # Text "a" verbindet Block 0 und Block 1
    g = citation_groups(n, texts, block=100)
    assert g[0] == g[1] == g[2] == g[3] and g[4] != g[0]
    sp = group_split(g, seed=1)
    assert len(set(sp[[0, 1, 2, 3]])) == 1


def test_containment_detects_overlap():
    a = [f"w{i}" for i in range(30)]
    c = containment([a], [a[5:25], [f"x{i}" for i in range(20)]], n=12)
    assert c[0] == 1.0 and c[1] == 0.0


def test_metrics_and_bootstrap_identity():
    y = np.array(["a", "b", "a", "b"])
    m = metrics(y, y, ["a", "b"])
    assert m["macro_f1"] == 1.0 and m["balanced_acc"] == 1.0
    d, lo, hi = bootstrap_diff(y, y, y, groups=[0, 0, 1, 1], classes=["a", "b"], n=50)
    assert d == lo == hi == 0.0
