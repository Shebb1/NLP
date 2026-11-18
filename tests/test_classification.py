import numpy as np

from nlp_utils.classification import binary_matrix, count_matrix, evaluate, predict_nb, top_words, train_nb


def test_binary_matrix_marks_presence_and_drops_oov():
    docs = [["a", "b", "a", "x"], [], ["b"]]
    vocab = ["a", "b"]
    assert count_matrix(docs, vocab).tolist() == [[2, 1], [0, 0], [0, 1]]
    assert binary_matrix(docs, vocab).tolist() == [[1, 1], [0, 0], [0, 1]]


def test_top_words_by_frequency():
    assert top_words([["a", "b", "b"], ["b", "c", "a"]], 2) == ["b", "a"]


def test_naive_bayes_lecture_example():
    """Folie 44-48: 'predictable with no fun' ist negativ (6.1e-5 vs 3.2e-5)."""
    train = [("just plain boring", "-"), ("entirely predictable and lacks energy", "-"),
             ("no surprises and very few laughs", "-"), ("very powerful", "+"), ("the most fun film of the summer", "+")]
    vocab = sorted({w for t, _ in train for w in t.split()})
    m = train_nb(count_matrix([t.split() for t, _ in train], vocab), [c for _, c in train])
    assert predict_nb(m, count_matrix(["predictable with no fun".split()], vocab)).tolist() == ["-"]


def test_evaluate_macro_and_micro():
    s, per, cm = evaluate(["a", "a", "b", "b"], ["a", "b", "b", "b"], ["a", "b"])
    assert cm.values.tolist() == [[1, 1], [0, 2]]
    assert np.isclose(s["accuracy"], 0.75) and np.isclose(s["micro_f1"], 0.75)
    assert np.isclose(per.loc["a", "f1"], 2 / 3) and np.isclose(per.loc["b", "f1"], 0.8)
