# Part 7 erklärt: Topic Modeling mit LDA

- **Notebooks:** `results/Part7_Vorabpruefung.ipynb` (Prüfungen V1 bis V10, Code eingefroren) und `results/Part7_TopicModeling.ipynb` (Aufgaben; Zellnummern unten sind Indizes in diesem Notebook). Code: `nlp_utils/topics.py`, Tests `tests/test_topics.py`, Abhängigkeit `pyldavis`.
- **Foliensätze:** Vorlesung *7. Topic modeling* (Folien 21, 22, 36 bis 38, 45, 46 bis 65, 68 bis 82, 84/85, 85 bis 92, 93), Zusammenfassung *Topic Modeling und Latent Dirichlet Allocation (LDA)*, Lab *Tasks for today* (Aufgaben 1 bis 4).
- **Entscheidungsdatei:** `results/files/part7_decisions.json` (Vorab-Entscheidungen plus `results`: Topics, Kennzahlen, K-Tabelle; strenges JSON ohne `NaN`). Interaktive Karten: `results/files/Part7_pyLDAvis_K7.html`, `_K15.html`, `_K30.html`.
- **Übernommen aus Part 2, 4, 5, 6:** Zelle 1 liest `part2_decisions.json` (davon: `amp` in 3 713 von 17 920 Texten), prüft Splitgrößen und Klassen gegen `part4_decisions.json` und gibt als Vergleichszahlen 0,223 (Part 4), 0,277 (Part 5) und 0,259 (Part 6) aus. Ein Datenfluss Part 6 → 7 existiert nicht, LDA arbeitet auf Wortzählungen.

> Topic Modeling ist **unüberwacht**: Das Modell sieht keine Labels. Es wird auf Train angepasst, Val ist die Held-out-Menge, Test wird nicht benutzt. Entschieden wird mit dem Seed-Rauschpegel (Std über 5 Seeds: c_v 0,0226, Val-Bound 0,0102): Eine Variante ersetzt den Standard nur, wenn sie ihn um mehr als diesen Pegel schlägt.

## Kurz erklärt: die Fachbegriffe dieses Parts
- **Topic:** eine Verteilung über Wörter. Die wahrscheinlichsten Wörter eines Topics lesen wir als Thema (Folie 21). Jedes Dokument ist eine Mischung aus Topics (Folie 22).
- **LDA (Latent Dirichlet Allocation):** ein Modell, das jedes Dokument als Mischung von K Topics erzeugt. Es wird per **Variational Inference** (online, Folie 65) oder Gibbs-Sampling (Folien 46 bis 65 behandeln das Training) angepasst.
- **K:** die Zahl der Topics, vorab zu wählen. **alpha, eta:** Dirichlet-Priors, die steuern, wie gemischt Dokumente und wie breit Topics sind (Folien 36 bis 38).
- **Coherence:** misst, ob die Top-Wörter eines Topics zusammengehören (Folie 92 nennt Coherence allgemein). **c_v** ist die Variante aus gensim: Schiebefenster über die Texte, normalisierte gemeinsame Vorkommen, Kosinus. Hoch = die Wörter gehören zusammen.
- **Held-out-Bound:** wie gut das Modell Val-Dokumente erklärt, die es nie gesehen hat (je größer, desto besser).
- **NMI (normalisierte gegenseitige Information):** 0 = Topic und Klasse sind unabhängig, 1 = identisch.
- **pyLDAvis / LDAvis:** interaktive Karte der Topics (Folie 93). **Jaccard-Überlappung:** wie viele Top-Wörter zwei Topics teilen.

---

## Aufgabe 1: Topic-Modell mit gensim erstellen, Vorverarbeitung überlegen
**Lösungsmöglichkeiten aus der Vorlesung (Folien 68 bis 82):** **LDA**, **LSI/SVD** (Matrixzerlegung), **NMF** (nur positive Faktoren), **Clustering** der Dokumente, **BERTopic** (Embeddings + Clustering). Beim Training von LDA: Gibbs-Sampling gegen Variational Inference (Folien 46 bis 65).
**Was das bedeutet:** Alle Verfahren suchen Gruppen von Wörtern, die zusammen vorkommen. LDA liefert Wahrscheinlichkeiten für Topic-Wörter und Dokument-Topics; NMF und LSI sind Matrixzerlegungen ohne diese Wahrscheinlichkeitsdeutung.
**Unsere Wahl und Ergebnis (Zellen 2 bis 7 und Vorab):** **LDA** mit `gensim.models.LdaModel`, weil das Lab es als Beispiel nennt („e.g. via the class LdaModel“) und `pyLDAvis.gensim_models` es erwartet. Vergleich mit NMF (V9): c_v 0,472 gegen 0,481 für LDA, unter dem Rauschpegel, LDA bleibt (NMF 5 Durchläufe 18 s, LDA 20 Durchläufe 246 s, nicht direkt vergleichbar).

| Prüfung | Frage | Ergebnis | Entscheidung |
|---|---|---|---|
| V1 | Was steckt in den Tokens? | 11 % Nicht-Wörter, 10 % Tokens unter 3 Zeichen, 2 % Fundstellen-Kürzel (32 Kürzel, aus dem Datensatz abgeleitet) | Bereinigung prüfen |
| V2 | Rauschpegel? | c_v ± 0,0226, Val-Bound ± 0,0102 | Schwellen für alle Regeln |
| V3 | Welche Tokens? | c_v gleich (0,445 / 0,450 / 0,447); Rauschwörter in den Top-10: 13,7 % / 6,7 % / 0 % | **C**: nur Buchstaben-Tokens ab 3 Zeichen, ohne Fundstellen-Kürzel; Wörterbuch 6 522 → 5 307 Wörter |
| V4 | Wörterbuch-Filter? | `no_above=0.3` 0,469 gegen 0,447, unter Rauschpegel; `no_below=5` ergibt NaN (c_v nicht berechenbar) | `no_below=20`, `no_above=0.5` |
| V5 | Durchläufe? | Bound −7,566 (1) bis −7,385 (20); 5 und 10 liegen mehr als den Rauschpegel zurück | `passes=20` |
| V6 | `alpha`, `eta`? | Kein Vorteil über dem Rauschpegel | `alpha="auto"`, `eta` symmetrisch |
| V7 | Welches Maß? | c_v steigt bis K=30, c_npmi Maximum bei K=15, u_mass und Bound bevorzugen kleine K | c_v Hauptmaß, die anderen als Gegenprobe |
| V8 | Welches K? | c_v 0,354 (K=2) bis 0,492 (K=30), Rauschband K=15 bis 30 | **K=15** (kleinstes im Band) |
| V9 | LDA oder NMF? | NMF 0,472, LDA 0,481 | LDA |
| V10 | Läuft pyLDAvis? | `pcoa` scheitert (komplexe Zahlen), `mmds` und `tsne` laufen | `mds="mmds"` |

**Ergebnis (Zelle 3, 3 Seeds):** 5 307 Wörter, 2,18 Mio. Tokens (Ø 164 je Dokument), kein leeres Dokument; **c_v 0,481 ± 0,020**, Held-out-Bound −7,481 ± 0,002, Überlappung der Top-Wörter (Jaccard) 0,024. **Rauschwörter 0 % gilt per Konstruktion:** Gezählt werden genau die Wörter, die Variante C entfernt hat, das ist eine Kontrolle der Bereinigung, kein Qualitätsmaß. **Echte Reste** stehen trotzdem in den Top-Wörtern: `amp` (HTML-Rest von `&amp;`, laut Part 2 in 3 713 Texten, Topic 8) und `pty` (Firmenzusatz, Topics 6, 8 und 13). Sie wurden nicht entfernt, weil eine Änderung im Preprocessing die ganze Kette ab Part 4 neu ausgelöst hätte.
**Eigene Ergänzung (nicht auf den Folien):** c_v, u_mass, Held-out-Bound, Jaccard-Überlappung, NMI und die Rauschpegel-Regel stammen aus gensim, scikit-learn und unserer Methodik; Folie 92 nennt nur „Coherence“ allgemein.

**Die 15 Topics (Seed 0, Nummern nach gensim, Namen von uns aus den Wörtern; Zelle 4 und `results.topics`):**

| Topic | Anteil | c_v | Wörter (Auszug) | Lesart |
|---|---|---|---|---|
| 2 | 5,5 % | 0,662 | company property debt trust creditor trustee | Gesellschafts- und Insolvenzrecht |
| 1 | 15,9 % | 0,604 | tribunal minister immigration affairs review | Migrationsrecht |
| 10 | 4,6 % | 0,573 | document privilege advice disclosure client | Beweisrecht, anwaltliches Privileg |
| 9 | 2,9 % | 0,571 | right title land native group traditional | Native Title |
| 11 | 2,6 % | 0,566 | commissioner taxation income tax taxpayer | Steuerrecht |
| 0 | 6,1 % | 0,555 | appeal application respondent order leave counsel | Rechtsmittel, Verfahrensgang |
| 13 | 4,6 % | 0,503 | mark trade patent design copyright infringement | Marken-, Patent-, Urheberrecht |
| 6 | 6,7 % | 0,482 | conduct commission competition consumer | Wettbewerb und Verbraucher |
| 8 | 6,8 % | 0,449 | pty damage plaintiff defendant loss award | Schadensersatz (enthält `amp`) |
| 3 | 6,0 % | 0,427 | act person power commonwealth criminal | öffentliches Recht, gemischt |
| 14 | 12,7 % | 0,424 | order proceeding cost discretion rule | Kosten, Verfahrensermessen |
| 12 | 4,4 % | 0,417 | proceeding jurisdiction federal high estoppel | Zuständigkeit, gemischt |
| 4 | 7,5 % | 0,406 | claim applicant evidence statement submit | allgemeine Prozesswörter |
| 7 | 4,0 % | 0,396 | penalty notice bankruptcy union time | gemischt |
| 5 | 9,6 % | 0,354 | act agreement term provision contract word | Vertrags- und Gesetzesauslegung |

**Stabilität:** Zwischen Seed 0 und den anderen Seeds liegt der mittlere Kosinus zugeordneter Topics bei 0,71 bzw. 0,73, das schlechteste Paar bei 0,14; **8 von 15** Topics werden mit Kosinus über 0,8 wiedergefunden. Topic-Namen sind Deutung, kein Messwert.

## Aufgabe 2: Mit pyLDAvis (`gensim_models`) visualisieren
**Lösungsmöglichkeiten aus der Vorlesung:** LDAvis (Folie 93): Topics als Kreise auf einer 2D-Karte, rechts die wichtigsten Wörter; Regler λ zwischen häufigen (λ = 1) und typischen Wörtern (kleines λ).
**Was das bedeutet:** Nahe Kreise haben ähnliche Wortverteilungen, überlappende Kreise ähneln sich stark; die Fläche ist der Anteil am Korpus.
**Unsere Wahl und Ergebnis (Zellen 8 bis 11):** `pyLDAvis.gensim_models.prepare(..., mds="mmds")` (der Standard `pcoa` scheitert mit unseren Versionen, V10), gespeichert als `results/files/Part7_pyLDAvis_K15.html` (plus K7 und K30) und als statische Karte im Notebook, `sort_topics=False` (gensim-Nummern). Am größten: Migration (16 % des Korpus), Kosten/Verfahrensermessen (13 %), Vertragsauslegung (10 %); Native Title und Steuer je 3 %.
**Auswertung der Karte (Näherung aus der 2D-Projektion):** Nahe beieinander liegen Wettbewerb (6) und Marken/Patent (13), Vertragsauslegung (5) und Wettbewerb (6), Migration (1) und Beweisprivileg (10), außerdem öffentliches Recht (3) und Native Title (9) sowie Steuer (11) und Zuständigkeit (12). Das sind meist Gebiete mit gemeinsamem Gesetzes- und Verfahrenswortschatz (`act`, `decision`, `applicant`), nicht inhaltliche Nachbarn. Am weitesten abseits: Rechtsmittel (0), Schadensersatz (8) und Native Title (9).

## Aufgabe 3: Topics interpretieren (Wörter, Klassen, Datensatz, Einsatz)
**Lösungsmöglichkeiten aus der Vorlesung:** Topics anhand der Top-Wörter lesen (Folie 85 fragt „What makes a topic (model) good?“; eine Zahl allein beantwortet das nicht), Coherence (Folien 85 bis 92), Vergleich mit bekannten Labels.
**Was das bedeutet:** Kohärenz ist ein Anhaltspunkt, entscheidend bleibt, ob man das Topic benennen kann.
**Unsere Wahl und Ergebnis (Zellen 12 bis 19):**
- **(a) Welche Topics ergeben mehr Sinn?** Am besten lesbar sind Topics mit klarem Rechtsgebiet (Insolvenz, Migration, Beweisprivileg, Native Title, Steuer, c_v 0,57 bis 0,66). Schwach sind Topics, die Verfahrensstadien oder mehrere Gebiete mischen: Vertrags- und Gesetzesauslegung (0,35), Strafzahlung/Konkurs/Gewerkschaft (0,40), allgemeine Prozesswörter (0,41). Die „typischsten“ Wörter nach Lift sind teils Eigennamen aus einzelnen Fällen (`dunstan`, `schweppes`, `yawuru`).
- **(b) Passen die Topics zu den Klassen?** Kaum. In jedem dominanten Topic ist `cited` die häufigste Klasse (41 bis 51 % gegen 45 % im Korpus). Einzelne Verschiebungen: `discussed` im Steuer-Topic 13 % gegen 5 % (326 Dokumente), `followed` im Beweisprivileg-Topic 13 % gegen 10 %, `referred to` in zwei Verfahrens-Topics 24 bis 25 % gegen 18 %. **NMI 0,007 (Train) und 0,021 (Val)**, bei zufällig gemischten Klassen 0,0016 und 0,013: über dem Zufall, aber nahe null. Eine logistische Regression auf den 15 Themenanteilen erreicht auf Val **Makro-F1 0,154** gegen **0,090** für die Mehrheitsklasse; Part 4 und 5 erreichten auf *Test* 0,223 und 0,277 (gleicher Split, aber Val gegen Test, daher nur als Größenordnung).
- **(c) Was sagt das Verfahren über den Datensatz, wo setzt man es ein?** Der Datensatz besteht aus Urteilsausschnitten vieler Rechtsgebiete, die LDA ohne Labels als lesbare Topics findet, während die Klassen darin kaum sichtbar sind. Einsetzen würde man es zur **Exploration** eines unbekannten Korpus, zur **Suche ähnlicher Urteile** und zur **Vorsortierung** nach Rechtsgebiet, nicht zur Vorhersage der Zitierrolle. Die Klassen beschreiben, *wie* ein Urteil verwendet wird, die Topics, *wovon* der Text handelt.

## Aufgabe 4: Verschiedene Themenzahlen K ausprobieren
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) kleines K (grobe Gebiete) gegen großes K (feine Topics), Maße je K vergleichen.
**Was das bedeutet:** Es gibt kein „richtiges“ K, die Maße widersprechen sich.
**Unsere Wahl und Ergebnis (Zellen 20 bis 24, 3 Seeds je K):**

| K | c_v | u_mass | Held-out-Bound | Überlappung | Topics je Dokument | NMI (Seed 0) |
|---|---|---|---|---|---|---|
| 7 | 0,437 | −1,43 | −7,368 | 0,044 | 2,4 | 0,004 |
| 15 | 0,481 | −1,59 | −7,481 | 0,024 | 2,8 | 0,007 |
| 30 | 0,492 | −1,84 | −7,615 | 0,020 | 3,1 | 0,009 |

- **c_v** steigt mit K (K=2 0,354, K=30 0,492; Zuwachs von 15 auf 30 nur +0,011, unter dem Rauschpegel 0,0226), **u_mass** sinkt mit K. Der **Held-out-Bound** hat sein Maximum bei K = 3 bis 5, liegt bis K = 7 im Rauschen (0,010) und fällt ab K = 10 ab. Beide Aussagen stimmen: Mehr Topics machen die Top-Wörter einheitlicher, erklären unbekannte Dokumente aber nicht besser.
- **Wie die Topics zusammenhängen:** K=7 liefert grobe Gebiete (Verfahren 22 %, Migration 20 %, Steuer/öffentliches Recht 17 %, Wettbewerb/Marken 16 %, Vertrag/Gesellschaft 12 %, Beweis 9 %, Native Title 5 %). Jedes der 7 Topics findet sich bei K=15 wieder (Kosinus über 0,5), kein K=15-Topic hängt an mehreren K=7-Topics. Von K=15 zu K=30 haben 10 der 15 Topics mehrere ähnliche Nachfolger; 6 der 30 haben kein Gegenstück.
- **Entscheidung K=15:** trennt die Gebiete, die ein Jurist unterscheidet, ohne dass die Karte unlesbar wird. K=7 reicht für einen Überblick, K=30 enthält Mischungen.
- **Grenzen:** Bag of Words (keine Wortreihenfolge), Kohärenz nur auf einer Stichprobe von 3 000 Dokumenten, 3 Seeds sind eine grobe Streuung, Topic-Namen sind Deutung. Neuronale Verfahren und BERTopic (Folien 73 bis 82) wurden nicht ausprobiert: Das Lab nennt `LdaModel`, und wir wollten die Methode nicht wechseln. Part 6 ist die Parallele (Wortvektoren statt Topics), Part 7 liefert den Beleg (NMI) für die Hypothese, dass Wortbedeutungen das Thema erfassen und nicht die Zitierart.

## Bedienung und Technik
- Reihenfolge: erst `Part7_Vorabpruefung.ipynb` (ca. 1 Stunde, schreibt `part7_decisions.json`), dann `Part7_TopicModeling.ipynb` (ca. 15 Minuten, ergänzt `results` und die HTML-Karten in `results/files/`).
- Die `.html`-Karten lassen sich ohne Python im Browser öffnen (laden d3 aus dem Netz).
