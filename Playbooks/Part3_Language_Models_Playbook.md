# Playbook: Part 3 – Unigram- und Bigram-Sprachmodelle (Legal-Text-Classification-Dataset)

Schritt-für-Schritt-Ablauf für die Aufgaben von Part 3, bearbeitet im (neu anzulegenden) Notebook `../results/Part3_Language_Models.ipynb`.
Baut auf Part 2 auf: Laden mit `nlp_utils/loading.py`, Tokenisierung/Preprocessing mit `nlp_utils/preprocessing.py`, Datensatz-Spalten `case_text` (Text) und `case_outcome` (Label, hier nicht gebraucht).

## Aufgaben und Abschnitte

| Aufgabe | Abschnitt | Status |
|---|---|---|
| Unigram- und Bigram-Modell implementieren (Log-Wahrscheinlichkeiten, unbekannte N-Gramme) | 1–5 | offen |
| Auf 80 % des Texts trainieren | 3, 6 | offen |
| N-Gramme mit hoher und niedriger Wahrscheinlichkeit erkunden | 7 | offen |
| Perplexität auf den restlichen 20 %, welches Modell ist besser? | 8, 9 | offen |
| Optional: Vergleich mit `nltk.lm` | 10 | offen |

## Offene Entscheidungen (Entwurf, Empfehlung = vorläufiger Default)

| # | Entscheidung | Vorläufiger Default | Status |
|---|---|---|---|
| E1 | Glättung für unbekannte N-Gramme (Abschnitt 5) | Add-k mit k=1 als Basis, kleinere k im Vergleich | offen |
| E2 | Satzgrenzen `<s>`/`</s>`: pro Text oder pro Satz (Abschnitt 2) | pro Satz (`sent_tokenize`), Split trotzdem nach Texten | offen |
| E3 | Preprocessing fürs LM (Abschnitt 2) | lower + ohne Satzzeichen, Stopwörter und Wortformen bleiben | offen |
| E4 | OOV/Vokabular: `MIN_COUNT` für `<UNK>` (Abschnitt 4) | `MIN_COUNT = 2` | offen |

## 1. Setup und Daten laden (Wiederverwendung aus Part 2)

```python
import sys; sys.path.insert(0, "..")          # Notebook liegt in results/
import collections, math
import numpy as np, pandas as pd
from nlp_utils import load_dataset, filter_text
from nlp_utils.preprocessing import preprocess_series, load_nlp

DATA_DIR = "../data/legal-text-classification"   # None = Download via kagglehub
df = load_dataset("legal_text_classification.csv", data_dir=DATA_DIR)
TEXT_COL = "case_text"
texts = filter_text(df, TEXT_COL)                # NaN/leer/Duplikate raus
print(len(df), "->", len(texts))
```

Prüfpunkt: gleiche Zeilenzahl wie in Part 2, Abschnitt 5.

## 2. Tokenisierung fürs Sprachmodell (bewusst *anders* als Part 2)

Für ein Sprachmodell will man den Text möglichst vollständig modellieren. Die Part-2-Defaults (Stopwörter raus, Lemma) würden die Wortfolge zerstören und Bigramme sinnlos machen. Empfehlung:

```python
LM_OPTS = dict(lower=True, remove_punct=True, remove_numbers=False,
               remove_stopwords=False, lemmatize=False, stem=False)
```

- Satzgrenzen: Jeden Text (oder jeden Satz) mit `<s>` … `</s>` umschließen. Einfachste Variante: pro Text. Bessere Variante: Sätze mit `nltk.sent_tokenize` trennen und pro Satz preprocessen.
- Laufzeit: spaCy auf allen Texten dauert. Zum Entwickeln mit einer Stichprobe arbeiten (`texts.sample(2000, random_state=42)`), am Ende alles. Tokenlisten ggf. als Pickle in `../data/` cachen.
- Im Notebook kurz begründen, warum Stopwörter hier bleiben (Unterschied zu Part 2, Abschnitt 10).

```python
tokens = preprocess_series(texts, **LM_OPTS, batch_size=64)
sents = [["<s>"] + t + ["</s>"] for t in tokens if t]
```

Prüfpunkt: `sents[0][:20]` ansehen; keine leeren Listen; Stopwörter vorhanden.

## 3. 80/20-Split

Auf Dokumentebene splitten (nicht mitten im Text), reproduzierbar:

```python
rng = np.random.default_rng(42)
idx = rng.permutation(len(sents))
cut = int(0.8 * len(sents))
train = [sents[i] for i in idx[:cut]]
test  = [sents[i] for i in idx[cut:]]
```

Prüfpunkt: `len(train) / len(sents) ≈ 0.8`, Token-Anzahl beider Teile ausgeben.

## 4. Vokabular und unbekannte Wörter

- Vokabular nur aus `train` bauen.
- Seltene Wörter (Häufigkeit < `MIN_COUNT`, z. B. 2) im Training durch `<UNK>` ersetzen, damit das Modell eine Wahrscheinlichkeit für `<UNK>` lernt.
- Im Test jedes Wort außerhalb des Vokabulars auf `<UNK>` abbilden.

```python
def build_vocab(sents, min_count=2):
    """Vokabular aus Trainingssätzen; Wörter unter min_count fallen weg (werden zu <UNK>)."""
    c = collections.Counter(w for s in sents for w in s)
    return {w for w, n in c.items() if n >= min_count} | {"<UNK>", "<s>", "</s>"}

def replace_oov(sents, vocab):
    return [[w if w in vocab else "<UNK>" for w in s] for s in sents]
```

Prüfpunkt: OOV-Rate im Test ausgeben (Anteil `<UNK>`).

## 5. Modelle implementieren

Wahrscheinlichkeiten immer als **log** (natürlicher Log oder log2, einheitlich!) speichern und summieren, nie multiplizieren (Underflow).
Unbekannte N-Gramme: **Add-k/Laplace-Smoothing** (k=1, optional kleiner, z. B. 0.1, testen). Bekannte Wörter in unbekannten Bigrammen bekommen so eine Wahrscheinlichkeit > 0; unbekannte Wörter laufen über `<UNK>`.

```python
class UnigramLM:
    def __init__(self, k=1.0): self.k = k
    def fit(self, sents, vocab):
        self.vocab = vocab
        self.counts = collections.Counter(w for s in sents for w in s if w != "<s>")
        self.N = sum(self.counts.values()); self.V = len(vocab)
        return self
    def logprob(self, w, context=None):
        """log P(w) mit Add-k."""
        return math.log((self.counts[w] + self.k) / (self.N + self.k * self.V))

class BigramLM:
    def __init__(self, k=1.0): self.k = k
    def fit(self, sents, vocab):
        self.vocab, self.V = vocab, len(vocab)
        self.uni = collections.Counter(w for s in sents for w in s[:-1])   # Kontextzählungen
        self.bi  = collections.Counter((a, b) for s in sents for a, b in zip(s, s[1:]))
        return self
    def logprob(self, w, context):
        """log P(w | context) mit Add-k."""
        return math.log((self.bi[(context, w)] + self.k) / (self.uni[context] + self.k * self.V))
```

numpy-Variante (optional, für Abschnitt 7 praktisch): Wort→Index-Mapping, Unigramme als Vektor, `np.log(...)`. Eine volle V×V-Bigrammmatrix ist bei großem Vokabular zu groß; dann `scipy.sparse` oder beim Counter bleiben.

Prüfpunkte:
- Unigram: `sum(exp(logprob(w)) for w in vocab - {"<s>"}) ≈ 1`.
- Bigram: für einige Kontexte `sum(exp(logprob(w, c)) for w in vocab) ≈ 1` (bei Add-k muss das aufgehen).
- `logprob` liefert für ein nie gesehenes Bigramm einen endlichen Wert (kein `-inf`, kein `ZeroDivisionError`).

## 6. Training

```python
vocab = build_vocab(train, min_count=2)
train_u, test_u = replace_oov(train, vocab), replace_oov(test, vocab)
uni = UnigramLM(k=1).fit(train_u, vocab)
bi  = BigramLM(k=1).fit(train_u, vocab)
print("V =", len(vocab), "Train-Tokens =", uni.N, "Bigramm-Typen =", len(bi.bi))
```

## 7. Hoch- und niedrig wahrscheinliche N-Gramme erkunden

- Top-20 und Bottom-20 Unigramme nach `logprob` (Bottom = Häufigkeit 1 bzw. knapp über `MIN_COUNT`).
- Top-20 Bigramme nach `P(b|a)` – Achtung: Bigramme mit seltenem Kontext haben oft P≈1; daher zusätzlich nur Kontexte mit Häufigkeit ≥ 20 betrachten und/oder nach gemeinsamer Häufigkeit sortieren.
- Niedrige Bigramme: gesehene Bigramme mit kleinster Wahrscheinlichkeit, plus Beispiele ungesehener Bigramme (z. B. `("the", "the")`) und ihre geglättete Wahrscheinlichkeit.
- Ergebnis als `pd.DataFrame` (Spalten: N-Gramm, Häufigkeit, log P, P) anzeigen.
- Interpretation: Top-Unigramme = Funktionswörter, Top-Bigramme = juristische Wendungen (`"of the"`, `"high court"`, `"s 12"` …). Kurz kommentieren, was das über den Datensatz verrät.
- Optional: Mit beiden Modellen einen kurzen Text generieren (Sampling), um den Qualitätsunterschied zu sehen.

## 8. Perplexität auf den 20 %

PP = exp(−(1/N) · Σ log P(wᵢ | Kontext)), N = Anzahl vorhergesagter Tokens (inkl. `</s>`, ohne `<s>`).

```python
def perplexity(model, sents):
    """Perplexität über alle Testsätze; Kontext = vorheriges Token (Unigram ignoriert ihn)."""
    logp, n = 0.0, 0
    for s in sents:
        for prev, w in zip(s, s[1:]):
            logp += model.logprob(w, prev); n += 1
    return math.exp(-logp / n)

print("Unigram PP:", perplexity(uni, test_u))
print("Bigram  PP:", perplexity(bi,  test_u))
```

Prüfpunkte:
- Beide Werte endlich und > 1; Unigram-PP < V.
- Perplexität auch auf `train_u` berechnen: Train-PP < Test-PP (sonst Fehler oder Leck).
- Log-Basis konsistent (bei log2: `2 ** (...)`).

## 9. Vergleich und Diskussion

- Tabelle: Modell × k (z. B. 1, 0.1, 0.01) × Train-PP × Test-PP.
- Erwartung: Bigram deutlich besser als Unigram. Laplace mit k=1 bestraft das Bigram-Modell stark (zu viel Masse auf ungesehene Bigramme); kleineres k verbessert es meist.
- Diskussion: Einfluss von `MIN_COUNT`/OOV-Rate (mehr `<UNK>` senkt PP künstlich, Vergleich nur bei gleichem Vokabular fair), Einfluss des Preprocessings, Datenmenge. Optional: Interpolation von Uni- und Bigram (λ auf einem Teil des Trainings wählen) als Ausblick.
- Fazit in einer Markdown-Zelle: „Welches Modell ist besser?“ mit Zahlen beantworten.

## 10. Optional: Sanity Check mit `nltk.lm`

```python
from nltk.lm import Laplace, MLE
from nltk.lm.preprocessing import padded_everygram_pipeline   # oder eigene Sätze nutzen
from nltk.util import bigrams

# Eigene Sätze ohne <s>/</s> übergeben, NLTK paddet selbst; gleiches Vokabular über unk_cutoff
raw_train = [s[1:-1] for s in train]
ngrams, flat = padded_everygram_pipeline(2, raw_train)
lm = Laplace(2); lm.fit(ngrams, flat)
test_bigrams = [bg for s in test for bg in bigrams(["<s>"] + s[1:-1] + ["</s>"])]
print("NLTK Bigram PP:", lm.perplexity(test_bigrams))
```

- Hinweise: `nltk.lm` nutzt log2 und eigene Padding-Symbole; Vokabular über `nltk.lm.Vocabulary(..., unk_cutoff=2)` angleichen. Kleine Abweichungen sind normal, die Größenordnung muss passen. Unigram analog mit `Laplace(1)`.
- `nltk.lm` ist langsam; auf einer Stichprobe vergleichen.
- Abweichungen dokumentieren und erklären (Padding, Vokabulargröße, `<s>` im Nenner).

## 11. Optional: Auslagern nach `nlp_utils`

Wenn die Modelle stehen: `UnigramLM`, `BigramLM`, `build_vocab`, `replace_oov`, `perplexity` nach `nlp_utils/lm.py` verschieben und in `tests/test_lm.py` mit einem Mini-Korpus testen (Wahrscheinlichkeiten summieren zu 1, Perplexität eines bekannten Beispiels per Hand nachgerechnet).

## Checkliste vor Abgabe

- [ ] Notebook läuft von oben nach unten ohne Fehler (Kernel neu starten).
- [ ] Split reproduzierbar (Seed), Vokabular nur aus Training.
- [ ] Alle Wahrscheinlichkeiten im Log-Raum, kein `-inf`.
- [ ] Tabellen für hoch/niedrig wahrscheinliche N-Gramme mit Kommentar.
- [ ] Perplexitäten beider Modelle + Antwort „welches ist besser und warum“.
- [ ] (Optional) NLTK-Vergleich mit Erklärung der Abweichungen.
