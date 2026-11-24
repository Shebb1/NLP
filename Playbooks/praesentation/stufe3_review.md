# Stufe 3: Review von `stufe2_slides.json`

Geprüft gegen `Praesentation_Playbook.md` (Abschnitt 0, 2, 3), `Docs/Gesamtuebersicht_Parts.md` und die Grafikdaten in `build_pptx.py` (`charts()`). Korrigierte Fassung: `stufe3_slides.json`. `build_pptx.py` wurde nicht ausgeführt und nicht geändert.

## Gesamturteil

Stufe 2 ist solide: 17 Folien, alle Zählgrenzen eingehalten, jede Zahl steht in der Gesamtübersicht (einzige Ausnahme: „Migration 0,60“ auf Folie 15, dort steht nur 0,604), die Zeitmarken laufen lückenlos von 0:00 bis 20:00 (Wechsel bei 6:30 und 13:15 wie im Playbook), jeder Part 2 bis 7 hat eine Grafik. Der Dreischritt Methode, Ergebnis, Entscheidung ist in jedem Part erkennbar (Part 7 erst nach der Korrektur), die Übergaben Rrecaj → Tahir-Sukumar (Folie 6/7) und Tahir-Sukumar → Dimitriadis (Folie 11/12) sind in den Notizen ausformuliert. Die Schwächen liegen nicht in falschen Zahlen, sondern darin, dass Zahlen auf der Folie nicht zur Grafik daneben passen (Folie 3, 4, 14, 15) und dass der rote Faden nur in den Notizen belegt war (Folie 8, 16). Beides ist in Stufe 3 behoben. Drei Punkte kann nur die Hauptsitzung lösen, weil sie Grafiken betreffen (siehe unten).

## Befunde

| Folie | Kategorie | Befund | Korrektur in `stufe3_slides.json` |
|---|---|---|---|
| 3 | Konsistenz | Stichpunkt nennt 176 und 7 064, G1 zeigt 17 920. 24 985 − 176 − 7 064 ergibt aber 17 745. Nur die Part-4-Zählung geht auf: 24 809 − 6 889 = 17 920 (Gesamtübersicht 10). | Stichpunkt und Notiz auf 6 889 Duplikate umgestellt, 24 809 in der Notiz. |
| 3 | Konsistenz | „Split … für alle Parts“ widerspricht Folie 6: Part 3 nutzt einen eigenen 80/20-Split auf 3 000 Texten. | „für Parts 4 bis 7“ (Gesamtübersicht 8, Zusammenhänge). |
| 4 | Konsistenz | Titel spricht vom Vokabular, G2 zeigt Tokens. Die Vokabularzahlen standen nur in der Notiz. | Titel „Die Pipeline reduziert 549 143 Tokens auf 217 185“; Vokabular 20 124 → 12 780 Typen als Stichpunkt. Kein „halbiert“ (wäre neu gerechnet). |
| 4 | Begriffe | „Wortformen“ und „Typen“ für dieselbe Größe. | Einheitlich „Typen“. |
| 6 | Design | Erster Stichpunkt wiederholt drei Balkenwerte aus G3. ∞ fehlt in G3 (nicht darstellbar) und braucht deshalb den Text. | Stichpunkt nennt nur ∞ und den Grund (15,4 % ungesehene Test-Bigramme). |
| 6 | Zusammenhang | Übergabe an Tahir-Sukumar ohne inhaltliche Brücke. | Übergabefrage: „Sagen die Wörter auch das Label vorher?“ |
| 7 | Konsistenz | 0,245 / 0,183 / 0,091 sind Val-Werte (G4-Achse), auf Folie 8 folgt Test 0,223. Ohne Kennzeichnung wirkt das wie ein Widerspruch. | „Val-Makro-F1“ in den Stichpunkten. |
| 7, 9, 12 | Begriffe | Schreibweise „1000“ neben „1 000“ (Folie 4). | Einheitlich „1 000“. |
| 8 | Zusammenhang | Der Part-4-Beleg für den roten Faden (Top-Wörter in allen Klassen fast gleich) stand nur in der Notiz, Folie 16 beruft sich aber darauf. | Stichpunkt „Top-Wörter in allen Klassen fast gleich: not, v, court“ ersetzt „Recall bei cited nur 0,42“ (bleibt in der Notiz). |
| 8, 11, 15 | Begriffe | „Mehrheitsklasse“, „Mehrheits-Accuracy“, „immer cited“ für dieselbe Vergleichsregel. G5 beschriftet sie mit „immer 'cited'“. | Auf Folien einheitlich „immer cited“ in Anführungszeichen (sonst liest sich der Titel von Folie 8 als „schlägt immer“), in der Notiz zu Folie 8 einmal als Mehrheitsklasse erklärt. |
| 2, 8, 13 | Begriffe | „Zitierart“ und „Zitierrolle“ gemischt, der rote Faden sagt „Zitierrolle“. „Thema“ ohne Bezug zu „Rechtsgebiet“. | Einheitlich „Zitierrolle“, auf Folie 2 eingeführt. Folie 13: „Embeddings erfassen das Rechtsgebiet, nicht die Zitierrolle“. |
| 9 | Konsistenz | G6 zeigt 0,278 und 0,300, die Notiz nennt den Vorsprung 0,023. Aus den gezeigten Werten ergibt sich 0,022. 0,023 steht so in der Gesamtübersicht (V8). | Zahl bleibt, Notiz sagt jetzt „weist das Notebook mit 0,023 aus“. Keine Rundungserklärung erfunden. Auf Nachfrage vorbereiten. |
| 10, 16 | Konsistenz | „Train 0,998, Test 0,41“ und „Test 0,38 bis 0,43“ sind Accuracies, stehen aber ohne Maß neben Makro-F1-Werten. Folie 16 ließ das „ca.“ der Quelle weg. | Maß „Accuracy“ ergänzt, „ca.“ ergänzt. |
| 11 | Konsistenz | „so groß wie Unterschiede“ ist stärker als die Quelle („ähnlich groß wie viele Unterschiede“, „ca.“). | Wortlaut der Quelle übernommen. |
| 11 | Zusammenhang | G5 zeigt schon den word2vec-Balken (0,259), die Übergabefrage „Liegt es an der Eingabe?“ ist damit auf der Folie beantwortet. | Notiz kündigt den Balken als Vorgriff an, Übergabefrage lautet „Warum hilft die dichtere Eingabe nicht?“. Grafik bleibt auf Folie 11 (Playbook Abschnitt 1). |
| 12 | Zusammenhang | Notiz begann mit „Die Frage: Hilft es, wenn …?“. Das passt nicht mehr zur neuen Übergabefrage von Folie 11 und zum Balken in G5. | Einstieg: „… und wir sehen, warum das nicht hilft.“ |
| 12, 13 | Begriffe | „Part-5-Netz“ neben „Lab-Netz“ (Folie 9 bis 11) und „Netz binär“ (G5). Part 5 hat zwei Netze, 0,277 gehört zum Lab-Netz 128/64/128. | Titel und Stichpunkte vergleichen jetzt die Eingaben (word2vec gegen Binärvektoren), Notizen sagen „Lab-Netz“. |
| 13 | Konsistenz | „Netze irren verschieden: 247 nur word2vec“ liest sich als Fehlerzahl. Laut Quelle löst nur word2vec diese 247 Beispiele. | „Richtig nur mit word2vec: 247, nur mit Binärvektoren: 351“. |
| 14 | Konsistenz | Titel nennt ein „Rauschband“, G8 wird aber ohne `band` gezeichnet. Der Stichpunkt wiederholte nur die Endpunkte der Kurve. | Stichpunkt trägt das Band als Zahl: „K = 15 bis 30: c_v nur +0,011, Rauschpegel 0,0226“ (Gesamtübersicht 7, V2 und V8). |
| 15 | Konsistenz | Folie nennt 0,66 und 0,60, G9 zeigt 0,662 und 0,604. „Migration 0,60“ steht so nicht in der Gesamtübersicht. G9 zeigt nur 10 der 15 Topics. | 0,662 und 0,604; Notiz sagt „zehn der 15 Topics“. |
| 15 | Zusammenhang | Part 7 endete ohne Entscheidung (Dreischritt). | Notiz: „LDA zum Erkunden, nicht zur Vorhersage der Zitierrolle“ (Gesamtübersicht 8, Empfehlungen). |
| 16 | Zusammenhang | Titel ist der rote Faden, die Stichpunkte belegten ihn nicht (nur F1, Accuracy, Überanpassung). | Erster Stichpunkt: „Beleg: fast gleiche Top-Wörter, Kosinus über 0,99, NMI 0,007“. Bester Makro-F1 und Accuracy-Hinweis in einem Stichpunkt zusammengezogen. |

Unverändert: Folien 1, 5 und 17, alle Sprecher, Grafikzuordnungen und Zeitmarken.

## Offen für die Hauptsitzung (in der JSON nicht lösbar)

1. **G8 ohne Rauschband.** In `build_pptx.py` wird G8 ohne `band` aufgerufen. Wenn das Band sichtbar sein soll, muss die Grafik geändert werden. Achtung: `line()` legt das Band um den ersten Wert (K=2), das passt für G8 nicht. Wo das Band genau liegt, steht im Part-7-Notebook bzw. in `results/part7_decisions.json`; die Gesamtübersicht nennt nur „Rauschband K=15–30“ und den Pegel 0,0226.
2. **Ergebnisfolien 8, 10 und 13 haben keine Grafik.** Das verletzt „Ergebnisfolien sind Grafik-zuerst“ aus Abschnitt 2. Der Grafikkatalog hat dafür keine passende ID. Jeder Part hat trotzdem eine Grafik (P4 auf Folie 7, P5 auf Folie 9, P6 auf Folie 12). Bei der Sichtprüfung beachten: Diese Folien nutzen bei 22 pt nur das obere Drittel.
3. **Folie 9, 0,023 gegen 0,022.** Im Notebook nachsehen, ob 0,023 aus ungerundeten Werten stammt, dann kann die Notiz das sagen.
4. **Vortragsdauer.** Die Notizen haben 82 bis 98 Wörter für Abschnitte von 60 bis 90 Sekunden (Folie 17: 64 Wörter). Das liegt in der Vorgabe von 60 bis 120 Wörtern, vorgelesen sind es aber eher 12 bis 13 Minuten. Die restliche Zeit füllt das freie Erklären der Grafiken. Risiko ist Unterlänge, nicht Überziehen.

## Zählung `stufe3_slides.json` (Wörter wie in `check()`, getrennt an Leerzeichen)

| Folie | Grafik | Titel | Stichpunkte (Wörter je Punkt) | Summe | Notiz |
|---|---|---|---|---|---|
| 1 | – | 7 | 4, 3, 8, 1 | 16 | 82 |
| 2 | – | 9 | 5, 8, 9, 7 | 29 | 93 |
| 3 | G1 | 8 | 7, 7, 9 | 23 | 88 |
| 4 | G2 | 9 | 8, 7, 7 | 22 | 87 |
| 5 | – | 7 | 10, 10, 8, 7 | 35 | 83 |
| 6 | G3 | 7 | 8, 6, 7 | 21 | 93 |
| 7 | G4 | 9 | 10, 8, 5 | 23 | 88 |
| 8 | – | 8 | 7, 7, 7, 9 | 30 | 97 |
| 9 | G6 | 6 | 9, 4, 8 | 21 | 93 |
| 10 | – | 9 | 7, 9, 12 | 28 | 87 |
| 11 | G5 | 11 | 6, 7, 10 | 23 | 88 |
| 12 | G7 | 8 | 9, 10, 6 | 25 | 90 |
| 13 | – | 8 | 8, 9, 6, 7 | 30 | 86 |
| 14 | G8 | 9 | 8, 9, 10 | 27 | 96 |
| 15 | G9 | 5 | 8, 8, 7 | 23 | 98 |
| 16 | – | 9 | 9, 7, 12, 7 | 35 | 82 |
| 17 | – | 8 | 5, 9 | 14 | 64 |

Alle Grenzen eingehalten: Titel höchstens 12 Wörter, höchstens 4 Stichpunkte mit je höchstens 12 Wörtern, höchstens 45 Wörter je Folie, Grafikfolien höchstens 3 Stichpunkte und 30 Wörter. Zeitmarken lückenlos von 0:00 bis 20:00, danach Fragen bis 30:00. Jede Zahl der korrigierten Fassung kommt in der Gesamtübersicht vor (maschinell geprüft, Leerzeichen normalisiert).
