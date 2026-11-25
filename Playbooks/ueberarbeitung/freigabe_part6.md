FREIGABE: ja

# Schlussprüfung Part 6 (Fable, nach Sonnet und Opus)

Geprüft: `results/Part6_Representations.ipynb` (26 Zellen, Stand Commit d14ff55), `results/files/part6_decisions.json`, `results/Part6_Vorabpruefung.ipynb` (nur Diff), Lab-Folie *Tasks for today* (`6-Representations_Lab.pdf`, gelesen), Akzeptanzkriterien S5 aus `Phase2_Playbook.md`.

Am Notebook wurde in der Schlussprüfung nichts geändert, deshalb kein Neulauf. Maßgeblich ist der vollständige Lauf von Opus (`logs/S5_part6_ueberarbeitung.log`, `EXIT 0`).

## Prüfpunkte

| Punkt | Ergebnis | Beleg |
|---|---|---|
| Notebook lief fehlerfrei | ja | `execution_count` 1 bis 13 lückenlos, 0 Error-Outputs, keine Code-Zelle ohne Output, Log endet mit `EXIT 0` |
| Lab-Aufgabe 1 (gensim, Doku) | sichtbar | Z2/Z3: gensim 4.4.0, `api.info` (3 000 000 Einträge) |
| Lab-Aufgabe 2 (Embedding laden, `similarity`, `most_similar`, Diskussion) | sichtbar | Z5 bis Z8 mit Tabellen und Listen, Auswertung Z9 |
| Lab-Aufgabe 3 (Part-5-Netz mit word2vec, Eingabedimension, Mittelwert) | sichtbar | Z10 bis Z13: 1000 → 300 Eingaben, 145 607 → 56 007 Parameter, 5 Seeds |
| Lab-Aufgabe 4 (Vergleich, Beispiele von Hand, Diskussion) | sichtbar | Z15/Z16 (Tabelle, F1 je Klasse, Confusion-Matrizen), Z19/Z20 (6 Beispiele, 2 im Einzelnen), Z22 bis Z24 |
| Vorgänger-Ergebnisse aus Datei | ja | Z1 liest `part2/4/5_decisions.json`; Z15 nimmt `P5["results"]["test_mean_5seeds"]`, `assert` gegen `P5["results"]["test_seed42"]` (±0,005) und `P4["test"]` (±1e-4); beide Asserts liefen durch |
| Akzeptanz 1: keine Literale | ja | `grep "0\.4058\|0\.2773"` im Notebook leer |
| Akzeptanz 2: Kennzahlen ±0,005 | ja | Test 5 Seeds 0,3834 / 0,2587; 247 / 351; 56 007 |
| Akzeptanz 3: Hypothese | ja | Z24: „*Hypothese* (Part 7 prüft sie …)“, Einschränkung Tuning genannt |
| Akzeptanz 4: JSON | ja | alle alten Schlüssel identisch zu `origin/master`, neu nur `results`; strenges JSON |
| Akzeptanz 5: Execution, vier Aufgaben | ja | siehe oben |
| Nur eigene Daten | ja | alle Wörter in Aufgabe 2 werden aus dem Train-Set berechnet (häufigste Wörter, Singular/Plural-Paare, OOV, Klassennamen); Beispiele in Z19 aus dem Test-Set; keine Folienbeispiele als Daten |
| Zahlen Notebook = JSON | ja | Z25 druckt `results` aus der Datei; Werte stimmen mit Z11 (56 007), Z12 (Mittel/Std), Z15 (Seed 42, Train-Accuracy 0,970), Z16 (247/351), Z22 (0,9947 bis 0,9995; 0,869 / 0,867) überein |
| Zahlen im Markdown = Outputs | ja | Z9, Z13, Z17, Z20, Z23, Z24 einzeln gegen die Outputs gelesen, keine Abweichung; „Median 127 (Vorab V4)“ steht so im Vorab-Notebook (Quelle B) |
| Gesperrte Dateien | unverändert | Commit d14ff55 berührt weder `nlp_utils` noch `Part6_Vorabpruefung.ipynb`; `pytest` 21 von 21 grün |

## Hinweise (kein Freigabe-Hindernis)

- Die Foliennummern im Text (61, 68, 71 bis 73, 75, 77 u. a.) konnte ich nicht an der Vorlesungs-PDF nachlesen (kein PDF-Werkzeug für die 4-MB-Datei in dieser Umgebung). Abgeglichen habe ich nur gegen andere Projektdateien: 71 bis 73 stehen so in `pruefbericht_part6.md` und `Pruefbericht_Gesamt.md`, 75 und 77 nur in `Phase2_Playbook.md`; 61 und 68 sind ungeprüft. Selbst gelesen habe ich nur die Lab-Folie. Offen für eine Sichtprüfung an der PDF.
- Aufgabe 3 „Modell aus Part 5 wiederverwenden“: `hidden_layer_sizes`, `activation`, `learning_rate_init` und `max_iter` sind in `part6_decisions.json` und `part5_decisions.json` gleich ([128, 64, 128], relu, 0,001, 200). Nur alpha weicht ab (0,0001 statt 1,0), begründet im Vorab-Notebook (V5/V6) und in Z24 genannt.
- Z24 formuliert „Die Klasse eines Zitats hängt an der Rolle des zitierten Urteils, nicht am Thema des Textes“ als Aussage direkt vor der markierten Hypothese. Das ist die Definition der Klassen im Datensatz und keine Messung; die eigentliche Deutung (Mittelwert erfasst das Thema) ist als Hypothese gekennzeichnet.
- Z1 druckt `DEC` ohne `results`, weil die Datei zu Beginn dieses Laufs den Schlüssel noch nicht hatte. Bei einem weiteren Lauf wäre der Ausdruck länger, die Zahlen blieben gleich.
- Seed 42 (Vergleich auf Einzelbeispielen) gehört nicht zu den fünf Seeds 0 bis 4 der Mittelwerte. Das Notebook weist beide Zeilen getrennt aus.
