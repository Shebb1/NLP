# Mögliche Fragen der Professorin zur Abschlusspräsentation (Gruppe 1F)

Sortiert von leicht nach schwer. Zahlen aus `Docs/Gesamtuebersicht_Parts.md`. Foliennummern beziehen sich auf `results/Abschlusspraesentation_1F.pptx`.

---

### 1. Was ist das Label in eurem Datensatz, und wie viele Klassen gibt es? (leicht)
**Antwort:** Das Label ist `case_outcome`: wie ein australisches Gerichtsurteil einen anderen Fall zitiert (z. B. `cited`, `referred to`, `applied`, `followed`). Ursprünglich 10 Klassen. Ab Part 4 haben wir 7 behalten, weil `affirmed`, `approved` und `related` nur 14, 9 und 8 Validierungsbeispiele haben (Precision 0,05 bis 0,16). Text ist `case_text`.
**Verweis:** Folie 2 und 3, Part 2 und Part 4 (P4).

### 2. Warum meldet ihr Makro-F1 statt Accuracy? (leicht)
**Antwort:** Die Klassen sind stark unbalanciert: `cited` ca. 49 % der Rohdaten, nach der Bereinigung erreicht „immer `cited`“ schon Accuracy 0,447. Dieses Modell erkennt aber keine andere Klasse (Makro-F1 0,088). Makro-F1 mittelt F1 über alle Klassen gleich gewichtet, kleine Klassen zählen also mit (Vorlesung 4, Folie 61/62).
**Verweis:** Folie 8 und 11, Part 4.

### 3. Was macht ihr mit Duplikaten, und warum ist das wichtig? (leicht bis mittel)
**Antwort:** 6 889 Texte kommen doppelt vor, 1 014 davon mit verschiedenen Labels. Wir entfernen die Widersprüche und behalten von den übrigen Duplikaten ein Exemplar: 24 985 → 17 920 → 16 906 Texte. Sonst könnte derselbe Text in Train und Test liegen (Leakage), und das Testergebnis wäre geschönt. Die Vorlesungsregel „nur auf Train trainieren, auf Test evaluieren“ wäre verletzt.
**Verweis:** Folie 3, Part 2 und Part 4 (P2).

### 4. Warum ist die Reihenfolge der Preprocessing-Schritte nicht egal? Nennt ein Beispiel. (mittel)
**Antwort:** Fünf Experimente in Part 2: Satzzeichen vor der Tokenisierung entfernen macht aus `s. 12(b)` `12b` und aus `U.S.` `us`. Kleinschreibung vor NER kostet die Entität `Court`. Zahlen vorher entfernen löscht alle Paragraphenverweise (2,1 → 0,0 pro Text). Daher feste Reihenfolge: Whitespace → spaCy-Tokenisierung → Filter → Lemma → zuletzt lower. Negationen (`not`) bleiben bewusst drin.
**Verweis:** Folie 5, Part 2 (B3).

### 5. Was ist Perplexität, und warum hat das Bigram ohne Glättung Perplexität unendlich? (mittel)
**Antwort:** Perplexität `PP = exp(−1/N · Σ log P)` misst, wie „überrascht“ das Modell im Mittel von ungesehenem Text ist: kleiner ist besser. 15,4 % der Test-Bigramme kamen im Training nicht vor. Ohne Glättung haben sie Wahrscheinlichkeit 0, log 0 = −∞, also PP = ∞. Add-1 hilft kaum (964,5, schlechter als das Unigram mit 721,7), weil bei V = 16 014 zu viel Masse an Ungesehenes geht. Die lineare Interpolation mit λ = 0,7 (auf Held-out aus dem Training gewählt) erreicht 157,9.
**Verweis:** Folie 6, Part 3.

### 6. Warum rechnet Naive Bayes im Log-Raum, und warum braucht ihr Laplace-Glättung? (mittel)
**Antwort:** Das Produkt vieler kleiner Wahrscheinlichkeiten läuft in den Underflow: bei uns waren 42,7 % der Dokumente für alle Klassen 0, Makro-F1 fiel auf 0,183 statt 0,245 (Vorlesung 4, Folie 53). Ohne Glättung hat jedes Dokument bei mindestens einer Klasse −∞, weil ein Wort in dieser Klasse nie gesehen wurde: Makro-F1 nur 0,091. Laplace `(count+1)/(Σcount+|V|)` verhindert Nullen.
**Verweis:** Folie 7 und 8, Part 4 (P8, P9).

### 7. Euer Netz hat Train-Accuracy 0,998, Test 0,41. Was bedeutet das, und was habt ihr dagegen getan? (mittel bis schwer)
**Antwort:** Starke Überanpassung (hohe Varianz, Vorlesung 5, Folie 59): Der Validierungsverlust ist ab Epoche 2 am niedrigsten und steigt danach (1,48 → 4,77). Gegenmaßnahme war L2-Regularisierung: alpha 1,0 hob Val-Makro-F1 von 0,278 auf 0,300, mehr als das Seed-Rauschen (Std 0,0145). Die Lücke blieb trotzdem. Early Stopping haben wir nicht eingesetzt, weil es nicht in den Unterlagen vorkam. Ehrlich: alpha 1,0 liegt am Rand des geprüften Bereichs.
**Verweis:** Folie 9 und 10, Part 5 (V5, V8).

### 8. Warum funktioniert alpha = 1,0 in Part 5, aber in Part 6 nicht? (schwer)
**Antwort:** Die Eingaben sind verschieden. In Part 5 sind es 1 000 Binärwerte (8,1 % Einsen), in Part 6 300 gemittelte word2vec-Werte im Bereich etwa −0,3 bis +0,3, ohne Skalierung. Mit alpha 1,0 sagt das word2vec-Netz nur noch `cited` vorher (Makro-F1 0,090, alle Seeds). Deshalb wurde alpha neu gewählt (0,0001: 0,260). Lehre: Hyperparameter hängen von der Repräsentation ab und lassen sich nicht ungeprüft übertragen. (Dass die kleine Skala der Grund ist, ist unsere Deutung, nicht separat getestet.)
**Verweis:** Folie 12 und 13, Part 5 (V8) und Part 6 (V5, V6).

### 9. Warum ist word2vec schlechter als einfache Binärvektoren, obwohl Embeddings „mehr Bedeutung“ tragen? (schwer)
**Antwort:** Drei Gründe aus unseren Analysen. (1) Der Mittelwert über ca. 100 Wörter verwischt die Bedeutung, die Klassen-Mittelwerte sind fast identisch (Kosinus > 0,99). (2) Embeddings erfassen das Thema (Rechtsgebiet), nicht die Zitierart. (3) Statische Embeddings kennen keine OOV-Wörter (Vorlesung 6, Folie 68); es fehlen gerade Zahlen, Paragraphen, Fundstellen-Kürzel und Fallnamen, also die zitatspezifischen Teile. Test: 0,259 gegen 0,277 Makro-F1. Die Netze irren aber verschieden (247 Beispiele löst nur word2vec, 351 nur das Part-5-Netz).
**Verweis:** Folie 13, Part 6.

### 10. Wie habt ihr K beim LDA gewählt, und warum bilden die Topics die Klassen nicht ab? (schwer)
**Antwort:** Kohärenz c_v steigt von 0,354 (K=2) bis 0,492 (K=30). K=15 bis 30 liegen im Seed-Rauschband (0,0226); wir nehmen das kleinste K im Band, K=15 (c_v 0,481, Zuwachs bis 30 nur +0,011). u_mass und Held-out-Bound bevorzugen kleine K, deshalb c_v als Hauptmaß und die anderen als Gegenprobe. Ob ein Topic gut ist, zeigt keine Zahl allein (Vorlesung 7, Folie 85), daher haben wir die Topics auch gelesen. Klassen: NMI nur 0,007 (Train) und 0,021 (Val); logistische Regression auf den Themenanteilen Makro-F1 0,154 (Val, Mehrheitsklasse 0,090). Die Topics sind Rechtsgebiete (Insolvenz, Migration, Steuer), das Label beschreibt die Zitierrolle. Das ist der rote Faden der ganzen Reihe.
**Verweis:** Folie 14 bis 16, Part 7 (V7, V8) und Gesamtfazit.
