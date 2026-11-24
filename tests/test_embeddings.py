import numpy as np

from nlp_utils.classification import per_class_top_words
from nlp_utils.embeddings import doc_vectors


class FakeKV(dict):
    vector_size = 2


def test_doc_vectors_mean_skips_oov_and_keeps_empty_zero():
    kv = FakeKV(a=np.array([1.0, 0.0]), b=np.array([0.0, 2.0]))
    X, hits = doc_vectors([["a", "b", "x"], ["x"], ["a", "a"]], kv)
    assert X.tolist() == [[0.5, 1.0], [0.0, 0.0], [1.0, 0.0]]
    assert hits.tolist() == [2, 0, 2]


def test_per_class_top_words_round_robin():
    toks = [["a", "a", "b"], ["c", "c", "a"]]
    assert per_class_top_words(toks, ["x", "y"], ["x", "y"], 3) == ["a", "c", "b"]
