"""Konfigurierbares Preprocessing für englische (juristische) Texte mit spaCy und NLTK.

Feste Reihenfolge in :func:`preprocess` (bewusst gewählt, siehe Notebook Abschnitt 9):

1. Whitespace normalisieren (Zeilenumbrüche, Tabs, Mehrfach-Leerzeichen)
2. Tokenisierung mit spaCy auf dem *Originaltext* (Großschreibung und Satzzeichen
   helfen Tokenizer, POS-Tagger und Lemmatizer; ``U.S.`` oder ``s 12(b)`` bleiben erhalten)
3. Filter: Satzzeichen/Leerraum, Zahlen, Stopwörter, Mindestlänge
   (Stopwörter werden über das Lemma geprüft, damit ``was``/``has`` wie ``be``/``have`` behandelt werden)
4. Normalisierung des Tokens: Lemma (spaCy) oder Stamm (NLTK Snowball) oder Originalform
5. Kleinschreibung erst ganz am Ende

Negationen (``not``, ``no``, ``nor``, ``never``) werden standardmäßig *nicht* als Stopwort
entfernt, weil sie in Urteilen die Bedeutung umkehren.
"""
from __future__ import annotations

import re
from functools import lru_cache
from typing import Iterable

import pandas as pd

NEGATIONS = frozenset({"not", "no", "nor", "never", "n't", "without", "neither"})
_WS = re.compile(r"\s+")


@lru_cache(maxsize=4)
def load_nlp(model: str = "en_core_web_sm"):
    """Lädt ein spaCy-Modell einmalig (gecacht). Parser und NER sind fürs Preprocessing unnötig."""
    import spacy

    return spacy.load(model, disable=["parser", "ner"])


@lru_cache(maxsize=1)
def _stemmer():
    from nltk.stem import SnowballStemmer

    return SnowballStemmer("english")


def normalize_whitespace(text: str) -> str:
    """Ersetzt jede Folge von Leerraum durch ein Leerzeichen und trimmt."""
    return _WS.sub(" ", text).strip()


def _tokens_from_doc(doc, *, lower, remove_punct, remove_numbers, remove_stopwords,
                     keep_negations, lemmatize, stem, min_len) -> list[str]:
    out = []
    for t in doc:
        if t.is_space:
            continue
        if remove_punct and (t.is_punct or not any(c.isalnum() for c in t.text)):
            continue
        if remove_numbers and (t.like_num or any(c.isdigit() for c in t.text)):
            continue
        low_lemma = t.lemma_.lower()
        if remove_stopwords and (t.is_stop or doc.vocab[low_lemma].is_stop):
            if not (keep_negations and (t.lower_ in NEGATIONS or low_lemma in NEGATIONS)):
                continue
        if t.text.count("(") > t.text.count(")") and t.i + 1 < len(doc) and doc[t.i + 1].text == ")":
            w = t.text + ")"  # spaCy trennt "12(b)" in "12(b" + ")": Verweis wieder zusammensetzen
        elif lemmatize:
            w = t.lemma_
        elif stem:
            w = _stemmer().stem(t.text)
        else:
            w = t.text
        if lower:
            w = w.lower()
        if len(w) < min_len:
            continue
        out.append(w)
    return out


def _check(lemmatize, stem):
    if lemmatize and stem:
        raise ValueError("lemmatize und stem schließen sich aus")


def preprocess(text: str, *, lower: bool = True, remove_punct: bool = True,
               remove_numbers: bool = False, remove_stopwords: bool = True,
               keep_negations: bool = True, lemmatize: bool = True, stem: bool = False,
               min_len: int = 1, nlp=None) -> list[str]:
    """Verarbeitet einen Text zu einer Tokenliste (Reihenfolge siehe Moduldocstring).

    Alle Schritte sind abschaltbar; mit allen Optionen auf False erhält man die reine
    spaCy-Tokenisierung. ``nlp`` erlaubt ein eigenes, bereits geladenes spaCy-Modell.
    """
    _check(lemmatize, stem)
    nlp = nlp or load_nlp()
    doc = nlp(normalize_whitespace(str(text)))
    return _tokens_from_doc(doc, lower=lower, remove_punct=remove_punct,
                            remove_numbers=remove_numbers, remove_stopwords=remove_stopwords,
                            keep_negations=keep_negations, lemmatize=lemmatize, stem=stem,
                            min_len=min_len)


def preprocess_series(texts: pd.Series | Iterable[str], *, nlp=None, batch_size: int = 64,
                      n_process: int = 1, **kwargs) -> pd.Series:
    """Wie :func:`preprocess`, aber effizient für viele Texte (``nlp.pipe``).

    Gibt eine Series von Tokenlisten mit dem Index der Eingabe zurück.
    """
    _check(kwargs.get("lemmatize", True), kwargs.get("stem", False))
    nlp = nlp or load_nlp()
    s = texts if isinstance(texts, pd.Series) else pd.Series(list(texts))
    cleaned = (normalize_whitespace(str(x)) for x in s)
    defaults = dict(lower=True, remove_punct=True, remove_numbers=False, remove_stopwords=True,
                    keep_negations=True, lemmatize=True, stem=False, min_len=1)
    defaults.update(kwargs)
    result = [_tokens_from_doc(doc, **defaults)
              for doc in nlp.pipe(cleaned, batch_size=batch_size, n_process=n_process)]
    return pd.Series(result, index=s.index, name="tokens")


def vocab_stats(token_lists: Iterable[list[str]]) -> dict:
    """Tokenanzahl, Vokabulargröße und Ø Tokens pro Text für eine Sammlung von Tokenlisten."""
    lists = list(token_lists)
    vocab = set()
    n = 0
    for toks in lists:
        n += len(toks)
        vocab.update(toks)
    return {"tokens": n, "vokabular": len(vocab), "tokens_pro_text": n / max(len(lists), 1)}
