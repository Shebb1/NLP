# Part 4 erklärt: Classification I – Naive Bayes

Notebook: `results/Part4_Classification_NaiveBayes.ipynb` · Wiederverwendet: `nlp_utils.load_dataset`, `filter_text`, `preprocess_series`
Grundlage, sonst nichts: Vorlesung *4. Classification I*, Zusammenfassung *Klassifikation im NLP*, Lab-Folie *Tasks for today*.

> Alle Entscheidungen fallen auf der **Validierungsmenge**. Die Testmenge wird nur einmal am Ende benutzt. Entscheidungsmaß ist Makro-F1, weil die Klassen unbalanciert sind (Folie 61/62).

## Implementierung
Naive Bayes ist von Hand nach Folie 50 umgesetzt, weil scikit-learn nicht im Projekt ist:
1. Prior `P(c) = N_c / N`
2. OOV-Wörter verwerfen
3. Laplace-Likelihood `p(w|c) = (count(w,c)+1) / (Σ count(w,c) + |V|)`
4. Scoring `argmax_c P(c)·Π p(w_i|c)`, gerechnet in Log-Form

Ein Selbsttest rechnet das Beispiel von Folie 44–48 nach: `P(−)P(S|−) = 6,1e−5` und `P(+)P(S|+) = 3,2e−5`.

## Entscheidungen

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| P1 | Sind die Labels da? | `case_outcome` hat 0 NaN, 10 Klassen. `case_text` hat 176 NaN. | Spalte direkt als Label nutzen. |
| P2 | Duplikate und Widersprüche | 6 889 doppelte Texte, davon 1 014 Texte mit mehr als einem Label | Texte mit Widerspruch raus, übrige Duplikate auf ein Exemplar. Es bleiben 16 906 Texte. Kein Text kann in Train und Test landen. |
| P3 | Reicht ein zufälliger 80/10/10-Split? | Größte Abweichung eines Klassenanteils zu Train: 1,31 Prozentpunkte (`cited`) | Zufallssplit mit Seed 42 bleibt (80/10/10 laut Zusammenfassung). |
| P4 | Alle 10 Klassen oder nur ein Teil? | `affirmed`, `approved` und `related` haben 14, 9 und 8 Val-Beispiele bei einer Precision von 0,05–0,16. | Diese 3 Klassen weglassen (Lab: „only use part of them“). Es bleiben **7 Klassen**. |
| P5 | Top-1000 global oder pro Klasse? | Makro-F1 global 0,245, pro Klasse 0,241. Die Listen teilen 916 von 1000 Wörtern. | **Globale Top-1000** aus Train. |
| P6 | Wörter außerhalb der 1000 | 30,1 % der Tokens sind OOV. Verwerfen: 0,245, `<UNK>`-Feature: 0,242 | **Verwerfen**, wie auf Folie 46. |
| P7 | „Leere“ Samples | 0 leere Samples in Train, Val und Test | Keine Sonderbehandlung. Im Fall der Fälle entscheidet der Prior (`cited`). |
| P8 | Log oder direktes Produkt? | Beim Produkt laufen 42,7 % der Dokumente für alle Klassen auf 0 (Underflow). Makro-F1 0,183 statt 0,245 | **Log** (Folie 53). |
| P9 | Laplace +1 oder keine Glättung? | Ohne Glättung hat jedes Dokument bei mindestens einer Klasse −∞. Die Accuracy steigt auf 0,464, der Makro-F1 fällt auf 0,091. | **Laplace +1.** |

## Test-Ergebnis (Aufgabe 4)
- **Naive Bayes:** Accuracy 0,312, Makro-P 0,224, Makro-R 0,240, Makro-F1 0,223. Mikro-P, -R und -F1 sind gleich der Accuracy, weil jede Instanz genau ein Label hat.
- **Vergleich „immer `cited`“:** Accuracy 0,447, Makro-F1 0,088.
- **Bewertung nach Folie 66 („Is this a good model?“):** Die Accuracy ist schlechter als bei der Mehrheitsklasse, der Makro-F1 aber 2,5-mal so hoch. Das Modell erkennt die kleinen Klassen teilweise, verliert dafür bei `cited` (Recall 0,42).
- **Häufigste Verwechslungen:** `cited` → `referred to` (124), `referred to` → `cited` (83), `cited` → `applied` (83).

## Manuelle Analyse
- Entschieden wird über Themenwörter wie `discovery`, `patent` oder `tribunal`, nicht über Hinweise auf die Zitierart. Ein oft wiederholtes Wort dominiert die Summe.
- Die Top-Wörter sind in allen Klassen fast gleich (`not`, `v`, `court`, …). Die 1000 häufigsten Wörter tragen deshalb wenig Information darüber, *wie* ein Fall zitiert wird. Das begrenzt das Ergebnis.
