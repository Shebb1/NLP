# Part 3 erklärt: Sprachmodelle (Unigram und Bigram, Perplexität)

**Ue3 behandelt Part 3.** Das Notebook heißt aus historischen Gründen `Ngram_Perplexitaet.ipynb` und fällt aus dem Muster `PartN_…`.

- **Notebook:** `results/Ngram_Perplexitaet.ipynb` (Zellnummern unten sind Indizes in diesem Notebook). Kein eigenes Modul in `nlp_utils/`, die Modelle sind kurze Lambdas und `Counter`.
- **Foliensätze:** Vorlesung *3. Language Modeling* (Ordner `02 - Language modeling`; Folien 47, 48, 49, 55, 56 bis 58, 60, 62 bis 66), Lab *Tasks for today* (L1 bis L5).
- **Entscheidungsdatei:** `results/files/part3_decisions.json`.
- **Übernommen aus Part 2:** `files/part2_decisions.json` liefert Datei, Textspalte, Seed 42 und die Variante `lm` (nur Satzzeichen entfernt, Vollformen, Stoppwörter bleiben), `pool` = 17 920 eindeutige Texte. Nichts davon ist im Notebook als Literal eingetragen.

## Kurz erklärt: die Fachbegriffe dieses Parts
- **Sprachmodell:** ein Modell, das jedem Satz eine Wahrscheinlichkeit gibt. Es sagt, wie wahrscheinlich ein Wort nach den vorigen ist.
- **Unigram / Bigram:** Unigram betrachtet jedes Wort für sich (`P(w)`), Bigram ein Wort gegeben das vorige (`P(w | v)`). Das ist die Markov-Annahme: Nur das letzte Wort zählt.
- **MLE (Maximum Likelihood):** Wahrscheinlichkeit = Zählung geteilt durch Gesamtzahl. Was nie gesehen wurde, bekommt 0.
- **Glättung:** nimmt von gesehenen Ereignissen etwas Wahrscheinlichkeit weg und gibt sie ungesehenen. **Laplace / Add-1** addiert zu jeder Zählung 1.
- **Perplexität (PP):** `exp(−Mittelwert log P)` auf dem Testtext. Kleiner ist besser. Anschaulich: aus wie vielen gleich wahrscheinlichen Wörtern das Modell pro Position effektiv wählt (Folie 60).
- **OOV / `<UNK>`:** Wörter außerhalb des Vokabulars werden auf ein gemeinsames Platzhalterwort abgebildet.
- **Held-out:** ein Teil der Trainingsdaten, der nur zum Einstellen eines Parameters dient, damit der Testteil unberührt bleibt.
- **Log-Raum:** Wahrscheinlichkeiten werden als Logarithmus addiert statt multipliziert, damit lange Produkte nicht auf 0 unterlaufen (Underflow).

---

## Aufgabe 1 (L1): Unigram- und Bigram-Modell, Log-Skalierung, ungesehene N-Gramme
**Lösungsmöglichkeiten aus der Vorlesung:**
- **MLE** (Zählung durch Gesamtzahl, Folie 47 als Ausgangspunkt) und **Laplace/Add-1** (Folie 47).
- **Backoff und Kneser-Ney** (Folie 48): bei einem ungesehenen Bigram auf das Unigram ausweichen, bzw. eine geschickter gewichtete Variante.
- **Log-Raum** (Folie 49) gegen Underflow.
**Was das bedeutet:** Ohne Glättung hat jedes im Training nie gesehene Bigram die Wahrscheinlichkeit 0, `log 0 = −∞` und damit die ganze Perplexität ∞. Es braucht also eine Regel für das Ungesehene.
**Unsere Wahl und Ergebnis (Zellen 3 und 4):** Alles im Log-Raum. Modelle: Unigram MLE und Add-1, Bigram MLE, Add-1, **Add-0,01** und die **lineare Interpolation** `λ·P_Bigram(w|v) + (1−λ)·P_Unigram(w)`. Satzmarker `<s>` und `</s>` einmal je Text, Vergleich mit und ohne (Zelle 3). Die Sparsity (dünne Besetzung) ist sichtbar: **249 097 Bigramm-Typen bei 16 015 Wörtern** (mit Marker). Bei einem ungesehenen Kontext fällt das ganze Gewicht auf den Unigram-Term, sonst summierten sich die Wahrscheinlichkeiten nur zu `1 − λ` (Korrektur der ursprünglichen Formel).
**Eigene Ergänzung (nicht auf den Folien):** Add-k (k = 0,01) und die lineare Interpolation. Begründung: Add-1 ist bei V = 16 014 Wörtern zu grob (siehe Aufgabe 4), die Interpolation löst dasselbe Problem wie Backoff mit nur einem Parameter λ und ist leichter zu prüfen. **Backoff (Folie 48) wurde nicht umgesetzt**, Kneser-Ney geht über den Rahmen des Labs hinaus.

## Aufgabe 2 (L2): Auf 80 % des Textes trainieren
**Lösungsmöglichkeiten aus der Vorlesung:** Train und Test trennen (Folie 55), der Testteil darf beim Training nicht vorkommen.
**Was das bedeutet:** Wer auf den Daten testet, auf denen er trainiert hat, misst nur Auswendiglernen.
**Unsere Wahl und Ergebnis (Zellen 1 und 2):** Pool sind die **17 920** eindeutigen Texte aus Part 2. Daraus **3 000** (Seed 42), davon **2 400 Train und 600 Test**, getrennt über ganze Texte, damit kein Satz eines Testtexts im Training liegt. **Warum nur 3 000:** die spaCy-Laufzeit; Folie 9 des Labs `12-IntroductionPreproc_Lab` erlaubt eine dokumentierte Reduktion (`part3_decisions.json`, Schlüssel `begruendung`). Trainings-Tokens: 1 070 846. Das Vokabular wird nur aus Train gebaut, Mindesthäufigkeit 2 (`min_count`), der Rest wird `<UNK>`: **V = 16 014**, im Testteil sind **2,37 %** der Tokens unbekannt (`oov_rate_test`).
**Variante `lm`:** Stoppwörter und Vollformen bleiben, weil ein Sprachmodell den Satzbau modelliert; Wendungen wie `pursuant to` sind der Inhalt. Das weicht bewusst vom Standard-Preprocessing aus Part 2 ab.

## Aufgabe 3 (L3): N-Gramme mit hoher und niedriger Wahrscheinlichkeit
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Rangliste nach Zählung oder nach bedingter Wahrscheinlichkeit, je für Unigramme und Bigramme, und die ungesehenen Fälle getrennt betrachten.
**Was das bedeutet:** Hohe Wahrscheinlichkeit zeigt, was das Modell „sicher“ weiß, niedrige, wo es kaum Belege hat. Ungesehenes bekommt nur durch die Glättung etwas.
**Unsere Wahl und Ergebnis (Zellen 5 und 6, Variante mit Marker):**
- **Hoch, Unigramme:** `the` 0,082, `of` 0,042, `to` 0,032, `in` 0,025, `that` 0,020. Funktionswörter.
- **Hoch, Bigramme (Kontext mindestens 200 Vorkommen):** `pursuant to` 1,00 (426-mal), `accordance with` 1,00, `relation to` 0,994, `native title` 0,993, `ex parte` 0,909. Feste Formeln der Rechtssprache.
- **Niedrig, Unigramme:** die seltensten haben Häufigkeit 2 (Mindesthäufigkeit) und sind Zahlen und Aktenzeichen-Fragmente (`-636`, `001`, `053`).
- **Niedrig, gesehene Bigramme:** `P = 1 / Häufigkeit des Kontexts`; am kleinsten hinter `the` (87 656 Vorkommen): `the 1844` usw. mit P ≈ 1,1·10⁻⁵.
- **Ungesehen** (**15,4 %** aller Test-Bigramme, z. B. `<s> hoy`, `privilege bears`): nur durch Add-1 geglättet, P ≈ 5·10⁻⁵ bis 6·10⁻⁵. Die zwei Niedrig-Tabellen sind nicht direkt vergleichbar (MLE gegen Add-1); genau diese Umverteilung macht Add-1 in Aufgabe 4 schlecht.

## Aufgabe 4 (L4): Perplexität auf den 20 %, „Which model is better?“
**Lösungsmöglichkeiten aus der Vorlesung:** Intrinsische Bewertung (Perplexität, Folien 56 bis 58, 60) oder extrinsische (in einer Anwendung testen). Perplexität misst auf dem Testteil; kleiner ist besser (Folien 62 bis 66).
**Was das bedeutet:** Ein Unigram-Modell mit PP ≈ 721 wählt pro Wortposition effektiv aus 721 Wörtern, das Bigram mit PP ≈ 157 aus 157.
**Unsere Wahl und Ergebnis (Zellen 7 bis 9). λ wird auf 10 % Held-out der Trainingstexte gewählt**, nicht auf dem Test: Held-out-Perplexität mit Marker bei λ = 0,5 / 0,6 / 0,7 / **0,8** / 0,9 / 0,95: 198,1 / 187,0 / 181,1 / **180,8** / 191,5 / 209,9, gewählt **λ = 0,8** (0,7 und 0,8 sind praktisch gleich).

| Modell | Marker ja | Marker nein |
|---|---|---|
| Unigram MLE | **720,9** | 721,7 |
| Unigram Add-1 | 722,4 | 723,2 |
| Bigram MLE | ∞ | ∞ |
| Bigram Add-1 | 966,6 | 964,5 |
| Bigram Add-0,01 | 220,6 | 219,7 |
| Bigram interpoliert, λ = 0,8 | **156,9** | 156,4 |

**Antwort auf „Which model is better?“:** das **Bigram mit Interpolation**, Perplexität **156,9 gegen 720,9** (Headline mit Satzmarkern, wie in der Vorlesung; ohne Marker 156,4 gegen 721,7). Das Bigram MLE ist unendlich, weil 15,4 % der Test-Bigramme nie im Training vorkommen. **Add-1 ist mit 966,6 sogar schlechter als das Unigram**: Bei V = 16 014 gehen bei einem Kontext mit 10 Vorkommen `V/(10+V)`, also rund 99,9 % der Masse an ungesehene Bigramme. Add-0,01 (220,6) und die Interpolation sind besser, weil sie das Unigram-Wissen für Ungesehenes nutzen. Satzmarker ändern wenig. Der Held-out-Wert (180,8) liegt über dem Testwert, weil das Held-out-Modell nur auf 90 % der Trainingstexte gefittet ist.
**Kontrollen (Zelle 9):** Die Wahrscheinlichkeiten über das Vokabular summieren sich zu 1 (gesehener Kontext `the` und ungesehener `</s>`, Toleranz 10⁻⁶), die Train-Perplexität (64,8) liegt unter der Test-Perplexität (156,9), und λ = 0 ergibt exakt Unigram Add-1 (722,399).

## Aufgabe 5 (L5, optional): Vergleich mit `nltk.lm`
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) NLTK bringt fertige Sprachmodelle mit (`nltk.lm`).
**Was das bedeutet:** Es wäre eine Gegenprobe der eigenen Rechnung.
**Unsere Wahl und Ergebnis:** **nicht umgesetzt**, weil die Aufgabe optional ist. Die eigene Rechnung ist über die Kontrollen in Aufgabe 4 geprüft.

## Übergabe (Zelle 10)
`files/part3_decisions.json` enthält Textzahl, Split, `min_count`, V, OOV-Rate, `lambda`, die Perplexitäten aller Zeilen (Bigram MLE als `null`), die Rate ungesehener Bigramme (0,1536 ohne, 0,154 mit Marker), die Headline (720,9 / 156,9), die eigenen Ergänzungen und die Begründung. Part 4 vergleicht seine Out-of-Vocabulary-Rate (30,1 % bei 1 000 Features) mit den 2,37 % hier (volles Vokabular).
