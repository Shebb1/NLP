# Playbook: Part 3 – Unigram- und Bigram-Sprachmodelle (Legal-Text-Classification-Dataset)

Schritt-für-Schritt-Ablauf für die Aufgaben von Part 3, bearbeitet im Notebook `../results/Ngram_Perplexitaet.ipynb`.
Baut auf Part 2 auf: Laden mit `nlp_utils/loading.py`, Tokenisierung/Preprocessing mit `nlp_utils/preprocessing.py`, Datensatz-Spalten `case_text` (Text) und `case_outcome` (Label, hier nicht gebraucht).

## Aufgaben und Abschnitte

| Aufgabe | Abschnitt | Status |
|---|---|---|
| Unigram- und Bigram-Modell implementieren (Log-Wahrscheinlichkeiten, unbekannte N-Gramme) | 1–5 | erledigt |
| Auf 80 % des Texts trainieren | 3, 6 | erledigt |
| N-Gramme mit hoher und niedriger Wahrscheinlichkeit erkunden | 7 | erledigt |
| Perplexität auf den restlichen 20 %, welches Modell ist besser? | 8, 9 | erledigt |
| Optional: Vergleich mit `nltk.lm` | 10 | offen |

## Entscheidungen (abgeleitet aus `../results/Ngram_Perplexitaet.ipynb`)

Grundlage: 3.000 Texte aus `case_text`, 80/20-Split über ganze Texte (2.400/600), 1,07 Mio. Trainingstokens, V = 16.014, 15,4 % der Test-Bigramme kommen im Training nicht vor.

| Modell | Perplexität Test |
|---|---|
| Unigram MLE / Add-1 | 721,7 / 723,2 |
| Bigram MLE (ohne Glättung) | ∞ |
| Bigram Add-1 | 964,5 |
| Bigram Add-0,01 | 219,7 |
| **Bigram interpoliert, λ = 0,7 (auf Held-out gewählt)** | **157,9** |

| # | Entscheidung | Festlegung | Begründung aus den Ergebnissen |
|---|---|---|---|
| E1 | Glättung für unbekannte N-Gramme (Abschnitt 5) | Lineare Interpolation: λ · P_MLE(w\|v) + (1 − λ) · P_Add-1(w), λ = 0,7 (auf einem Held-out aus dem Training gewählt) | Ohne Glättung ist die Perplexität ∞, weil 15,4 % der Test-Bigramme ungesehen sind. Add-1 ist mit 964,5 sogar schlechter als das Unigram (721,7), weil bei V = 16.014 zu viel Masse auf ungesehene Bigramme geht. Add-0,01 (219,7) hilft, die Interpolation ist mit 157,9 am besten. Held-out-Kurve (ohne Marker): 0,5 → 198,7, 0,6 → 188,0, 0,7 → 182,4, 0,8 → 182,8, 0,9 → 194,7, 0,95 → 214,7. λ wird auf einem Held-out aus dem Training gewählt (0,7), der Test-Teil bleibt unberührt. |
| E2 | Satzmarker `<s>`/`</s>` (Abschnitt 2) | Ein Marker-Paar pro Text; Satzsegmentierung mit `sent_tokenize` nur optional | Mit Markern 158,4, ohne 157,9 (Unigram 720,9 vs. 721,7): der Effekt ist vernachlässigbar, weil ein Text im Schnitt ca. 450 Tokens hat und die Grenzen kaum ins Gewicht fallen. Satzweise Marker brauchen einen zusätzlichen Schritt auf dem Originaltext und stolpern über Abkürzungen (`s.`, `v.`, `U.S.`); ein Nutzen ist nicht belegt. Die ursprüngliche Wahl „pro Satz“ ist damit zurückgestuft auf eine optionale Erweiterung. |
| E3 | Preprocessing fürs LM (Abschnitt 2) | `lower=True, remove_punct=True, remove_stopwords=False, lemmatize=False` | Im Notebook so verwendet: Top-Unigramme sind Funktionswörter (`the` 0,082, `of` 0,042), sichere Bigramme sind feste Wendungen (`pursuant to` 1,00, `accordance with` 1,00). Ohne Stopwörter gäbe es diese Wendungen nicht, und die Perplexität wäre nicht mit Standardwerten vergleichbar. |
| E4 | OOV/Vokabular (Abschnitt 4) | `MIN_COUNT = 2` (Wörter mit Häufigkeit 1 → `<UNK>`) | Ergibt V = 16.014 bei nur 2,37 % `<UNK>` im Test. Ein höherer Wert würde die Perplexität durch mehr `<UNK>` künstlich senken; bei 2,37 % ist dieser Effekt klein und für beide Modelle gleich. |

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

Für ein Sprachmodell will man den Text möglichst vollständig modellieren. Die Part-2-Defaults (Stopwörter raus, Lemma) würden die Wortfolge zerstören und Bigramme sinnlos machen. Festlegung (E3):

```python
LM_OPTS = dict(lower=True, remove_punct=True, remove_numbers=False,
               remove_stopwords=False, lemmatize=False, stem=False)
```

- Satzmarker (E2): **ein Paar `<s>` … `</s>` pro Text**. Im Notebook bringt das nur 157,9 → 158,4 Unterschied, satzweise Marker lohnen den Zusatzaufwand nicht.
- Optional: satzweise Marker mit `nltk.sent_tokenize` auf dem Originaltext (*vor* dem Entfernen der Satzzeichen); dabei Abkürzungen wie `s.`, `v.`, `U.S.` prüfen.
- Laufzeit: spaCy auf allen Texten dauert. Zum Entwickeln mit einer Stichprobe arbeiten (`texts.sample(2000, random_state=42)`), am Ende alles. Tokenlisten ggf. als Pickle in `../data/` cachen.
- Im Notebook kurz begründen, warum Stopwörter hier bleiben (Unterschied zu Part 2, Abschnitt 10).

```python
tokens = preprocess_series(texts, **LM_OPTS, batch_size=64)
docs = {doc_id: [["<s>"] + t + ["</s>"]] for doc_id, t in tokens.items() if t}   # eine Sequenz pro Text
```

Prüfpunkt: Anzahl Texte und Ø Tokens pro Text ausgeben; keine leeren Sequenzen; Stopwörter vorhanden. `docs` hat pro Text eine Liste von Sequenzen, so bleibt die optionale satzweise Variante ohne Codeänderung in Abschnitt 3 möglich.

## 3. 80/20-Split

Nach ganzen Texten splitten, reproduzierbar:

```python
rng = np.random.default_rng(42)
doc_ids = rng.permutation(list(docs))
cut = int(0.8 * len(doc_ids))
train = [s for d in doc_ids[:cut] for s in docs[d]]
test  = [s for d in doc_ids[cut:] for s in docs[d]]
```

Prüfpunkt: 80 % der Texte im Training; Anteil der Tokens ausgeben (kann leicht von 80 % abweichen); keine Text-ID in beiden Teilen.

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
Unbekannte N-Gramme (Entscheidung E1): **lineare Interpolation**. Das Unigram-Modell bekommt Add-k (k=1), damit jedes Wort (inkl. `<UNK>`) P > 0 hat. Das Bigram-Modell selbst ist ungeglättet (MLE); ungesehene Bigramme fallen über die Interpolation auf das Unigram zurück:

P_interp(w | v) = λ · P_MLE(w | v) + (1 − λ) · P_uni(w)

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
    def fit(self, sents, vocab):
        self.vocab, self.V = vocab, len(vocab)
        self.uni = collections.Counter(w for s in sents for w in s[:-1])   # Kontextzählungen
        self.bi  = collections.Counter((a, b) for s in sents for a, b in zip(s, s[1:]))
        return self
    def logprob(self, w, context):
        """log P(w | context) als MLE; -inf bei ungesehenem Bigramm (nur innerhalb der Interpolation nutzen)."""
        c = self.bi[(context, w)]
        return math.log(c / self.uni[context]) if c else -math.inf

class InterpolatedLM:
    """λ · P_bigram + (1-λ) · P_unigram; nie -inf, weil P_unigram > 0."""
    def __init__(self, uni, bi, lam=0.7): self.uni, self.bi, self.lam = uni, bi, lam
    def logprob(self, w, context):
        p_bi = math.exp(self.bi.logprob(w, context))   # 0 bei ungesehenem Bigramm
        p_uni = math.exp(self.uni.logprob(w))
        return math.log(self.lam * p_bi + (1 - self.lam) * p_uni)
```

numpy-Variante (optional, für Abschnitt 7 praktisch): Wort→Index-Mapping, Unigramme als Vektor, `np.log(...)`. Eine volle V×V-Bigrammmatrix ist bei großem Vokabular zu groß; dann `scipy.sparse` oder beim Counter bleiben.

Prüfpunkte:
- Unigram: `sum(exp(logprob(w)) for w in vocab - {"<s>"}) ≈ 1`.
- Interpoliert: für einige Kontexte `sum(exp(interp.logprob(w, c)) for w in vocab - {"<s>"}) ≈ 1`.
- Reines Bigram liefert für ungesehene Bigramme `-inf`; deshalb wird es für die Perplexität nur interpoliert verwendet (Abschnitt 8).
- `logprob` liefert für ein nie gesehenes Bigramm einen endlichen Wert (kein `-inf`, kein `ZeroDivisionError`).

## 6. Training

```python
vocab = build_vocab(train, min_count=2)
train_u, test_u = replace_oov(train, vocab), replace_oov(test, vocab)
uni = UnigramLM(k=1).fit(train_u, vocab)
bi  = BigramLM().fit(train_u, vocab)

# λ wählen: 10 % des Trainings als Held-out abtrennen, Modelle auf dem Rest fitten,
# λ ∈ {0.5, 0.6, …, 0.95} durchprobieren (Notebook: Optimum bei 0.7), das λ mit kleinster Held-out-Perplexität nehmen,
# dann Modelle auf dem ganzen Training neu fitten. Die 20 % Test dafür NICHT benutzen.
interp = InterpolatedLM(uni, bi, lam=BEST_LAMBDA)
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
print("Bigram (interpoliert) PP:", perplexity(interp, test_u))
```

Prüfpunkte:
- Beide Werte endlich und > 1; Unigram-PP < V.
- Perplexität auch auf `train_u` berechnen: Train-PP < Test-PP (sonst Fehler oder Leck).
- Log-Basis konsistent (bei log2: `2 ** (...)`).

## 9. Vergleich und Diskussion

- Tabelle: Unigram, interpoliertes Bigram (bestes λ) × Train-PP × Test-PP; dazu Kurve Held-out-PP über λ.
- Erwartung (Notebook): Unigram ≈ 722, Bigram Add-1 ≈ 965, Add-0,01 ≈ 220, interpoliert ≈ 158. Das interpolierte Bigram ist klar besser als das Unigram. λ=0 entspricht genau dem Unigram-Modell (gute Kontrolle).
- Optional als Vergleich: Bigram mit Laplace (Add-1), um zu zeigen, wie stark Add-1 das Bigram bestraft.
- Diskussion: Einfluss von `MIN_COUNT`/OOV-Rate (mehr `<UNK>` senkt PP künstlich, Vergleich nur bei gleichem Vokabular fair), Einfluss des Preprocessings, Datenmenge.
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

- Hinweise: `nltk.lm` nutzt log2 und eigene Padding-Symbole; Vokabular über `nltk.lm.Vocabulary(..., unk_cutoff=2)` angleichen. Für den Vergleich mit der Interpolation eignet sich `nltk.lm.InterpolatedLanguageModel`/`WittenBellInterpolated`, ein exakter Abgleich gelingt eher für das Unigram (`Laplace(1)`). Kleine Abweichungen sind normal, die Größenordnung muss passen. Unigram analog mit `Laplace(1)`.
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
