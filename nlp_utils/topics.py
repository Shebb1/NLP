"""Topic Modeling mit gensim (Part 7): Korpus bauen, LDA trainieren, Topics und Dokument-Topic-Verteilungen auswerten."""
from __future__ import annotations

import re
from collections import Counter

import numpy as np
import pandas as pd
from gensim.corpora import Dictionary
from gensim.models import CoherenceModel, LdaModel

# Fundstellen im Datensatz: "[2002] FCA 224" und "(2002) 190 ALR 121" -> Kürzel der Gerichte und Entscheidungssammlungen
_CITE = re.compile(r"\[\d{4}\]\s+(?:\d+\s+)?([A-Za-z]{2,10})\s+\d+|\(\d{4}\)\s+\d+\s+([A-Za-z]{2,10})\s+\d+")


def citation_abbreviations(texts, min_count: int = 100) -> set[str]:
    """Kürzel aus Fundstellen (Gerichte, Entscheidungssammlungen), klein geschrieben, mindestens ``min_count`` mal vorkommend."""
    c = Counter(a.lower() for t in texts for m in _CITE.finditer(str(t)) for a in m.groups() if a)
    return {a for a, n in c.items() if n >= min_count}


def clean_tokens(token_lists, *, min_len: int = 3, alpha_only: bool = True, drop=frozenset()) -> list[list[str]]:
    """Filtert Tokenlisten: nur Buchstaben-Tokens, Mindestlänge, optional eine Stoppliste ``drop``."""
    return [[w for w in t if len(w) >= min_len and (w.isalpha() or not alpha_only) and w not in drop] for t in token_lists]


def apply_variant(token_lists, key: str, abbr=frozenset()) -> list[list[str]]:
    """Token-Varianten aus Part 7 (V3): A = Part-4-Tokens roh, B = nur Buchstaben-Tokens ab 3 Zeichen, C = wie B ohne ``abbr``."""
    if key == "A":
        return [list(t) for t in token_lists]
    return clean_tokens(token_lists, drop=frozenset(abbr) if key == "C" else frozenset())


def build_corpus(token_lists, *, no_below: int = 20, no_above: float = 0.5, dictionary: Dictionary | None = None):
    """Gibt ``(dictionary, bow)`` zurück. Mit ``dictionary`` wird nur umgerechnet (z. B. für Val), sonst wird gefiltert.

    ``no_below``: Wort muss in mindestens so vielen Dokumenten stehen. ``no_above``: höchstens in diesem Anteil der Dokumente.
    """
    token_lists = list(token_lists)
    if dictionary is None:
        dictionary = Dictionary(token_lists)
        dictionary.filter_extremes(no_below=no_below, no_above=no_above)
        dictionary.compactify()
    return dictionary, [dictionary.doc2bow(t) for t in token_lists]


def train_lda(bow, dictionary, num_topics: int, *, seed: int = 0, passes: int = 10, alpha="auto", eta=None,
              iterations: int = 50, chunksize: int = 2000) -> LdaModel:
    """``gensim.models.LdaModel`` mit festem Seed (Variational Inference, Online-Training in Chunks)."""
    return LdaModel(bow, id2word=dictionary, num_topics=num_topics, passes=passes, iterations=iterations,
                    chunksize=chunksize, alpha=alpha, eta=eta, random_state=seed, eval_every=None)


def topic_words(model, n: int = 10) -> pd.DataFrame:
    """Eine Zeile je Topic mit den ``n`` wichtigsten Wörtern."""
    rows = [{"topic": k, "wörter": " ".join(w for w, _ in model.show_topic(k, n))} for k in range(model.num_topics)]
    return pd.DataFrame(rows).set_index("topic")


def doc_topics(model, bow) -> np.ndarray:
    """Dense-Matrix ``(Dokumente, Topics)`` der Themenanteile (Zeilen summieren sich zu 1)."""
    theta = np.zeros((len(bow), model.num_topics))
    for i, doc in enumerate(bow):
        for k, p in model.get_document_topics(doc, minimum_probability=0.0):
            theta[i, k] = p
    return theta


def coherence(model, kind: str, *, texts=None, bow=None, dictionary=None) -> float:
    """Kohärenz des Modells: ``c_v`` und ``c_npmi`` brauchen ``texts``, ``u_mass`` braucht ``bow``."""
    cm = CoherenceModel(model=model, texts=texts, corpus=bow, dictionary=dictionary or model.id2word,
                        coherence=kind, processes=1)
    return float(cm.get_coherence())


def topic_overlap(model, n: int = 10) -> float:
    """Mittlere Jaccard-Überlappung der Top-``n``-Wörter über alle Topic-Paare (0 = disjunkt, 1 = identisch)."""
    sets = [{w for w, _ in model.show_topic(k, n)} for k in range(model.num_topics)]
    pairs = [len(a & b) / len(a | b) for i, a in enumerate(sets) for b in sets[i + 1:]]
    return float(np.mean(pairs)) if pairs else 0.0


def doc_sparsity(theta: np.ndarray, threshold: float = 0.1) -> float:
    """Mittlere Anzahl Topics je Dokument mit Anteil über ``threshold`` (kleiner = konzentrierter, Folie 45)."""
    return float((theta > threshold).sum(1).mean())


def noise_share(model, noise: set[str], n: int = 10) -> float:
    """Anteil der Top-``n``-Wörter aller Topics, die in ``noise`` liegen (z. B. Fundstellen-Kürzel)."""
    top = [w for k in range(model.num_topics) for w, _ in model.show_topic(k, n)]
    return float(np.mean([w in noise for w in top]))
