# Part 5 erklärt: Classification II – Neuronale Netze

Notebooks: `results/Part5_Vorabpruefung.ipynb` (Prüfungen V1–V9) und `results/Part5_Classification_NeuralNetworks.ipynb` (Aufgaben) · Entscheidungen maschinenlesbar in `results/files/part5_decisions.json` · Wiederverwendet: `nlp_utils.classification` (Splits, Top-Wörter, Binärvektoren, Naive Bayes, Evaluation)
Grundlage, sonst nichts: Vorlesung *5. Classification II: Neural Networks*, Zusammenfassung *Neuronale Netze*, Lab-Folie *Tasks for today*.

> Alle Entscheidungen fallen auf der **Validierungsmenge**, jede Variante als Mittel über mehrere Seeds. Eine Abweichung vom Lab-Standard wird nur übernommen, wenn sie den Seed-Rauschpegel (Std 0,0145 Makro-F1, V4) übersteigt. Die Testmenge wird nur für die Endergebnisse benutzt. Maß ist Makro-F1 (unbalancierte Klassen, wie in Part 4).

## Umsetzung (Lab-Aufgaben)
1. Häufigste Wörter aus Part 4 wiederverwenden (nur auf Train gezählt).
2. Binärvektoren: Eintrag 1, wenn das Wort im Sample vorkommt (Folie 54).
3. `MLPClassifier` mit 128/64/128 versteckten Neuronen. Eingabe: 1000 Neuronen, Ausgabe: 7 Neuronen mit Softmax (Mehrklassen).
4. Training auf Train, Test auf Test, Vergleich mit Naive Bayes auf denselben Splits.
5. Optional: andere Netzgrößen.

Nachgerechnet (im Haupt-Notebook): Kreuzentropie-Beispiel Folie 30/31 ($J(W)=1{,}03$), der Vorwärtsdurchlauf von Hand stimmt mit `predict_proba` überein, die Parameterzahl (145 607) stimmt mit scikit-learn überein.

## Entscheidungen der Vorab-Prüfungen

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Stimmt der Projektstand? | Keine gemeinsamen Texte in Train/Val/Test. Naive Bayes reproduziert Part 4 (Test 0,312 / Makro-F1 0,223). | Splits und 7 Klassen aus Part 4 unverändert. |
| V2 | Wie sehen die Binärvektoren aus? | 8,1 % Einsen, 81 Wörter je Dokument im Mittel, keine leeren Vektoren. | Keine Sonderbehandlung, keine Skalierung. |
| V3 | Eingabe- und Ausgabeschicht? | 1000 Eingaben, 7 Ausgaben mit Softmax, 145 607 Parameter bei 13 306 Beispielen. | Architektur 1000-128-64-128-7. Labels übernimmt scikit-learn. |
| V4 | Zufallsstreuung durch Seed? | Val-Makro-F1 0,264–0,295, Std 0,0145. | Mittel über Seeds, Std ist die Schwelle für alle Änderungen. |
| V5 | Überanpassung? | Train-Accuracy 0,999. Val-Verlust ab Epoche 2 am niedrigsten und danach stark steigend (1,48 → 4,77). | Starke Überanpassung. Kein Early Stopping (nicht in den Unterlagen), `max_iter` 200 mit sklearn-Abbruch, Gegenmaßnahme über V8. |
| V6 | Aktivierung (ReLU, tanh, Sigmoid)? | 0,278 / 0,268 / 0,284 (Sigmoid +0,006, im Rauschen, dreimal so langsam). | **ReLU**. |
| V7 | Lernrate? | 0,0001: 0,266 (143 Epochen), 0,001: 0,278, 0,01: 0,262. | **0,001** (Standard). |
| V8 | Regularisierung (alpha)? | 0,0001: 0,278, 0,01: 0,282, 0,1: 0,296, 1,0: 0,300. | **alpha = 1,0** (Vorsprung 0,023 > Rauschpegel). Der beste Wert liegt am Rand des geprüften Bereichs. |
| V9 | Globale oder Pro-Klasse-Wortliste? | 0,278 gegen 0,295 (Vorsprung 0,017, nur knapp über 0,0145). | **Pro Klasse**, knappste Entscheidung. Abweichung von Part 4 (dort global für Naive Bayes). |

Grenze: V6–V9 wurden einzeln entschieden. Alpha 1,0 und die Pro-Klasse-Liste zusammen ergeben auf Val 0,298 (Aufgabe 4), also nicht die Summe der Einzelgewinne.

## Entscheidung im Haupt-Notebook
| Frage | Ergebnis | Entscheidung |
|---|---|---|
| Andere Netzgröße (Aufgabe 6, 2 Seeds auf Val)? | 32: 0,287, 128/64: 0,313, Lab 128/64/128: 0,284, 256/128/256: 0,298 | **128/64** schlägt das Lab-Netz um 0,029 (> 0,0145). Bestätigung auf Test (5 Seeds): Makro-F1 0,295 gegen 0,277. Die Streuung in Aufgabe 4 liegt bei 0,021, der Vorsprung ist also nur knapp mehr als eine Standardabweichung. |
| Welches Netz ist die Referenz für Aufgabe 4 und 5? | – | Das Lab-Netz 128/64/128, wie von der Aufgabe verlangt. 128/64 wird zusätzlich genannt. |

## Test-Ergebnis (Aufgabe 4 und 5)
| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Netz 128/64/128 (Mittel 5 Seeds) | 0,406 ± 0,011 | 0,293 | 0,270 | 0,277 ± 0,014 |
| Netz 128/64 (Mittel 5 Seeds) | 0,433 ± 0,010 | – | – | 0,295 ± 0,010 |

- Das Netz ist beim Makro-F1 in 6 von 7 Klassen besser als Naive Bayes (`distinguished` gleich). Die Accuracy der Mehrheitsklasse erreicht es nicht.
- Überanpassung: Train-Accuracy 0,998 gegen Test 0,41, trotz alpha 1,0. Nur 30,5 % der Test-Vorhersagen haben p > 0,9, davon sind 59 % richtig (schlecht kalibriert).
- Der Vergleich ist kein reiner Modellvergleich: Das Netz nutzt Binärvektoren und die Pro-Klasse-Liste, Naive Bayes Zählvektoren und die globale Liste (Referenz aus Part 4).

## Task 4 aus der Vorlesung (Folie 39), gerechnet
- Lernrate zu klein: 143 statt 35 Epochen, schlechterer F1. Zu groß: größte Streuung, schlechterer Mittelwert.
- Alle Startgewichte 0: Das Netz sagt nur `cited` voraus (Val-Makro-F1 0,090). Alle Startgewichte 0,1: Neuronen einer Schicht bleiben identisch (Symmetrie).

## Manuelle Analyse
- Häufigste Verwechslungen: `referred to` → `cited` (133), `cited` → `referred to` (92), `applied` → `cited` (82).
- Die Wörter geben kaum Hinweise darauf, *wie* ein Fall zitiert wird. Das begrenzt Naive Bayes und das Netz gleichermaßen.

## Technische Hinweise
- `scikit-learn` ist neu in `environment.yml` und `pyproject.toml`.
- Die Notebooks erwarten die Daten unter `data/legal-text-classification/` (nicht im Repo). Das Haupt-Notebook liest `results/files/part5_decisions.json`, das das Vorab-Notebook schreibt.
- Auf diesem Rechner stört MATLAB im PATH die MKL-Bibliothek der conda-Umgebung (Absturz bei der ersten Matrixmultiplikation). Wer die Notebooks außerhalb von PyCharm startet, nimmt MATLAB aus dem PATH.
