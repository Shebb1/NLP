# Part 4 erklärt: Classification I, Naive Bayes

- **Notebook:** `results/Part4_Classification_NaiveBayes.ipynb` (Zellnummern unten sind Indizes in diesem Notebook). Code: `nlp_utils/classification.py`, Test `tests/test_classification.py`.
- **Foliensätze:** Vorlesung *4. Classification I* (Folien 37/38, 46, 47, 50, 53, 59 bis 64, 66), Zusammenfassung *Klassifikation im NLP*, Lab *Tasks for today* (A1 bis A4).
- **Entscheidungsdatei:** `results/files/part4_decisions.json` (Klassen, Splitgrößen, Val-Entscheidungen, Test-Kennzahlen, Konfusionsmatrix). Part 5, 6 und 7 lesen sie.
- **Übernommen aus Part 2 und 3:** Zelle 1 liest `part2_decisions.json` und `part3_decisions.json`, prüft den SHA-256 von `preprocessing.py` gegen Part 2 (die Token-Caches gelten nur für diese Funktion) und nimmt Seed 42 aus Part 2. Die Zählungen aus Part 2 (1 014 Widerspruchstexte) werden in Zelle 5 gegen die Neuberechnung geprüft. Aus Part 3 kommt die Vergleichszahl für unbekannte Wörter (2,37 %, Zelle 19).

> Alle Entscheidungen fallen auf der **Validierungsmenge** (Val). Die Testmenge wird nur einmal am Ende benutzt. Entscheidungsmaß ist Makro-F1, weil die Klassen unbalanciert sind (Folie 61/62).

## Kurz erklärt: die Fachbegriffe dieses Parts
- **Naive Bayes:** ein Klassifikator, der pro Klasse `Prior × Produkt der Wort-Likelihoods` ausrechnet und die Klasse mit dem größten Wert nimmt. „Naiv“, weil er annimmt, dass Wörter sich gegenseitig nicht beeinflussen.
- **Prior `P(c)`:** wie häufig eine Klasse im Training ist. **Likelihood `p(w|c)`:** wie häufig ein Wort in dieser Klasse vorkommt.
- **Laplace-Glättung (+1):** jede Wortzählung um 1 erhöhen, damit nie eine Wahrscheinlichkeit 0 entsteht (Folie 47).
- **Bag-of-Words:** ein Dokument wird nur durch Wortzählungen beschrieben, die Reihenfolge fällt weg (Folie 37/38).
- **OOV (out of vocabulary):** Wörter außerhalb der gewählten 1 000 Features.
- **Precision:** Anteil der Vorhersagen einer Klasse, die stimmen. **Recall:** Anteil der Dokumente einer Klasse, die gefunden werden. **F1:** harmonisches Mittel beider.
- **Makro-F1:** F1 je Klasse berechnen und *gleich gewichtet* mitteln, kleine Klassen zählen so mit (Folie 61/62). **Mikro:** alle Entscheidungen zusammenzählen; bei genau einem Label je Dokument gleich der Accuracy.

---

## Aufgabe 1 (A1): Klassenlabels prüfen und bereitstellen (bei vielen Klassen nur einen Teil)
**Lösungsmöglichkeiten aus der Vorlesung:** Alle Klassen nehmen oder, laut Lab-Folie, nur einen Teil („feel free to only use part of them“). Vorher gilt die Vorlesungsregel „nur auf Train trainieren, auf Test evaluieren“: Gleiche Texte in beiden Mengen würden sie unterlaufen.
**Was das bedeutet:** Zu seltene Klassen haben so wenige Val-Beispiele, dass ein einziges Dokument die Kennzahl stark verschiebt. Doppelte Texte würden Train und Test verbinden (Leakage).
**Unsere Wahl und Ergebnis:**
- **P1 (Zelle 3):** `case_outcome` hat 0 NaN und 10 Klassen; `case_text` hat 176 NaN.
- **P2 (Zellen 5, 6):** Von 24 809 Texten ohne NaN sind **6 889 überzählige Zeilen** (Duplikate). Es bleiben 17 920 eindeutige Texte, von denen **1 014** verschiedene Labels tragen (Texte, nicht Zeilen). Diese 1 014 werden komplett entfernt (kein richtiges Label bestimmbar), die übrigen Duplikate auf ein Exemplar reduziert: **16 906 Texte**. Kein Text liegt dann in Train und Test.
- **P3 (Zellen 7, 8):** Größte Abweichung eines Klassenanteils zwischen den Mengen 1,31 Prozentpunkte (`cited`). Der einfache Zufallssplit 80/10/10 mit Seed 42 bleibt (Zusammenfassung nennt 80/10/10): 13 524 / 1 690 / 1 692.
- **P4 (Zellen 13 bis 15):** `affirmed`, `approved`, `related` haben 14, 9 und 8 Val-Beispiele (weniger als `min_val_support` = 30) bei Precision 0,05 bis 0,16. Makro-F1 mit allen 10 Klassen: 0,212. Diese drei Klassen entfallen, es bleiben **7 Klassen**. Splitgrößen danach: **13 306 / 1 659 / 1 665** (`split_sizes.nach_klassenfilter`).
**Eigene Ergänzung:** die Schwelle von 30 Val-Beispielen, die Mehrheitsklassen-Baseline („immer `cited`“) und die Prüfung P2 sind unsere Zutaten, begründet durch die Zahlen oben.

## Aufgabe 2 (A2): Die 1 000 häufigsten Wörter finden (optional: pro Klasse)
**Lösungsmöglichkeiten aus der Vorlesung:** Bag-of-Words-Features aus einer Wortliste (Folie 37/38). Die Liste kann global (ganzes Train) oder pro Klasse gebildet werden (Lab: „optional: per class“).
**Was das bedeutet:** Global heißt: die 1 000 häufigsten Wörter im ganzen Train. Pro Klasse heißt: die häufigsten je Klasse, reihum zusammengeführt, bis 1 000 verschiedene Wörter erreicht sind. Gezählt wird nur auf Train, damit nichts aus Val oder Test einfließt.
**Unsere Wahl und Ergebnis (P5, Zellen 16 bis 18):** Val-Makro-F1 **global 0,245** gegen **pro Klasse 0,240** (`macro_f1_global` 0,2453, `macro_f1_pro_klasse` 0,2405; das Notebook schreibt 0,240). Die Listen teilen **916 von 1 000 Wörtern**, die Top-Wörter sind in allen Klassen fast gleich (`not`, `v`, `court`, `case`, …). **Entscheidung: global.**

## Aufgabe 3 (A3): Naive Bayes mit den 1 000 Wörtern; Wörter außerhalb und „leere“ Samples
**Lösungsmöglichkeiten aus der Vorlesung:** Die vier Schritte auf Folie 50: (1) Prior `P(c) = N_c/N`, (2) OOV-Wörter verwerfen (Folie 46/50) oder auf `<UNK>` abbilden, (3) Laplace-Likelihood `(count(w,c)+1) / (Σ count + |V|)` (Folie 47), (4) `argmax P(c)·Π p(w_i|c)`, in Log-Form (Folie 53: „small numbers, common to use log“). Dazu Glättung ja oder nein.
**Was das bedeutet:** Naive Bayes wurde von Hand umgesetzt, weil Folie 50 die vier Schritte vorgibt und sie so sichtbar werden. Die Formeln werden in `tests/test_classification.py` (`test_naive_bayes_hand_example`) an einem eigenen Mini-Beispiel nachgerechnet, nicht an dem der Folie. Das Produkt vieler kleiner Zahlen unterläuft auf 0, der Logarithmus verwandelt es in eine Summe.
**Unsere Wahl und Ergebnis (Val):**
- **P6, OOV (Zelle 19):** **30,1 %** der Val-Tokens liegen außerhalb der 1 000 Features (Part 3 hatte 2,37 % bei vollem Vokabular; Vorlesung Folie 46). Verwerfen: Makro-F1 0,245, `<UNK>`-Feature: 0,242. **Entscheidung: verwerfen.**
- **P7, leere Samples (Zelle 21):** 0 leere Samples in Train, Val und Test (jeder Text enthält mindestens ein Feature-Wort). Der Fall wird trotzdem vorgeführt: Ein Dokument mit leerer Tokenliste geht durch `predict_nb` und ergibt den Prior, die Klasse `cited`. Keine Sonderbehandlung.
- **P8, Log oder Produkt (Zelle 23):** Beim Produkt läuft der Score bei **42,7 %** der Val-Dokumente für alle Klassen auf 0, die Entscheidung fällt dann auf die erste Klasse (`applied`), also willkürlich: Makro-F1 **0,183 statt 0,245**. **Entscheidung: Log.**
- **P9, Laplace oder keine Glättung (Zelle 25):** Ohne Glättung hat jedes Val-Dokument bei mindestens einer Klasse −∞, das Modell sagt für alle 1 659 Dokumente `cited` voraus. Die Accuracy steigt auf 0,464, der Makro-F1 fällt auf **0,090** (0,0905). **Entscheidung: Laplace +1.**

## Aufgabe 4 (A4): Split, Training nur auf Train, Inferenz auf Test, Maße, manuelle Analyse
**Lösungsmöglichkeiten aus der Vorlesung:** Accuracy, Precision, Recall, F1, Makro gegen Mikro (Folien 59 bis 64), und die Frage „Is this a good model?“ (Folie 66).
**Was das bedeutet:** Accuracy allein täuscht bei unbalancierten Klassen: „immer die häufigste Klasse“ hat schon 0,447. Makro-F1 bestraft, wenn kleine Klassen nie erkannt werden.
**Unsere Wahl und Ergebnis (Zellen 27 bis 33, einmalig auf Test):**
- **Naive Bayes:** Accuracy **0,312**, Makro-P 0,224, Makro-R 0,240, **Makro-F1 0,223**. Mikro-Werte gleich der Accuracy (ein Label je Instanz).
- **Immer `cited`:** Accuracy 0,447, Makro-F1 0,088. Bewertung nach Folie 66: Die Accuracy ist schlechter, der Makro-F1 aber 2,5-mal so hoch. Das Modell erkennt kleine Klassen teilweise und verliert dafür bei `cited` (Recall 0,42).
- **Häufigste Verwechslungen** (Konfusionsmatrix): `cited` → `referred to` (124), `referred to` → `cited` (83), `cited` → `applied` (83).
- **Manuelle Analyse (Zelle 31), 3 richtige und 5 falsche Fälle:** In den richtigen entscheiden Themenwörter (`fair`, `reasonable`, `bias` für `applied` bei einem Befangenheitstest; `ltd`, `pty`, `financial` für `cited`). In den falschen kippen Themenwörter mit hoher Anzahl im Text (`discovery` 8,3, `mark` 6,2, `appellant` 4,8). Beobachtung an diesen acht Beispielen: Ein häufig wiederholtes Wort trägt viel zur Summe bei, weil jedes Vorkommen einzeln mitzählt. Das ist eine Beobachtung, kein Beweis für alle Fälle.
- **Gegenprobe (Zelle 32):** Das Modul `nlp_utils.classification` liefert dieselben Test-Metriken wie das Notebook (Toleranz 10⁻⁹).
**Grenze:** Die Top-Wörter sind in allen Klassen fast gleich, die 1 000 häufigsten Wörter tragen das Thema des Falls, nicht die Zitierart. Das begrenzt das Ergebnis.

## Übergabe (Zelle 33)
`files/part4_decisions.json`: Klassen, Splitgrößen vor und nach dem Klassenfilter, Val-Entscheidungen (P5, P6, P8, P9), Test-Kennzahlen insgesamt und je Klasse, Konfusionsmatrix, Mehrheitsklasse. Part 5 prüft damit seine Splitgrößen und vergleicht gegen 0,312 / 0,223; Part 6 und 7 ebenso.
