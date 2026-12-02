# Podcast-Skript: Grundlagen des Natural Language Processing (Kapitel 3 bis 7), angepasst an unser Legal-Projekt

*Sprecher: **Mia** (Moderatorin, stellt die praxisnahen Fragen) & **Alex** (NLP-Experte, erklärt Schritt für Schritt)*

**Hinweis zur Fassung:** Jedes Konzept wird zuerst allgemein erklärt und dann an unserem Projekt gezeigt: Kaggle *legal-text-classification* (australische Gerichtsurteile, `case_text` = Text, `case_outcome` = Label, 10 Klassen, ab Part 4 auf 7 reduziert). Alle Zahlen stammen aus `Docs/Gesamtuebersicht_Parts.md`, den `UeX`-Docs und den `results/files/partN_decisions.json`. Wo wir etwas **nicht** gemacht oder gemessen haben, sagt das Skript es ausdrücklich. Folienbeispiele (Rick-Roll, Katzen/Hunde, Wölfe/Huskys usw.) sind durch Beispiele aus unseren Rechtstexten ersetzt, wo es sinnvoll ist. Der Befund aus Part 8 (gruppierter Split) ist noch nicht abgeschlossen und deshalb nur als vorläufig erwähnt.

---

## Intro

**Mia:** Hallo und herzlich willkommen zu unserem Deep-Dive-Podcast rund um die Grundlagen des Natural Language Processing! Heute nehmen wir uns fünf zentrale Vorlesungseinheiten vor, Kapitel 3 bis 7: Sprachmodelle, klassische und neuronale Textklassifikation, Embeddings und Topic Modeling. Bei jedem Thema klären wir drei Fragen: Was gibt es? Wie funktioniert es im Detail? Und wofür braucht man das in der Praxis? Diesmal mit einer Besonderheit: Wir zeigen jedes Konzept an unserem eigenen Projekt, der Klassifikation australischer Gerichtsurteile. Hi Alex!

**Alex:** Hi Mia! Freut mich. Unser Datensatz besteht aus Urteilstexten, die andere Fälle zitieren. Das Label `case_outcome` sagt, *wie* ein Fall zitiert wird: `cited`, `referred to`, `applied`, `followed`, `discussed` und so weiter. Rund die Hälfte der Texte ist `cited` (48,9 % in den Rohdaten). Dieselben Daten begleiten uns durch alle fünf Themen, und das Schöne ist: Man sieht, wie die Methoden aufeinander aufbauen und wo sie an dieser Aufgabe an Grenzen stoßen. Legen wir los mit **Kapitel 3: Language Modeling**!

---

## Episode 1: Language Modeling (Sprachmodellierung)

**Mia:** Thema eins: **Was ist ein Language Model** und **wofür braucht man es**?

**Alex:** Ein Sprachmodell ist ein statistisches Modell, das zwei äquivalente Dinge tut: Es berechnet, wie wahrscheinlich ein ganzer Satz ist, oder wie wahrscheinlich ein bestimmtes nächstes Wort nach einer Wortfolge ist. Die Standardbeispiele aus der Vorlesung: „He briefed reporters on the statement“ ist viel wahrscheinlicher als „He briefed to reporters the statement“.

Wofür man das braucht:

* **Autovervollständigung:** tippst du „natural“, schlägt das Modell „language“ vor.
* **Rechtschreibkorrektur:** „fifteen minutes“ statt „fifteen minuets“ erkennt man am Kontext.
* **Maschinelle Übersetzung:** „high winds“ statt „large winds“.
* **Spracherkennung:** akustisch ähnliche Lautfolgen wie „I saw a van“ und „eyes awe of an“ unterscheidet man anhand ihrer Wahrscheinlichkeit.

In unserem Projekt dient das Sprachmodell als erste Berührung mit den Rechtstexten und zeigt, was in ihnen steckt. Wir wollen sehen, welche Wortfolgen im Rechtstext praktisch festgelegt sind. Das beste Beispiel: Im Bigramm-Modell folgt auf `pursuant` das Wort `to` mit Wahrscheinlichkeit 1,00, und `native` gefolgt von `title` kommt auf 0,993. Das sind Wendungen, bei denen das Modell praktisch sicher ist.

**Mia:** Klingt einleuchtend. Aber **wie funktioniert** das mathematisch?

**Alex:** Schritt eins ist die **Kettenregel**: Die Wahrscheinlichkeit eines Satzes zerlegen wir in ein Produkt bedingter Wahrscheinlichkeiten, Wort 1, dann Wort 2 gegeben Wort 1, dann Wort 3 gegeben Wort 1 und 2, und so weiter. Das Problem: Für lange Satzanfänge gibt es in keinem Korpus genug Beispiele.

**Mia:** Und die Lösung?

**Alex:** Schritt zwei, die **Markov-Annahme**: Das nächste Wort hängt nur von den letzten $k$ Wörtern ab. Daraus entstehen die **N-Gramm-Modelle**:

* **Unigramm** ($n=1$): kein Kontext, nur die Einzelwahrscheinlichkeiten.
* **Bigramm** ($n=2$): nur das unmittelbar vorhergehende Wort.
* **Trigramm** ($n=3$): die letzten zwei Wörter. Größere nutzt man selten, weil sonst zu viele Kombinationen fehlen.

**Und bei uns?** Wir haben Unigramm und Bigramm gebaut. Die Sparsity, also die dünne Besetzung, sieht man sofort: Aus 2 400 Trainingstexten (von 3 000 gezogenen, 1 070 846 Trainings-Tokens) ergeben sich bei einem Vokabular von 16 014 Wörtern schon **249 097 verschiedene Bigramme**. Bei Trigrammen wäre es noch deutlich dünner besetzt. Das ist der Grund, warum wir bei zwei Wörtern aufgehört haben. Wichtig war die Vorverarbeitung: Für das Sprachmodell haben wir die Variante `lm` genutzt, also Satzzeichen weg, aber **Stoppwörter und Vollformen bleiben**. Der Grund: Bei Wendungen wie `pursuant to` ist genau das Stoppwort der Inhalt. Würden wir `to` löschen, könnte das Modell die Wendung nicht lernen.

**Mia:** Wie schätzt man dann konkret die Zahlen?

**Alex:** Schritt drei, die **Maximum-Likelihood-Schätzung**: Man zählt, wie oft zwei Wörter direkt hintereinander vorkommen, $\text{Count}(w_{i-1}, w_i)$, und teilt durch die Anzahl, wie oft $w_{i-1}$ überhaupt vorkam. Die Vorlesung zeigt das an einem Liedtext. Bei uns ist es der gleiche Rechenweg an Rechtstexten: Wenn `pursuant` im Training fast immer von `to` gefolgt wird, ist $P(\text{to} \mid \text{pursuant})$ nahe 1, und genau das haben wir gemessen.

**Mia:** Was passiert, wenn im Testtext eine Kombination vorkommt, die im Training nie vorkam? Dann wäre die Wahrscheinlichkeit Null.

**Alex:** Genau, und weil wir alles multiplizieren, würde der ganze Satz auf Null fallen. Deshalb Schritt vier: **Smoothing** und **Log-Space**.

* **Laplace (Add-One):** +1 im Zähler, +$V$ im Nenner.
* **Backoff:** auf kürzere N-Gramme ausweichen. **Kneser-Ney:** die fortgeschrittene Variante.
* **Log-Raum:** Aus Produkten werden Summen, das verhindert Rundungsfehler bei langen Texten.

Bei uns ist das Problem real: **15,4 % der Bigramme im Testteil kommen im Training nie vor**. Ohne Glättung wäre unsere Bigramm-Perplexität unendlich.

**Mia:** Und welche Glättung hat bei euch am besten funktioniert?

**Alex:** Das ist ein schönes Ergebnis, weil es gegen die Intuition geht. Wir haben alles im Log-Raum gerechnet und mehrere Varianten verglichen:

* **Add-1** (Laplace) gibt eine Perplexität von **966,6** und ist damit sogar schlechter als das Unigramm. Der Grund: Bei $V = 16\,014$ und einem Kontext, der zehnmal vorkam, gehen rund 99,9 % der Wahrscheinlichkeit an Bigramme, die nie auftauchen.
* **Add-0,01** kommt auf 220,6.
* Eine **lineare Interpolation** mischt Bigramm und Unigramm: $\lambda \cdot P_\text{Bigramm} + (1-\lambda) \cdot P_\text{Unigramm}$. Das ist eine eigene Ergänzung von uns, sie steht nicht auf den Folien. Sie löst dasselbe Problem wie Backoff, braucht aber nur einen Parameter. Backoff selbst haben wir **nicht** umgesetzt, Kneser-Ney auch nicht.

Das $\lambda$ haben wir nicht auf dem Test gewählt, sondern auf einem Held-out-Anteil der Trainingstexte: Bei $\lambda$ = 0,5 / 0,6 / 0,7 / 0,8 / 0,9 / 0,95 sind es 198,1 / 187,0 / 181,1 / **180,8** / 191,5 / 209,9. Wir haben **$\lambda$ = 0,8** gewählt.

**Mia:** Und wie bewertet man am Ende, ob das Modell gut ist?

**Alex:** Entweder *extrinsisch*, also in einer echten Anwendung, oder schneller und *intrinsisch* mit der **Perplexity**: Sie misst, wie überrascht das Modell vom ungesehenen Testtext ist. Mathematisch ist es die inverse Testwahrscheinlichkeit, normiert mit der $N$-ten Wurzel. Anschaulich ist sie der gewichtete Verzweigungsfaktor, also zwischen wie vielen gleich wahrscheinlichen Wörtern das Modell im Schnitt wählt. **Niedriger ist besser.**

Unser Ergebnis: **Bigramm mit Interpolation 156,9 gegen Unigramm 720,9.** Das heißt: Das Bigramm-Modell wählt an jeder Stelle effektiv zwischen etwa 157 Wörtern, das Unigramm-Modell zwischen etwa 721. Zwei Kontrollen, die wir eingebaut haben: Die Wahrscheinlichkeiten über das Vokabular summieren sich zu 1, und die Train-Perplexität (64,8) liegt unter der Test-Perplexität (156,9), wie es sein muss. Bei der Interpolation fällt das ganze Gewicht auf den Unigramm-Term, wenn der Kontext ungesehen ist, sonst würde die Summe nur $1-\lambda$ ergeben. Und die Out-of-Vocabulary-Rate im Testteil liegt bei 2,37 %.

---

## Episode 2: Classification I, Klassifikation und Naive Bayes

**Mia:** Jetzt wissen wir, wie Textwahrscheinlichkeiten funktionieren. **Kapitel 4: Classification I.** **Was ist Textklassifikation** und **wofür braucht man sie**?

**Alex:** Klassifikation heißt: rohe Textdokumente automatisch festen, bekannten Klassen zuordnen. Das ist überwachtes Lernen, weil wir Trainingsbeispiele mit richtigen Labels brauchen. Einsatzgebiete sind Spam-Erkennung, Themen- und Genre-Zuordnung (etwa Sport gegen Entertainment oder MeSH-Kategorien bei medizinischen Artikeln) und Sentiment-Analyse bei Filmkritiken und Produktbewertungen.

Bei uns ist die Aufgabe: Gegeben der Text eines Urteils, sage vorher, ob der Fall `cited`, `referred to`, `applied`, `followed`, `distinguished`, `discussed` oder `considered` wird. Praktischer Nutzen wäre eine automatische Einordnung von Zitaten in juristischen Datenbanken.

**Mia:** **Welche Arten von Klassifikatoren gibt es?**

**Alex:** Zwei Familien:

* **Generativ:** Der Klassifikator baut für jede Klasse ein Modell, wie typische Dokumente dieser Klasse aussehen, und prüft bei einem neuen Dokument, welches Klassenmodell es eher erzeugt haben könnte: $\arg\max_c P(d \mid c)P(c)$. Naive Bayes gehört dazu. Auf unsere Daten übertragen: Es lernt, welche Wörter in `applied`-Urteilen vorkommen, und welche in `cited`-Urteilen.
* **Diskriminativ:** Er lernt nur die Trennlinie zwischen den Klassen und modelliert direkt $P(c \mid d)$. Die neuronalen Netze aus dem nächsten Kapitel gehören dazu.

**Mia:** Wie bereitet man die Daten vor?

**Alex:** Man teilt in **Training Set** (Parameter lernen), **Validation Set** (Entscheidungen treffen, Modell wählen) und **Test Set** (finale, unabhängige Prüfung). Bei uns gilt eine strenge Regel: Alle Entscheidungen fallen auf Val, der Test wird einmal am Ende benutzt.

Aber bevor wir überhaupt splitten, kam bei uns ein Datenproblem, das in den Folien nicht vorkommt. Der Rohdatensatz hat 24 985 Zeilen, davon 176 ohne Text. Es gibt 6 889 überzählige doppelte Zeilen, und **1 014 Texte stehen mit mehreren verschiedenen Labels im Datensatz**. Hätten wir das nicht bereinigt, könnte derselbe Text in Train und Test liegen. Das nennt man **Leakage**: Das Modell wird für etwas belohnt, das es schon gesehen hat. Deshalb haben wir die widersprüchlichen Texte entfernt und den Rest auf ein Exemplar reduziert: **16 906 Texte**. Der Split ist 80/10/10 mit Seed 42. Danach haben wir drei sehr seltene Klassen (`affirmed`, `approved`, `related`, mit 14, 9 und 8 Val-Beispielen, unter unserer Schwelle von 30) weggelassen. Es bleiben **7 Klassen** und Splitgrößen von **13 306 / 1 659 / 1 665**.

**Mia:** Und wie funktioniert **Naive Bayes** dann?

**Alex:** Für den Text nutzt man das **Bag-of-Words-Modell**: alle Wörter in eine Tüte, Grammatik und Reihenfolge weg, nur zählen. Bei uns sind die Features die **1 000 häufigsten Wörter** des Trainingskorpus. Wir haben geprüft, ob die Liste global oder pro Klasse gebildet werden soll: global Makro-F1 0,245, pro Klasse 0,240, und 916 von 1 000 Wörtern sind gleich. Wir haben global genommen.

Der **Satz von Bayes**: Die Wahrscheinlichkeit einer Klasse gegeben das Dokument ist proportional zur Likelihood mal dem Prior. „Naiv“ heißt: Alle Wörter werden als voneinander unabhängig angenommen. Die vier Schritte aus der Vorlesung haben wir von Hand umgesetzt, damit man sie sieht:

1. **Priors berechnen:** Wie oft kommt jede Klasse im Training vor? Bei uns dominiert `cited` stark. Würde man immer `cited` raten, hätte man 44,7 % Accuracy.
2. **Unbekannte Wörter filtern (OOV):** Wörter außerhalb der 1 000 werden verworfen. Bei uns sind das **30,1 % der Wörter**. Wir haben auch die Alternative `<UNK>` geprüft (0,242 gegen 0,245 beim Verwerfen) und das Verwerfen beibehalten. Leere Dokumente nach dem Filtern gab es 0.
3. **Likelihoods:** $P(w_i \mid c)$ mit **Laplace-Smoothing**. Ohne Glättung ist das Ergebnis eine Katastrophe: Das Modell sagt für alle Dokumente `cited`, Accuracy 0,464, Makro-F1 nur 0,090.
4. **Scoring im Log-Raum:** Prior mal alle Likelihoods, die höchste Klasse gewinnt. Mit dem normalen Produkt statt Log laufen **42,7 % der Dokumente in den Underflow**, der Makro-F1 sinkt auf 0,183. Das ist die Antwort auf die Frage, warum wir im Log-Raum rechnen.

An acht manuell angeschauten Beispielen sieht man, was das Modell wirklich tut: Bei einem Befangenheitstest entscheiden `fair`, `reasonable`, `bias` für `applied`. Bei `cited` tragen Wörter wie `ltd`, `pty`, `financial`. Bei falschen Fällen kippen Themenwörter mit hoher Anzahl im Text, etwa `discovery`, `mark` oder `appellant`, weil jedes Vorkommen einzeln in die Summe eingeht. Das ist eine Beobachtung an acht Beispielen, kein Beweis für alle Fälle.

**Mia:** Und am Ende müssen wir prüfen, wie gut der Klassifikator arbeitet. **Welche Metriken gibt es?**

**Alex:** Alles startet mit der **Confusion Matrix**: True Positives, True Negatives, False Positives (Fehlalarme) und False Negatives (übersehene Treffer). Daraus:

* **Accuracy** $= \frac{TP+TN}{\text{alle}}$.
* **Precision** $= \frac{TP}{TP+FP}$, **Recall** $= \frac{TP}{TP+FN}$.
* **F1** $= 2\cdot\frac{P \cdot R}{P + R}$. Bei mehreren Klassen mittelt man über Klassen (**Makro**) oder über Beispiele (**Mikro**).

Das Standardargument der Vorlesung sind Patienten: Sind 96 % gesund, hat ein Modell, das immer „gesund“ sagt, 96 % Accuracy und ist nutzlos. **Wir haben dasselbe Problem im Kleinen:** „Immer `cited`“ hat Accuracy 0,447, aber Makro-F1 nur **0,088**. Unser Naive Bayes hat Accuracy **0,312** und Makro-F1 **0,223**. Die Accuracy ist also schlechter, der Makro-F1 aber 2,5-mal so hoch: Das Modell erkennt kleine Klassen teilweise und verliert dafür bei `cited` (Recall 0,42). Deshalb ist **Makro-F1 unsere Hauptkennzahl** für alle weiteren Modelle. Die häufigste Verwechslung: `cited` wird 124-mal für `referred to` gehalten. Und eine Grenze, die wir festhalten: Die Top-Wörter sind in allen Klassen fast gleich (`not`, `v`, `court`, `case`). Die 1 000 häufigsten Wörter tragen das **Thema** des Falls, nicht die **Zitierart**. Das begrenzt, was Naive Bayes hier schaffen kann.

---

## Episode 3: Classification II, Neuronale Netze und Transfer Learning

**Mia:** Naive Bayes ist stark, aber linear und „naiv“. In **Kapitel 5** steigen wir auf **Neuronale Netze** um. **Was gibt es** an Bausteinen und **wie funktioniert** so ein Netz?

**Alex:** Der kleinste Baustein ist ein **einzelnes Neuron** in drei Schritten:

1. Eingabewerte $x_1 \dots x_m$ mit je einem **Gewicht** $w_i$ multiplizieren.
2. Aufsummieren und einen **Bias** $w_0$ addieren: $z = w_0 + \sum x_i w_i$. Geometrisch ist das eine gerade Trennlinie.
3. Die Summe durch eine **nicht-lineare Aktivierungsfunktion** $g(z)$ schicken: **Sigmoid** (0 bis 1), **Tanh** (−1 bis 1) oder **ReLU** ($\max(0,z)$).

Bei uns ist die Eingabe eine **Binärmatrix**: für jedes der 1 000 Wörter eine 0 oder 1, ob es im Text vorkommt. Nur **7,9 % der Einträge sind 1**. Die Information, *wie oft* ein Wort vorkommt, geht dabei verloren. Das Netz hat 1 000 Eingänge, Hidden Layers mit 128, 64 und 128 Neuronen und 7 Ausgänge für die 7 Klassen, zusammen **145 607 Parameter**.

**Mia:** Warum reicht ein einzelnes Neuron nicht?

**Alex:** Es kann nur lineare Trennlinien ziehen, es scheitert schon am XOR-Problem. Schaltet man viele Neuronen in Schichten hintereinander (Input, ein oder mehrere Hidden Layers, Output; ab drei Hidden Layers spricht man von Deep Learning) mit nicht-linearen Aktivierungen dazwischen, werden Netze zu universellen Approximatoren. Für die Klassifikation nutzt man im letzten Layer **Softmax**: Es macht aus den 7 Ausgaben Wahrscheinlichkeiten, die sich zu 1 summieren. Wir haben ReLU, Softmax und Adam mit Mini-Batches genommen. Wir haben auch Sigmoid und tanh getestet: ReLU 0,278, tanh 0,268, Sigmoid 0,284. Das liegt im Rauschen, wir sind bei ReLU geblieben.

**Mia:** Wie funktioniert das Training?

**Alex:** Vier Schritte:

1. **Loss-Funktion:** Für Klassifikation die **Cross-Entropy**, gemittelt über den Datensatz ergibt sie die Kostenfunktion $J(W)$.
2. **Zufällige Initialisierung:** kleine zufällige Gewichte. Warum nicht alle gleich? Das haben wir ausprobiert, weil die Vorlesung genau diese Aufgabe stellt (Task 4): **Sind alle Startgewichte 0, sagt das Netz nur noch `cited` vorher** (Makro-F1 0,090). **Sind alle Gewichte 0,1, sind alle Neuronen identisch**, weil sie dasselbe lernen: das Symmetrie-Problem.
3. **Gradient Descent:** $W \leftarrow W - \eta \frac{\partial J}{\partial W}$ mit Lernrate $\eta$. Auch das haben wir gemessen: Lernrate 0,0001 braucht 143 Epochen statt rund 35 (Makro-F1 0,266), 0,001 ergibt 0,278, 0,01 ergibt 0,262. Wir haben 0,001 genommen.
4. **Backpropagation:** Kettenregel rückwärts von Output bis Input, um zu sehen, wie ein Gewicht vorne den Fehler hinten beeinflusst.

Ergebnis auf dem Test, gemittelt über 5 Seeds: Accuracy **0,406 ± 0,011**, **Makro-F1 0,277 ± 0,014**, gegen Naive Bayes 0,312 / 0,223. Beim Seed 42 war der F1 in 6 von 7 Klassen höher als bei Naive Bayes. Wichtig ist die Methode dahinter: Wir haben zuerst gemessen, wie stark die Ergebnisse allein durch den Seed schwanken (Std 0,0145 Makro-F1). Nur ein Unterschied größer als diese Schwankung zählt als Entscheidung. Ein größeres Netz 128/64 kam auf 0,295 ± 0,010, ein Unterschied im Rauschen, das Lab-Netz bleibt Referenz.

**Mia:** Gibt es Fallstricke? Und was ist Transfer Learning?

**Alex:** Drei klassische Gefahren:

* **Overfitting:** Das Netz lernt die Trainingsdaten auswendig. Gegenmittel: mehr Daten, Regularisierung, Dropout, Data Augmentation. **Bei uns ist es stark:** Die Train-Accuracy liegt bei 0,998, die Test-Accuracy bei 0,41. Der Val-Verlust ist schon in Epoche 2 am niedrigsten und steigt dann von 1,48 auf 4,77. Gegen Überanpassung hat `scikit-learn` weder Dropout noch Augmentation, und Early Stopping steht nicht in unseren Unterlagen, deshalb haben wir nur die L2-Regularisierung (`alpha`) genutzt. Das beste Ergebnis kam bei `alpha = 1,0` (0,300), am Rand des geprüften Bereichs. Offen ist, ob noch höhere Werte besser wären.
* **Distribution Shift:** Die Daten im Betrieb sehen anders aus als im Training. Bei uns zeigt sich ein Vorgeschmack, wie anfällig die Aufgabe für Datenaufbau ist: Dass Texte doppelt oder mit widersprüchlichen Labels im Datensatz standen, hätte Train und Test künstlich ähnlich gemacht. Das haben wir vor dem Split bereinigt (Part 8 prüft dazu gerade einen gruppierten Split; ein erster Befund ist, dass der Makro-F1 dabei von 0,306 auf 0,194 sinkt. Das ist **vorläufig** und noch nicht abgenommen).
* **Spurious Correlations:** Das berühmte Beispiel sind Wölfe, die nur am Schnee im Bild erkannt werden. Unsere Entsprechung ist eine Deutung, die wir nicht separat getestet haben: Die Wörter tragen das **Rechtsgebiet** (Migration, Steuer, Insolvenz), nicht die **Zitierart**. Ein Modell, das am Thema erkennt, was es nur an der Zitierrolle erkennen sollte, nutzt Scheinmerkmale. Auch der Netz-Output zeigt Schwächen: Nur 30,5 % der Vorhersagen haben p > 0,9, und davon sind nur 59 % richtig. Das Netz ist also **schlecht kalibriert**.

**Transfer Learning** heißt: ein vortrainiertes Basismodell auf die eigene Aufgabe anpassen, entweder als **Feature Extractor** (vordere Schichten einfrieren, nur eine neue letzte Schicht trainieren) oder per **Fine-Tuning** (obere Schichten vorsichtig weitertrainieren). In unserem Projekt kommt das im nächsten Kapitel in der leichtesten Form vor: Wir laden fertige word2vec-Vektoren. Nachtrainieren auf unseren Rechtstexten haben wir nicht gemacht.

---

## Episode 4: Representations, wie Text zu Zahlen wird (TF-IDF und Embeddings)

**Mia:** Jetzt **Kapitel 6: Representations**. Netze rechnen nur mit Zahlen. Bisher hatten wir One-Hot- oder binäre Bag-of-Words-Vektoren. Warum reicht das nicht?

**Alex:** Zwei Nachteile. Erstens explodiert die Vektorlänge mit dem Vokabular. Zweitens stehen alle Wörter im One-Hot-Raum senkrecht aufeinander, das Modell hat keine Ahnung, dass Wörter verwandt sind. **Das haben wir an unserem Datensatz nachgemessen:** Der Kosinus zwischen zwei verschiedenen One-Hot-Wörtern ist immer 0, auch bei *Court* und *Tribunal*. Mit word2vec dagegen liegen *Court* und *Tribunal* bei **0,66**, *applicant* und *application* bei **0,56**, *case* und *evidence* bei **0,42**. Wir brauchen kompakte Vektoren, die Bedeutung abbilden. Dafür gibt es TF-IDF und Word Embeddings.

**Mia:** Starten wir mit **TF-IDF**. **Wie funktioniert das** und **wofür braucht man es**?

**Alex:** TF-IDF ist eine starke Baseline für Textklassifikation und der Klassiker beim Information Retrieval, um zu messen, wie gut ein Dokument zu einer Suchanfrage passt. Zwei Schritte:

1. **Term Frequency:** $\log_{10}(1 + \text{Count}(i,j))$, um extreme Häufigkeiten abzumildern.
2. **Inverse Document Frequency:** $\log_{10}(D / df(i))$. Wörter, die in vielen Dokumenten stehen, werden bestraft.

Multipliziert ergibt das hohe Werte für charakteristische Fachwörter, niedrige für Füllwörter. Über die **Kosinus-Ähnlichkeit** vergleicht man Vektoren.

**Ehrlich zu unserem Projekt:** TF-IDF haben wir **nicht** als Features umgesetzt, das Lab verlangt es nicht, und wir haben es nicht gemessen. Man kann aber an unseren Daten gut erklären, was es täte: Das Wort `court` steht in praktisch jedem Urteil, die IDF wäre nahe 0, das Wort sagt also nichts über das Thema. Ein Wort wie `immigration` steht nur in einem Teil der Urteile und bekäme ein hohes Gewicht. Das ist ein Gedankenbeispiel, keine Messung. Ein Hinweis darauf, dass der Gedanke zu unserem Problem passt: Unsere Top-Wörter für Naive Bayes sind in allen Klassen fast gleich (`not`, `v`, `court`), genau die Art Wörter, die TF-IDF herunterwichtet. Ob TF-IDF die Klassifikation verbessern würde, wissen wir nicht, getestet haben wir es nicht.

**Mia:** Und wie funktionieren **Embeddings** wie Word2Vec, GloVe und fastText?

**Alex:** Die Idee geht auf J.R. Firth zurück: *„Du erkennst ein Wort an der Gesellschaft, die es umgibt.“* Wörter, die in ähnlichen Kontexten vorkommen, haben ähnliche Bedeutung. In unseren Texten stehen `applicant` und `respondent` in sehr ähnlichen Satzumgebungen („the ___ submitted that …“), also müssen sie nah beieinander liegen. Bei **Word2Vec (Skip-gram)** trainiert man ein kleines Netz:

1. Zielwort und echter Nachbar aus einem Fenster von $\pm 2$ Wörtern als **positives Beispiel** (Label 1).
2. Per **Negative Sampling** zufällige Wörter als **negative Beispiele** (Label 0).
3. Zwei Projektionsmatrizen wandeln One-Hot-Vektoren in dichte Vektoren um (z. B. 300 Dimensionen) und werden per Gradient Descent so optimiert, dass echte Paare nahe 1 und falsche nahe 0 landen.
4. Danach wirft man den Output-Layer weg. Die gelernte Matrix $W_T$ liefert für jedes Wort einen dichten Bedeutungsvektor, das **Embedding**. (Die Alternative **CBOW** sagt umgekehrt das Zielwort aus dem Kontext vorher.)

**Bei uns:** Wir haben kein eigenes word2vec auf dem Datensatz trainiert, sondern das vortrainierte **`word2vec-google-news-300`** über gensim geladen: 3 Mio. Einträge mal 300 Dimensionen. Das trainiert man in der Praxis fast nie selbst. Pro Dokument bilden wir den **Mittelwert** der Wortvektoren, das gibt feste 300 Eingänge statt 1 000 und ein Netz mit nur **56 007 Parametern**.

**Mia:** Mit diesen Vektoren kann man ja sogar rechnen.

**Alex:** Ja, im Vektorraum entstehen geometrische Beziehungen: *King − Man + Woman* landet bei *Queen*. Auf unseren Daten haben wir das mit Singular/Plural-Paaren geprüft: **5 von 6** Rechnungen landen auf Platz 1, zum Beispiel *cases − case + Tribunal → Tribunals*. *evidences* scheitert, weil *evidence* kaum einen Plural hat. Die Nachbarsuche `most_similar` liefert passende Wörter (`Judge`, `claimant`, `respondent`), aber auch Großschreibvarianten, Tippfehler (`decison`) und Wörter aus fremden Rechtsgebieten (`habeas_corpus_proceeding`).

Weiterentwicklungen: **GloVe** zerlegt die globale Kookkurrenzmatrix, **fastText** zerlegt Wörter in Buchstaben-N-Gramme und kann so auch unbekannte Wörter abdecken, **doc2vec** erzeugt Vektoren für ganze Dokumente. Bei uns relevant ist vor allem fastText, denn das Problem mit unbekannten Wörtern ist real: Fundstellen-Kürzel (`NSWLR`, `ATPR`), Fallnamen (`GPEL`) und britische Schreibweisen (`favour`, `offence`) haben im Google-News-Embedding **keinen Vektor**. Wir haben sie einfach übersprungen. 88,4 % der Vorkommen werden mit den Originalformen gefunden (mit Lemma und Kleinschreibung nur 83,5 %). Deshalb haben wir die Originalformen genommen, die knappste Entscheidung der ganzen Reihe (Vorsprung 0,0147 bei einer Seed-Schwankung von 0,0119). fastText, doc2vec und GloVe haben wir **nicht getestet**.

**Mia:** Und, hat es etwas gebracht?

**Alex:** Teilweise. Das word2vec-Netz erreicht auf dem Test Accuracy **0,383 ± 0,018** und Makro-F1 **0,259 ± 0,013**. Das ist besser als Naive Bayes (0,223), aber **0,018 schlechter als das Netz auf Binärvektoren (0,277)**, und das ist mehr als eine Seed-Standardabweichung. Es gibt eine interessante Einstellungsfalle: `alpha = 1,0` hat im Binärnetz geholfen, zerstört aber das word2vec-Netz (nur noch `cited`, Makro-F1 0,090). Wir mussten `alpha = 0,0001` nehmen. Eine Regularisierungsstärke gehört also immer zur Eingabe.

Und ein Beispiel dafür, was der Mittelwert tut: Bei Test-Dokument 1108 (`applied`) trifft das word2vec-Netz die Klasse, weil viele inhaltliche Wörter gemittelt werden, das Binärnetz verfehlt sie. Bei Test-Dokument 124 (`cited`) gibt es nur 18 Tokens, die Fallnamen sind unbekannt, und das Zitiermuster „See, for example“ geht im Mittelwert unter. Die Klassen-Mittelvektoren liegen mit Kosinus 0,995 bis 0,9995 fast aufeinander. Unsere Deutung, als Hypothese und nicht bewiesen: Der Mittelwert der Embeddings erfasst das Thema, nicht die Zitierart. Einschränkung: Das Binärnetz ist stärker getunt als das word2vec-Netz.

**Mia:** Risiken?

**Alex:** Drei. **Bias:** Embeddings übernehmen Vorurteile der Trainingsdaten. Unser Embedding wurde auf Nachrichtentexten trainiert, nicht auf Rechtstexten. Wie sehr das bei Rechtsbegriffen eine Rolle spielt, haben wir nicht untersucht. **Statisch:** Ein Wort hat immer einen Vektor, egal in welchem Kontext. Bei Rechtstexten ist das spürbar, weil Wörter wie `application` oder `order` je nach Rechtsgebiet etwas anderes bedeuten. Kontextuelle Modelle wie BERT lösen das, die haben wir nicht verwendet. **Explainability:** Einzelne Dimensionen sind für Menschen nicht interpretierbar.

---

## Episode 5: Topic Modeling, Themen entdecken ohne Labels

**Mia:** Zum Finale, **Kapitel 7: Topic Modeling**. Bisher kannten wir die Klassen vorher. Was, wenn wir einen Berg unbeschrifteter Dokumente haben?

**Alex:** Dann braucht man **Topic Modeling**, ein **unüberwachtes Verfahren**, das verborgene Themenstrukturen findet. Einsatz: Datenexploration in Archiven, Hotelbewertungen nach Aspekten sortieren (Zimmer, Lage, Service), Diskurse in den Sozialwissenschaften über Jahrzehnte verfolgen, Suchverbesserung durch Query Expansion.

Bei uns passt das besonders, weil es eine echte Frage beantwortet: **Sortieren sich unsere Urteile von selbst nach Zitierart?** Wir hätten dann keine Labels gebraucht. Spoiler: nein.

**Mia:** Welche Methoden gibt es, und **wie funktioniert LDA**?

**Alex:** LDA ist das Standardverfahren, ein **generatives probabilistisches Modell** mit zwei Annahmen:

1. Jedes **Thema** ist eine Wahrscheinlichkeitsverteilung über Wörter.
2. Jedes **Dokument** ist eine Mischung aus Themen.

Beobachten können wir nur die fertigen Dokumente, Themen und Anteile sind latent. Die Inferenz läuft per **Collapsed Gibbs Sampling**: Zuerst legt man $K$ fest und weist jedem Wort zufällig ein Thema zu. Dann geht man Wort für Wort durch, löscht kurz die Zuweisung und bewertet jedes Thema mit $P(\text{Thema} \mid \text{Dokument}) \cdot P(\text{Wort} \mid \text{Thema})$. Man würfelt ein neues Thema aus und wiederholt das tausendfach, bis es stabil ist. Die Dirichlet-Parameter $\alpha$ (wie gemischt Dokumente sind) und $\beta$ (wie breit Themen sind) steuern das.

**Bei uns:** Wir haben `gensim.LdaModel` genutzt (Variational Inference, nicht Gibbs; die Vorlesung stellt beide vor), mit **K = 15**, 20 Durchläufen und `alpha="auto"`. Das Wörterbuch haben wir bereinigt: Wörter, die in weniger als 20 Dokumenten oder in mehr als der Hälfte vorkommen, fliegen raus. Danach bleiben **5 307 Wörter** und 2,18 Mio. Tokens. Wir haben geprüft, was in den Tokens steckt, und 11 % Nicht-Wörter, 10 % Kurztokens und 2 % Fundstellen-Kürzel gefunden. Auch die Zahl der Durchläufe war eine Entscheidung: Der Held-out-Bound steigt von −7,566 (ein Durchlauf) auf −7,385 (20 Durchläufe).

**Und das Ergebnis lässt sich lesen.** Die Topics, die LDA gefunden hat (Namen sind unsere Deutung der Top-Wörter):

| Topic | Anteil | c_v | Wörter (Auszug) | Lesart |
|---|---|---|---|---|
| 2 | 5,5 % | 0,662 | company property debt trust creditor trustee | Gesellschafts- und Insolvenzrecht |
| 1 | 15,9 % | 0,604 | tribunal minister immigration affairs review | Migrationsrecht |
| 9 | 2,9 % | 0,571 | right title land native group traditional | Native Title |
| 11 | 2,6 % | 0,566 | commissioner taxation income tax taxpayer | Steuerrecht |
| 5 | 9,6 % | 0,354 | act agreement term provision contract word | Vertrags- und Gesetzesauslegung (schwach) |

LDA findet also von allein Migrationsrecht, Insolvenzrecht, Steuerrecht und Native Title. Migration ist mit 16 % das größte Thema im Korpus. Das ist der Beleg für unsere Deutung: Die Wörter bilden **Rechtsgebiete** ab.

**Mia:** Welche **anderen Ansätze** gibt es neben LDA?

**Alex:** Drei Gruppen:

* **Matrixfaktorisierung:** SVD / LSI und NMF zerlegen die Dokument-Term-Matrix. Wir haben **NMF** zum Vergleich getestet: c_v 0,472 gegen 0,481 bei LDA, dabei lief LDA 246 s bei 20 Durchläufen, NMF 18 s bei 5 Durchläufen (nicht direkt vergleichbar). Wir sind bei LDA geblieben.
* **Neuronale Topic Models:** VAE, ProdLDA, Contextualized Topic Models.
* **Clustering auf Embeddings:** Top2Vec und **BERTopic** (Embeddings, UMAP, HDBSCAN, dann c-TF-IDF für die Schlagwörter).

Neuronale Verfahren und BERTopic haben wir **nicht** umgesetzt.

**Mia:** Wie **evaluiert und visualisiert** man Topic Models ohne richtige Labels?

**Alex:** Drei Wege:

1. **Menschliche Bewertung:** Wortwolken lesen oder den **Word Intrusion Task**: Man schmuggelt ein fremdes Wort in ein Thema und prüft, ob Menschen es finden. Das haben wir nicht systematisch gemacht, wir haben die Top-Wörter selbst gelesen. Das ist Interpretation, kein Test mit mehreren Personen.
2. **Automatische Kohärenz:** **c_v** misst auf dem Korpus, ob die Top-Wörter gemeinsam vorkommen. Unser Wert: **0,481 ± 0,020**. Wir haben c_v, u_mass, Held-out-Bound, Jaccard und NMI selbst ergänzt, Folie 92 nennt Coherence nur allgemein. Die Themen sind kaum überlappend (Jaccard 0,024), im Schnitt kommen 2,8 Topics pro Dokument vor.
3. **pyLDAvis:** die interaktive Karte. Der Standard `pcoa` scheitert in unserer Umgebung, mit `mmds` läuft es. Wir haben Karten für K = 7, 15 und 30 in `results/files/` gespeichert. Auf der Karte liegen Wettbewerb (6) und Marken/Patent (13) sowie Migration (1) und Beweisprivileg (10) nah beieinander. Das sind meist Gebiete mit gemeinsamem Gesetzes- und Verfahrenswortschatz. Rechtsmittel (0), Schadensersatz (8) und Native Title (9) liegen abseits.

**Mia:** Und wie wählt man $K$?

**Alex:** Es gibt kein richtiges $K$. c_v steigt mit K: 0,437 für K = 7, 0,481 für K = 15, 0,492 für K = 30. Der Held-out-Bound ist bei K = 3 bis 5 am besten und fällt ab K = 10. Unser Kompromiss: K = 15 ist das kleinste K im Rauschband, K = 7 reicht für einen Überblick. Von K = 15 zu K = 30 spalten sich 10 der 15 Topics auf. Auch die **Stabilität** haben wir geprüft: Zwischen verschiedenen Seeds ähneln sich zugeordnete Topics mit Kosinus 0,71 bis 0,73, und 8 von 15 Topics sind stabil.

Die Schlussfrage ist unsere Ausgangsfrage: **Passen die Topics zu den Klassen?** Kaum. In jedem dominanten Topic ist `cited` die häufigste Klasse (41 bis 51 % gegen 45 % im Korpus). Kleine Verschiebungen gibt es, etwa `discussed` im Steuer-Topic mit 13 % gegen 5 %. Der Zusammenhang zwischen Topics und Klassen (**NMI**) liegt bei **0,007 (Train) und 0,021 (Val)**, über dem Zufall (0,0016 und 0,013), aber nahe null. Eine logistische Regression auf den 15 Themenanteilen kommt auf Val auf Makro-F1 **0,154**, die Mehrheitsklasse auf 0,090. Das ist nur als Größenordnung mit unseren Test-Werten vergleichbar, weil Val gegen Test steht. Zwei echte Reste in den Topics sollten wir erwähnen: `amp` (ein HTML-Rest von `&amp;`, in 3 713 Texten) und `pty`. Wir haben sie nicht entfernt, weil eine Änderung im Preprocessing die ganze Kette ab Part 4 neu ausgelöst hätte.

---

## Outro: Was das Ganze zusammen sagt

**Mia:** Was für ein Ritt! Von Wortpaaren über Bayes und Backpropagation bis zu Embeddings und LDA. Was ist die Quintessenz an unserem Projekt?

**Alex:** Die Tabelle der Klassifikatoren auf dem Test, 7 Klassen:

| Modell | Accuracy | Makro-F1 |
|---|---|---|
| immer `cited` | 0,447 | 0,088 |
| Naive Bayes (Kap. 4) | 0,312 | 0,223 |
| Netz 128/64/128, Binärvektoren (Kap. 5) | 0,406 | 0,277 |
| Netz 128/64, Binärvektoren (Kap. 5) | 0,433 | 0,295 |
| Netz 128/64/128, word2vec-Mittel (Kap. 6) | 0,383 | 0,259 |
| LDA-Themenanteile + logistische Regression (Kap. 7, auf Val) | – | 0,154 (Mehrheitsklasse 0,090) |

Netzwerkzahlen sind Mittel über 5 Seeds, die Streuung von etwa 0,01 bis 0,02 ist so groß wie viele Unterschiede. Die Aussage der Reihe: **Bessere Repräsentationen und unüberwachte Themen verbessern die Klassifikation kaum.** Unsere Deutung, nicht separat getestet: Das Problem liegt eher im Label als in der Modellkomplexität. Es sagt, wie ein Fall zitiert wird, die Wörter sagen, wovon er handelt.

**Mia:** Und was nimmt man als Praxis mit?

**Alex:** Vier Dinge: Erstens Makro-F1 melden, nicht nur Accuracy. Zweitens Seeds mitteln und zuerst den Rauschpegel messen. Drittens die Testmenge nur am Ende benutzen und Duplikate und Label-Widersprüche vor dem Split entfernen, sonst gibt es Leakage. Viertens: Für Exploration und Suche ist LDA mit K = 7 oder 15 brauchbar, für die Vorhersage der Zitierrolle nicht.

**Mia:** Danke dir, Alex!

**Alex:** Sehr gerne, Mia! Bis zum nächsten Mal!

---

## Quellenhinweis (nicht zum Vorlesen)

| Kapitel | Quellen im Repo |
|---|---|
| 3 Language Modeling | `Docs/Ue3_Erklaerung_LanguageModels.md`, `results/files/part3_decisions.json`, `results/Ngram_Perplexitaet.ipynb` |
| 4 Naive Bayes | `Docs/Ue4_Erklaerung_Classification_NaiveBayes.md`, `part4_decisions.json`, `Docs/Ue1_…` (Datenzahlen) |
| 5 Neuronale Netze | `Docs/Ue5_Erklaerung_Classification_NeuralNetworks.md`, `part5_decisions.json` |
| 6 Representations | `Docs/Ue6_Erklaerung_Representations.md`, `part6_decisions.json` |
| 7 Topic Modeling | `Docs/Ue7_Erklaerung_TopicModeling.md`, `part7_decisions.json` |
| Gesamt | `Docs/Gesamtuebersicht_Parts.md` |

**Nicht aus dem Repo belegt, sondern allgemeine Erklärung oder Gedankenbeispiel:** die Formeln und Begriffe der Vorlesung, das TF-IDF-Beispiel mit `court` und `immigration`, der Satz zu Bias und statischen Embeddings bei Rechtsbegriffen. Der Part-8-Befund (0,306 auf 0,194) ist vorläufig.
