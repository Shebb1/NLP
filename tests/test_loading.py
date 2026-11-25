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


def test_load_local_dir(tmp_path):
    from nlp_utils import list_files, load_dataset

    _df().to_csv(tmp_path / "x.csv", index=False)
    assert list_files(data_dir=tmp_path) == ["x.csv"]
    assert load_dataset("x.csv", data_dir=tmp_path).shape == (5, 2)


def test_update_decisions(tmp_path):
    import json

    from nlp_utils import update_decisions

    f = tmp_path / "d.json"
    update_decisions(f, a=1)
    update_decisions(f, b=float("nan"), c={"x": float("nan")})
    out = update_decisions(f, a=2)
    assert out == {"a": 2, "b": None, "c": {"x": None}}
    assert json.loads(f.read_text(encoding="utf-8")) == out


def test_update_decisions_old_nan(tmp_path):
    from nlp_utils import update_decisions

    f = tmp_path / "d.json"
    f.write_text('{"old": {"v": NaN}}', encoding="utf-8")   # Altlast aus früheren Läufen
    assert update_decisions(f, new=1) == {"old": {"v": None}, "new": 1}
