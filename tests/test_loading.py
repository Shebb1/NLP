import pandas as pd

from nlp_utils import describe_dataset, filter_text


def _df():
    return pd.DataFrame({"t": ["a b", " a b ", None, "", "c"], "l": ["x", "x", "y", "y", "z"]})


def test_filter_text_series():
    s = filter_text(_df(), "t")
    assert list(s) == ["a b", "c"] and s.notna().all()


def test_filter_text_with_label_keeps_alignment():
    out = filter_text(_df(), "t", label_col="l", drop_duplicates=False)
    assert list(out["t"]) == ["a b", "a b", "c"] and list(out["l"]) == ["x", "x", "z"]


def test_describe_runs(capsys):
    describe_dataset(_df(), "t", "l")
    assert "Shape" in capsys.readouterr().out
