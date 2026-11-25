# Part 5 erklärt: Classification II, Neuronale Netze

- **Notebooks:** `results/Part5_Vorabpruefung.ipynb` (Prüfungen V1 bis V9, Code eingefroren) und `results/Part5_Classification_NeuralNetworks.ipynb` (Aufgaben; Zellnummern unten sind Indizes in diesem Notebook). Code: `nlp_utils/classification.py`.
- **Foliensätze:** Vorlesung *5. Classification II: Neural Networks* (Folien 8, 15, 18 bis 21, 23, 24 bis 46, 33 bis 40, 53, 54, 56, 59, 60), Zusammenfassung *Neuronale Netze*, Lab *Tasks for today* (L1 bis L5).
- **Entscheidungsdatei:** `results/files/part5_decisions.json`. Das Vorab-Notebook schreibt die Entscheidungen, das Haupt-Notebook ergänzt unter `results` die Endergebnisse. Part 6 und 7 lesen sie.
- **Übernommen aus Part 4:** Splits und Klassen über `load_part4_splits`. Zelle 1 liest `part4_decisions.json` und prüft per `assert` Splitgrößen (13 306 / 1 659 / 1 665) und die 7 Klassen. Naive Bayes wird neu gerechnet und gegen `part4_decisions.json` geprüft (Zelle 16).

> Alle Entscheidungen fallen auf der **Validierungsmenge**, jede Variante als Mittel über mehrere Seeds. Eine Abweichung vom Lab-Standard wird nur übernommen, wenn sie den **Seed-Rauschpegel** übersteigt (Standardabweichung 0,0145 Makro-F1, V4). Die Testmenge wird nur für Endergebnisse benutzt.

## Kurz erklärt: die Fachbegriffe dieses Parts
- **Neuron / Schicht:** Ein Neuron bildet eine gewichtete Summe seiner Eingaben und schickt sie durch eine **Aktivierungsfunktion** (ReLU, tanh, Sigmoid, Folie 18 bis 20). Mehrere Schichten (Eingabe, versteckte, Ausgabe) ergeben das Netz.
- **Softmax:** wandelt die 7 Ausgabewerte in Wahrscheinlichkeiten um, die sich zu 1 addieren; die Klasse mit dem höchsten Wert gewinnt (Mehrklassen, Folie 21). **Sigmoid** passt dagegen zu zwei Klassen.
- **Kreuzentropie:** der Verlust, den das Training minimiert: der negative Mittelwert des Logarithmus der Wahrscheinlichkeit, die das Netz der richtigen Klasse gibt (Folien 30/31).
- **Backpropagation / Mini-Batch:** Die Gewichte werden mit dem Gradienten des Verlusts verbessert. Batch nutzt alle Daten je Schritt, stochastisch ein Beispiel, Mini-Batch eine kleine Gruppe (Folie 40, sklearn-Standard: 200).
- **Lernrate:** Schrittweite der Gewichtsänderung (Folien 33 bis 39). **alpha:** Stärke der L2-Regularisierung (Strafe für große Gewichte).
- **Überanpassung (Overfitting):** Das Netz lernt die Trainingsdaten auswendig und generalisiert schlecht (hohe Varianz, Folie 59). Abhilfen laut Folie 60: mehr Daten, Regularisierung, Dropout, Datenaugmentation.
- **Seed:** Startwert des Zufallsgenerators. Verschiedene Seeds geben verschiedene Netze; die Streuung ist der **Rauschpegel**.
- **Kalibrierung:** ob „p = 0,9“ wirklich in 90 % der Fälle stimmt.

---

## Aufgabe 1 (L1): Die häufigsten Wörter aus Part 4 wiederverwenden
**Lösungsmöglichkeiten aus der Vorlesung:** Wortliste global oder pro Klasse (Lab: „optional: per class“), gezählt nur auf Train.
**Was das bedeutet:** Die 1 000 Wörter sind die Eingabedimensionen des Netzes. Zählt man auch auf Val/Test, fließt Wissen aus diesen Mengen ein.
**Unsere Wahl und Ergebnis (V9 im Vorab-Notebook, Zelle 3):** **Pro-Klasse-Liste** (`per_class_top_words`), Überschneidung mit der globalen Liste **916 von 1 000 Wörtern**. Beide Listen sehen am Anfang gleich aus (`not`, `v`, `court`, …).
**V9 offen eingeordnet:** Entschieden wurde im Vorab-Notebook bei alpha 0,0001: Pro-Klasse 0,2948 gegen global 0,2779 (Vorsprung 0,017, knapp über dem Rauschpegel 0,0145). Beim späteren Endwert alpha 1,0 ist kein Vorteil messbar: Pro-Klasse 0,2982 (5 Seeds, Std 0,0206, Zelle 12) gegen global 0,3005 (V8, 3 Seeds). Die Liste bleibt trotzdem, weil das Lab sie erlaubt und Part 6 darauf aufbaut. Neu entschieden wird nicht, das kostet über 5 Stunden Rechenzeit für einen Unterschied im Rauschen.

## Aufgabe 2 (L2): Binärvektoren für den ganzen Datensatz
**Lösungsmöglichkeiten aus der Vorlesung:** One-hot, Bag-of-Words-Zählung oder **Binärvektor** (Folien 53, 54, 56). Folie 54: „word x exists in the sample“.
**Was das bedeutet:** Jedes Dokument wird ein Vektor aus 1 000 Nullen und Einsen: 1, wenn das Wort vorkommt. Die Häufigkeit geht verloren, die Länge zählt nicht mehr mit.
**Unsere Wahl und Ergebnis (Zelle 5):** Binärvektoren, Form 13 306 / 1 659 / 1 665 × 1 000, Werte 0/1. **7,9 % Einsen** für die tatsächlich benutzte Pro-Klasse-Liste (im Beispiel-Dokument 30 von 1 000 Wörtern). **8,1 %** gilt nur für die globale Liste (V2). Keine leeren Vektoren, keine Skalierung.

## Aufgabe 3 (L3): Das Netz 128/64/128, Eingabe- und Ausgabeschicht
**Lösungsmöglichkeiten aus der Vorlesung:** Aktivierung Sigmoid, tanh oder ReLU (Folie 8, 18 bis 20); Ausgabe Sigmoid bei zwei, **Softmax bei mehreren Klassen** (Folie 21); Struktur Eingabe – versteckte Schichten – Ausgabe (Folie 15); Training per Mini-Batch-Gradientenabstieg mit Backpropagation (Folien 24 bis 46).
**Was das bedeutet:** Die Eingabeschicht hat so viele Neuronen wie Vokabelwörter (1 000), die Ausgabeschicht eines je Klasse (7). Dazwischen die drei versteckten Schichten mit 128, 64 und 128 Neuronen.
**Unsere Wahl und Ergebnis (Zellen 8 bis 10):** `MLPClassifier` 1000-128-64-128-7, **145 607 Parameter** (von Hand nachgerechnet und von scikit-learn bestätigt), Softmax, Adam und Mini-Batch (sklearn-Standard). Der Vorwärtsdurchlauf von Hand stimmt mit `predict_proba` überein. Die Kreuzentropie liegt auf Val bei 2,243 und damit über dem Wert des reinen Ratens bei 7 Klassen (`ln 7` = 1,946): Das Netz ist bei falschen Vorhersagen oft sehr sicher, das bestraft die Kreuzentropie. Die Folienbeispiele (Folie 30/31) werden nur zitiert, gerechnet wird mit den Daten dieses Notebooks.
**Vorab-Entscheidungen (Val-Makro-F1, 3 Seeds):**

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Stimmt der Projektstand? | Keine gemeinsamen Texte in Train/Val/Test. Naive Bayes reproduziert Part 4 (0,312 / 0,223). | Splits und Klassen aus Part 4 |
| V3 | Ein-/Ausgabe | 1 000 Eingaben, 7 Ausgaben, 145 607 Parameter bei 13 306 Beispielen | Architektur 1000-128-64-128-7 |
| V4 | Seed-Streuung | Val-Makro-F1 0,264 bis 0,295, Std 0,0145 | Mittel über Seeds, Std als Schwelle |
| V5 | Überanpassung? | Train-Accuracy 0,999, Val-Verlust ab Epoche 2 am niedrigsten und dann steigend (1,48 → 4,77) | starke Überanpassung; kein Early Stopping (nicht in den Unterlagen), `max_iter` 200 |
| V6 | Aktivierung | ReLU 0,278, tanh 0,268, Sigmoid 0,284 (+0,006, im Rauschen, dreimal so langsam) | **ReLU** |
| V7 | Lernrate | 0,0001: 0,266 (143 Epochen); 0,001: 0,278 (35 Epochen); 0,01: 0,262 | **0,001** |
| V8 | alpha | 0,0001: 0,278; 0,01: 0,282; 0,1: 0,296; 1,0: 0,300 | **alpha = 1,0** (Vorsprung 0,023 > 0,0145); der beste Wert liegt am Rand des geprüften Bereichs |
| V9 | Wortliste | siehe Aufgabe 1 | Pro Klasse, knappste Entscheidung |

**Warum nicht gegen Überanpassung mit Dropout oder Augmentation?** Folie 60 nennt vier Abhilfen. `MLPClassifier` bietet nur die L2-Regularisierung über alpha; Dropout und Datenaugmentation gibt es in scikit-learn nicht (V8-Text). Early Stopping steht nicht in den Unterlagen. Grenze: V6 bis V9 wurden einzeln entschieden; alpha 1,0 und die Pro-Klasse-Liste zusammen ergeben 0,298 auf Val, nicht die Summe der Einzelgewinne.
**Eigene Ergänzung:** die Entscheidungsregel mit Rauschpegel, Adam als Solver, die Kalibrierungsanalyse (Aufgabe 4).

## Aufgabe 4 (L4): Auf Train trainieren, auf Test testen, Maße, Vergleich mit Naive Bayes
**Lösungsmöglichkeiten aus der Vorlesung:** Accuracy, Precision, Recall, F1, Makro und Mikro (Part 4, Folien 59 bis 64); Vergleich auf denselben Splits.
**Was das bedeutet:** Ein einzelner Lauf hängt am Zufall (Seed). Deshalb Hauptmodell mit Seed 42 plus Mittel über 5 Seeds.
**Unsere Wahl und Ergebnis (Zellen 11 bis 17, Test):**

| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes, globale Liste (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Naive Bayes, Pro-Klasse-Liste | 0,318 | 0,229 | 0,243 | 0,228 |
| Netz 128/64/128, Seed 42 | 0,416 | 0,304 | 0,273 | 0,280 |
| Netz 128/64/128, Mittel 5 Seeds | 0,406 ± 0,011 | 0,293 | 0,270 | 0,277 ± 0,014 |
| Netz 128/64, Mittel 5 Seeds | 0,433 ± 0,010 | – | – | 0,295 ± 0,010 |

(± ist die Standardabweichung über die 5 Seeds.)
- **Seed 42 gegen Naive Bayes:** höherer F1 in 6 von 7 Klassen (`distinguished` gleich, 0,147). Das sind Seed-42-Zahlen, keine Mittel.
- **Überanpassung:** Train-Accuracy **0,998** gegen Test **0,41**, selbst mit alpha 1,0. Nur 30,5 % der Test-Vorhersagen haben p > 0,9, davon sind 59 % richtig: schlecht kalibriert.
- **Verwechslungen:** `referred to` → `cited` (133), `cited` → `referred to` (92), `applied` → `cited` (82). Wie bei Naive Bayes dominiert `cited`.
- **Einschränkung:** Der Vergleich ist kein reiner Modellvergleich (Binärvektoren auf der Pro-Klasse-Liste gegen Zählvektoren auf der globalen). Die Wortliste erklärt den Abstand aber nicht: Naive Bayes auf der Pro-Klasse-Liste liegt nur 0,005 höher als auf der globalen und bleibt 0,049 unter dem Netz.
- **Task 4 der Vorlesung (Folie 39, Zellen 23 bis 24):** Zu kleine Lernrate: 143 statt 35 Epochen, die F1-Unterschiede (0,266 / 0,278 / 0,262) liegen im Seed-Rauschen. Alle Startgewichte 0: Das Netz sagt nur `cited` voraus (Val-Makro-F1 0,090). Alle Startgewichte 0,1: Die Neuronen einer Schicht bleiben identisch (Symmetrie). Darum werden Gewichte zufällig gestartet.

## Aufgabe 5 (L5, optional): Andere Netzgrößen
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) kleiner (32), zwei Schichten (128/64), größer (256/128/256).
**Was das bedeutet:** Mehr Parameter heißt mehr Kapazität, aber auch mehr Auswendiglernen.
**Unsere Wahl und Ergebnis (Zellen 19 bis 21, 2 Seeds, Val):** 32 → 0,287 (Train-Accuracy 0,80), **128/64 → 0,312**, Lab 128/64/128 → 0,284, 256/128/256 → 0,298. 128/64 schlägt das Lab-Netz um 0,029 (> 0,0145), Test (5 Seeds): Makro-F1 0,295 gegen 0,277, Accuracy 0,433 gegen 0,406. Der Vorsprung ist nur knapp mehr als eine Standardabweichung (0,021 auf Val, siehe Aufgabe 1), die Tendenz bestätigt sich auf Test, ist aber klein.
**Entscheidung:** Das **Lab-Netz 128/64/128 bleibt das Referenzmodell** für Aufgabe 4 und für Part 6 (die Aufgabe verlangt es, und Part 6 übernimmt das Netz); 128/64 wird zusätzlich genannt. Das 128/64-Netz hat den höchsten Makro-F1 der Reihe, aber der Abstand liegt im Rauschen.

## Übergabe (Zelle 29)
`part5_decisions.json` mit den Vorab-Schlüsseln (Vokabular, Architektur, alpha, Rauschpegel, Evidenz V6 bis V9) und neu `results`: Anteil Einsen (0,079; 0,081 für die globale Liste), 145 607 Parameter, Train- und Val-Mittel, Test Seed 42, Test-Mittel und Streuung über 5 Seeds, Werte je Klasse, Netzgrößen-Tabelle, Test 128/64, Naive Bayes auf der Pro-Klasse-Liste. Part 6 liest alles davon, was es als Vergleichszahl braucht.

## Technische Hinweise
- `scikit-learn` steht in `environment.yml` und `pyproject.toml`. Die Daten liegen unter `data/legal-text-classification/` (nicht im Repo).
- Reihenfolge: erst das Vorab-Notebook, dann das Haupt-Notebook (Lauf ca. 60 bis 75 Minuten).
- Auf diesem Rechner stört MATLAB im PATH die MKL-Bibliothek der conda-Umgebung. Außerhalb von PyCharm die Umgebung aktivieren und MATLAB aus dem PATH nehmen.
