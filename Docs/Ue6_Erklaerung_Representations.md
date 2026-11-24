# Part 6 erklärt: Representations – word2vec-Embeddings

Notebooks: `results/Part6_Vorabpruefung.ipynb` (Prüfungen V1–V8) und `results/Part6_Representations.ipynb` (Aufgaben) · Entscheidungen maschinenlesbar in `results/files/part6_decisions.json` · Neu: `nlp_utils.embeddings.doc_vectors` (Mittelwert der Wort-Embeddings), `nlp_utils.classification.per_class_top_words` (Pro-Klasse-Liste aus Part 5, vorher nur im Notebook)
Grundlage, sonst nichts: Vorlesung *6. Representations*, Zusammenfassung *Repräsentationen und Embeddings für Textdaten*, Lab-Folie *Tasks for today*.

> Alle Entscheidungen fallen auf der **Validierungsmenge**, jede Variante als Mittel über mehrere Seeds. Standard ist das Netz aus Part 5 unverändert („Re-using your model from last week“). Eine Abweichung wird nur übernommen, wenn sie den Seed-Rauschpegel übersteigt (Std 0,0119 Makro-F1, V7) oder wenn der Standard nicht funktioniert (V5). Die Testmenge wird nur für die Endergebnisse benutzt. Maß ist Makro-F1.

## Umsetzung (Lab-Aufgaben)
1. gensim installieren (neu in `environment.yml` und `pyproject.toml`).
2. `word2vec-google-news-300` über `gensim.downloader` laden (ca. 1,6 GB, liegt danach in `~/gensim-data`). Ähnlichkeiten mit `similarity` und `most_similar` testen. `api.load` liefert `KeyedVectors`, daher `kv.similarity` statt `model.wv.similarity`.
3. Im Part-5-Netz die Binärvektoren durch den **Mittelwert der Wort-Embeddings** ersetzen. Eingabe 1000 → 300 Neuronen, Ausgabe bleibt 7 mit Softmax, 56 007 statt 145 607 Parameter.
4. Vergleich mit Mehrheitsklasse, Naive Bayes und Part-5-Netz auf demselben Test-Set, Beispiele von Hand analysieren.

## Entscheidungen der Vorab-Prüfungen

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Stimmt der Projektstand? | Part-5-Netz reproduziert (Val 0,4473 / Makro-F1 0,3159). | Splits, 7 Klassen und Netz aus Part 5 übernehmen. |
| V2 | Wie sieht das Embedding aus? | 3 Mio. Einträge × 300, unterscheidet Groß-/Kleinschreibung, nicht lemmatisiert. | Laden wie im Lab. Token-Quelle prüfen (V3). |
| V3 | Welche Tokens findet word2vec? | Part-4-Tokens (A, Lemma klein): 83,5 % der Vorkommen. Originalformen (B): 88,4 %. Kein Dokument ohne Treffer. Es fehlen vor allem Zahlen, in A auch kleingeschriebene Abkürzungen (`hca`, `fca`). | Beide brauchbar, Wahl in V8. |
| V4 | Mittelwert oder Matrix? | Mittelwert: 300 Werte je Dokument, Werte etwa −0,3 bis +0,3. | **Mittelwert**, OOV-Wörter überspringen. Die Matrix passt nicht in den `MLPClassifier`, und die Unterlagen zeigen kein Netz für Matrix-Eingaben. Keine Skalierung (nicht in den Unterlagen). |
| V5 | Läuft das Part-5-Netz unverändert? | Mit alpha 1,0 sagt es nur `cited` voraus (Makro-F1 0,090, alle Seeds). | **Nein**, alpha neu wählen. |
| V6 | Welches alpha? | 0,0001: 0,260 · 0,01: 0,259 · 0,1: 0,251 · 1,0: 0,090. | **alpha = 0,0001** (bester Wert, zugleich sklearn-Standard). `max_iter` bleibt 200 wie in Part 5, kein Early Stopping (nicht in den Unterlagen). |
| V7 | Zufallsstreuung durch Seed? | Val-Makro-F1 0,259, Std 0,0119 (5 Seeds). | Schwelle für V8, 5 Seeds im Haupt-Notebook. |
| V8 | Token-Quelle A oder B? | A 0,260, B 0,274 (Vorsprung 0,0147). | **Originalformen (B)**, knappste Entscheidung. Passt zur besseren Abdeckung aus V3. |

Grenzen: Die Seeds waren 3 je Variante, die Unterschiede in V6 und V8 sind klein. Mit alpha 0,0001 endet das Training meist an `max_iter=200`, nicht von selbst.

## Test-Ergebnis (Aufgabe 4)
| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Netz Binärvektoren (Part 5, Mittel 5 Seeds) | 0,406 | 0,293 | 0,270 | 0,277 |
| Netz word2vec (Mittel 5 Seeds) | 0,383 ± 0,018 | 0,261 | 0,260 | 0,259 ± 0,013 |

- word2vec schlägt Naive Bayes, liegt aber 0,018 unter dem Part-5-Netz (mehr als eine Seed-Standardabweichung).
- Die Netze irren an verschiedenen Stellen: 247 Test-Beispiele löst nur word2vec, 351 nur Part 5.
- Überanpassung wie in Part 5: Train-Accuracy 0,97.

## Wortähnlichkeiten (Aufgabe 2)
Regel: In den Aufgaben stehen **nur Daten aus unserem Datensatz**. Die Beispiele aus den Folien (Wortpaare, Analogien, Fantasiewörter) zeigen nur, *welche Art* von Prüfung sinnvoll ist. Die Wörter werden automatisch aus der Trainingsmenge abgeleitet.
- Die 10 häufigsten Datensatz-Wörter sind in One-hot alle orthogonal (Kosinus 0). In word2vec: *Court/Tribunal* 0,66, *applicant/application* 0,56, *case/evidence* 0,42.
- Vektorrechnung (Folie 64/65) mit Singular/Plural-Paaren aus dem Datensatz: 5 von 6 Treffern auf Platz 1 (z. B. *cases − case + Tribunal → Tribunals*).
- OOV (Folie 68): Fundstellen-Kürzel (`NSWLR`, `ATPR`), Fallnamen (`GPEL`) und britische Schreibweisen (`favour`, `offence`) haben keinen Vektor.
- `most_similar` zeigt Plural, Großschreibung, Tippfehler (`decison`) und Begriffe aus fremden Rechtsgebieten (`habeas_corpus_proceeding`) als Nachbarn.
- Auch in V2 (Vorab) wurde die handverlesene Wortliste durch die 12 häufigsten Datensatz-Tokens ersetzt.

## Manuelle Analyse
- Die Wörter, die dem Dokumentvektor am nächsten liegen, sind beliebige seltene Google-News-Einträge. Der Mittelwert über rund 100 Wörter verwischt die Bedeutung.
- Die Klassen-Mittelwerte sind fast gleich (Kosinus > 0,99, Verfahren aus Folie 28/37). Die Embeddings erfassen das Thema, nicht die Art des Zitats.
- Fehlende Wörter sind Zahlen, Paragraphen und Fallnamen (`WAFJ`, `Rasomen`), also genau die zitatspezifischen Teile.

## Technische Hinweise
- `gensim` ist neu in `environment.yml` und `pyproject.toml`. Das Embedding wird beim ersten Lauf heruntergeladen (1,6 GB, ca. 3,6 GB im Arbeitsspeicher).
- Die Originalform-Tokens werden beim ersten Lauf erzeugt (ca. 5 min) und in `data/legal-text-classification/tokens_part6_orig.pkl` gecacht (nicht im Repo).
- Das Haupt-Notebook liest `results/files/part6_decisions.json`, das das Vorab-Notebook schreibt.
- Laufzeit: Vorab-Notebook ca. 2,5 h, Haupt-Notebook ca. 45 min.
- Wer die Notebooks außerhalb von PyCharm startet, aktiviert die conda-Umgebung (sonst stürzt MKL bei der ersten Matrixmultiplikation ab) und nimmt MATLAB aus dem PATH.
