# Playbook: Abschlusspräsentation NLP, Gruppe 1F (Legal Text)

Termin: 9.12., Block 15:15 bis 16:45. Vorgabe: ca. 20 min Vortrag (3 Vortragende, je ca. 6 bis 7 min) plus ca. 10 min Fragen, Diskussion, Umbau.
Gruppe: Rrecaj, Tahir-Sukumar, Dimitriadis. Datensatz: Kaggle *legal-text-classification* (`case_text`, `case_outcome`).

Lieferungen:
- `results/Abschlusspraesentation_1F.pptx` (Folien, Grafiken, Sprechernotizen)
- `Docs/Pruefungsfragen_Praesentation.md` (10 Fragen mit Musterantwort und Folienverweis)
- Arbeitsstände der drei Stufen in `playbooks/praesentation/`

## 0. Regeln (gelten in allen Stufen)

1. **Nur Zahlen aus dem Repo.** Zahlenquelle ist `Docs/Gesamtuebersicht_Parts.md` (fasst Docs, Playbooks, Decisions-JSON und Notebook-Ausgaben zusammen). Jede Zahl auf einer Folie muss dort stehen. Nichts neu rechnen außer Differenzen, die dort schon genannt sind.
2. **Folienbeispiele aus der Vorlesung nur als Erklärhilfe**, nie als Daten oder Ergebnis.
3. **Keine bestehenden Dateien ändern**, nur neue anlegen.
4. **Lücken offen benennen** (z. B. Part 3 ohne Folienbezug, Part 7 auf Val statt Test).

## 1. Gliederung (Entscheidung und Begründung)

Pro Part derselbe Dreischritt **Methode → Ergebnis → Entscheidung**. Begründung: Die Professorin kann die Parts so schnell vergleichen, und unsere Notebooks sind genauso aufgebaut (Prüfungen V1 bis Vn, dann Entscheidung). Roter Faden über alle Parts: *Die Wörter tragen das Rechtsgebiet, nicht die Zitierrolle.*

| # | Folie | Vortrag | Zeit (relativ) |
|---|---|---|---|
| 1 | Titel, Gruppe, Agenda | Rrecaj | 0:00 |
| 2 | Motivation und Aufgabe | Rrecaj | |
| 3 | Datensatz: Bereinigung 24 985 → 16 906 | Rrecaj | |
| 4 | Part 2: Preprocessing-Pipeline | Rrecaj | |
| 5 | Part 2: Reihenfolge zählt | Rrecaj | |
| 6 | Part 3: Sprachmodelle, Perplexität | Rrecaj | bis 6:30 |
| 7 | Part 4: Naive Bayes, Methode | Tahir-Sukumar | 6:30 |
| 8 | Part 4: Ergebnis (Accuracy gegen Makro-F1) | Tahir-Sukumar | |
| 9 | Part 5: Neuronales Netz, Methode und Rauschregel | Tahir-Sukumar | |
| 10 | Part 5: Ergebnis und Überanpassung | Tahir-Sukumar | |
| 11 | Zwischenstand: Vergleich der Klassifikatoren | Tahir-Sukumar | bis 13:15 |
| 12 | Part 6: word2vec als Eingabe | Dimitriadis | 13:15 |
| 13 | Part 6: Ergebnis und Analyse | Dimitriadis | |
| 14 | Part 7: LDA, Wahl von K | Dimitriadis | |
| 15 | Part 7: Topics gegen Klassen | Dimitriadis | |
| 16 | Gesamtfazit und Lessons learned | Dimitriadis | bis 20:00 |
| 17 | Fragen | alle | 20:00 bis 30:00 |

Aufteilung: Jede Person ca. 6,5 min mit 5 bis 6 Folien. Die Zuordnung der Personen ist ein Vorschlag; sie steht nur in Fußzeile und Notizen und kann ohne Umbau getauscht werden. Der genaue Startzeitpunkt im Block 15:15 bis 16:45 steht im Terminplan; die Zeiten oben sind relativ zum eigenen Start.

## 2. Design-Regeln (Prüfmaßstab für Stufe 3)

Entscheidung: schlicht, hoher Kontrast, eine Akzentfarbe. Begründung: Beamer im Hörsaal, Zahlen müssen aus der letzten Reihe lesbar sein.

- 16:9, weißer Hintergrund, Akzent Dunkelblau `#1F3A5F`, Orange `#D9822B` nur für *unsere Entscheidung / unser gewähltes Modell*.
- **Titel = Kernaussage** als Satz, max. 12 Wörter.
- **Max. 4 Stichpunkte pro Folie, max. 12 Wörter pro Stichpunkt, max. 45 Wörter pro Folie** (ohne Titel, Quelle, Grafik).
- Schrift: Titel ≥ 28 pt, Text ≥ 18 pt, Grafikbeschriftung ≥ 12 pt.
- **Jeder Part hat mindestens eine Grafik** aus echten Ergebnissen. Ergebnisfolien sind Grafik-zuerst (Grafik ≥ halbe Folie).
- Jede Folie hat eine Quellzeile und eine Sprechernotiz (ca. 60 bis 120 Wörter).
- Nicht erlaubt: Tabellen größer als 5 × 4, Code auf Folien, Folienbeispiele als Daten.

## 3. Grafikkatalog (alle Zahlen aus der Gesamtübersicht)

| ID | Inhalt | Abschnitt Gesamtübersicht |
|---|---|---|
| G1 | Bereinigung 24 985 → 17 920 → 16 906 | 2, 4 (P2), 10 |
| G2 | Tokens nach jedem Preprocessing-Schritt (1 000 Texte) | 2 (B2) |
| G3 | Perplexität der Sprachmodelle | 3 |
| G4 | Part 4: Makro-F1 je nach Log/Produkt und Glättung (P8, P9) | 4 |
| G5 | Accuracy und Makro-F1 aller Klassifikatoren auf Test | 8 |
| G6 | Part 5: alpha gegen Val-Makro-F1 | 5 (V8) |
| G7 | Part 6: alpha gegen Val-Makro-F1 (Standard kollabiert) | 6 (V6) |
| G8 | Part 7: c_v über K, gewählt K = 15 | 7 (V8) |
| G9 | Part 7: Topics nach c_v | 7 |

Erzeugt mit matplotlib in `playbooks/praesentation/build_pptx.py`, jede Zahl dort mit Fundstelle kommentiert.

## 4. Drei Stufen

### Stufe 1: Entwurf (Sonnet 5.5)
Drei Sonnet-Subagenten parallel, einer pro Vortragsblock (Folien 1 bis 6, 7 bis 11, 12 bis 17). So entwirft Sonnet jeden Part 2 bis 7, und jede Person bekommt einen zusammenhängenden Block.
Eingabe: dieses Playbook, `Docs/Gesamtuebersicht_Parts.md`, die passenden `Docs/Ue*.md`.
Ausgabe: `playbooks/praesentation/stufe1_block{A,B,C}.md`, pro Folie Titel, Stichpunkte, Grafik-ID, Sprechernotiz, Quelle.

### Stufe 2: Überarbeitung (Opus 5.5)
Ein Opus-Subagent liest die drei Entwürfe und die Gesamtübersicht, prüft jede Zahl gegen die Quelle, vereinheitlicht Begriffe und Übergänge zwischen den Vortragenden, kürzt auf die Design-Regeln.
Ausgabe: `playbooks/praesentation/stufe2_slides.json`, je Folie `{"nr","speaker","title","bullets":[],"chart":"G?"|null,"notes","source"}`.

### Stufe 3: Review (Fable, claude-fable-5-2)
Ein Fable-Subagent prüft `stufe2_slides.json` gegen Abschnitt 0 und 2: Konsistenz (gleiche Zahlen und Begriffe überall), Zusammenhang (roter Faden, Übergänge), Design (Zählung Stichpunkte/Wörter, Grafik je Part, Überladung).
Ausgabe: `stufe3_review.md` (Befunde) und korrigierte `stufe3_slides.json`.

### Danach (Hauptsitzung)
1. `build_pptx.py` baut aus `stufe3_slides.json` Grafiken und PPTX und prüft die Wortgrenzen automatisch.
2. Rendern über PowerPoint (PNG-Export), Sichtprüfung jeder Folie auf Überlauf, Lesbarkeit, Überladung.
3. `Docs/Pruefungsfragen_Praesentation.md`: 10 Fragen, leicht → schwer, mit Musterantwort und Verweis auf Folie und Part.

Das Ausführungsprotokoll steht in `playbooks/praesentation/protokoll.md`.
