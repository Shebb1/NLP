import numpy as np

from nlp_utils.classification import binary_matrix, count_matrix, evaluate, predict_nb, top_words, train_nb


def test_binary_matrix_marks_presence_and_drops_oov():
    docs = [["a", "b", "a", "x"], [], ["b"]]
    vocab = ["a", "b"]
    assert count_matrix(docs, vocab).tolist() == [[2, 1], [0, 0], [0, 1]]
    assert binary_matrix(docs, vocab).tolist() == [[1, 1], [0, 0], [0, 1]]


def test_top_words_by_frequency():
    assert top_words([["a", "b", "b"], ["b", "c", "a"]], 2) == ["b", "a"]


def test_naive_bayes_hand_example():
    """Eigenes Mini-Beispiel, von Hand gerechnet (Folie 50: Prior, Laplace-Likelihood)."""
    train = [(["a", "a", "b"], "x"), (["b", "c"], "y")]
    vocab = ["a", "b", "c"]
    m = train_nb(count_matrix([t for t, _ in train], vocab), [c for _, c in train])
    assert m["classes"].tolist() == ["x", "y"] and np.allclose(m["prior"], [0.5, 0.5])
    assert np.allclose(m["lik"][0], [3 / 6, 2 / 6, 1 / 6]) and np.allclose(m["lik"][1], [1 / 5, 2 / 5, 2 / 5])
    # x: 0.5 * 3/6 * 2/6 = 0.0833, y: 0.5 * 1/5 * 2/5 = 0.04
    assert predict_nb(m, count_matrix([["a", "b"]], vocab)).tolist() == ["x"]


def test_evaluate_macro_and_micro():
    s, per, cm = evaluate(["a", "a", "b", "b"], ["a", "b", "b", "b"], ["a", "b"])
    assert cm.values.tolist() == [[1, 1], [0, 2]]
    assert np.isclose(s["accuracy"], 0.75) and np.isclose(s["micro_f1"], 0.75)
    assert np.isclose(per.loc["a", "f1"], 2 / 3) and np.isclose(per.loc["b", "f1"], 0.8)
