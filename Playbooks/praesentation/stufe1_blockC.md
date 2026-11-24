# Stufe 1, Block C: Folien 12 bis 17 (Sprecher Dimitriadis, ca. 6,5 min)

Quelle aller Zahlen: `Docs/Gesamtuebersicht_Parts.md` (Abschnitt in "Quelle" je Folie). Folienbeispiele aus der Vorlesung werden nirgends als Daten verwendet; Wortpaare und Zahlen stammen aus unserem Datensatz.
Offene Lücken, die im Block benannt werden: Part 7 steht auf Val statt Test; nur 3 Seeds je Variante in Part 6 V6/V8; Part-6-V8 ist knapp (Vorsprung 0,0147 bei Rauschen 0,0119).

---

## Folie 12: Part 6 Methode: word2vec-Mittelwert ersetzt die Binärvektoren

- Eingabe: Mittelwert der Wort-Embeddings, 300 statt 1000 Werte
- Vortrainiertes Google-News-Modell, Wörter ohne Vektor werden übersprungen
- Standard-Netz aus Part 5 kollabiert bei alpha 1,0
- Unsere Entscheidung: alpha = 0,0001

**Grafik:** G7 (alpha gegen Val-Makro-F1: 0,0001: 0,260; 0,01: 0,259; 0,1: 0,251; 1,0: 0,090)

**Sprechernotiz (ca. 95 Wörter):**
Ich übernehme bei Part 6. Die Frage ist: Hilft es, wenn das Netz statt Binärvektoren dichte Wortbedeutungen bekommt? Wir nehmen das vortrainierte word2vec-Modell von Google News und mitteln die Vektoren aller Wörter eines Urteils. Die Eingabe schrumpft damit von 1000 auf 300 Werte, das Netz hat nur noch 56 007 statt 145 607 Parameter. Wichtig ist der Befund im Diagramm: Das Part-5-Netz mit alpha 1,0 sagt nur noch die Klasse cited voraus, Makro-F1 nur 0,090. Wir haben alpha neu gewählt, 0,0001 war am besten. Die Regularisierung hängt also von der Eingabe ab. Was kam am Ende heraus?

**Quelle:** Gesamtübersicht Abschnitt 6 (Aufgabe, V5, V6); Abschnitt 8 (Regularisierung)

---

## Folie 13: Part 6 Ergebnis: word2vec schlägt Naive Bayes, aber nicht das Part-5-Netz

- Test-Makro-F1: word2vec 0,259, Part-5-Netz 0,277, Naive Bayes 0,223
- Immer cited: Accuracy 0,447, aber Makro-F1 nur 0,088
- Klassen-Mittelwerte fast identisch, Kosinus über 0,99
- Embeddings erfassen das Thema, nicht die Zitierart

**Grafik:** G5 (Accuracy und Makro-F1 aller Klassifikatoren auf Test; word2vec 0,383 / 0,259)

**Sprechernotiz (ca. 100 Wörter):**
Auf dem Testset liegt word2vec bei Makro-F1 0,259, also über Naive Bayes mit 0,223, aber 0,018 unter dem Part-5-Netz mit 0,277. Der Unterschied ist größer als die Seed-Streuung von etwa 0,012. Die Netze irren an verschiedenen Stellen: 247 Beispiele löst nur word2vec, 351 nur das Part-5-Netz. Die Train-Accuracy liegt bei 0,97, also wieder starke Überanpassung. Der Grund steht in unserer manuellen Analyse: Die Klassen-Mittelwerte der Dokumentvektoren sind fast gleich, Kosinus über 0,99. Die Embeddings erfassen das Thema, nicht, wie ein Fall zitiert wird. Ob das auch ohne Labels so ist, zeigt Part 7.

**Quelle:** Gesamtübersicht Abschnitt 6 (Test-Ergebnis, Manuelle Analyse); Abschnitt 8 (Vergleichstabelle)

---

## Folie 14: Part 7 LDA: K = 15 ist ein Kompromiss aus Kohärenz und Lesbarkeit

- LDA ohne Labels: Anpassung auf Train, Val als Held-out
- Bereinigung senkt Rauschwörter in den Top-10 von 13,7 % auf 0 %
- c_v steigt mit K: 0,354 bei K=2, 0,492 bei K=30
- Unsere Entscheidung: K = 15, kleinstes K im Rauschband

**Grafik:** G8 (c_v über K, gewählt K = 15)

**Sprechernotiz (ca. 100 Wörter):**
Part 7 ist unüberwacht: LDA sieht keine Labels, wir passen auf Train an und nutzen Val als Held-out. Zuerst die Bereinigung: Ohne sie stehen 13,7 % Rauschwörter wie Zahlen und Fundstellen-Kürzel in den Top-Wörtern, danach 0 %. Dann die Wahl von K. Die Kohärenz c_v steigt von 0,354 bei K gleich 2 bis 0,492 bei K gleich 30. Ab K gleich 15 liegen die Werte im Rauschband von 0,0226. Wir nehmen deshalb das kleinste K im Band, also 15, und vergleichen mit K gleich 7 und 30. Was steckt in den 15 Topics, und passen sie zu unseren Klassen?

**Quelle:** Gesamtübersicht Abschnitt 7 (V2, V3, V8, Ergänzende Zahlen V8)

---

## Folie 15: Part 7 Topics: LDA findet Rechtsgebiete, nicht Zitierrollen

- 15 Topics: c_v 0,481, Insolvenz 0,66, Migration 0,60
- Schwächstes Topic: Vertragsauslegung mit c_v 0,35
- Klassenbezug fast null: NMI 0,007 (Train), 0,021 (Val)
- Themenanteile als Merkmale: Makro-F1 0,154, Mehrheitsklasse 0,090 (Val)

**Grafik:** G9 (Topics nach c_v)

**Sprechernotiz (ca. 105 Wörter):**
Die 15 Topics sind gut lesbar: Insolvenzrecht hat c_v 0,66, Migration 0,60, dazu Beweisprivileg, Native Title und Steuer. Schwach ist das Topic Vertrags- und Gesetzesauslegung mit 0,35. Die Topic-Namen sind allerdings unsere Deutung. Der entscheidende Punkt: Die Topics hängen kaum mit den Klassen zusammen, NMI 0,007 auf Train und 0,021 auf Val. Eine logistische Regression auf den Themenanteilen erreicht Makro-F1 0,154 gegen 0,090 für die Mehrheitsklasse. Ehrlich ist: Das ist Val, nicht Test, also nicht direkt mit den anderen Modellen vergleichbar. Es bestätigt aber das Bild aus Part 6. Damit zum Gesamtfazit.

**Quelle:** Gesamtübersicht Abschnitt 7 (Ergebnisse Haupt-Notebook, Klassenvergleich); Abschnitt 8 (Hinweis Val gegen Test); Abschnitt 10

---

## Folie 16: Gesamtfazit: Die Wörter tragen das Rechtsgebiet, nicht die Zitierrolle

- Naive Bayes, Netze, word2vec, LDA: Makro-F1 nie über 0,295
- Accuracy täuscht: immer cited erreicht 0,447, aber Makro-F1 0,088
- Netze überanpassen: Train 0,97 bis 0,999, Test etwa 0,38 bis 0,43
- Lessons learned: Rauschpegel messen, Makro-F1 melden, Test nur am Ende

**Grafik:** keine

**Sprechernotiz (ca. 110 Wörter):**
Unser roter Faden: Die Wörter tragen das Rechtsgebiet, nicht die Zitierrolle. Das zeigt sich in allen Parts. Beste Test-Makro-F1 ist 0,295 beim Netz mit 128/64 Neuronen, Naive Bayes liegt bei 0,223, word2vec bei 0,259. Accuracy täuscht, denn immer cited bringt 0,447 bei Makro-F1 0,088. Die Netze überanpassen stark, Train bis 0,999, Test etwa 0,38 bis 0,43. Gelernt haben wir: erst den Seed-Rauschpegel messen und nur größere Unterschiede als Entscheidung zählen, Makro-F1 melden, die Testmenge nur am Ende nutzen. Das Problem liegt vermutlich im Label, nicht in der Modellkomplexität. Das ist unsere Interpretation, nicht separat getestet. Wir freuen uns auf Ihre Fragen.

**Quelle:** Gesamtübersicht Abschnitt 8 (Kernerkenntnisse, Vergleich der Klassifikatoren, Zusammenhänge, Aussage der Reihe); Abschnitt 9

---

## Folie 17: Fragen und Diskussion

- Danke für die Aufmerksamkeit
- Wir beantworten gern Ihre Fragen
- Gruppe 1F: Rrecaj, Tahir-Sukumar, Dimitriadis

**Grafik:** keine

**Sprechernotiz (ca. 65 Wörter):**
Damit sind wir am Ende. Zusammengefasst: Wir haben dieselben sieben Klassen mit Naive Bayes, neuronalen Netzen und word2vec klassifiziert und mit LDA unüberwacht untersucht. Alle Ansätze finden das Rechtsgebiet, keiner die Zitierrolle zuverlässig. Gern gehen wir auf Fragen ein, zum Beispiel zur Wahl von K, zu alpha in Part 6 oder dazu, warum Makro-F1 wichtiger ist als Accuracy.

**Quelle:** Gesamtübersicht Abschnitt 8 (Aussage der Reihe)
