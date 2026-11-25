# Part 6 erklärt: Representations, word2vec-Embeddings

- **Notebooks:** `results/Part6_Vorabpruefung.ipynb` (Prüfungen V1 bis V8, Code eingefroren) und `results/Part6_Representations.ipynb` (Aufgaben; Zellnummern unten sind Indizes in diesem Notebook). Neu: `nlp_utils/embeddings.py` (`doc_vectors`, Mittelwert der Wort-Embeddings), `per_class_top_words` in `classification.py`.
- **Foliensätze:** Vorlesung *6. Representations* (Folien 9 bis 38, 15, 21, 27/28, 36/37, 50, 53, 61, 62, 64/65, 68, 71 bis 73, 75, 77/78), Zusammenfassung *Repräsentationen und Embeddings für Textdaten*, Lab *Tasks for today* (Aufgaben 1 bis 4).
- **Entscheidungsdatei:** `results/files/part6_decisions.json` (Vorab-Entscheidungen plus `results` mit den Endergebnissen).
- **Übernommen aus Part 2, 4, 5:** Zelle 1 liest `part2_decisions.json` (Variante `orig` = Originalformen: `lemmatize=False`, `lower=False`), `part4_decisions.json` und `part5_decisions.json` (inklusive `results`), prüft die Splitgrößen und vergleicht gegen deren Zahlen. Das Part-5-Netz wird mit Seed 42 neu trainiert und gegen `results.test_seed42` aus Part 5 geprüft (Toleranz 0,005). Vor dem Laden prüft das Notebook, ob der Token-Cache `tokens_part6_orig.pkl` zur Datenlänge passt; sonst Abbruch („erst `Part6_Vorabpruefung.ipynb` ausführen“).

> Alle Entscheidungen fallen auf der **Validierungsmenge**, jede Variante als Mittel über mehrere Seeds. Standard ist das Netz aus Part 5 unverändert („Re-using your model from last week“). Eine Abweichung wird nur übernommen, wenn sie den Seed-Rauschpegel (Std 0,0119 Makro-F1, V7) übersteigt oder wenn der Standard nicht funktioniert (V5). Die Testmenge wird für die Endergebnisse einmal benutzt.

## Kurz erklärt: die Fachbegriffe dieses Parts
- **One-hot:** jedes Wort ist ein Vektor aus lauter Nullen und einer Eins. Alle verschiedenen Wörter sind gleich weit auseinander (Kosinus 0). **TF-IDF:** Wortzählung, gewichtet nach Seltenheit. Beides kennt keine Ähnlichkeit zwischen Wörtern.
- **Embedding:** ein dichter Vektor (hier 300 Zahlen) je Wort, so gelernt, dass Wörter in ähnlichen Kontexten ähnliche Vektoren haben (Folien 9 bis 38).
- **word2vec** lernt Embeddings aus Kontexten, in zwei Varianten: **Skip-Gram** (aus dem Wort den Kontext vorhersagen) und **CBOW** (aus dem Kontext das Wort), Folien 53, 62. **GloVe** (Folie 71) ist ein anderes Verfahren, **fastText** (Folie 72) bildet Vektoren aus Zeichenfolgen, **doc2vec** (Folie 73) lernt einen Vektor je Dokument.
- **Kosinus-Ähnlichkeit:** Maß für den Winkel zwischen zwei Vektoren, 1 = gleiche Richtung, 0 = unabhängig (Folie 21).
- **Dokumentvektor:** hier der Mittelwert der Embeddings aller Wörter eines Dokuments.
- **OOV:** Wörter ohne Vektor. **Zentroid / Klassen-Mittelwert:** der Mittelwert der Dokumentvektoren einer Klasse.

---

## Aufgabe 1: gensim installieren und die word2vec-Dokumentation ansehen
**Lösungsmöglichkeiten aus der Vorlesung:** Embeddings selbst trainieren (Skip-Gram oder CBOW, Folien 53, 62) oder vortrainierte laden (Vorlesungsrat, Folien 77/78).
**Was das bedeutet:** Selbst trainieren braucht viel Text. Ein vortrainiertes Modell hat schon aus Milliarden Wörtern gelernt, kennt aber unsere Fachsprache nur zum Teil.
**Unsere Wahl und Ergebnis (Zellen 2, 3):** gensim 4.4.0 (neu in `environment.yml` und `pyproject.toml`), vortrainiertes **`word2vec-google-news-300`**. `api.info` meldet **3 000 000** Einträge mit je 300 Dimensionen (die Zahl stammt aus dieser Ausgabe, nicht aus einer Folie).

## Aufgabe 2: Embedding laden und mit Wortähnlichkeiten experimentieren
**Lösungsmöglichkeiten aus der Vorlesung:** `similarity()` (Kosinus), `most_similar()`, Vektorrechnung mit Wortvektoren (Folien 64/65), OOV (Folie 68).
**Was das bedeutet:** Wenn die Vektoren Bedeutung tragen, stehen verwandte Wörter nah beieinander und Beziehungen lassen sich addieren und subtrahieren.
**Unsere Wahl und Ergebnis (Zellen 5 bis 9, nur Wörter aus unserem Datensatz, aus Train abgeleitet; die Folienbeispiele zeigen nur die Art der Prüfung):**
- One-hot: Kosinus zwischen allen verschiedenen Wörtern 0. word2vec: *Court*/*Tribunal* **0,66**, *applicant*/*application* **0,56**, *case*/*evidence* **0,42**.
- Vektorrechnung mit Singular/Plural-Paaren aus dem Datensatz: **5 von 6** Treffern auf Platz 1 (z. B. *cases − case + Tribunal → Tribunals*). *evidences* scheitert, weil *evidence* kaum einen Plural hat.
- `most_similar`: passende Nachbarn (`Judge`, `claimant`, `respondent`), aber auch Großschreibung, Tippfehler (`decison`) und fremde Rechtsgebiete (`habeas_corpus_proceeding`).
- **OOV (Folie 68):** Fundstellen-Kürzel (`NSWLR`, `ATPR`), Fallnamen (`GPEL`) und britische Schreibweisen (`favour`, `offence`) haben keinen Vektor.

## Aufgabe 3: Eingaben des Part-5-Netzes durch word2vec ersetzen, Dokumentvektor als Mittelwert (oder Matrix)
**Lösungsmöglichkeiten aus der Vorlesung:** (Folien 75, 77/78 nennen nur das Nachtrainieren; Mittelwert gegen Matrix nennt das Lab) **Mittelwert** der Wortvektoren (ein Vektor fester Länge je Dokument) oder eine **Matrix** aus allen Wortvektoren; dazu ob das Embedding danach nachtrainiert wird (Folien 75, 77/78).
**Was das bedeutet:** Der `MLPClassifier` erwartet einen Eingabevektor fester Länge. Eine Matrix mit je Dokument anderer Zeilenzahl passt nicht hinein, und die Unterlagen zeigen kein Netz für Matrix-Eingaben.
**Unsere Wahl und Ergebnis (Vorab-Entscheidungen und Zellen 10 bis 13):**

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V3 | Welche Tokens findet word2vec? | Part-4-Tokens (A, Lemma, klein): 83,5 % der Vorkommen. Originalformen (B): 88,4 %. Fehlen: Zahlen, kleingeschriebene Kürzel (`hca`, `fca`). | beide brauchbar, Wahl in V8 |
| V4 | Mittelwert oder Matrix? | Mittelwert: 300 Werte je Dokument, etwa −0,3 bis +0,3 | **Mittelwert**, OOV überspringen, keine Skalierung |
| V5 | Läuft das Part-5-Netz unverändert? | Mit alpha 1,0 nur `cited` (Makro-F1 0,090, alle Seeds) | **nein**, alpha neu wählen |
| V6 | Welches alpha? | 0,0001: 0,260 · 0,01: 0,259 · 0,1: 0,251 · 1,0: 0,090 | **alpha = 0,0001** (auch sklearn-Standard) |
| V7 | Seed-Streuung | Val 0,259, Std 0,0119 (5 Seeds) | Schwelle für V8 |
| V8 | Token-Quelle A oder B? | A 0,260, B 0,274 (Vorsprung 0,0147) | **Originalformen (B)**, knappste Entscheidung |

Die Eingabe schrumpft von 1 000 auf **300 Neuronen**, unabhängig von der Vokabulargröße (Folie 61); die Ausgabe bleibt 7 mit Softmax. **56 007** statt 145 607 Parameter. Kein Dokument ist ohne Treffer (0 Nullvektoren). Test über 5 Seeds: Accuracy **0,383 ± 0,018**, Makro-F1 **0,259 ± 0,013**, Train-Accuracy 0,97. Drei von fünf Seeds laufen bis `max_iter = 200`.

## Aufgabe 4: Ergebnisse vergleichen, Beispiele von Hand analysieren
**Lösungsmöglichkeiten aus der Vorlesung:** Vergleich auf demselben Test-Set; Klassen als Summe ihrer Dokumentvektoren und Kosinus (Folien 27/28, 36/37).
**Was das bedeutet:** Gleiche Splits und gleiche Maße machen die Zeilen vergleichbar; konkrete Dokumente zeigen, *warum* ein Netz irrt.
**Unsere Wahl und Ergebnis (Zellen 14 bis 24, Test):**

| | Accuracy | Makro-P | Makro-R | Makro-F1 |
|---|---|---|---|---|
| immer `cited` | 0,447 | 0,064 | 0,143 | 0,088 |
| Naive Bayes (Part 4) | 0,312 | 0,224 | 0,240 | 0,223 |
| Netz Binärvektoren (Part 5, Mittel 5 Seeds) | 0,406 | 0,293 | 0,270 | 0,277 |
| Netz word2vec (Mittel 5 Seeds) | 0,383 ± 0,018 | 0,261 | 0,260 | 0,259 ± 0,013 |

word2vec schlägt Naive Bayes, liegt aber 0,018 unter dem Part-5-Netz (mehr als eine Standardabweichung). Die Netze irren verschieden: **247** Test-Beispiele löst nur word2vec, **351** nur das Part-5-Netz (Seed 42).
**Zwei Beispiele von Hand (Zelle 20):**
- **Test 1108**, wahr `applied`, Part 5 sagt `discussed`, word2vec `applied`: langer Text (877 Tokens, 788 mit Vektor) über Ansprüche nach ss 51AC und 52 und einen schriftlichen Vertrag; er wendet eine Regel auf den Fall an. Das Part-5-Netz sieht nur, welche der 1 000 Listenwörter vorkommen. Der Mittelwert über viele inhaltliche Wörter trifft hier die richtige Klasse, obwohl die dem Dokumentvektor nächsten Wörter (`By_Laurelle_Gilbert`) nichts mit dem Text zu tun haben.
- **Test 124**, wahr `cited`, Part 5 `cited`, word2vec `referred to`: nur 18 Tokens, 11 mit Vektor („This approach has been approved in many cases. See, for example, Rasomen …“). Fallnamen und Fundstelle sind OOV, es bleiben Allerweltswörter. Das Zitiermuster „See, for example“ erfasst das Part-5-Netz über einzelne Wörter, der Mittelwert verliert es.
**Warum verwischt der Mittelwert?** Über im Median **127** Wörter je Dokument (V4) landen alle Dokumentvektoren in derselben Region. Die Klassen-Mittelwerte haben Kosinus **0,995 bis 0,9995**; ein Dokument liegt im Mittel bei 0,869 zum eigenen und bei 0,867 zu den fremden Klassen-Mittelwerten, praktisch kein Unterschied. (Einschränkung: Die Mittelwerte sind nicht zentriert, ein gemeinsamer Anteil häufiger Wörter treibt den Kosinus hoch; der Abstand eigen gegen fremd ist aussagekräftiger.) Das *passt zum* Netz-Ergebnis, erklärt es aber nicht zwingend.
**Deutung als Hypothese:** Der Mittelwert der Wort-Embeddings erfasst vor allem das **Thema** (Rechtsgebiet), nicht die Zitierart. Das ist eine Deutung, die Part 7 mit Themenmodellen prüft (NMI 0,007 und 0,021).
**Einschränkung des Vergleichs:** Das Part-5-Netz wurde stärker getunt (vier Netzgrößen, Wortlisten, alpha) als das word2vec-Netz, das dessen Architektur übernimmt (nur alpha und Token-Quelle wurden geprüft).
**Alternativen aus der Vorlesung, nicht getestet:** fastText hätte auch für OOV-Wörter wie Fallnamen einen Vektor (Folie 72), doc2vec lernt einen Dokumentvektor statt des Mittelwerts (Folie 73), GloVe ist ein anderes vortrainiertes Embedding (Folie 71), dazu spezialisierte Embeddings und Nachtrainieren (Folien 75, 77/78). Das Lab gibt das vortrainierte Google-News-Modell vor.
**Domäne:** Google News ist kein juristischer Text, Fallnamen, Zahlen und Paragraphen (`20(a)(v)`) fehlen, also genau die zitatspezifischen Teile.

## Übergabe und Technik
- `part6_decisions.json`, Schlüssel `results`: `n_params`, `val_mean`, `test_seed42`, `test_mean_5seeds`, `test_std_5seeds`, `only_w2v_right` (247), `only_binary_right` (351), `centroid_cos_min_max`, `doc_own_vs_other_centroid`, `train_acc`. Part 7 braucht davon nur die Vergleichszahl 0,259 (kein Datenfluss, LDA arbeitet auf Wortzählungen).
- Das Embedding wird beim ersten Lauf heruntergeladen (1,6 GB, ca. 3,6 GB Arbeitsspeicher). Die Originalform-Tokens (ca. 5 Minuten) werden in `data/legal-text-classification/tokens_part6_orig.pkl` gecacht (nicht im Repo).
- Laufzeit: Vorab-Notebook ca. 2,5 h, Haupt-Notebook ca. 45 min. Außerhalb von PyCharm die conda-Umgebung aktivieren und MATLAB aus dem PATH nehmen (MKL-Absturz).
