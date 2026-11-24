import numpy as np

from nlp_utils.topics import (apply_variant, build_corpus, citation_abbreviations, clean_tokens, doc_sparsity, doc_topics,
                              noise_share, topic_overlap, topic_words, train_lda)

# Zwei klar getrennte Wortgruppen, damit LDA mit K=2 sie wiederfinden muss
A, B = ["alpha", "beta", "gamma", "delta"], ["omega", "sigma", "kappa", "theta"]
DOCS = [A * 5 for _ in range(30)] + [B * 5 for _ in range(30)]


def test_citation_abbreviations_counts_only_frequent_patterns():
    texts = ["see [2002] FCA 224 and (2002) 190 ALR 121", "also [1999] FCA 10", "(1990) 5 CLR 3"]
    assert citation_abbreviations(texts, min_count=2) == {"fca"}
    assert citation_abbreviations(texts, min_count=1) == {"fca", "alr", "clr"}


def test_clean_tokens_and_variants():
    toks = [["court", "2002", "s", "fca", "act"]]
    assert clean_tokens(toks) == [["court", "fca", "act"]]
    assert clean_tokens(toks, drop={"fca"}) == [["court", "act"]]
    assert apply_variant(toks, "A") == toks
    assert apply_variant(toks, "B") == [["court", "fca", "act"]]
    assert apply_variant(toks, "C", {"fca"}) == [["court", "act"]]


def test_build_corpus_filters_and_reuses_dictionary():
    docs = [["a1", "common", "rare"]] + [["a1", "common"]] * 4 + [["common"]] * 5
    dic, bow = build_corpus(docs, no_below=2, no_above=0.9)
    assert set(dic.token2id) == {"a1"}   # "common" steht in allen Dokumenten (> 0,9), "rare" nur in einem (< 2)
    _, bow2 = build_corpus([["a1", "unbekannt"]], dictionary=dic)
    assert bow2 == [[(dic.token2id["a1"], 1)]]


def test_lda_separates_two_word_groups_and_theta_rows_sum_to_one():
    dic, bow = build_corpus(DOCS, no_below=1, no_above=1.0)
    m = train_lda(bow, dic, 2, seed=0, passes=10, alpha="symmetric")
    tops = [set(topic_words(m, 4).loc[k, "wörter"].split()) for k in range(2)]
    assert sorted(map(sorted, tops)) == sorted([sorted(A), sorted(B)])
    theta = doc_topics(m, bow)
    assert theta.shape == (60, 2) and np.allclose(theta.sum(1), 1.0)
    assert (theta[:30].argmax(1) == theta[0].argmax()).all() and (theta[30:].argmax(1) != theta[0].argmax()).all()
    assert topic_overlap(m, 4) == 0.0
    assert doc_sparsity(theta) == 1.0
    assert noise_share(m, set(A), 4) == 0.5
