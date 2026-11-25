# Playbook: Nächtliche Gesamtüberarbeitung (Branch `Überarbeitung`)

Stand: 2026-11-24, Basis `origin/master` @ 1ec3cad (PR 14 bis 17 gemergt).
Start erst, wenn der User im Thread **"go"** schreibt.

## 0. Harte Regeln (gelten für jeden Schritt)

1. Gearbeitet wird **nur** auf dem Branch `Überarbeitung`. Kein PR nach master, kein Merge, kein Push auf andere Branches.
2. Daten: ausschließlich `data/legal-text-classification` (Spalten `case_text`, `case_outcome`). Folienbeispiele sind nie Daten.
3. Inhaltliche Grundlage: nur Aufgaben, Informationen und Konzepte der Professorin (Foliensätze/Lab-Aufgaben der Parts). Was nicht aus den Folien kommt, wird entfernt oder als „eigene Ergänzung, begründet durch Ergebnis X“ markiert.
4. Notebooks laufen mit dem conda-PATH-Fix gegen den MKL-Absturz und der Daten-Junction. Kein `gh`.
5. Ein Commit pro abgeschlossenem Schritt, Push nach jedem Part (`git push -u origin Überarbeitung`).
6. Rollen-Reihenfolge je Schritt (Vorgabe User): erst **Sonnet 5.5** führt aus, dann **Opus 5.5** überarbeitet, zum Schluss **Fable 5.2** (`claude-fable-5-2`) prüft und ergänzt. Fable plant das Phase-2-Playbook; dort gilt dieselbe Reihenfolge. Kein Schritt gilt als fertig ohne Fable-Freigabe.
7. Entscheidungen hat der User delegiert: eigene Tests fahren, nach Ergebnissen entscheiden, Begründung in `results/files/partX_decisions.json` und im Doc festhalten.

## 1. Ausgangslage (Inventar)

| Part | Notebook | Doc | Entscheidungsdatei |
|---|---|---|---|
| 2 Data loading & Preprocessing | `results/Part2_Data_loading_Preprocessing.ipynb` | `Docs/Ue1_Erklaerung_DataLoadUndPreprosessing.md` | – |
| 3 Language Models | `results/Ngram_Perplexitaet.ipynb` | (nur Playbook + Gesamtübersicht) | – |
| 4 Naive Bayes | `results/Part4_Classification_NaiveBayes.ipynb` | `Docs/Ue4_…NaiveBayes.md` | – |
| 5 Neural Networks | `results/Part5_…NeuralNetworks.ipynb` (+ `Part5_Vorabpruefung`) | `Docs/Ue5_…` | `part5_decisions.json` |
| 6 Representations | `results/Part6_Representations.ipynb` (+ Vorabprüfung) | `Docs/Ue6_…` | `part6_decisions.json` |
| 7 Topic Modeling | `results/Part7_TopicModeling.ipynb` (+ Vorabprüfung) | `Docs/Ue7_…` | `part7_decisions.json` |

Gemeinsamer Code: `nlp_utils/` (loading, preprocessing, classification, embeddings, topics) mit Tests in `tests/`.
Gesamtdokumente: `Docs/Gesamtuebersicht_Parts.md`, `results/Abschlusspraesentation_1F.pptx` (17 Folien, 20 min, 3 Vortragende, gebaut von `Playbooks/praesentation/build_pptx.py`), `Docs/Pruefungsfragen_Praesentation.md`.

**Quelle Folien (vom User genannt):** `C:\Users\Shebb\OneDrive\Shazaib\Hochschule München\07 - WS2627\NLP - Natural Language Processing`. Je Part: Vorlesung, `_Lab.pdf` (Aufgaben) und `_Summary.pdf`. Zuordnung: 01 Intro/Preproc → Part 2, 02 Language modeling → Part 3, 03 NB → Part 4, 04 NN → Part 5, 05 Representations → Part 6, 06 Topic Modeling → Part 7. Nur lesen, nie ins Repo kopieren.

## 2. Abhängigkeitskette der Parts

```
Part 2 (Laden, Split, Preprocessing-Varianten)
  └─> Part 3 (n-Gramm-LM, Perplexität auf demselben Split/Preprocessing)
  └─> Part 4 (NB-Baseline auf Part-2-Preprocessing; Preprocessing-Wahl aus Part 2/3)
        └─> Part 5 (NN vergleicht sich mit NB-Baseline aus Part 4)
              └─> Part 6 (Repräsentationen: Embeddings als Features, Vergleich mit Part 4/5)
                    └─> Part 7 (Topics auf Part-2-Korpus; Topics in Bezug zu den Klassen)
```

Pflicht-Übergaben (als Dateien unter `results/files/` persistiert, vom Folge-Notebook eingelesen, nicht hartkodiert):
- Part 2 → alle: fester Split (Seed, Indizes) und gewählte Preprocessing-Pipeline (`part2_decisions.json`, neu).
- Part 3 → 4: Erkenntnis zu Vokabular/OOV und n-Gramm-Ordnung (`part3_decisions.json`, neu).
- Part 4 → 5/6: Baseline-Metriken (Macro-F1, Accuracy, Konfusionsmatrix) (`part4_decisions.json`, neu).
- Part 5 → 6: bestes NN-Setup und Metriken (vorhanden, prüfen).
- Part 6 → 7: beste Repräsentation (vorhanden, prüfen).

Die Arbeit folgt strikt dieser Kette. Ändert sich ein früherer Part, werden alle späteren neu ausgeführt.

## 3. Phase 1: Prüfen (nichts ändern)

### P1.0 Quellen sichern (Opus, ca. 15 min)
Folien suchen (siehe oben), Lab-Aufgaben je Part als Liste „Aufgabe → geforderter Output“ in `Playbooks/ueberarbeitung/aufgaben_je_part.md` schreiben. Commit.

### P1.1 Prüfplan (Opus, ca. 15 min)
Prüfkatalog je Part mit drei Ebenen, jede Prüfung mit konkretem Kriterium:
- **E1 Quelle & Daten:** Nur legal-text-classification geladen? Folienbeispiele als Daten? Methoden/Begriffe aus den Folien belegt? Fremdmethoden ohne Begründung?
- **E2 Aufgabenerfüllung & Aufbau:** Jede Lab-Aufgabe hat einen sichtbaren Output im Notebook? Notebook läuft fehlerfrei von oben nach unten? Nutzt Ergebnisse des Vorgänger-Parts (Datei gelesen, nicht hartkodiert)? Zahlen im Notebook = Zahlen in der Entscheidungsdatei?
- **E3 Docs:** Pro Aufgabe: Aufgabe → Lösungsmöglichkeiten (aus Vorlesung) → Bedeutung → gewählte Lösung mit Notebook-Zahl. Zahlen stimmen mit Notebook überein? Verständlich ohne Vorwissen?

### P1.2 Prüfung ausführen (Sonnet, 6 Subagenten parallel, je Part einer, ca. 30 min)
Jeder Subagent liest Notebook (inkl. Outputs), Doc, Entscheidungsdatei und relevante `nlp_utils`-Module und füllt den Katalog. Ausgabe: `Playbooks/ueberarbeitung/pruefbericht_partX.md` mit Tabelle `Ebene | Befund | Fundstelle (Datei:Zelle/Zeile) | Schwere (kritisch/mittel/gering) | Abhängigkeit (betrifft Part …)`.
Ein siebter Subagent prüft Gesamtübersicht, Präsentation (Folientexte via python-pptx) und Prüfungsfragen.

### P1.3 Gegenprüfung (Fable, ca. 20 min)
Fable prüft jede kritische und Stichproben der übrigen Fundstellen nach (stimmt die Fundstelle? fehlt etwas?), ergänzt übersehene Befunde, korrigiert Schweregrade. Ergebnis: `Playbooks/ueberarbeitung/Pruefbericht_Gesamt.md`, gegliedert je Ebene und Part, plus Abhängigkeitsmatrix. Commit + Push.

**Prüfpunkt A:** Ohne Gesamtbericht kein Phase-2-Start.

## 4. Phase 2: Überarbeiten

### P2.0 Phase-2-Playbook (Fable, ca. 20 min)
Fable formuliert aus dem Gesamtbericht `Playbooks/ueberarbeitung/Phase2_Playbook.md`: je Part die konkreten Änderungen (Zelle, was, warum, Folienbezug), Tests, Akzeptanzkriterien, geschätzte Laufzeit. Abarbeitung nach demselben Schema: Opus plant, Sonnet führt aus, Fable prüft gegen. Grundsatz: minimale Änderung, die das Kriterium erfüllt; vorhandene `nlp_utils` wiederverwenden.

### P2.1 bis P2.6 Notebooks, je Part in Kettenreihenfolge (2 → 3 → 4 → 5 → 6 → 7)
Je Part:
1. Sonnet ändert Notebook (und ggf. `nlp_utils` + Test).
2. `pytest tests/` grün.
3. Notebook komplett neu ausführen (`jupyter nbconvert --to notebook --execute --inplace`, Timeout passend), Outputs gespeichert.
4. Entscheidungsdatei `results/files/partX_decisions.json` schreiben/aktualisieren (Zahlen aus dem Lauf, Begründung).
5. Fable prüft: alle Lab-Outputs vorhanden, Vorgänger-Ergebnisse eingelesen, nur eigene Daten, Zahlen konsistent.
6. Commit `Überarbeitung Part X: …` + Push.

**Prüfpunkt B je Part:** Fable-Freigabe. Ohne Freigabe kein Start des nächsten Parts.

### P2.7 Docs (nach allen Notebooks)
Je `Docs/UeX_…` (Part 3 bekommt `Docs/Ue3_Erklaerung_LanguageModels.md`, falls der Bericht es fordert): Schema **Aufgabe → Lösungsmöglichkeiten (Vorlesung) → Bedeutung → unsere Wahl + Zahl aus Notebook**. Fachliche Tiefe des Moduls, einfache Sprache. Danach `Docs/Gesamtuebersicht_Parts.md` mit Abhängigkeitskette und finalen Zahlen. Fable prüft jede Zahl gegen die Entscheidungsdateien.

### P2.8 Präsentation und Prüfungsfragen
`Playbooks/praesentation/stufe3_slides.json` und Grafiken (G1–G10) an neue Zahlen anpassen, `build_pptx.py` neu laufen lassen. Rahmen bleibt: 17 Folien, 20 min, 3 Vortragende, Sprechernotizen. Danach `Docs/Pruefungsfragen_Praesentation.md` anpassen. Fable prüft Folienzahlen gegen Docs.

**Prüfpunkt C:** Konsistenzlauf: ein Skript sammelt alle Kennzahlen aus `results/files/*_decisions.json` und sucht sie in Docs, Gesamtübersicht, PPTX-Text und Prüfungsfragen. Jede Abweichung wird behoben.

## 5. Lange Trainingsläufe

- Vor jedem Volllauf ein Kurzlauf (Teilstichprobe, z. B. 10 %) als Rauchtest.
- Läufe über 10 min im Hintergrund starten, Log in `Playbooks/ueberarbeitung/logs/`, nicht pollen, auf Abschluss warten.
- Zeitbudget je Part: 90 min. Bei Überschreitung Hyperparameter-Raster verkleinern (mit Begründung im Decisions-File), keine Aufgaben streichen.
- Seeds fest (aus Part 2), damit Läufe reproduzierbar sind.
- Modelle/Checkpoints nach `models/` (nicht ins Git).

## 6. Abbruch- und Rollback-Regeln

- Notebook bricht zweimal am selben Fehler ab: Ursache im Log festhalten, Notebook auf letzten Commit zurücksetzen (`git restore`), Part als „offen“ markieren, mit dem nächsten **unabhängigen** Schritt weitermachen. Abhängige Parts warten.
- Ergebnis eines Parts wird deutlich schlechter als vorher (z. B. Macro-F1 mehr als 3 Punkte unter altem Wert) ohne fachlichen Grund: alte Variante behalten, neue als Vergleich dokumentieren.
- Fable verweigert die Freigabe zweimal: Part zurück auf Stand vor Phase 2, Befund in den Abschlussbericht.
- Nie: Force-Push, Änderungen an master, Änderungen an `data/`.
- master bleibt unberührt; jeder Commit auf `Überarbeitung` ist ein Rücksprungpunkt.

## 7. Abschlussbericht am Morgen

`Playbooks/ueberarbeitung/Abschlussbericht.md` und Kurzfassung im Thread:
1. Was fertig ist (je Part: Status, alte vs. neue Kennzahlen).
2. Getroffene Entscheidungen mit Begründung (Verweis auf Decisions-Files).
3. Offene Punkte und was der User tun muss.
4. Commit-Liste des Branches.
5. Hinweis: nichts in master; alles auf Branch `Überarbeitung`.

## 8. Zeitplan (Schätzung)

| Block | Dauer |
|---|---|
| Phase 1 (P1.0–P1.3) | ca. 1,5 h |
| P2.0 | 20 min |
| Notebooks Part 2–7 | 4 bis 7 h (Part 5/6 dominieren) |
| Docs + Gesamtübersicht | 1,5 h |
| Präsentation + Prüfungsfragen + Konsistenzlauf | 1 h |
| Abschlussbericht | 15 min |
| **Summe** | **ca. 9 bis 11 h** |
