# Part 8 – Prüfungsfragen, Antworten und Folienvorschläge

Ergänzt `Docs/Pruefungsfragen_Praesentation.md`, ersetzt sie nicht. Alle Zahlen stammen aus `results/files/part8_decisions.json` und `Docs/Part8_Retrospektive_Evaluation.md` (Abschnittsnummern in Klammern). „Val“ = Validierung, „Test“ = Part-4-Test (retrospektiv), „CV gruppiert“ = Kreuzvalidierung, bei der Ausschnitte desselben Urteils zusammenbleiben.

---

## A. Datensatz und Aufgabe

**1. Warum dieser Datensatz?** Er ist englischsprachig, groß genug (24 985 Zeilen) und hat eine echte sprachliche Aufgabe: Aus einem Urteilsausschnitt soll erkannt werden, wie ein früheres Urteil behandelt wird. Das verbindet alle Vorlesungsthemen von Preprocessing bis Topic Modeling. Ehrlich: Seine Struktur (Zeilen = Zitierbeziehungen, nach Urteil sortiert) haben wir erst in Part 8 vollständig verstanden.

**2. Was ist die Forschungsfrage?** Lässt sich die Rolle eines zitierten Urteils (`cited`, `applied`, `followed`, …) aus dem Text vorhersagen, und was begrenzt das? Part 8 fragt konkret: Liegt die Grenze bei den Daten, der Aufgabenstellung, der Repräsentation oder dem Modell?

**3. Was bedeuten die Spalten?** `case_title` ist das **zitierte** Urteil, `case_text` ein Ausschnitt aus dem **zitierenden** Urteil, `case_id` eine Zeilennummer, also eine Zitierbeziehung. Belegt an Zeilen: `Case1` und `Case3` haben denselben Text, verschiedene Titel, und beide Titel stehen im Text (§2.1). Aus den Daten erschlossen, nicht aus einer Datensatzbeschreibung.

**4. Warum ist die Aufgabe schwer?** Die Klassen unterscheiden sich in feinen Formulierungen („see X“ kann `cited` oder `referred to` sein). Fast alle Fehler laufen in `cited` oder `referred to` (128 + 86 Verwechslungen auf Val, §11). Dazu kommt die Unbalance (`cited` 49,5 % der Paare). Mehrdeutige Texte sind dagegen kaum das Problem: Ein Modell, das pro Text das häufigste Label kennt, käme auf 95,3 % (§2.2).

**5. Warum 7 statt 10 Klassen?** `affirmed`, `approved`, `related` hatten nur 14, 9 und 8 Val-Beispiele; F1-Werte darauf wären Zufall (Part 4, P4). Das ist geblieben.

**6. Warum habt ihr Texte entfernt, und war das richtig?** Part 4 hat 1 014 Texte mit mehreren Labels als Widersprüche entfernt. Part 8 zeigt: In 1 011 davon zitiert derselbe Absatz **verschiedene** Fälle, kein Paar aus Text und zitiertem Fall hat zwei Labels (§2.2). Es waren also gültige Zitierbeziehungen, keine Fehler. Als Schutz gegen identische Texte in Train und Test war das Entfernen trotzdem vertretbar; die Begründung „Widerspruch“ war falsch.

**7. Können verschiedene Labels für denselben Text richtig sein?** Ja, wenn der Text mehrere Fälle zitiert, jeweils mit eigener Rolle. Nur ein echter Widerspruch wurde gefunden (Bushell v Repatriation Commission).

---

## B. Vorverarbeitung und Repräsentation

**8. Warum Lemma statt Stemming, und was bewirkt das wirklich?** Part 2 hat das mit lesbaren Grundformen und Vokabulargrößen begründet. Part 8 hat es klassifizierend geprüft: Lemma 0,395, Porter-Stemming 0,399, Rohtext 0,388 (Val, gleiche Pipeline); alle Unterschiede im Rauschen (§4). Die Wahl war nicht falsch, aber auch kein Gewinn.

**9. Welche Wirkung haben Stoppwörter, Negationen, Zahlen, Fundstellen?** Keine messbare (alle Δ unter 0,005, Intervalle schließen 0 ein, §4). Auch das Entfernen der Negationen schadet nicht messbar; für Bag-of-N-Grams sind sie offenbar kein entscheidendes Signal.

**10. Warum nur 1 000 Wörter?** Lab-Vorgabe. Part 8 zeigt, dass das deutlich begrenzt: 1 000 → alle Wörter (27 656) hebt Val-Makro-F1 von 0,263 auf 0,345 (§3).

**11. Warum verlieren eure Modelle die Wortreihenfolge, und hilft es, sie zurückzuholen?** Bag-of-Words zählt nur Vorkommen. Mit 1- bis 3-Grammen steigt Val von 0,345 auf 0,395 (§3). Die Brücke zu Part 3: Dort waren Bigramme im Sprachmodell viel besser (Perplexität 157 gegen 721). Auf Rohtext gewinnen N-Gramme ähnlich viel, es liegt also nicht an künstlichen Bigrammen nach Stoppwortentfernung.

**12. Lernt das Modell Zitiersprache oder Rechtsgebiete?** Teils Zitiersprache (`distinguishable`, `unlike`, `cf`, `refer`, `discuss`), teils Stil und Kürzel (`j`, `jj`, `alr`), keine Rechtsgebiete (§3, LogReg-Koeffizienten). Zusätzlich erkennt es bekannte Fälle wieder: Der Titel allein erreicht 0,174 gegen etwa 0,09 der Mehrheit (§6).

**13. Warum ist word2vec schlechter als Binärvektoren?** Part 8 trennt zwei Ursachen: Der Mittelwert ist für ein lineares Modell kaum trennbar (LogReg 0,14 bis 0,16). Für das Netz lag es dagegen an der Skala: Standardisiert erreicht dasselbe Netz 0,302 und damit das Niveau des Binärnetzes (§8.1).

**14. Warum brauchen Repräsentationen verschiedene Hyperparameter?** L2 bestraft Gewichte unabhängig von der Eingabeskala. word2vec-Mittelwerte schwanken je Dimension nur um 0,027, die Gewichte müssen also groß sein, und alpha 1 drückt sie auf null: Kollaps auf `cited` (0,090). Nach Standardisierung kollabiert alpha 1 nicht mehr (0,30). Die Part-6-Deutung ist damit **getestet und bestätigt**.

---

## C. Modelle, Überanpassung, Ungleichgewicht

**15. Warum Makro-F1 und nicht Accuracy?** „Immer `cited`“ hat Accuracy 0,447, Makro-F1 0,088. Makro-F1 gewichtet jede Klasse gleich und zeigt, ob seltene Rollen erkannt werden.

**16. Warum schlägt die Mehrheitsbaseline eure alten Modelle in der Accuracy?** Naive Bayes und das Netz verteilen Vorhersagen auf seltene Klassen und treffen dabei `cited` seltener. A-FINAL liegt erstmals darüber (Test 0,490 gegen 0,447, §3).

**17. Warum Overfitting, und warum hat Regularisierung nicht gereicht?** 145 607 Parameter auf 13 306 Beispielen, Binärvektoren mit 7,9 % Einsen: Das Netz kann einzelne Texte auswendig lernen. Part 8: Early Stopping auf Val-Makro-F1 ändert den Test nicht (0,278 gegen 0,277); alpha 3 und 10 schließen die Lücke nur durch Unteranpassung (Val 0,17 bzw. 0,09, §7). Die Lernkurve steigt noch: Mehr Daten würden helfen.

**18. Was ist im Trainingsverlauf überraschend?** Der Val-Verlust ist in Epoche 3 am kleinsten, der Val-Makro-F1 aber erst um Epoche 20. Das Netz wird früh überzuversichtlich, ordnet aber noch länger besser zu. Early Stopping am Verlust wäre also zu früh (§7).

**19. Hilft Klassengewichtung?** Nein. `balanced`, Wurzel-Gewichte und Oversampling liegen innerhalb ±0,002 Makro-F1; Undersampling kostet 0,126 (§5). Gewichtung verschiebt nur zwischen den Klassen.

**20. Welches Modell ist das beste, und ist ein Netz nötig?** A-FINAL: logistische Regression auf Binärvektoren mit Lemma-1–3-Grammen und allen Wörtern, Test 0,353 / 0,490 (Naive Bayes 0,223, Netz 0,277). Training etwa 1 Minute. Ein einfaches lineares Modell mit besserer Repräsentation schlägt das Netz klar.

---

## D. Zielfall und Kontext

**21. Hilft es, nur den Kontext um den zitierten Fall zu nehmen?** Nein. Bestes Fenster (±50 Tokens) 0,238 gegen 0,271 für den ganzen Text (Val, Zitierpaar-Aufgabe, §6). Das Fenster schlägt aber gleich lange Zufallsausschnitte (+0,038) und den Textanfang (+0,034). Die Information steckt also verteilt im ganzen Ausschnitt.

**22. Lernt das Modell nur bekannte Fälle?** Teilweise. Ohne Fallnamen verliert das Fenster 0,034; der Titel allein erreicht 0,174. Derselbe Fall wird oft gleich behandelt, das ist ein Nebenweg, den das Modell nutzt.

**23. Wie habt ihr den Zielfall gefunden, und wie zuverlässig?** Über `case_title`: voller Titel, Name, Partei oder Fundstelle im Text, ohne das Label zu benutzen. Gefunden in 99,8 % der Paare; 40 zufällige Treffer geprüft, alle richtig (§2.3).

---

## E. Methodik, Leakage, Belastbarkeit

**24. Wie vermeidet ihr Data Leakage?** Vokabular, IDF, Skalierung und Sampling nur auf Train; Auswahl nur auf Val; Test einmal. **Neu in Part 8:** Der Zufallssplit von Part 4 hatte eine nicht erkannte Leakage. Die Zeilen sind nach Urteil sortiert, benachbarte Ausschnitte überlappen. Ein Drittel der Test-Texte teilt mindestens die Hälfte seiner 12-Wort-Abschnitte mit Train (§2.4).

**25. Wie stark verfälscht das die Ergebnisse?** Dieselbe Pipeline: zufällige CV 0,306, nach Urteilsblöcken gruppierte CV 0,194 Makro-F1. A-FINAL schlägt R0 auf Val um 0,124, in der gruppierten CV nur um 0,029, aber in allen 5 Folds (§3). Unsere absoluten Testwerte aus Part 4 bis 6 sind daher zu optimistisch; die Rangfolge der Modelle bleibt.

**26. Wie stellt ihr faire Vergleiche sicher?** Ein Faktor pro Schritt bei fester Pipeline; gleiche Beispiele für alle Varianten; dieselbe Auswahlregel (C auf Val) für alle; vorab festgelegte Schwelle (Δ ≥ 0,015, Bootstrap-Intervall ohne 0, Accuracy höchstens −0,05), committet vor den Versuchen.

**27. Wie belastbar sind die Unterschiede?** Netze: 3 bis 5 Seeds, Std etwa 0,01. Lineare Modelle sind deterministisch; dort Cluster-Bootstrap (ganze Urteilsblöcke werden gezogen) und gruppierte CV. Die Seed-Streuung ist kein Signifikanztest; deshalb die Bootstrap-Intervalle.

**28. Ist euer Test noch unabhängig?** Nein. Er ist seit Part 4 bekannt; wir werten ihn nur einmal und retrospektiv aus. Die gruppierte CV ist unabhängiger, aber auch keine externe Prüfung.

**29. Sind eure Ergebnisse reproduzierbar?** Naive Bayes und das Part-5-Netz mit Seed 42 kamen exakt wieder heraus (0,3117 / 0,2234 und 0,4156 / 0,2797). Versionen, Seeds und Datensatz-Hash stehen in `part8_decisions.json`.

---

## F. LDA

**30. Warum 15 Themen, was ist gute Kohärenz?** Unverändert aus Part 7: c_v steigt bis K = 30, ab 15 im Rauschband; das kleinste K im Band. Gute c_v heißt: Die Top-Wörter eines Themas stehen oft gemeinsam in Dokumenten. Das sagt nichts über die Klassifikation.

**31. Warum hängen Themen kaum mit den Rollen zusammen, und bringen sie etwas als Zusatzmerkmal?** Themen sind Rechtsgebiete, Rollen sind Zitierhandlungen. Part 8: Themenanteile allein 0,157 (Part 7: 0,154), zusätzlich zu Textmerkmalen +0,004 und damit im Rauschen (§8.2). Ergänzung: Die NMI auf Val (0,021) liegt nur wenig über dem Wert mit vertauschten Labels (0,013).

---

## G. Reflexion

**32. Warum habt ihr die Lab-Aufgaben erweitert?** Die Labs ließen offene Fragen zurück (warum so schwach, warum Overfitting, warum word2vec schlechter). Part 8 prüft diese Fragen mit kontrollierten Versuchen, statt sie nur zu deuten.

**33. Was hat tatsächlich geholfen?** Mehr Vokabular und N-Gramme (stärkste Maßnahme), Standardisierung bei word2vec, ein lineares Modell statt des Netzes.

**34. Welche Hypothesen wurden nicht bestätigt?** Lokaler Kontext besser als ganzer Text; Klassengewichtung hilft; Early Stopping hilft; Preprocessing ist wichtig; LDA hilft zusätzlich.

**35. Was würdet ihr anders machen?** Von Anfang an Datensatzstruktur und `case_title` prüfen; nach Urteil gruppiert splitten; mehr als 1 000 Wörter und N-Gramme zulassen; Eingaben vor Netzen standardisieren; zuerst ein lineares Referenzmodell bauen.

**36. Welchen praktischen Nutzen haben die Ergebnisse?** Für eine Rechtsrecherche wäre Test-Makro-F1 0,35 zu schwach für automatische Entscheidungen. Es könnte aber Zitierungen vorsortieren (`cited` wird gut erkannt, F1 0,67 auf Val). Wichtiger ist der methodische Nutzen: Gruppierte Splits sind bei solchen Daten Pflicht.

**37. Welche Limitationen bleiben?** Spaltenbedeutung nur erschlossen; Blockgrenzen genähert; Test bekannt; kein Transformer; keine menschliche Annotation; nur 3 Seeds bei Netzen (§13).

**38. (schwer) Ist ein Makro-F1 von 0,35 auf einem Test mit Leakage überhaupt aussagekräftig?** Als absoluter Wert nicht, als Vergleich schon: Alle Modelle sehen dieselbe Leakage, und in der gruppierten CV bleibt die Reihenfolge A-FINAL vor R0 in allen Folds erhalten (Δ +0,023 bis +0,041).

**39. (schwer) Habt ihr eure Kriterien nachträglich angepasst?** Nein. Kriterien und Versuche stehen im vorher committeten `Docs/Part8_Versuchsplan.md`. Ein einziger zusätzlicher Versuch (Gewichtung × Vokabular) ist als explorativ markiert (§9).

**40. (schwer) Warum wurde kein Transformer getestet, obwohl das naheliegt?** Keine GPU, `torch` nicht installiert, und die Umgebung sollte für Parts 2 bis 7 unverändert bleiben. Zudem zeigt E2, dass mehr Kontextverständnis das Problem nicht automatisch löst, wenn schon der Zielfall-Kontext weniger trägt als der ganze Text.

---

## H. Vorschlag für die Präsentation (20 Minuten)

Part 8 ergänzt den roten Faden („Thema ≠ Zitierrolle“), ersetzt ihn nicht. **Vorschlag: 3 Hauptfolien (etwa 4 Minuten) nach der bisherigen Gesamtfazit-Folie, dazu 4 Backup-Folien.** Die Präsentationsdatei selbst ist noch nicht geändert.

**Hauptfolie 1 – „Was ist ein Label eigentlich?“** Tabelle aus §2.2 (1 014 Konflikte → 1 011 verschiedene zitierte Fälle, 0 echte Paar-Konflikte) und der Satz: Das Label gehört zur Zitierbeziehung. Abbildung `klassenverteilung.png`.

**Hauptfolie 2 – „Unser Split war zu optimistisch“** Abbildung `leakage_containment.png` und die Zahl 0,306 → 0,194 (zufällige gegen gruppierte CV). Botschaft: Ausschnitte desselben Urteils überlappen.

**Hauptfolie 3 – „Was wirklich hilft“** Balken: Naive Bayes 0,223, Netz 0,277, A-FINAL 0,353 (Test, retrospektiv), darunter gruppierte CV 0,206 → 0,235. Daneben drei Zeilen „kein Effekt“: Preprocessing, Klassengewichtung, Early Stopping. Ein Satz zu word2vec: Standardisieren statt alpha senken.

**Backup A** – Kontextfenster (`e2_kontextfenster.png`): Der ganze Text schlägt das Fenster, das Fenster schlägt den Zufall, Anonymisierung kostet. **Backup B** – Netzverlauf und Lernkurve (`e5_verlauf_labnetz.png`, `e5_lernkurve.png`). **Backup C** – Vorverarbeitung (`e4_vorverarbeitung.png`) und Ungleichgewicht (`e6_f1_je_klasse.png`). **Backup D** – Konfusionsmatrix A-FINAL und das Fehlerbeispiel „see Colgate-Palmolive“ (`konfusion_final_val.png`).
