# Part 8 – Versuchsplan: Retrospektive Evaluation und gezielte Modelloptimierung

Stand: 30.11.2026, vor den Hauptversuchen festgeschrieben (Präregistrierung). Spätere Änderungen stehen unten in „Nachträge“ und gelten als explorativ.

Part 8 ist keine Lab-Aufgabe, sondern eine eigene Untersuchung. Grundlage war ein externer Arbeitsauftrag. Dieser Plan prüft ihn gegen den echten Projektstand, korrigiert ihn und legt fest, was gemessen wird und wann ein Versuch als hilfreich gilt.

---

## 1. Bestandsaufnahme (Phase 1, bereits ausgeführt)

### 1.1 Geprüfte Zahlen

Alle Zahlen des Arbeitsauftrags wurden gegen `results/files/part2_decisions.json` bis `part7_decisions.json` geprüft. Sie stimmen.

| Angabe im Auftrag | Quelle | Befund |
|---|---|---|
| 24 985 Zeilen, 176 NaN, 17 920 Texte, 1 014 Texte mit mehreren Labels | `part2_decisions.json` | stimmt |
| 16 906 Texte, 7 Klassen, 13 306 / 1 659 / 1 665 | `part4_decisions.json` | stimmt (16 630 = Summe nach Klassenfilter) |
| Mehrheitsbaseline 0,447 / 0,088; Naive Bayes 0,312 / 0,223 (Test) | `part4_decisions.json` | stimmt; **heute exakt reproduziert** (0,3117 / 0,2234) |
| Netz 128/64/128: 0,406 / 0,277; 128/64: 0,433 / 0,295 (Test, 5 Seeds) | `part5_decisions.json` | stimmt |
| word2vec-Netz 0,383 / 0,259 (Test, 5 Seeds) | `part6_decisions.json` | stimmt |
| Train-Accuracy 0,998, Test 0,416 (Seed 42) | `part5_decisions.json` | stimmt |
| NMI 0,007 (Train), 0,021 (Val); LogReg auf Themen 0,154 gegen 0,090 (Val) | `part7_decisions.json` | stimmt; **Ergänzung:** NMI bei zufällig vertauschten Labels ist auf Val schon 0,013 ± 0,002, der Abstand ist also noch kleiner als die Zahl 0,021 vermuten lässt |

Weitere Ausgangslage: `pytest` 22 von 22 Tests grün. Hardware: Intel Core i5-1245U (Notebook-CPU), 32 GB RAM, **keine GPU**. Umgebung `nlp`: Python 3.12.15, scikit-learn 1.9.1, numpy 2.5.4, pandas 3.0.6, gensim 4.4.0, spaCy 3.8.16. **Nicht installiert:** `torch`, `transformers`, `sentence-transformers`, `imbalanced-learn`. Das word2vec-Modell aus Part 6 liegt lokal im gensim-Cache.

### 1.2 Bedeutung der Spalten (aus den Daten erschlossen)

Die Kaggle-Seite wurde nicht abgerufen. Die Bedeutung ist **aus konkreten Zeilen erschlossen**:

- `case_id` (`Case1` … `Case25000`) ist eine **Zeilennummer**, also eine Zitierbeziehung, nicht ein Urteil. Sie ist streng aufsteigend.
- `case_title` ist das **zitierte** Urteil, mit Fundstelle. Beispiel Zeile `Case1`: Titel „Alpine Hardwood (Aust) Pty Ltd v Hardys Pty Ltd (No 2) [2002] FCA 224 ; (2002) 190 ALR 121“; genau diese Zeichenkette steht im Text.
- `case_text` ist ein **Ausschnitt aus dem zitierenden Urteil** rund um die Zitierung, nicht das ganze Urteil (Median 1 399 Zeichen).
- `case_outcome` beschreibt, **wie das zitierende Urteil den zitierten Fall behandelt**.
- Das zitierende Urteil selbst steht in keiner Spalte.

### 1.3 Kernbefund: Die „Label-Konflikte“ sind keine Annotationsfehler

| Messung | Ergebnis |
|---|---|
| Texte mit mehr als einer Zeile | 3 950 (10 839 Zeilen) |
| davon mit mehreren Labels (Part 4: „Widersprüche“) | 1 014 |
| davon: alle Zeilen haben **verschiedene zitierte Fälle** | **1 011** |
| Paare (Text, zitierter Fall) mit mehr als einem Label | **0** |
| Texte mit mehreren Zeilen und gleichem Label (in Part 4 auf ein Exemplar reduziert) | 2 936 |
| Zielfall (Name ohne Fundstelle) wörtlich im Text gefunden | 97,2 % der Zeilen |

Die drei Ausnahmen wurden von Hand angesehen. Zwei davon sind keine Konflikte (derselbe Fall zweimal mit gleichem Label). Echt widersprüchlich ist nur „Bushell v Repatriation Commission“: zweimal `referred to`, einmal `discussed`, mit leicht anderer Schreibweise der Fundstelle.

**Folgerung:** Das Label gehört zum Paar (Textausschnitt, zitierter Fall), nicht zum Text. Ue1 beschreibt das bereits richtig („derselbe Absatz zitiert mehrere Fälle“), Part 4 hat die Texte trotzdem als Widersprüche entfernt. Die Part-4-Aufgabe „Text → Label“ ist eine **zielfallblinde Vereinfachung** der eigentlichen Annotation. Das ist kein Fehler im Code, aber eine Umdeutung der Aufgabe, die alle Ergebnisse von Part 4 bis 7 betrifft.

**Gegengewicht:** Auf Zeilenebene ist der Schaden begrenzt. Wer pro Text nur das häufigste Label vorhersagt, liegt bei den 24 483 Zeilen der 7 Klassen trotzdem zu 95,3 % richtig. Mehrdeutige Texte allein erklären also die schwache Leistung (Accuracy 0,41) nicht.

### 1.4 Weitere Beobachtungen

- **Reihenfolge der Zeilen:** Gleiche Texte liegen in der `case_id`-Folge nahe beieinander (Median-Abstand 3, 3 564 direkte Nachbarn). Die Zeilen sind nach zitierendem Urteil sortiert. Der Part-4-Split mischt zufällig, daher können Ausschnitte **aus demselben Urteil** in Train und Test liegen (überlappende, nicht identische Absätze). Das ist ein Leakage-Risiko, das in Part 4 nicht geprüft wurde.
- **Wiederkehrende zitierte Fälle:** 2 822 Titel kommen mehrfach vor (9 113 Zeilen), „Minister for Immigration and Ethnic Affairs v Wu Shan Liang“ allein 70-mal. Ein Modell könnte bekannte Fälle wiedererkennen statt die Zitierformulierung zu lesen.
- **Begründete Entscheidungen** (Experiment auf Val): Klassenfilter, globale Wortliste (Part 4), Log und Laplace, alpha und Wortliste (Part 5), alpha und Token-Quelle (Part 6), K und Bereinigung (Part 7).
- **Nur plausibel begründet:** Lemmatisierung statt Stemming (nur Vokabulargröße verglichen, keine Klassifikation), Grenze 1 000 Wörter (Lab-Vorgabe), Entfernen der Mehrfachtexte, Zufallssplit ohne Gruppierung, keine Klassengewichtung, Trainingsdauer ohne Early Stopping.

---

## 2. Forschungsfrage und Teilhypothesen

**Leitfrage:** Welche Faktoren begrenzen die Klassifikation juristischer Zitierrollen in unserem Datensatz, und welche gezielten Änderungen an Aufgabe, Repräsentation, Vorverarbeitung und Modell verringern diese Grenze?

| ID | Hypothese | Typ | Prüfung |
|---|---|---|---|
| H0 | Die bisherigen Kennzahlen sind reproduzierbar | Kontrolle | E0 |
| H1 | Der Part-4-Zufallssplit überschätzt die Leistung, weil Ausschnitte desselben Urteils in Train und Test liegen | Daten | E1 |
| H2 | Der lokale Kontext um den Zielfall trägt mehr Information über die Rolle als der ganze Ausschnitt | Daten/Aufgabe | E2 |
| H3 | Modelle lernen teils den zitierten Fall selbst (Wiedererkennung) statt der Zitierformulierung | Daten | E2 (Titel-Baseline, Anonymisierung) |
| H4 | Mehr Wörter als 1 000 und TF-IDF-Gewichtung verbessern die Klassifikation | Repräsentation | E3 |
| H5 | Bigramme verbessern die Klassifikation (Verbindung zu Part 3) | Repräsentation | E3 |
| H6 | Ein lineares Modell ist mindestens so gut wie das Part-5-Netz | Modell | E3, E5 |
| H7 | Die Preprocessing-Wahl aus Part 2 (Lemma, Stoppwörter weg) ist für die Klassifikation nicht schlechter als Alternativen | Vorverarbeitung | E4 |
| H8 | Early Stopping und stärkere Regularisierung verbessern das Netz auf Val | Modell | E5 |
| H9 | Klassengewichtung verbessert seltene Klassen auf Kosten der Accuracy | Ungleichgewicht | E6 |
| H10 | Die schlechte word2vec-Leistung liegt teils an der Mittelung und an der Skala (alpha-Kollaps) | Repräsentation | E7 |
| H11 | LDA-Themenanteile liefern zusätzlich zu Textfeatures keinen messbaren Nutzen | Repräsentation | E7 |

---

## 3. Zwei Aufgaben, getrennt ausgewertet

- **Aufgabe A (historisch):** genau die Part-4-Daten und der Part-4-Split (16 630 Texte, 7 Klassen). Nur hier sind Zahlen direkt mit Part 4 bis 6 vergleichbar.
- **Aufgabe B (neu, Zitierpaar):** jede Zeile ist ein Paar (Textausschnitt, zitierter Fall), 7 Klassen, 24 483 Zeilen, **gruppierter Split**. Gruppe = zusammenhängende Blöcke von 100 aufeinanderfolgenden `case_id`, zusammengelegt mit allen Zeilen desselben Textes (Union-Find). Geprüft wird, dass kein identischer Text zwei Partitionen berührt und keine Riesengruppe entsteht. Split 80/10/10 nach Gruppen, Seed 42.

Zahlen aus A und B stehen in **getrennten Tabellen** und werden nicht direkt verglichen.

---

## 4. Versuche (priorisiert)

### E0 Reproduktion (Priorität 1, gering)
Naive Bayes (erledigt, exakt) und das Part-5-Netz 128/64/128 mit Seed 42 (Ziel: Test 0,4156 / 0,2797). Abweichung → Ursache prüfen (Versionen, Seeds).

### E1 Datenprüfung und Leakage (Priorität 1, mittel)
1. Spalten, Konflikte, Zielfallsuche: Abdeckung je Methode (voller Titel, Name ohne Fundstelle, erste Partei, Fundstelle) und je Klasse.
2. Validierung der Zielfallsuche an 40 zufälligen Zeilen: Steht im Fenster wirklich der Zielfall? (von Claude geprüft, **keine menschliche Annotation**).
3. Leakage im Part-4-Split: Anteil der Test-Texte, die mit einem Train-Text einen Abschnitt von 12 aufeinanderfolgenden Wörtern teilen; gleiche Messung für einen Block-Split.
4. Gruppierter gegen zufälligen Split auf Aufgabe A: dieselbe Pipeline (LogReg, TF-IDF) mit 5-facher Kreuzvalidierung, einmal zufällig, einmal nach Blöcken gruppiert (ohne Part-4-Test).

### E2 Zielfall und lokaler Kontext (Priorität 1, mittel bis hoch)
Auf Aufgabe B, **nur auf den Zeilen mit gefundenem Zielfall**, alle Varianten auf exakt denselben Beispielen. Klassifikator fest: LogReg auf TF-IDF (1–2-Gramme, auf Train gefittet).

| Variante | Eingabe |
|---|---|
| A | ganzer Textausschnitt |
| C | Satz mit der Zitierung |
| D | Satz ± 1 Satz |
| E10/25/50/100 | Fenster von k Tokens links und rechts der Zitierung |
| F | wie bestes E, Name des Zielfalls durch `TARGETCASE` ersetzt |
| G | A und bestes E als getrennte Featureblöcke (Positionsinformation über den Block, nicht über eine Markierung) |
| T | **nur der Titel** des zitierten Falls (Wiedererkennungs-Baseline) |

**Kontrollen:** gleich langes Fenster an zufälliger Stelle; Fenster um eine andere Zitierung im selben Text (wo vorhanden); Anfang des Textes gleicher Länge; Vergleich „gefundene“ gegen „nicht gefundene“ Zeilen mit Modell A (sind die gefundenen leichter?); Genauigkeit auf Texten mit mehreren Zielfällen (kann das Modell verschiedene Zielfälle desselben Textes trennen?). Die Fenstergröße wird auf Val gewählt.

Hinweis: Eine Markierung `[TARGET]` im Bag-of-Words würde nur ein zusätzliches Wort hinzufügen, keine Position. Deshalb Fenster und getrennte Featureblöcke statt Markierung.

### E3 Repräsentation und Klassifikator (Priorität 2, gering)
Aufgabe A, Val. Ein Faktor pro Schritt, Referenz **R0 = LogReg auf Binärvektoren der globalen Top-1 000 (Part-4-Tokens)**, damit die Brücke zu Part 5 sichtbar bleibt.
1. Gewichtung: binär → Häufigkeit → TF-IDF (sublinear).
2. Vokabular: 1 000 / 5 000 / 20 000 / alle mit mindestens 2 Dokumenten.
3. N-Gramme: 1; 1–2; 1–3; nur 2; Zeichen-3–5-Gramme.
4. Klassifikator bei fester bester Repräsentation: Multinomial-NB, Complement-NB, LogReg, lineare SVM. Regularisierungsstärke C jeweils auf Val aus {0,1; 0,3; 1; 3; 10}.
5. Wichtigste Merkmale je Klasse aus den LogReg-Koeffizienten: Zitierformulierung oder Rechtsgebiet/Fallname?

### E4 Vorverarbeitung (Priorität 2, gering bis mittel)
Feste Pipeline aus E3 (bestes lineares Modell). Varianten auf dem Rohtext mit einem einfachen Regex-Tokenizer (kein neuer spaCy-Lauf): Rohtext klein; ohne Kleinschreibung; Stoppwörter weg (mit/ohne Negationen); Zahlen weg; Fundstellen weg; Fallnamen anonymisiert; `&amp;` repariert; Porter-Stemming; dazu die gespeicherten Part-4-Lemma-Tokens. Gemessen: Tokens, Vokabular, OOV gegenüber Train, Makro-F1, F1 je Klasse.

### E5 Überanpassung des Netzes (Priorität 3, mittel)
Binärvektoren wie Part 5 (Pro-Klasse-Liste). Netze 128/64/128 und 128/64. Training epochenweise (`partial_fit`), nach jeder Epoche Train- und Val-Verlust, Accuracy und Makro-F1. **Early Stopping auf Val-Makro-F1** (Geduld 5 Epochen), alpha ∈ {1; 3; 10}, 3 Seeds. Lernkurve mit 25 / 50 / 100 % der Trainingsdaten. Parameterzahl und Zeit je Lauf. Dropout ist in scikit-learn nicht verfügbar; ein Frameworkwechsel wäre nicht kontrolliert vergleichbar und entfällt.

### E6 Klassenungleichgewicht (Priorität 3, gering)
Bestes lineares Modell aus E3: ohne Gewichtung; `class_weight="balanced"`; Gewichte mit Wurzel der Inversen; zufälliges Oversampling und Undersampling nur im Train (numpy, kein neues Paket). Sample Weighting ist bei LogReg mathematisch dasselbe wie Klassengewichtung und wird nicht doppelt geführt.

### E7 word2vec und LDA vertieft (Priorität 4, mittel)
word2vec (Part-6-Tokens, Originalformen): Mittelwert gegen TF-IDF-gewichteten Mittelwert; standardisiert gegen roh; LogReg und Netz. **Skalentest:** Netz mit alpha 1,0 auf standardisierten Vektoren. Kollabiert es nicht mehr, stützt das die Part-6-Deutung „Skala“. LDA: K = 15 mit Part-7-Einstellungen auf Train, Themenanteile allein, TF-IDF allein, beides zusammen.

### E8 Transformer (Priorität 5, hoch) – vorab als **nicht ausführbar** eingestuft
Keine GPU, `torch` nicht installiert. Fine-Tuning eines BERT-Modells auf 13 000 Beispielen bräuchte auf dieser CPU geschätzt viele Stunden pro Lauf und mehrere Läufe. Die Umgebung wird für Part 8 nicht verändert. Dokumentiert werden Gründe, Schätzung und ein sinnvolles Vorgehen (eingefrorene Embeddings eines kleinen Modells auf den E2-Fenstern).

### E9 Fehleranalyse und menschliche Gegenprüfung (Priorität 2)
Val von Aufgabe A: Fehlerrate gegen Textlänge, OOV-Anteil, Anzahl Zitierungen im Text, Klassenhäufigkeit, Zahl der Zielfälle pro Text; Übereinstimmung der Modelle (Naive Bayes, bestes lineares Modell, Netz); Texte, bei denen alle irren. Menschliche Annotation: **nur Vorlage** (60 Paare, zwei Bedingungen ohne und mit markiertem Zielfall, Label verborgen) plus Auswertungsfunktion für Übereinstimmung und Cohen's Kappa. Es werden keine menschlichen Urteile erfunden.

---

## 5. Methodik

- **Primärmaß:** Makro-F1 (Klassen gleich gewichtet; die Mehrheitsklasse erreicht sonst schon 0,447 Accuracy). Zusätzlich Accuracy, Balanced Accuracy, Makro-Precision/-Recall, F1 je Klasse, Konfusionsmatrix, Zeit.
- **Auswahl nur auf Val** (Aufgabe A: Part-4-Val; Aufgabe B: gruppierter Val). Die Part-4-Testmenge ist bekannt und daher **retrospektiv**. Sie wird pro Endkonfiguration genau einmal ausgewertet und so gekennzeichnet.
- **Unabhängigere Schätzung:** gruppierte 5-fache Kreuzvalidierung auf Train+Val (ohne Test) für die Endkonfigurationen. Auch das ist keine externe Prüfung, weil die Daten vorher angesehen wurden.
- **Fit nur auf Train:** Vokabular, IDF, Skalierung, Sampling.
- **Stabilität:** deterministische Modelle (LogReg, NB, SVM) ohne künstliche Seeds; Streuung über Kreuzvalidierungsfolds. Netze: 3 Seeds, Mittel ± Std.
- **Unsicherheit:** gepaarter Bootstrap (1 000 Ziehungen) der Makro-F1-Differenz auf denselben Beispielen, **nach Text gruppiert** (Cluster-Bootstrap), 95-%-Intervall.

### Vorab festgelegte Entscheidungskriterien

Ein Versuch gilt als **hilfreich**, wenn
1. Δ Makro-F1 (Val) ≥ **0,015** gegenüber der Referenz (entspricht dem Seed-Rauschen 0,0145 aus Part 5) **und**
2. das 95-%-Bootstrap-Intervall von Δ die 0 ausschließt **und**
3. die Accuracy um nicht mehr als 0,05 fällt; fällt sie stärker, wird der Zielkonflikt ausdrücklich diskutiert.

Für H2 (Kontext) müssen **alle drei** Kontrollen geschlagen werden: ganzer Text, Zufallsfenster gleicher Länge, Fenster um eine andere Zitierung. Bei Anonymisierung (F) darf der Vorteil nicht verschwinden, sonst wird H3 gestützt. Unterschiede unter 0,015 heißen „im Rauschen“. Alles, was nicht in diesem Plan steht, wird als explorativ markiert.

---

## 6. Abweichungen vom ursprünglichen Arbeitsauftrag

| Punkt im Auftrag | Abweichung | Begründung |
|---|---|---|
| Label-Konflikte als mögliche Annotationsfehler | als **mehrere gültige Zitierbeziehungen** belegt (1 011 von 1 014), neue Aufgabe B | Daten zeigen es direkt; ändert die Deutung von Part 4 bis 7 |
| Zielfall per Regex/Fuzzy suchen | `case_title` nennt den Zielfall, Suche nach Name, Partei, Fundstelle | 97 % Abdeckung ohne Fuzzy-Matching; Fuzzy wäre fehleranfälliger |
| Vergleich mit bisherigem Split | **zusätzlich gruppierter Split** und Leakage-Messung | Zeilen sind nach Urteil sortiert; im Auftrag nicht erkannt |
| Textmarkierung `[TARGET]` (Variante B) | ersetzt durch Fenster und getrennte Featureblöcke (G) | Bag-of-Words kennt keine Position (im Auftrag selbst angemerkt) |
| Titel-Baseline | **neu** | 2 822 Titel kommen mehrfach vor; Wiedererkennung muss ausgeschlossen werden |
| Obergrenze für zielfallblinde Modelle | **neu** (95,3 % Accuracy) | trennt Mehrdeutigkeit von Modellschwäche |
| Dropout, Frameworkwechsel | entfällt | scikit-learn hat kein Dropout; ein anderes Framework wäre kein kontrollierter Vergleich |
| Sample Weighting getrennt von Klassengewichten | zusammengelegt | bei LogReg identisch |
| Oversampling mit `imbalanced-learn` | in numpy | Paket fehlt, keine neue Abhängigkeit |
| Preprocessing-Varianten mit spaCy | Regex-Tokenizer + gespeicherte Lemma-Tokens | spaCy über alle Texte dauert Stunden; Lemma liegt im Cache |
| Transformer (Fine-Tuning) | vorab als nicht ausführbar eingestuft | keine GPU, `torch` fehlt; Umgebung bleibt unverändert |
| LDA-Kohärenz und K neu prüfen | nicht wiederholt | in Part 7 mit 3 Seeds und Rauschband belegt; nur der neue Featurevergleich |
| Menschliche Annotation | nur Vorlage | Annotationen dürfen nicht erfunden werden |
| Fehleranalyse an 100 Texten von Hand | quantitativ auf ganz Val + kommentierte Beispiele | belastbarer als eine kleine Stichprobe |

---

## 7. Erwartete Einschränkungen

- Die Spaltenbedeutung ist aus den Daten erschlossen, nicht aus einer Datensatzbeschreibung.
- Blockgrenzen von 100 Zeilen sind eine Näherung für „gleiches Urteil“.
- Die Zielfallsuche kann bei häufigen Parteinamen (`R`, `Minister`) das falsche Vorkommen treffen; deshalb Stichprobe.
- Alle Daten wurden in Part 2 bis 7 schon angesehen; es gibt keine unberührte Testmenge.
- Kein Transformer-Ergebnis; eine Aussage über kontextsensitive Modelle bleibt offen.

## 8. Ablage

`Docs/Part8_Versuchsplan.md` (dieses Dokument), `Docs/Part8_Retrospektive_Evaluation.md`, `Docs/Part8_Pruefungsfragen_und_Antworten.md`, `results/Part8_Vorabpruefung.ipynb`, `results/Part8_Retrospektive_Evaluation.ipynb`, `results/files/part8_decisions.json`, `results/part8/` (CSV-Ergebnisse, Vorhersagen, Abbildungen, Annotationsvorlage), `nlp_utils/part8.py`, `tests/test_part8.py`. Parts 2 bis 7 und ihre Entscheidungsdateien bleiben unverändert.

## Nachträge
(während der Durchführung ergänzt)

1. **Bootstrap-Cluster in Aufgabe A:** Blöcke à 20 `case_id` statt „Text“, weil in Aufgabe A jeder Text nur einmal vorkommt und überlappende Ausschnitte desselben Urteils zusammengehören (strenger als geplant).
2. **E2-Pipeline:** Uni- und Bigramme auf Regex-Tokens mit der in E3 gewählten Gewichtung (binär) statt „TF-IDF 1–2-Gramme“, weil Fenster Positionen im Rohtext brauchen. Alle Varianten nutzen dieselbe Pipeline; der Vergleich bleibt kontrolliert.
3. **Explorativ, nicht präregistriert:** Wechselwirkung Gewichtung × Vokabulargröße (`results/Part8_Nachtrag_explorativ.ipynb`), weil TF-IDF in E7b mit großem Vokabular über A-FINAL lag.
4. **pairs.pkl:** Der Zwischenspeicher mit den Datensatztexten war kurz versioniert und wurde danach aus Git entfernt.
