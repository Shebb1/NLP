# Part 8 – Retrospektive Evaluation und gezielte Modelloptimierung

**Art:** eigene Untersuchung, keine Lab-Aufgabe. **Plan:** `Docs/Part8_Versuchsplan.md` (vor den Versuchen committet, mit vorab festgelegten Kriterien). **Notebooks:** `results/Part8_Vorabpruefung.ipynb` (E0, E1, Annotationsvorlage), `results/Part8_Retrospektive_Evaluation.ipynb` (E2, E3, E4, E6, E9, Test), `results/Part8_Netze_und_Repraesentationen.ipynb` (E5, E7, E8), `results/Part8_Nachtrag_explorativ.ipynb` (ein nachträglicher, explorativer Versuch). **Zahlen:** `results/files/part8_decisions.json`, CSV-Tabellen und Vorhersagen in `results/part8/`, Abbildungen in `results/part8/figures/`. Parts 2 bis 7 und ihre Entscheidungsdateien sind unverändert.

**Lesehilfe.** „Val“ = Validierungsmenge, auf der ausgewählt wird. „Test (retrospektiv)“ = die Part-4-Testmenge; sie ist seit Part 4 bekannt und daher keine unberührte Prüfung. „CV gruppiert“ = 5-fache Kreuzvalidierung auf Train+Val, bei der Ausschnitte desselben Urteils nicht getrennt werden. Δ = absolute Differenz im Makro-F1, in eckigen Klammern das 95-%-Intervall aus einem Cluster-Bootstrap (1 000 Ziehungen). **Hilfreich** heißt nach Plan: Δ ≥ 0,015, Intervall ohne 0, Accuracy fällt höchstens um 0,05.

---

## 0. Kurzfassung

1. **Die 1 014 „widersprüchlichen“ Texte sind keine Annotationsfehler.** In 1 011 Fällen zitiert derselbe Absatz verschiedene Fälle. Kein Paar (Text, zitierter Fall) hat zwei Labels. Das Label gehört zur Zitierbeziehung, nicht zum Text.
2. **Der Part-4-Zufallssplit ist durch überlappende Ausschnitte desselben Urteils verzerrt.** Ein Drittel der Test-Texte teilt mindestens die Hälfte seiner 12-Wort-Abschnitte mit Train-Texten. Dieselbe Pipeline erreicht zufällig gemischt 0,306 Makro-F1, nach Urteil gruppiert nur 0,194. **Das ist der größte gemessene Einzeleffekt in Part 8.**
3. **Mehr Wörter und N-Gramme verbessern die Klassifikation, aber weniger als es auf dem alten Split aussieht.** A-FINAL (LogReg, Lemma, 1–3-Gramme, ganzes Vokabular) liegt auf Val 0,124 über der Referenz R0 und im retrospektiven Test bei 0,353 (Naive Bayes 0,223, Netz 0,277). In der gruppierten CV schrumpft der Vorsprung auf 0,029 (0,235 gegen 0,206), ist aber in allen 5 Folds positiv.
4. **Der lokale Kontext um den Zielfall hilft nicht** (H2 nicht bestätigt). Das beste Fenster (±50 Tokens) liegt 0,033 unter dem ganzen Text, schlägt aber Zufallsfenster, Textanfang und das anonymisierte Fenster. Ohne den Fallnamen verliert das Fenster 0,034: Ein Teil der Leistung ist **Wiedererkennung bekannter Fälle** (H3 gestützt; schon der Titel allein erreicht 0,174).
5. **Kein Effekt:** Klassengewichtung und Oversampling, alle Preprocessing-Varianten (Lemma, Stemming, Stoppwörter, Negationen, Zahlen, Fundstellen), LDA-Themen als Zusatzmerkmale, Early Stopping und alpha > 1.
6. **word2vec:** Die Part-6-Deutung „alpha 1 kollabiert wegen der kleinen Skala“ ist **bestätigt**. Auf standardisierten Vektoren kollabiert dasselbe Netz nicht mehr (Val 0,302 statt 0,090).
7. **Nicht ausgeführt:** Transformer (keine GPU, `torch` fehlt), menschliche Annotation (Vorlage liegt bereit).

---

## 1. E0 – Reproduzierbarkeit (H0)

**Beobachtung/Problem.** Alle späteren Vergleiche setzen voraus, dass die alten Zahlen mit dem heutigen Code und der heutigen Umgebung wieder herauskommen.
**Umsetzung.** Naive Bayes (Part 4) und das Lab-Netz 128/64/128 mit Seed 42 (Part 5) neu berechnet (Vorabprüfung, Zelle 3).
**Ergebnis.** Naive Bayes Test 0,3117 / 0,2234, Netz 0,4156 / 0,2797 (333 s, 79 Epochen): **exakt** wie in `part4_decisions.json` und `part5_decisions.json`. `pytest`: alle alten 22 und die 7 neuen Tests grün.
**Schlussfolgerung.** H0 bestätigt. Umgebung: Python 3.12.15, scikit-learn 1.9.1, numpy 2.5.4, pandas 3.0.6, gensim 4.4.0; SHA-256 des Datensatzes in `part8_decisions.json`.

---

## 2. E1 – Datenprüfung: Spalten, Konflikte, Zielfall, Leakage

### 2.1 Bedeutung der Spalten
**Problem.** Part 2 bis 7 haben `case_title` nie benutzt; was es bedeutet, war nicht geprüft.
**Methode.** Ablesen an Zeilen (keine Datensatzbeschreibung abgerufen; die Deutung ist **aus den Daten erschlossen**).
**Ergebnis.** `Case1` und `Case3` haben denselben Text, aber verschiedene Titel, und beide Titel stehen wörtlich im Text. Also: `case_title` = **zitiertes** Urteil mit Fundstelle; `case_text` = Ausschnitt aus dem **zitierenden** Urteil (Median 1 399 Zeichen); `case_id` = Zeilennummer (eindeutig, streng aufsteigend), also eine Zitierbeziehung; das zitierende Urteil steht in keiner Spalte. 18 581 verschiedene Titel auf 24 985 Zeilen.

### 2.2 Die „Label-Konflikte“
**Problem.** Part 4 (P2) hat 1 014 Texte mit mehreren Labels als Widersprüche entfernt.
**Ergebnis (Vorabprüfung, Zelle 7):**

| Messung | Zahl |
|---|---|
| Zeilen mit Text | 24 809 |
| Texte mit mehr als einer Zeile | 3 950 (10 839 Zeilen) |
| Texte mit mehreren Labels | 1 014 |
| davon alle Zeilen mit verschiedenem zitiertem Fall | 1 011 |
| Paare (Text, zitierter Fall) mit mehr als einem Label | **0** |
| Mehrfachtexte mit gleichem Label (in Part 4 auf ein Exemplar reduziert) | 2 936 |

Die drei Ausnahmen wurden von Hand gelesen: zwei sind keine Konflikte (derselbe Fall zweimal mit gleichem Label), einer ist echt („Bushell v Repatriation Commission“, zweimal `referred to`, einmal `discussed`, Fundstelle leicht verschieden geschrieben).
**Wirkung auf die Klassenverteilung.** In den Konflikttexten sind `applied` (13,1 % gegen 10,0 %), `followed` (12,8 % gegen 9,2 %) und `considered` (9,3 % gegen 6,9 %) häufiger, `cited` seltener (41,6 % gegen 49,5 %). Part 4 hat also bevorzugt Beispiele seltener Klassen entfernt (`figures/klassenverteilung.png`).
**Obergrenze ohne Zielfall.** Wer pro Text das häufigste Label vorhersagt, liegt bei den 24 483 Paaren der 7 Klassen zu **95,3 %** richtig. Die Mehrdeutigkeit gleicher Texte begrenzt ein textbasiertes Modell also nur wenig.
**Interpretation.** Die Entfernung war als Leakage-Schutz vertretbar (derselbe Text sonst in Train und Test), die Begründung „Widerspruch/Rauschen“ war aber falsch. Ue1 hatte die richtige Erklärung schon notiert.

### 2.3 Lässt sich der Zielfall finden?
**Methode.** Suche ohne Label: voller Titel → Name ohne Fundstelle → Teil vor „;“ → erste Partei → Fundstelle (Regex-Tokens). `nlp_utils/part8.py: find_target`.
**Ergebnis.** voller Titel 93,3 %, Name 4,0 %, Fundstelle 1,4 %, Partei 1,1 %, Teil vor „;“ 0,1 %, **nicht gefunden 0,16 %** (40 Zeilen). Kaum Unterschiede zwischen den Klassen. Stichprobe von 40 Treffern (Zelle 13/14), von Claude durchgesehen, **keine menschliche Annotation**: alle 40 bezeichnen den Zielfall. 79 % der Texte enthalten mindestens zwei Fundstellen.
**Schlussfolgerung.** Die Zielfallidentifikation ist zuverlässig möglich; E2 ist durchführbar.

### 2.4 Leakage durch überlappende Ausschnitte (H1)
**Beobachtung.** Wiederholte Texte liegen in der `case_id`-Folge nahe beieinander (Median-Abstand 3). Die Zeilen sind nach zitierendem Urteil sortiert. Benachbarte Zeilen haben oft **überlappende, nicht identische** Ausschnitte. Part 4 hat nur identische Texte entfernt.
**Messung.** Containment = Anteil der 12-Wort-Abschnitte eines Test-Textes, die irgendwo im Train vorkommen (`figures/leakage_containment.png`).

| Split | Test-Texte mit ≥ 50 % | mit ≥ 80 % | Median |
|---|---|---|---|
| Part 4 (zufällig) | 33,6 % | 25,2 % | 0,120 |
| Blöcke à 20 `case_id` | 13,5 % | 7,6 % | 0,028 |
| Blöcke à 100 `case_id` | 8,0 % | 3,6 % | 0,016 |

Beispiel (Zelle 18): Test-Zeile 11 (`cited`) und Train-Zeile 10 (`followed`) beginnen mit demselben Satz über „Hexal Australia v Roche Therapeutics“; der Train-Text ist nur länger.
**Wirkung (Zelle 20).** Dieselbe feste Pipeline (LogReg, TF-IDF 1–2-Gramme), 5-fache CV auf Train+Val:

| CV | Makro-F1 | Accuracy |
|---|---|---|
| zufällig | 0,306 ± 0,011 | 0,522 ± 0,008 |
| gruppiert (Blöcke à 100) | **0,194 ± 0,011** | 0,462 ± 0,011 |

**Interpretation.** H1 bestätigt. Etwa ein Drittel der Makro-F1-Leistung auf zufällig gemischten Daten beruht darauf, dass Teile desselben Absatzes schon im Training standen. Die Testzahlen von Part 4 bis 6 sind deshalb wahrscheinlich **zu optimistisch** (ihre Rangfolge muss das nicht ändern).
**Limitation.** Blöcke à 100 sind eine Näherung für „gleiches Urteil“; Gruppen verbinden sich über identische Texte zu 106 Gruppen (größte 2 034 Zeilen). Auch damit bleiben 8 % stark überlappende Texte (z. B. oft zitierte Passagen).

---

## 3. E3 – Repräsentation und Klassifikator (Aufgabe A, Val)

**Problem.** Part 4/5 nutzen 1 000 Wörter, Binär- bzw. Häufigkeitsvektoren und keine Wortfolgen. Ob das die Leistung begrenzt, war nicht geprüft.
**Methode.** Referenz **R0** = LogReg auf denselben Binärvektoren (Top-1 000, Lemma) wie Part 4/5. Dann je Schritt ein Faktor; C/alpha auf Val (Zellen 5 bis 15).

| Schritt | Variante | Val-Makro-F1 | Merkmale |
|---|---|---|---|
| Referenzen | Mehrheit / Naive Bayes (Part 4) / R0 | 0,091 / 0,245 / 0,271 | 1 000 |
| E3.1 Gewichtung (1 000) | binär / Häufigkeit / TF-IDF | 0,263 / 0,252 / 0,255 | 1 000 |
| E3.2 Vokabular | 1 000 / 5 000 / 20 000 / alle (min_df 2) | 0,263 / 0,326 / 0,338 / **0,345** | bis 27 656 |
| E3.3 N-Gramme, Lemma | 1 / 1–2 / **1–3** / nur 2 | 0,345 / 0,383 / **0,395** / 0,391 | bis 821 111 |
| E3.3 N-Gramme, Rohtext | 1 / 1–2 / 1–3 / nur 2 | 0,345 / 0,379 / 0,388 / 0,380 | bis 1 077 535 |
| E3.3 Zeichen-3–5-Gramme | Rohtext | 0,380 | 167 945 |
| E3.4 Klassifikator (Lemma 1–3) | MNB / CNB / **LogReg** / lineare SVM | 0,385 / 0,375 / **0,395** / 0,385 | 821 111 |

(R0 und E3.1-binär unterscheiden sich nur in der Implementierung der Binärvektoren; 0,271 gegen 0,263 liegt im Rauschen.)

**Kriterium gegen R0 (Zelle 21):** Vokabular Δ +0,074 [+0,039; +0,109], N-Gramme Δ +0,124 [+0,087; +0,160]: beide **hilfreich**. Gewichtung bei 1 000 Wörtern: −0,009, nicht hilfreich.
**Gegenprüfungen.** Künstliche Bigramme: Auf dem Rohtext (Stoppwörter und Negationen erhalten) gewinnen N-Gramme ähnlich viel (0,345 → 0,388), der Effekt hängt also nicht an gelöschten Zwischenwörtern. Klassifikator: Alle vier linearen Modelle liegen innerhalb von 0,02; der Gewinn kommt aus der Repräsentation, nicht aus dem Modell.
**Was lernt das Modell (Zelle 15, `logreg_top_merkmale.csv`)?** Teils Zitiersprache (`distinguished`: *distinguishable*, *unlike*, *different*, *not case*; `cited`: *cf*; `considered`: *example*, *court observe*, *observation*; `discussed`: *discuss*, *passage*; `referred to`: *refer*), teils Kürzel und Stil (`alr`, `aust`, `j`, `jj`, `honours`), teils Zahlen. Rechtsgebiete stehen nicht oben.
**Retrospektiver Test (einmal, Zelle 36):**

| Modell | Test-Makro-F1 | Accuracy | Balanced Acc. |
|---|---|---|---|
| Mehrheit | 0,088 | 0,447 | 0,143 |
| Naive Bayes (Part 4) | 0,223 | 0,312 | 0,240 |
| Netz 128/64/128 (Part 5, 5 Seeds) | 0,277 | 0,406 | – |
| Netz 128/64 (Part 5, 5 Seeds) | 0,295 | 0,433 | – |
| R0 (LogReg, Binär Top-1 000) | 0,248 | 0,416 | 0,244 |
| **A-FINAL** (LogReg, Lemma 1–3-Gramme, alle Wörter) | **0,353** | **0,490** | 0,333 |

A-FINAL − R0 = +0,105 [+0,073; +0,138], A-FINAL − Naive Bayes = +0,129 [+0,093; +0,161]. Erstmals liegt ein Modell auch in der **Accuracy über der Mehrheitsbaseline** (0,490 gegen 0,447).
**Gruppierte CV (Zelle 23):** A-FINAL 0,235 ± 0,010, R0 0,206 ± 0,004; Δ je Fold +0,023 / +0,041 / +0,028 / +0,027 / +0,026.
**Interpretation.** H4 und H5 bestätigt, H6 bestätigt (ein lineares Modell schlägt das Netz). **Aber:** Der Vorsprung schrumpft unter Gruppierung von 0,12 auf 0,03. Lange N-Gramme sind genau die Merkmale, die überlappende Ausschnitte wiedererkennen. Ein großer Teil des Gewinns auf dem alten Split ist daher wahrscheinlich Wiedererkennung; ein kleiner, stabiler Teil bleibt.
**Limitation.** Schrittweise Auswahl kann Wechselwirkungen übersehen (siehe Abschnitt 9, Nachtrag).

---

## 4. E4 – Vorverarbeitung (H7)

**Problem.** Part 2 hat Lemma statt Stemming und das Entfernen von Stoppwörtern nur über Vokabulargrößen begründet.
**Methode.** Feste Pipeline (binär, 1–3-Gramme, LogReg C = 10), nur die Tokenisierung wird geändert (Zelle 17, `figures/e4_vorverarbeitung.png`).

| Variante | Vokabular (Train) | Val-Makro-F1 | Δ zu „roh klein“ [95 %] |
|---|---|---|---|
| roh klein (Referenz) | 41 470 | 0,388 | – |
| Groß/Klein erhalten | 47 992 | 0,391 | +0,003 [−0,010; +0,017] |
| ohne HTML-Reparatur | 41 493 | 0,384 | −0,004 [−0,016; +0,006] |
| Stoppwörter weg, Negationen bleiben | 41 180 | 0,392 | +0,003 [−0,017; +0,026] |
| Stoppwörter und Negationen weg | 41 174 | 0,391 | +0,003 [−0,015; +0,023] |
| Zahlen weg | 38 961 | 0,393 | +0,004 [−0,012; +0,022] |
| Fundstellen weg | 41 034 | 0,386 | −0,002 [−0,018; +0,013] |
| Fallnamen ersetzt | 36 820 | 0,381 | −0,007 [−0,020; +0,006] |
| Porter-Stemming | 30 668 | 0,399 | +0,011 [−0,007; +0,029] |
| Lemma (Part 2/4) | 44 830 | 0,395 | +0,007 |

**Interpretation.** Alle Unterschiede liegen im Rauschen. Die Part-2-Wahl (Lemma, Stoppwörter weg, Negationen behalten) ist **nicht schlechter**, aber auch nicht nachweislich besser als Rohtext oder Stemming. Auch das gezielte Entfernen der Negationen ändert nichts messbar; die Negations-Hypothese aus dem Auftrag ist damit für Bag-of-N-Grams nicht gestützt. Das Ersetzen der Fallnamen kostet tendenziell (−0,007), passend zu E2.
**Schlussfolgerung.** Preprocessing ist für diese Aufgabe kein Hebel. H7 bestätigt in der schwachen Form „nicht schlechter“.

---

## 5. E6 – Klassenungleichgewicht (H9)

**Methode.** A-FINAL-Repräsentation, LogReg; Gewichtung nur im Train (Zelle 19, `figures/e6_f1_je_klasse.png`).

| Variante | Makro-F1 | Δ zu ohne [95 %] | Accuracy | Balanced Acc. |
|---|---|---|---|---|
| ohne Gewichtung | 0,395 | – | 0,517 | 0,374 |
| `balanced` | 0,394 | −0,001 [−0,018; +0,016] | 0,508 | 0,373 |
| Wurzel der Inversen | 0,396 | +0,001 [−0,020; +0,019] | 0,518 | 0,370 |
| Oversampling | 0,393 | −0,002 [−0,022; +0,022] | 0,479 | 0,385 |
| Undersampling (380 je Klasse) | 0,270 | **−0,126** [−0,155; −0,095] | 0,304 | 0,336 |

**Interpretation.** H9 nicht bestätigt: Gewichtung verschiebt nur einzelne Klassen (`distinguished` 0,41 → 0,44, `applied` 0,29 → 0,27), ohne den Makro-F1 zu ändern. Undersampling wirft 95 % der Daten weg und schadet deutlich. Bei einem gut regularisierten linearen Modell mit vielen Merkmalen ist das Ungleichgewicht nicht der Engpass; die seltenen Klassen sind schlecht, weil ihre Formulierungen sich überschneiden, nicht weil sie zu selten gewichtet werden (Deutung).

---

## 6. E2 – Zielfall und lokaler Kontext (H2, H3; Aufgabe B)

**Beobachtung.** Das Label gehört zum Paar (Ausschnitt, zitierter Fall); 79 % der Texte nennen mehrere Fundstellen.
**Hypothese H2.** Der Kontext um den Zielfall trägt mehr Information als der ganze Ausschnitt.
**Methode.** Aufgabe B: alle 24 483 Paare, gruppierter Split (Blöcke à 100, Union über identische Texte; Train 19 525 / Val 2 341 / Test 2 617; kein Text in zwei Partitionen). Nur Zeilen mit gefundenem Zielfall (24 443). Alle Varianten auf denselben Zeilen, Binärvektoren aus Uni- und Bigrammen (Regex-Tokens, Gewichtung aus E3), LogReg mit C auf Val; Bootstrap nach Text (Zellen 25 bis 30, `figures/e2_kontextfenster.png`). Eine `[TARGET]`-Markierung im Bag-of-Words trüge keine Position; deshalb Fenster und getrennte Featureblöcke.

| Variante | Tokens (Mittel) | Val-Makro-F1 | Δ zu ganzem Text [95 %] |
|---|---|---|---|
| A ganzer Text | 453 | **0,271** | – |
| Fenster ±10 / ±25 / **±50** / ±100 | 31 / 56 / 93 / 148 | 0,206 / 0,213 / **0,238** / 0,220 | ±50: −0,033 [−0,066; +0,001] |
| C Satz / D Satz ±1 | 40 / 85 | 0,223 / 0,215 | −0,047 / −0,056 |
| G ganzer Text + Fenster ±50 | – | 0,251 | −0,019 [−0,042; +0,004] |
| F Fenster ±50, Zielfall anonymisiert | – | 0,203 | −0,068 |
| T nur Titel | 13 | 0,174 | −0,097 |
| Kontrolle Zufallsfenster (103 Tokens) | 103 | 0,200 | −0,071 |
| Kontrolle Textanfang (103 Tokens) | 103 | 0,203 | −0,067 |

Fenster ±50 gegen Kontrollen: Zufallsfenster +0,038 [+0,007; +0,071], Textanfang +0,034 [+0,005; +0,063], anonymisiert +0,034 [+0,008; +0,062], Titel +0,063 [+0,034; +0,093]. Gegen ein gleich langes Fenster um eine **andere** Fundstelle im selben Text (1 483 Val-Zeilen): 0,234 gegen 0,220, +0,013 [−0,028; +0,055], im Rauschen.
**Weitere Gegenprüfungen.** Die gefundenen Zeilen sind praktisch alle Zeilen (nur 2 von 2 341 Val-Zeilen nicht gefunden); eine Auswahlverzerrung ist damit ausgeschlossen. Auf den 318 Val-Zeilen, deren Text mehrere Zielfälle mit verschiedenen Labels hat, trennt das Fenster die Zielfälle **nicht** besser (Accuracy 0,390 gegen 0,399 mit ganzem Text).
**Retrospektiver Test B:** ganzer Text 0,223, Fenster ±50 0,194, anonymisiert 0,190, Titel 0,167; Fenster − ganzer Text −0,029 [−0,057; +0,000].
**Interpretation.**
- **H2 nicht bestätigt.** Der ganze Ausschnitt ist für ein Bag-of-N-Grams-Modell informativer als jedes Fenster. Der Kontext um die Zitierung ist informativer als ein beliebiger gleich langer Ausschnitt, aber nicht als der Rest des Textes zusammen.
- **H3 gestützt.** Der Titel allein liegt weit über der Mehrheit (0,174 gegen etwa 0,09), und das Fenster verliert ohne den Fallnamen 0,034. Bekannte Fälle werden teils wiedererkannt (derselbe Fall wird oft gleich behandelt).
- Das Zielfenster schlägt das Fenster um eine andere Fundstelle nicht sicher. Ob die Rolle lokal kodiert ist, bleibt offen; für BoW ist sie es nicht messbar.
- Mögliche Gründe (Deutung, nicht getestet): Die Zitierrolle steht oft nicht direkt neben dem Namen, sondern in Sätzen davor oder danach („that principle applies here“); der ganze Ausschnitt trägt zudem Stil- und Gerichtsmerkmale des zitierenden Urteils.
**Limitation.** Nur lineare BoW-Modelle; ein kontextsensitives Modell könnte das Fenster anders nutzen (E8 nicht ausgeführt). Satzgrenzen per Regex sind eine Näherung.

---

## 7. E5 – Überanpassung des Netzes (H8)

**Beobachtung.** Part 5: Train-Accuracy 0,998, Test 0,41; Val-Verlust ab Epoche 2 am niedrigsten.
**Methode.** Eigene Epochenschleife (`partial_fit`), Early Stopping auf Val-Makro-F1 (Geduld 5), alpha 1 / 3 / 10, Netze 128/64/128 und 128/64, je 3 Seeds. Die eingebaute Option `early_stopping` von scikit-learn nutzt einen internen Split und die Accuracy, daher nicht verwendet (Netz-Notebook, Zellen 3 bis 9). Dropout gibt es in scikit-learn nicht; ein Frameworkwechsel wäre kein kontrollierter Vergleich.
**Verlauf des Lab-Netzes (Seed 0, `figures/e5_verlauf_labnetz.png`):** Val-Verlust am kleinsten in Epoche 3 (1,457), danach steigend (2,54 in Epoche 40); Val-Makro-F1 steigt dagegen bis etwa Epoche 20 (0,293) und bleibt dann bei 0,28. **Verlust und F1 zeigen verschiedene Stopp-Punkte:** Das Netz wird früh überzuversichtlich (Verlust steigt), ordnet aber noch länger besser zu.

| Netz | alpha | Parameter | beste Epoche | Train-F1 | Val-F1 (± Std) | Lücke |
|---|---|---|---|---|---|---|
| 128/64/128 | 1 | 145 607 | 17 | 0,725 | **0,296** ± 0,013 | 0,43 |
| 128/64 | 1 | 136 839 | 13 | 0,625 | 0,294 ± 0,017 | 0,33 |
| 128/64/128 | 3 | 145 607 | 36 | 0,175 | 0,169 ± 0,021 | 0,01 |
| 128/64 | 3 | 136 839 | 25 | 0,220 | 0,192 ± 0,012 | 0,03 |
| beide | 10 | – | 1–2 | 0,09 | 0,09 | ≈ 0 |

**Lernkurve (`figures/e5_lernkurve.png`).** Val-Makro-F1 des Netzes 0,227 / 0,265 / 0,296 mit 25 / 50 / 100 % der Trainingsdaten; R0 0,214 / 0,239 / 0,271. Beide steigen noch.
**Retrospektiver Test.** Lab-Netz mit Early Stopping, 3 Seeds: 0,278 ± 0,009 (Part 5 ohne Early Stopping: 0,277). Accuracy 0,371 (Part 5: 0,406).
**Interpretation.** H8 nicht bestätigt. Early Stopping ändert den Makro-F1 nicht und senkt die Accuracy. alpha ab 3 beseitigt die Lücke, aber durch **Unteranpassung** (Kollaps Richtung `cited`); eine kleine Lücke allein ist also kein Erfolg. Die steigenden Lernkurven sprechen dafür, dass **mehr Daten** mehr helfen würden als mehr Regularisierung. Der wirksame Hebel ist die Repräsentation (E3), nicht das Training des Netzes.

---

## 8. E7 – word2vec und LDA vertieft (H10, H11)

### 8.1 word2vec
**Methode.** Part-6-Token-Quelle und Embedding; LogReg (C auf Val) und das Part-6-Netz mit alpha 1 auf rohen und standardisierten Mittelwerten (Netz-Notebook, Zelle 11).

| Repräsentation | Modell | Val-Makro-F1 |
|---|---|---|
| Mittelwert roh (Werte −0,30 … 0,27, Std je Dimension 0,027) | LogReg | 0,139 |
| Mittelwert standardisiert | LogReg | 0,164 |
| TF-IDF-gewichteter Mittelwert, standardisiert | LogReg | 0,132 |
| Mittelwert roh | Netz alpha 1, 3 Seeds | 0,091 (nur `cited`, alle Seeds) |
| Mittelwert standardisiert | Netz alpha 1, 3 Seeds | **0,308 / 0,305 / 0,292** |

**Interpretation.** H10 in Teilen bestätigt: Der alpha-Kollaps aus Part 6 liegt an der **Skala** der Eingaben. Nach Standardisierung erreicht dasselbe Netz mit alpha 1 mehr als das Part-6-Netz mit alpha 0,0001 (Val 0,269) und liegt auf dem Niveau des Binärnetzes (0,296). Die Lehre aus Part 6 („Hyperparameter hängen von der Repräsentation ab“) war richtig; die Abhilfe wäre aber Standardisieren gewesen, nicht alpha zu senken. TF-IDF-Gewichtung des Mittelwerts hilft nicht. Lineare Modelle auf Mittelwerten bleiben schwach: Die Information steckt nicht linear im Mittelwert.
**Limitation.** Nur Val, kein Test; nur 3 Seeds; fastText und lokale Fenster nicht geprüft.

### 8.2 LDA als Zusatzmerkmal
LDA mit Part-7-Einstellungen nur auf Train (234 s), LogReg mit `class_weight="balanced"` wie Part 7:

| Merkmale | Val-Makro-F1 |
|---|---|
| nur 15 Themenanteile | 0,157 (Part 7: 0,154) |
| nur Text (TF-IDF 1–2-Gramme, Rohtext) | 0,427 |
| Text + Themenanteile | 0,431, Δ +0,004 [−0,006; +0,014] |

**Interpretation.** H11 bestätigt: Themen bringen zusätzlich zu Textmerkmalen nichts Messbares. Part 7 ist reproduziert (0,157 gegen 0,154). Rechtsgebiet und Zitierrolle sind verschiedene Informationen; das schließt nicht aus, dass andere semantische Repräsentationen helfen (siehe 8.1).

---

## 9. Nachtrag (explorativ, nicht präregistriert): Gewichtung × Vokabular

Nach den Ergebnissen fiel auf, dass TF-IDF mit großem Vokabular in 8.2 (0,427) über A-FINAL (binär, 0,395) liegt, obwohl E3.1 bei nur 1 000 Wörtern binär gewählt hatte. `results/Part8_Nachtrag_explorativ.ipynb` prüft nur diese Wechselwirkung (Lemma, 1–3-Gramme, alle Wörter) auf Val und in der gruppierten CV; der Test wird nicht angefasst.

| Gewichtung | Val-Makro-F1 | Val-Accuracy | CV gruppiert (5 Folds) |
|---|---|---|---|
| binär (A-FINAL) | 0,395 | 0,517 | 0,235 ± 0,010 |
| TF-IDF (sublinear) | 0,416 | 0,550 | 0,225 ± 0,012 |

TF-IDF − binär auf Val: +0,021 [−0,004; +0,044], Intervall schließt 0 ein. In der gruppierten CV liegt TF-IDF in **allen 5 Folds** knapp unter binär (−0,002 bis −0,020).
**Interpretation.** Kein belastbarer Vorteil; der Val-Vorsprung verschwindet, wenn Ausschnitte desselben Urteils zusammenbleiben. A-FINAL bleibt unverändert. Der Befund passt zu E1: Was auf dem zufällig gemischten Val besser aussieht, kann Wiedererkennung überlappender Ausschnitte sein.

---

## 10. E8 – Transformer: nicht ausgeführt

In der Umgebung `nlp` fehlen `torch` und `transformers`, der Rechner hat keine GPU (Intel Core i5-1245U, 32 GB RAM). Die Umgebung wurde nicht verändert, damit Parts 2 bis 7 reproduzierbar bleiben. Fine-Tuning von BERT-base auf 13 306 Texten mit bis zu 512 Tokens wäre auf dieser CPU eine Frage vieler Stunden je Epoche (Schätzung, nicht gemessen). Sinnvoller nächster Schritt: ein eingefrorenes kleines Satzmodell auf den kurzen Fenstern aus E2 mit LogReg. E2 dämpft die Erwartung: Wenn schon das Fenster weniger Information trägt als der ganze Text, kann ein kontextsensitives Modell das Zielfall-Problem nicht automatisch lösen.

---

## 11. E9 – Fehleranalyse und menschliche Gegenprüfung

**Fehler nach Merkmalen (A-FINAL, Val, `error_analysis_merkmale.csv`).** Kaum Zusammenhang mit der Länge (Fehlerrate 0,45 bis 0,53), dem OOV-Anteil (0,44 bis 0,52) oder der Zahl der Fundstellen (0,46 bis 0,51). Texte mit mehreren Zielfällen werden **seltener** falsch klassifiziert (0,35 bei 2, 0,27 bei mehr als 4), vermutlich weil ihre Passagen im Train häufiger überlappend vorkommen (passt zu E1; Deutung).
**Nach Klasse:** `cited` 0,26 Fehlerrate, `applied`, `considered`, `discussed` je etwa 0,74, `followed` 0,70, `distinguished` und `referred to` je 0,61. A-FINAL ist in allen Klassen besser als R0.
**Verwechslungen:** `referred to` → `cited` 128, `cited` → `referred to` 86, `applied` → `cited` 83, `followed` → `cited` 65, `considered` → `cited` 56 (`figures/konfusion_final_val.png`). Fast alle Fehler laufen in die Mehrheitsklasse oder ihre Nachbarin.
**Modelle im Vergleich:** 18,6 % der Val-Texte haben alle drei Modelle (Naive Bayes, R0, A-FINAL) richtig, 31,3 % alle falsch, 13,0 % nur A-FINAL richtig.
**Beispiel (Zelle 34), alle irren:** ein Text über Kostenentscheidungen, der Colgate-Palmolive mit „see“ zitiert, Label `cited`, vorhergesagt `referred to`. Zwischen „see X“ als `cited` und als `referred to` ist kaum ein sprachlicher Unterschied erkennbar; das spricht für unscharfe Klassengrenzen (Deutung, durch die Annotation zu prüfen).
**Menschliche Gegenprüfung: offen.** Vorlage für 60 Paare aus dem Val der Aufgabe B in `results/part8/`: `annotation_bedingung1_ohne_zielfall.csv`, `annotation_bedingung2_mit_zielfall.csv` (Zielfall mit `>>> <<<` markiert), Schlüssel getrennt (`annotation_schluessel_NICHT_VOR_DER_ANNOTATION_OEFFNEN.csv`). Ablauf: zwei Personen, unabhängig, erst Bedingung 1, dann 2; Felder Rolle, Sicherheit 1–5, Begründung, mehrdeutig ja/nein. Auswertung danach: prozentuale Übereinstimmung und Cohen's Kappa (`sklearn.metrics.cohen_kappa_score`) zwischen den Personen und gegen den Schlüssel. **Es wurden keine Bewertungen erfunden.**

---

## 12. Gesamtvergleich

### 12.1 Aufgabe A (Part-4-Split, direkt vergleichbar mit Part 4 bis 6)

| Experiment | Modell | Eingabe | Val-F1 | Test-F1 | Test-Acc. | Streuung | Entscheidung |
|---|---|---|---|---|---|---|---|
| Part 4 (original) | Naive Bayes | Häufigkeit Top-1 000 | 0,245 | 0,223 | 0,312 | deterministisch | reproduziert |
| Part 5 (original) | Netz 128/64/128 | Binär Top-1 000 (pro Klasse) | 0,298 | 0,277 | 0,406 | ± 0,014 (5 Seeds) | reproduziert (Seed 42) |
| Part 5 (original) | Netz 128/64 | wie oben | 0,312 | 0,295 | 0,433 | ± 0,010 | – |
| Part 6 (original) | Netz w2v | Mittelwert 300 | 0,269 | 0,259 | 0,383 | ± 0,013 | – |
| E3 R0 | LogReg | Binär Top-1 000 | 0,271 | 0,248 | 0,416 | deterministisch | neue Referenz |
| E5 | Netz 128/64/128 + Early Stopping | wie Part 5 | 0,296 | 0,278 | 0,371 | ± 0,009 (3 Seeds) | keine Verbesserung |
| E7 | Netz w2v standardisiert, alpha 1 | Mittelwert 300 | 0,302 | – | – | ± 0,009 (3 Seeds) | Skalen-Deutung bestätigt |
| **A-FINAL** | LogReg | Binär, Lemma 1–3-Gramme, alle Wörter | **0,395** | **0,353** | **0,490** | CV gruppiert ± 0,010 | **beste präregistrierte Konfiguration** |

### 12.2 Gruppierte CV (Train+Val, Blöcke à 100)

| Pipeline | Makro-F1 | Accuracy |
|---|---|---|
| TF-IDF 1–2-Gramme, zufällige CV | 0,306 ± 0,011 | 0,522 |
| TF-IDF 1–2-Gramme, gruppierte CV | 0,194 ± 0,011 | 0,462 |
| R0, gruppiert | 0,206 ± 0,004 | 0,378 |
| A-FINAL, gruppiert | 0,235 ± 0,010 | 0,414 |

### 12.3 Aufgabe B (Zitierpaare, gruppierter Split; nicht mit A vergleichbar)

| Eingabe | Val-F1 | Test-F1 |
|---|---|---|
| ganzer Text | 0,271 | 0,223 |
| Fenster ±50 um den Zielfall | 0,238 | 0,194 |
| Fenster ±50, anonymisiert | 0,203 | 0,190 |
| nur Titel | 0,174 | 0,167 |

### 12.4 Antworten auf die Leitfragen

- **Stärkste Maßnahme:** mehr Vokabular und Wort-N-Gramme (+0,12 auf Val, +0,10 im Test gegen R0). Unter Gruppierung bleiben +0,03.
- **Seltene Klassen:** A-FINAL verbessert alle Klassen gegenüber R0. Klassengewichtung verschiebt nur zwischen den Klassen.
- **Überanpassung:** Keine Maßnahme verringert die Lücke ohne Unteranpassung. Mehr Daten helfen laut Lernkurve.
- **Stabil:** A-FINAL − R0 in allen 5 gruppierten Folds positiv. Die Leakage-Differenz (0,11) ist groß gegen die Fold-Streuung (0,01).
- **Zu klein oder unsicher:** Preprocessing, Gewichtung, LDA-Zusatz, Kontrollfenster „andere Fundstelle“.
- **Wirkungslos oder schädlich:** Early Stopping, alpha ≥ 3, Undersampling, Kontextfenster statt ganzem Text.
- **Aufwand:** A-FINAL braucht etwa 1 Minute Training, das Netz 1 bis 10 Minuten bei schlechterem Ergebnis; Multinomial- und Complement-NB unter 1 Sekunde bei 0,375 bis 0,385.
- **Bestätigte Entscheidungen:** Makro-F1 als Hauptmaß; Lemma und Stoppwörter (nicht schlechter); keine Klassengewichtung (kein Nutzen); die Deutung „Themen ≠ Zitierrolle“; die Skalen-Deutung in Part 6.
- **Zu korrigierende oder zu relativierende Entscheidungen:** (1) Die Konflikttexte waren keine Widersprüche. (2) Der Zufallssplit überschätzt alle Testwerte; ein nach Urteil gruppierter Split wäre richtig gewesen. (3) Die 1 000-Wörter-Grenze und Unigramme begrenzen die Leistung deutlich. (4) In Part 6 hätte man standardisieren statt alpha senken sollen.

---

## 13. Limitationen

- Spaltenbedeutung aus den Daten erschlossen, nicht aus einer Datensatzbeschreibung.
- Blöcke à 100 `case_id` als Näherung für „gleiches Urteil“; Restüberlappung 8 %.
- Die Part-4-Testmenge ist bekannt und hat dieselbe Leakage wie Val. Testwerte sind retrospektiv.
- Die gruppierte CV nutzt die auf Val gewählten Hyperparameter (keine verschachtelte Suche).
- Nur lineare BoW-Modelle und MLPs; kein Transformer.
- Keine menschliche Annotation; Aussagen über Mehrdeutigkeit der Klassen sind Deutung.
- Netze mit 3 Seeds (Zeitgründe); Bootstrap-Intervalle sind gruppiert, aber nicht für Mehrfachvergleiche korrigiert.
- Nachtrag: Der Zwischenstand `results/part8/pairs.pkl` (Datensatz-Cache mit Texten) war in einem Commit versioniert und ist danach aus Git genommen; er steht noch in der Branch-Historie.

## 14. Übersicht: was ausgeführt wurde

| Versuch | Status | Begründung |
|---|---|---|
| E0 Reproduktion | ausgeführt | exakt |
| E1 Spalten, Konflikte, Zielfall, Leakage | ausgeführt | – |
| E2 Zielfall und Kontext | ausgeführt | Sätze per Regex genähert |
| E3 Repräsentation, Klassifikator | ausgeführt | – |
| E4 Vorverarbeitung | ausgeführt | Regex statt neuem spaCy-Lauf; Lemma aus Cache |
| E5 Netz: Early Stopping, alpha, Lernkurve | ausgeführt | Dropout nicht verfügbar; Lernraten nicht neu geprüft (Part 5 V7) |
| E6 Ungleichgewicht | ausgeführt | – |
| E7 word2vec, LDA | ausgeführt | fastText, lokale Fenster, K-Wahl nicht wiederholt (Part 7 belegt) |
| E8 Transformer | nicht ausgeführt | keine GPU, `torch` fehlt |
| E9 Fehleranalyse | ausgeführt | – |
| E9 menschliche Annotation | vorbereitet, offen | keine Bewertungen erfunden |
| Nachtrag Gewichtung × Vokabular | ausgeführt, explorativ | nachträglich entstanden |

## 15. Mögliche weitere Untersuchungen

1. Menschliche Annotation mit der Vorlage durchführen (beantwortet, ob die Klassen für Menschen trennbar sind).
2. Alle Modelle von Part 4 bis 6 auf einem gruppierten Split neu bewerten.
3. Eingefrorene Satzembeddings eines kleinen Transformer-Modells auf den E2-Fenstern.
4. Klassen zusammenfassen (z. B. `cited` und `referred to`) und prüfen, ob die Aufgabe dann trennbar wird.
5. Ein Modell, das Ausschnitt und Zielfall-Fenster gemeinsam, aber positionsbewusst nutzt (z. B. Abstand jedes Wortes zum Zielfall als Gewicht).
