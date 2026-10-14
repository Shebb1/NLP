import pandas as pd
import pytest

from nlp_utils.preprocessing import preprocess, preprocess_series, vocab_stats

TEXT = "The appellants were not entitled to costs under s 12(b) of the Act.\n\nAppeal dismissed."


def test_default_lemmatizes_lowercases_and_keeps_negation():
    toks = preprocess(TEXT)
    assert "not" in toks
    assert "appellant" in toks
    assert "the" not in toks and "." not in toks
    assert all(t == t.lower() for t in toks)


def test_all_off_is_plain_tokenization():
    toks = preprocess(TEXT, lower=False, remove_punct=False, remove_stopwords=False, lemmatize=False)
    assert toks[0] == "The" and "." in toks


def test_remove_numbers_and_stem():
    toks = preprocess(TEXT, remove_numbers=True, lemmatize=False, stem=True)
    assert not any(c.isdigit() for t in toks for c in t)
    assert "dismiss" in toks


def test_lemmatize_and_stem_exclusive():
    with pytest.raises(ValueError):
        preprocess(TEXT, stem=True)


def test_series_matches_single_and_keeps_index():
    s = pd.Series([TEXT, "No order as to costs."], index=[10, 20])
    out = preprocess_series(s)
    assert list(out.index) == [10, 20]
    assert out[10] == preprocess(TEXT)
    assert vocab_stats(out)["tokens"] == sum(map(len, out))


def test_section_reference_stays_balanced():
    assert "12(b)" in preprocess("Costs under s 12(b) of the Act.")
