# Mögliche Fragen der Professorin zur Abschlusspräsentation (Gruppe 1F)

Sortiert von leicht nach schwer. Zahlen aus `results/files/part2_decisions.json` bis `part7_decisions.json` und `Docs/Gesamtuebersicht_Parts.md`. **Basis seit Part 9:** Hauptzahl jeder Ergebnisfrage ist der Makro-F1 in gruppierter 5-facher CV (alle 9 Modelle auf denselben Folds, `results/part9/`, `Docs/Part9_Abschliessende_Validierung.md`). Werte aus dem Zufallssplit (Test) sind retrospektiv und zu optimistisch; sie stehen nur noch zum Vergleich. Foliennummern beziehen sich auf `results/Abschlusspraesentation_1F.pptx` (33 Folien, Stand Part 9), Vorlesungsfolien auf die Foliensätze der Professorin („Vorlesung n“ = Nummer auf der Titelfolie: 2 = Preprocessing in `12-IntroductionPreproc`, 3 = Language Modeling, 4 = Classification I, 5 = Classification II, 6 = Representations, 7 = Topic Modeling).

---

### 1. Was ist das Label in eurem Datensatz, und wie viele Klassen gibt es? (leicht)
**Antwort:** Das Label ist `case_outcome`: wie ein australisches Gerichtsurteil einen anderen Fall zitiert (z. B. `cited`, `referred to`, `applied`, `followed`). Ursprünglich 10 Klassen. Ab Part 4 haben wir 7 behalten, weil `affirmed`, `approved` und `related` nur 14, 9 und 8 Validierungsbeispiele haben (Precision 0,05 bis 0,16). Text ist `case_text`.
**Verweis:** Folie 3, Part 2 und Part 4 (P4); Lab-Folie „Tasks for today“ (Vorlesung 4): „feel free to only use part of them“.

### 2. Warum meldet ihr Makro-F1 statt Accuracy? (leicht)
**Antwort:** Die Klassen sind stark unbalanciert: `cited` ca. 49 % der Rohdaten, nach der Bereinigung erreicht „immer `cited`“ schon Accuracy 0,447. Dieses Modell erkennt aber keine andere Klasse (Makro-F1 0,088). Makro-F1 mittelt F1 über alle Klassen gleich gewichtet, kleine Klassen zählen also mit (Vorlesung 4, Folie 61/62).
**Verweis:** Folie 3 und 12, Part 4.

### 3. Was macht ihr mit Duplikaten, und warum ist das wichtig? (leicht bis mittel)
**Antwort:** Zwei verschiedene Einheiten. Von den 24 809 Zeilen mit Text sind 6 889 überzählige Zeilen (Wiederholungen), es bleiben 17 920 verschiedene Texte. (Part 2 nennt 7 064, weil dort die überzähligen NaN-Zeilen mitzählen.) Davon tragen 1 014 *verschiedene Texte* mehr als ein Label; diese Widersprüche entfernen wir komplett. Ergebnis: 24 985 Zeilen → 17 920 → 16 906 Texte. Sonst könnte derselbe Text in Train und Test liegen (Leakage), und das Testergebnis wäre geschönt. Das verletzte die Vorlesungsregel „nur auf Train trainieren, auf Test evaluieren“ (Vorlesung 4).
**Verweis:** Folie 4, Part 2 (Zelle 10) und Part 4 (P2).

### 4. Warum ist die Reihenfolge der Preprocessing-Schritte nicht egal? Nennt ein Beispiel. (mittel)
**Antwort:** Fünf Experimente in Part 2, jedes an einer Textstelle aus `case_text`: Satzzeichen vor der Tokenisierung entfernen macht aus `p.` das Token `p`, aus `A.B.C.` `abc` und aus 2 Sätzen 1 (Text 17031). Kleinschreibung vor NER lässt spaCy in einem Satz nur 3 statt 5 Entitäten finden, `Goldberg J` und `Guidelines` gehen verloren (Text 17412). Stoppwörter nach dem Lemma entfernen löscht 2 632 Tokens mehr. Zahlen vorher entfernen löscht alle Paragraphenverweise (2,1 → 0,0 pro Text), das ist per Konstruktion so und dient als Kontrolle. Daher feste Reihenfolge: Whitespace → spaCy-Tokenisierung → Filter → Lemma → zuletzt lower. Negationen (`not`) bleiben bewusst drin.
**Verweis:** Folie 6, Part 2 (Aufgabe 8, Zellen 26 bis 30); Vorlesung 2, Folien 74 bis 78.

### 5. Was ist Perplexität, und warum hat das Bigram ohne Glättung Perplexität unendlich? (mittel)
**Antwort:** Perplexität `PP = exp(−1/N · Σ log P)` misst, wie „überrascht“ das Modell im Mittel von ungesehenem Text ist: kleiner ist besser (Vorlesung 3, Folien 56 bis 58, 60). 15,4 % der Test-Bigramme kamen im Training nicht vor. Ohne Glättung haben sie Wahrscheinlichkeit 0, log 0 = −∞, also PP = ∞. Laplace/Add-1 (Folie 47) hilft nicht: 966,6, schlechter als das Unigram mit 720,9, weil bei V = 16 014 zu viel Masse an Ungesehenes geht. Die lineare Interpolation mit λ = 0,8 (auf Held-out aus dem Training gewählt, Headline mit Satzmarkern) erreicht 156,9.
**Verweis:** Folie 8, Part 3 (Zellen 7 bis 9).

### 6. Warum rechnet Naive Bayes im Log-Raum, und warum braucht ihr Laplace-Glättung? (mittel)
**Antwort:** Das Produkt vieler kleiner Wahrscheinlichkeiten läuft in den Underflow: bei uns waren 42,7 % der Dokumente für alle Klassen 0, Makro-F1 fiel auf 0,183 statt 0,245 (Vorlesung 4, Folie 53). Ohne Glättung hat jedes Dokument bei mindestens einer Klasse −∞, weil ein Wort in dieser Klasse nie gesehen wurde: Makro-F1 nur 0,090. Laplace `(count+1)/(Σcount+|V|)` verhindert Nullen (Folie 47).
**Verweis:** Folie 13, Part 4 (P8, P9).

### 7. Euer Netz hat Train-Accuracy 0,998, Test 0,41. Was bedeutet das, und was habt ihr dagegen getan? (mittel bis schwer)
**Antwort:** Starke Überanpassung (hohe Varianz, Vorlesung 5, Folie 59): Der Validierungsverlust war in der Vorabprüfung ab Epoche 2 am niedrigsten und stieg danach (1,48 → 4,77). Gegenmaßnahme war L2-Regularisierung: alpha 1,0 hob Val-Makro-F1 von 0,278 auf 0,300, mehr als das Seed-Rauschen (Std 0,0145). Die Lücke blieb trotzdem. Dropout und Datenaugmentation (Folie 60) gibt es in scikit-learn nicht, Early Stopping steht nicht in den Unterlagen. Ehrlich: alpha 1,0 liegt am Rand des geprüften Bereichs.
**Verweis:** Folie 19, Part 5 (V5, V8).

### 8. Warum funktioniert alpha = 1,0 in Part 5, aber in Part 6 nicht? (schwer)
**Antwort:** Die Eingaben sind verschieden. In Part 5 sind es 1 000 Binärwerte (7,9 % Einsen im trainierten Netz), in Part 6 dagegen 300 gemittelte word2vec-Werte im Bereich etwa −0,3 bis +0,3, ohne Skalierung. Mit alpha 1,0 sagt das word2vec-Netz nur noch `cited` vorher (Makro-F1 0,090, alle Seeds). Deshalb wurde alpha neu gewählt (0,0001: 0,260). Lehre: Hyperparameter hängen von der Repräsentation ab und lassen sich nicht ungeprüft übertragen. (Dass die kleine Skala der Grund ist, ist unsere Deutung, nicht separat getestet.)
**Verweis:** Folie 18 und 23, Part 5 (V8) und Part 6 (V5, V6); Vorlesung 5, Folie 60.

### 9. Warum ist word2vec schlechter als einfache Binärvektoren, obwohl Embeddings „mehr Bedeutung“ tragen? (schwer)
**Antwort:** Drei Beobachtungen aus Part 6 und eine Deutung. (1) Der Mittelwert über im Median 127 Wörter verwischt die Bedeutung, die Klassen-Mittelwerte sind fast identisch (Kosinus über 0,99). (2) Statische Embeddings kennen keine OOV-Wörter (Vorlesung 6, Folie 68); es fehlen Zahlen, Paragraphen, Fundstellen-Kürzel und Fallnamen, also die zitatspezifischen Teile. (3) Das Part-5-Netz ist stärker getunt. **Hypothese:** Die Embeddings erfassen das Thema (Rechtsgebiet), nicht die Zitierart; Part 7 stützt sie, denn Topics hängen kaum mit den Klassen zusammen (NMI 0,007 bzw. 0,021). Test (Zufallssplit): 0,259 gegen 0,277 Makro-F1; gruppiert (Part 9): 0,183 roh bzw. 0,189 standardisiert gegen 0,213, standardisiert in 0/5 Folds besser (−0,025). Die Netze irren verschieden (mit Seed 42 löst nur word2vec 247, nur das Part-5-Netz 351). Alternativen, die wir nicht getestet haben: fastText gegen OOV (Folie 72), doc2vec statt Mittelwert (Folie 73).
**Verweis:** Folie 22 bis 24, Part 6.

### 10. Wie habt ihr K beim LDA gewählt, und warum bilden die Topics die Klassen nicht ab? (schwer)
**Antwort:** Kohärenz c_v (sie misst, ob die Top-Wörter eines Topics gemeinsam in denselben Dokumenten vorkommen) steigt von 0,354 (K=2) bis 0,492 (K=30). K=15 bis 30 liegen im Seed-Rauschband (0,0226); wir nehmen das kleinste K im Band, K=15 (c_v 0,481, Zuwachs bis 30 nur +0,011). u_mass und Held-out-Bound bevorzugen kleine K (Bound: Maximum bei K = 3 bis 5, bis K = 7 im Rauschen, ab K = 10 fallend), deshalb c_v als Hauptmaß und die anderen als Gegenprobe. Ob ein Topic gut ist, zeigt keine Zahl allein (Vorlesung 7, Folie 85 stellt die Frage „What makes a topic (model) good?“), daher haben wir die Topics auch gelesen. Zur Bereinigung: Zahlen, Kurztokens und Fundstellen-Kürzel fliegen raus, die Rauschwort-Kennzahl 0 % gilt per Konstruktion; echte Reste wie `amp` und `pty` bleiben. Klassen: NMI (0 = Topic verrät nichts über die Klasse) nur 0,007 (Train) und 0,021 (Val); logistische Regression auf den Themenanteilen Makro-F1 0,154 (Val, Mehrheitsklasse 0,090). Die Topics sind Rechtsgebiete (Insolvenz, Migration, Steuer), das Label beschreibt die Zitierrolle. Das ist der rote Faden der ganzen Reihe.
**Verweis:** Folie 26 bis 28, Part 7 (V3, V7, V8) und Gesamtfazit.

### 11. Warum habt ihr Interpolation statt Backoff genommen, und warum kein `nltk.lm`? (mittel)
**Antwort:** Backoff (Vorlesung 3, Folie 48) weicht bei einem ungesehenen Bigram auf das Unigram aus. Die lineare Interpolation löst dasselbe Problem mit einem einzigen Parameter λ, den wir auf Held-out wählen, und ist leichter zu prüfen: Die Wahrscheinlichkeiten summieren sich zu 1, und λ = 0 ergibt exakt Unigram Add-1. Interpolation und Add-k sind unsere Ergänzung zu Laplace (Folie 47) und als solche im Notebook markiert. `nltk.lm` ist im Lab optional und nicht umgesetzt; unsere Rechnung ist über die Kontrollen in Zelle 9 geprüft.
**Verweis:** Folie 8, Part 3 (Zelle 0 und 9).

### 12. Warum nur 3 000 Texte in Part 3? (leicht bis mittel)
**Antwort:** Die spaCy-Laufzeit. Von den 17 920 eindeutigen Texten ziehen wir 3 000 (Seed 42), 2 400 Train und 600 Test. Die Lab-Folie 9 (`12-IntroductionPreproc_Lab`) erlaubt eine dokumentierte Reduktion; die Begründung steht im Notebook und in `part3_decisions.json`. Das Vokabular hat 16 014 Wörter, im Test sind 2,37 % unbekannt. Ein Lauf mit allen Texten ist nicht gemacht, die Zahlen gelten für die 3 000.
**Verweis:** Folie 8, Part 3 (Zelle 2).

### 13. Warum bleibt das Lab-Netz 128/64/128 das Hauptmodell, obwohl 128/64 höher liegt? Warum die Pro-Klasse-Liste? (schwer)
**Antwort:** Die Lab-Aufgabe verlangt 128/64/128, und Part 6 übernimmt dieses Netz („Re-using your model from last week“). Das Netz 128/64 hat den höchsten Test-Makro-F1 (0,295 gegen 0,277), aber der Abstand liegt im Rauschen: Val-Vorsprung 0,029 bei einer Standardabweichung von 0,021 über 5 Seeds, Test-Streuung ca. 0,01. Beide werden genannt. Gruppiert (Part 9): 0,227 gegen 0,213, +0,013, unter der Schwelle 0,015, also nicht belastbar. Die Pro-Klasse-Liste wurde im Vorab-Notebook bei alpha 0,0001 gewählt (0,2948 gegen 0,2779). Bei alpha 1,0 ist kein Vorteil messbar (0,2982 gegen 0,3005 für global). Wir haben sie beibehalten, weil das Lab sie erlaubt, Part 6 darauf aufbaut und eine Neuentscheidung über 5 Stunden Rechenzeit für einen Unterschied im Rauschen kostet. Naive Bayes auf der Pro-Klasse-Liste liegt bei 0,228, also kaum anders als auf der globalen (0,223).
**Verweis:** Folie 17 und 19, Part 5 (Notebook-Aufgaben 5 und 6, im Doc `Ue5` Aufgabe 4 und 5; Zellen 17, 21).

---

## Fragen zur gruppierten Basis (Part 9) und zu mit/ohne cited

### 14. Warum ist euer bestes Ergebnis jetzt 0,235 und nicht mehr 0,353? (mittel)
**Antwort:** 0,353 ist der Test-Makro-F1 von A-FINAL im Zufallssplit. Derselbe Absatz steht oft mehrfach im Datensatz, weil er mehrere Fälle zitiert; zufällig gemischt landen fast gleiche Texte in Train und Test. Nach Urteil gruppiert (`GroupKFold(5)`, Blöcke à 100, 253 Gruppen) fällt der Wert auf 0,235 ± 0,010. Das ist die ehrliche Zahl. Mit Blöcken à 20 / 300 ergibt sich 0,264 / 0,229, die Rangfolge hält überall.
**Verweis:** Folie 15 und 30, Part 8 (E1), Part 9 (Abschnitte 3 und 6).

### 15. Woran erkennt ihr, ob ein Modell „belastbar“ besser ist? Warum kein t-Test? (schwer)
**Antwort:** Kriterium aus Part 8, unverändert: Δ Makro-F1 ≥ 0,015 und das 95-%-Intervall aus dem Cluster-Bootstrap über Gruppen (1 000 Ziehungen) schließt 0 aus. Zusätzlich zählen wir, in wie vielen Folds das Modell besser ist. A-FINAL gegen R0: +0,029 [0,019; 0,039], 5/5. Kein t-Test, weil sich die Trainingsteile der Folds zu 75 % überlappen und die Folds damit nicht unabhängig sind.
**Verweis:** Folie 30, Part 9 (Abschnitt 3, `paarvergleiche.csv`).

### 16. Ist das neuronale Netz besser als die logistische Regression? (mittel bis schwer)
**Antwort:** Gegen Naive Bayes ja: +0,022, 4/5 Folds, belastbar. Gegen die einfache LogReg R0 (binär, Top-1000) nur +0,009 [0,000; 0,019], 3/5 Folds, nicht belastbar. Gegen A-FINAL verliert es belastbar (−0,020, 5/5). Ein lernfähigeres Modell schlägt also nicht klar ein lineares Modell mit besseren Merkmalen.
**Verweis:** Folie 20 und 30, Part 9.

### 17. Hilft TF-IDF? (mittel)
**Antwort:** Nein. Mit denselben 1–3-Grammen liegt TF-IDF gruppiert bei 0,215, binär (A-FINAL) bei 0,235: −0,020, in 5/5 Folds, belastbar schlechter. Bei 1 000 Wörtern war es schon auf Val leicht unter binär (0,255 gegen 0,263). Deutung: Bei kurzen Ausschnitten zählt vor allem, ob ein Wort vorkommt.
**Verweis:** Folie 10 und 22, Part 9.

### 18. Was ändert sich ohne die Klasse cited, und ist das auch gruppiert so? (mittel)
**Antwort:** Ohne cited (6 Klassen) steigt jeder Makro-F1, die Reihenfolge bleibt. Gruppiert: Naive Bayes 0,193 → 0,235, R0 0,206 → 0,237, A-FINAL 0,235 → 0,291, Mehrheit 0,089 → 0,083. Im Zufallssplit ebenso (z. B. A-FINAL Test 0,353 → 0,403). Naive Bayes gewinnt gruppiert in allen sechs Klassen, am meisten referred to (0,25 → 0,44). Wertet man cited und referred to zusammen, steigen alle Modelle um etwa 0,02, die Rangfolge bleibt. Einzige gekippte Entscheidung: alpha bei word2vec (0,0001 → 0,1). Achtung: Makro-F1 über 6 und 7 Klassen ist nicht 1:1 vergleichbar. Netze und word2vec sind ohne cited nur im Zufallssplit gerechnet.
**Verweis:** Folie 9, 14 und 31, `Docs/Ohne_cited_Vergleich.md`, Part 9 (Abschnitt 5).

### 19. Was sind die Grenzen eurer Validierung? (schwer)
**Antwort:** Keine neue unabhängige Testmenge; Hyperparameter wurden auf Val gewählt (Selektionsverzerrung, Nested CV aus Aufwandsgründen verworfen); die Gruppierung ist über `case_id`-Blöcke nur angenähert, weil eine Kennung des zitierenden Urteils fehlt; Netze mit einem Seed je Fold; die menschliche Gegenprüfung ist vorbereitet (Leitfaden), aber nicht durchgeführt. Vokabular, Wortlisten, IDF und Scaler werden nur im Train-Fold gelernt (Tests grün).
**Verweis:** Folie 32, Part 9 (Abschnitte 2 und 7).
