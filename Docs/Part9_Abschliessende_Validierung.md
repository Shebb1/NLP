# Part 9 – Abschließende wissenschaftliche Validierung

Notebook: `results/Part9_Abschliessende_Validierung.ipynb` · Rechenlauf: `results/Part9_lauf.py` · Modul: `nlp_utils/validation.py` · Tests: `tests/test_validation.py` (Suite: 42 grün) · Ergebnisse: `results/part9/`, `results/files/part9_decisions.json` · Demos: `results/demos/`

## 1. Rahmen und Anforderungen

Bewertungsrahmen der Professorin (`12-IntroductionPreproc.pdf`): Notebook (alle Kursmethoden angewendet, Reflexion, Visualisierung, Quellen, technische Qualität, Dokumentation) und Präsentation („not overloaded with details“, Reflexion, Fokus auf die interessantesten Befunde, Vortrag und Teamwork). Gruppe 1F: 20 Minuten Vortrag und 10 Minuten Fragen.

**Unsicherheiten.** Eine schriftliche Gewichtung der Kriterien liegt nicht vor. Für das Ethik-Lab (25.11.) gibt es im Projekt **kein Notebook und keine Doku**; das ist die einzige offene Pflichtlücke. Die Fakultäts-Handreichung zur KI-Nutzung verlangt, KI-Anteile zu kennzeichnen und vorher mit der Betreuung abzustimmen, und rät bei Datenanalyse und Visualisierung von LLMs ab. Das muss die Gruppe selbst klären.

## 2. Bestandsaufnahme und Entscheidungen

| Untersuchungspunkt | Stand vor Part 9 | Lücke | Relevanz | Maßnahme | Begründung |
|---|---|---|---|---|---|
| Modellvergleich gruppiert | nur R0 und A-FINAL (Part 8) | NB, Netze, w2v, TF-IDF nur Zufallssplit | hoch | alle 9 Modelle auf denselben 5 Folds | Rangfolge sonst unbelegt |
| Fold-interne Vorverarbeitung | für LogReg (Part 8) | Netze/w2v nie im Fold | hoch | `fit_predict`: Vokabular, Wortliste je Klasse, IDF, Scaler nur im Train-Fold; Tests | Leakage ausschließen |
| Early Stopping | sklearn-MLP ohne `early_stopping` | keine | – | geprüft | kein interner Zufallssplit |
| Nested CV (Frage B) | fehlt | Selektionsverzerrung | mittel | verworfen, Verzerrung benannt | ca. 400 Netz-Fits |
| Gruppierung | Blöcke à 100 + identische Texte | Empfindlichkeit offen | mittel | Blöcke 20/100/300 | methodische statt ergebnisgetriebene Wahl |
| Aufgabe B (Zitierpaare) | Part 8: Fenster, Anonymisierung | keine | niedrig | nicht wiederholt | kein Zusatznutzen |
| Menschliche Gegenprüfung | 60 Items, Vorlagen leer | Leitfaden, Gegenbalancierung | mittel | `Docs/Part9_Annotationsleitfaden.md`; Auswertung bricht bei leeren Vorlagen ab | keine erfundenen Bewertungen |
| `cited` entfernen/zusammenfassen | ohne cited nur Zufallssplit | nicht gruppiert | niedrig | Diagnose gruppiert | Aufgabe ändert sich |
| BERT / Legal-BERT | fehlt | – | niedrig | Ausblick | nicht Kursstoff, Aufwand |
| Ethik-Lab | fehlt | Pflicht | hoch | durch die Gruppe | eigene Stellungnahme nötig |

## 3. Ergebnis: alle Modelle auf identischen gruppierten Folds

Train+Val von Part 4 (7 Klassen), `GroupKFold(5)`, 253 Gruppen. Gate: R0 und A-FINAL reproduzieren Part 8 je Fold exakt.

| Modell | Makro-F1 (Mittel ± Std, 5 Folds) | Accuracy | Rechenzeit |
|---|---|---|---|
| Mehrheit | 0,089 ± 0,002 | 0,451 | <1 s |
| Netz w2v roh (P6) | 0,183 ± 0,008 | 0,309 | 29 min |
| Netz w2v standardisiert (P8) | 0,189 ± 0,003 | 0,333 | 2 min |
| Naive Bayes (P4) | 0,193 ± 0,006 | 0,269 | 13 s |
| R0 LogReg binär Top-1000 | 0,206 ± 0,004 | 0,378 | 46 s |
| Netz binär 128/64/128 (P5) | 0,213 ± 0,012 | 0,362 | 12 min |
| LogReg TF-IDF 1–3-Gramme | 0,215 ± 0,012 | 0,450 | 10 min |
| Netz binär 128/64 (P5) | 0,227 ± 0,015 | 0,376 | 8 min |
| **A-FINAL** | **0,235 ± 0,010** | 0,414 | 6 min |

Paarvergleiche (Cluster-Bootstrap über Gruppen, 1 000 Ziehungen; Kriterium aus Part 8 unverändert: Δ ≥ 0,015 und Intervall ohne 0):

| Vergleich | Δ Makro-F1 | 95 %-Intervall | Folds besser | belastbar |
|---|---|---|---|---|
| A-FINAL vs. R0 | +0,029 | [0,019; 0,039] | 5/5 | ja |
| A-FINAL vs. Netz 128/64/128 | +0,020 | [0,010; 0,031] | 5/5 | ja |
| A-FINAL vs. TF-IDF 1–3 | +0,020 | [0,011; 0,030] | 5/5 | ja |
| A-FINAL vs. Naive Bayes | +0,042 | [0,029; 0,055] | 5/5 | ja |
| Netz 128/64/128 vs. Naive Bayes | +0,022 | [0,010; 0,033] | 4/5 | ja |
| Netz 128/64/128 vs. R0 | +0,009 | [0,000; 0,019] | 3/5 | nein |
| Netz 128/64 vs. 128/64/128 | +0,013 | [0,003; 0,023] | 4/5 | nein (Δ < 0,015) |
| w2v standardisiert vs. roh | +0,006 | [−0,004; 0,016] | 4/5 | nein |
| w2v standardisiert vs. Netz binär | −0,025 | [−0,035; −0,015] | 0/5 | schlechter |

Kein t-Test: Die Trainingsteile der Folds überlappen zu 75 %.

## 4. Was sich gegenüber früheren Aussagen ändert

- **Bestätigt:** A-FINAL bleibt das beste Modell, belastbar gegen alle anderen. Netze schlagen Naive Bayes. Word2Vec-Mittelwerte bleiben hinter binären Wortvektoren.
- **Relativiert:** Alle Werte sinken unter gruppierter Evaluation (A-FINAL: 0,353 Test-Zufallssplit, 0,235 gruppiert). Der Vorsprung des Netzes vor R0 ist nicht belastbar.
- **Korrigiert:** Die Standardisierung behebt den Kollaps bei alpha 1 (Part 8, Val 0,090 → 0,302), hebt das w2v-Netz gruppiert aber nicht belastbar über die rohe Variante mit kleinem alpha. Der Kollaps war eine Ursache, nicht die ganze Schwäche der Mittelwert-Repräsentation.
- **Bestätigt (TF-IDF):** TF-IDF 1–3-Gramme liegt belastbar 0,020 unter derselben Merkmalsmenge binär (A-FINAL).

## 5. Diagnosen (andere Aufgabe, nicht mit 7 Klassen vergleichbar)

- `cited` + `referred to` gemeinsam gewertet (dieselben Vorhersagen): alle Modelle etwa +0,02, Rangfolge unverändert. Die Schwäche ist nicht nur diese Verwechslung.
- Ohne `cited`, gruppiert (6 Klassen, Mehrheitsbaseline 0,083): A-FINAL 0,291, R0 0,237, NB 0,235.

## 6. Gruppierung

| Block | Gruppen | Restüberlappung ≥ 50 % | R0 | A-FINAL |
|---|---|---|---|---|
| 20 | 1 260 | 12,3 % | 0,217 | 0,264 |
| 100 | 253 | 5,1 % | 0,206 | 0,235 |
| 300 | 85 | 3,6 % | 0,205 | 0,229 |

Blöcke à 100 bleiben: Strengere Gruppen senken die Überlappung kaum weiter, die Werte bleiben stabil, die Rangfolge hält überall. Gruppiert wird nach dem **zitierenden** Urteil (angenähert über `case_id`).

## 7. Die zehn Leitfragen

1. **Forschungsfrage:** Lässt sich die Rolle einer Zitierung (7 Klassen) aus dem Gerichtstext automatisch bestimmen?
2. **Warum schwierig:** feine juristische Formulierungsunterschiede; `cited` dominiert (45 % in Train+Val); viele Texte zitieren mehrere Fälle mit verschiedenen Rollen.
3. **Was die Daten enthalten:** Text um eine Zitierung und das Label der Beziehung zu einem bestimmten zitierten Fall.
4. **Was fehlt:** eine Kennung des zitierenden Urteils und die Markierung, welcher Fall gemeint ist (Part 8: 1 011 der 1 014 entfernten Texte zitieren verschiedene Fälle).
5. **Sinnvoll:** Makro-F1 als Hauptmaß; LogReg mit binären Wort-N-Grammen.
6. **Korrigiert:** Zufallssplit als alleinige Grundlage; Erklärung des w2v-Kollapses allein über Regularisierung.
7. **Belastbar:** A-FINAL gegen alle; Netz binär gegen Naive Bayes.
8. **Unsicher:** Netz gegen R0; Netzgröße; Standardisierung gegen kleines alpha.
9. **Daten oder Modelle:** Ein großer Teil der früheren Werte stammte aus überlappenden Texten (Daten). Die verbleibende Schwäche betrifft vor allem seltene Rollen; ob Menschen sie trennen können, ist offen.
10. **Limitationen:** keine neue unabhängige Testmenge; Hyperparameter auf Val gewählt; Gruppierung nur angenähert; Netze mit einem Seed je Fold; menschliche Gegenprüfung nicht durchgeführt.

## 8. Abschlussübersicht

| Anforderung | Status | Umsetzung | Ergebnis | Limitation |
|---|---|---|---|---|
| Gruppierter Modellvergleich (A) | Neu implementiert und ausgeführt | Part 9 | Abschnitt 3 | Selektionsverzerrung |
| Nested CV (B) | Begründet verworfen | – | – | Aufwand |
| Fold-interne Vorverarbeitung | Neu implementiert und ausgeführt | `fit_predict`, Tests | Tests grün | – |
| Gruppierung, Datenqualität | Neu implementiert und ausgeführt | Abschnitt 6 | Blöcke à 100 bestätigt | Gruppen angenähert |
| Aufgabe A vs. B | Bereits vollständig erfüllt | Part 8 | – | – |
| Menschliche Gegenprüfung | Vorbereitet, menschliche Durchführung erforderlich | Leitfaden, Auswertung | – | Laien als Bewertende |
| `cited` entfernen/zusammenfassen | Neu implementiert und ausgeführt (Diagnose) | Abschnitt 5 | Rangfolge stabil | andere Aufgabe |
| w2v, TF-IDF, LDA | Neu implementiert und ausgeführt | Abschnitt 4, LDA-Demo | Abschnitt 4 | – |
| BERT | Bewusst als weiterführende Forschung eingeordnet | – | – | – |
| Interaktive Demos | Neu implementiert und ausgeführt | `results/demos/*.html`, offline | – | Vortragsrechner nicht getestet |
| Ethik-Lab | Offen, durch die Gruppe | – | – | Pflichtlücke |
