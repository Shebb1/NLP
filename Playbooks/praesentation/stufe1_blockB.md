# Stufe 1, Block B: Folien 7 bis 11 (Tahir-Sukumar, ca. 6,5 min)

Zahlenquelle: `Docs/Gesamtuebersicht_Parts.md` (G.). Alle Zahlen stehen dort wörtlich. Keine Vorlesungsbeispiele als Daten.
Orange (`#D9822B`) nur für das gewählte Modell: Naive Bayes Laplace + Log (Folie 7), alpha = 1,0 (Folie 9), Netz 128/64 (Folie 11).

---

## Folie 7: Part 4 Methode

**Titel:** Naive Bayes von Hand: sieben Klassen, 16 906 saubere Texte

**Stichpunkte:**
- Widersprüche raus, Duplikate auf ein Exemplar: 16 906 Texte
- Split 80/10/10, Seed 42; 7 Klassen, Top-1000-Wörter
- Laplace +1, Log-Form, unbekannte Wörter verworfen
- Entscheidungen auf Val, Test nur einmal am Ende

**Grafik:** G4 (Makro-F1: Produkt 0,183 gegen Log 0,245; ohne Glättung 0,091 gegen Laplace +1)

**Sprechernotiz:** Wir beginnen mit Naive Bayes, den wir nach Folie 50 von Hand gebaut haben. Zuerst die Daten: Wir entfernen Texte mit widersprüchlichen Labels und lassen von Duplikaten ein Exemplar stehen. Übrig bleiben 16 906 Texte, und kein Text liegt in Train und Test zugleich. Drei seltene Klassen haben wir weggelassen, es bleiben sieben. Merkmale sind die 1000 häufigsten Wörter aus Train. Jede Entscheidung fiel auf der Validierungsmenge. Zwei Beispiele zeigt das Diagramm: Das direkte Produkt läuft bei 42,7 Prozent der Dokumente in Underflow, Makro-F1 0,183 statt 0,245. Ohne Glättung fällt er auf 0,091. Deshalb Log und Laplace. Wie gut das Modell am Ende ist, zeigt die nächste Folie.

**Quelle:** G. Abschnitt 4 (P2, P4, P5, P6, P8, P9); `Docs/Ue4_Erklaerung_Classification_NaiveBayes.md`

---

## Folie 8: Part 4 Ergebnis

**Titel:** Naive Bayes schlägt die Mehrheitsklasse beim Makro-F1, nicht bei der Accuracy

**Stichpunkte:**
- Accuracy 0,312 gegen 0,447 für „immer cited“
- Makro-F1 0,223 gegen 0,088, rund 2,5-mal so hoch
- Recall bei `cited` nur 0,42
- Häufigste Verwechslung: `cited` → `referred to` (124)

**Grafik:** G5 (Ausschnitt: „immer cited“ und Naive Bayes, Accuracy und Makro-F1)

**Sprechernotiz:** Auf der Testmenge erreicht Naive Bayes eine Accuracy von 0,312. Das klingt schlecht, denn schon die Regel „immer cited“ kommt auf 0,447. Aber die Klassen sind unbalanciert, deshalb zählt der Makro-F1. Dort liegt Naive Bayes bei 0,223, die Mehrheitsregel nur bei 0,088, also etwa das 2,5-Fache. Das Modell erkennt die kleinen Klassen teilweise und verliert dafür bei cited, der Recall liegt bei 0,42. Am häufigsten verwechselt es cited mit referred to, 124 Fälle. Der Grund: Die Top-Wörter sind in allen Klassen fast gleich. Ob ein neuronales Netz das besser kann, prüfen wir als Nächstes.

**Quelle:** G. Abschnitt 4 (Test-Ergebnis, Manuelle Analyse)

---

## Folie 9: Part 5 Methode und Rauschregel

**Titel:** Das Netz startet im Lab-Standard; Änderungen zählen nur über dem Rauschpegel

**Stichpunkte:**
- Binärvektoren: 1000 Eingänge, 7 Softmax-Ausgänge, 145 607 Parameter
- Seed-Rauschpegel: Std 0,0145 Makro-F1
- Abweichung nur, wenn der Vorsprung größer als 0,0145 ist
- Gewählt: ReLU, Lernrate 0,001, alpha = 1,0, Pro-Klasse-Liste

**Grafik:** G6 (alpha gegen Val-Makro-F1: 0,278 / 0,282 / 0,296 / 0,300; alpha = 1,0 orange)

**Sprechernotiz:** Beim Netz haben wir uns eine feste Regel gegeben. Zuerst haben wir gemessen, wie stark das Ergebnis allein durch den Zufallsseed schwankt: Die Standardabweichung beträgt 0,0145 Makro-F1. Nur eine Änderung, die den Standard um mehr als diesen Wert schlägt, wird übernommen. Das Diagramm zeigt es für die Regularisierung alpha: Von 0,0001 bis 1,0 steigt der Makro-F1 auf Val von 0,278 auf 0,300, der Vorsprung von 0,023 liegt über dem Rauschen. Wir wählen alpha gleich 1,0, auch wenn der Wert am Rand des geprüften Bereichs liegt. Bei Sigmoid statt ReLU lag der Unterschied mit 0,006 im Rauschen. Was dabei herauskommt, sehen wir jetzt.

**Quelle:** G. Abschnitt 5 (V3, V4, V6, V7, V8, V9); `Docs/Ue5_Erklaerung_Classification_NeuralNetworks.md`

---

## Folie 10: Part 5 Ergebnis und Überanpassung

**Titel:** Das Netz überanpasst stark: Train 0,998, Test nur 0,41

**Stichpunkte:**
- Test-Makro-F1: 0,277 (128/64/128), 0,295 (128/64), 5 Seeds
- Besser als Naive Bayes in 6 von 7 Klassen
- Nur 30,5 % der Vorhersagen haben p > 0,9, davon 59 % richtig
- Häufigste Verwechslung: `referred to` → `cited` (133)

**Grafik:** keine (Zahlenkarte Train-Accuracy 0,998 gegen Test-Accuracy 0,41; Echtzahlen, keine Diagrammdaten im Katalog)

**Sprechernotiz:** Das Netz erreicht auf Test einen Makro-F1 von 0,277, die kleinere Variante 128/64 kommt auf 0,295, jeweils gemittelt über fünf Seeds. Es ist in sechs von sieben Klassen besser als Naive Bayes. Aber es lernt die Trainingsdaten fast auswendig: Train-Accuracy 0,998, Test nur 0,41, und das trotz alpha gleich 1,0. Schon ab Epoche 2 steigt der Val-Verlust, von 1,48 auf 4,77. Außerdem ist das Netz schlecht kalibriert: Nur 30,5 Prozent der Vorhersagen sind sehr sicher, und davon stimmen nur 59 Prozent. Der Grund bleibt derselbe: Die Wörter verraten wenig über die Zitierrolle. Jetzt stellen wir alle Modelle nebeneinander.

**Quelle:** G. Abschnitt 5 (V5, Test-Ergebnis, Manuelle Analyse)

---

## Folie 11: Zwischenstand Vergleich der Klassifikatoren

**Titel:** Das Netz führt beim Makro-F1, erreicht aber die Mehrheits-Accuracy nicht

**Stichpunkte:**
- Makro-F1 steigt: 0,088 → 0,223 → 0,277 → 0,295
- Accuracy bleibt unter der Mehrheitsklasse (0,447)
- Kein reiner Modellvergleich: Binär- gegen Zählvektoren, andere Wortliste
- Streuung 0,01 bis 0,02 ist so groß wie viele Unterschiede

**Grafik:** G5 (Accuracy und Makro-F1 auf Test: immer `cited`, Naive Bayes, Netz 128/64/128, Netz 128/64; Netz 128/64 orange)

**Sprechernotiz:** Hier der Zwischenstand auf der Testmenge, jeweils von links nach rechts: immer cited, Naive Bayes, Netz 128/64/128 und Netz 128/64. Der Makro-F1 steigt von 0,088 über 0,223 und 0,277 auf 0,295. Die Accuracy liegt bei 0,447, 0,312, 0,406 und 0,433, also bleibt jedes Modell unter der Mehrheitsregel. Zwei Einschränkungen: Das Netz nutzt Binärvektoren und eine Pro-Klasse-Wortliste, Naive Bayes Zählvektoren und eine globale Liste. Und die Streuung über Seeds ist ähnlich groß wie viele Unterschiede. Vielleicht liegt es an der Eingabe. Deshalb gibt mein Kollege jetzt das Wort an Part 6 weiter: Was ändern word2vec-Embeddings?

**Quelle:** G. Abschnitt 8 (Vergleich der Klassifikatoren), Abschnitt 5 (Test-Ergebnis)
