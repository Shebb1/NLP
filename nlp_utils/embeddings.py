"""Dokumentvektoren aus vortrainierten Word Embeddings (Part 6, Lab-Folie: Mittelwert der Wort-Embeddings)."""
from __future__ import annotations

import numpy as np


def doc_vectors(token_lists, kv):
    """Mittelwert der Embeddings aller Tokens eines Dokuments, die im Embedding-Vokabular stehen.

    OOV-Tokens werden übersprungen (statische Embeddings kennen sie nicht, Vorlesung 6, Folie 68).
    Ein Dokument ohne einzigen Treffer bleibt der Nullvektor. ``kv`` braucht ``vector_size``,
    ``in`` und ``[]`` (gensim ``KeyedVectors``). Gibt ``(X, treffer_je_dokument)`` zurück.
    """
    X = np.zeros((len(token_lists), kv.vector_size), dtype=np.float32)
    hits = np.zeros(len(token_lists), dtype=int)
    for i, toks in enumerate(token_lists):
        vecs = [kv[w] for w in toks if w in kv]
        if vecs:
            X[i] = np.mean(vecs, axis=0)
            hits[i] = len(vecs)
    return X, hits
