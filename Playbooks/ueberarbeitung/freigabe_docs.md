FREIGABE: ja

# Schlussprüfung Docs, Gesamtübersicht, Präsentation, Prüfungsfragen (Fable, nach Sonnet und Opus)

Geprüft: `Docs/Ue1`, `Ue3` bis `Ue7`, `Docs/Gesamtuebersicht_Parts.md`, `Docs/Pruefungsfragen_Praesentation.md`, `Playbooks/praesentation/stufe3_slides.json`, `build_pptx.py` (`charts()`), `results/Abschlusspraesentation_1F.pptx`, G2 und G3 als Bild, `check_zahlen.py`, `logs/S12_ausnahmen.md`. Maßstab: Akzeptanzkriterien S8 bis S12 aus `Phase2_Playbook.md`. Alle sechs Docs, die Gesamtübersicht, die Fragen und alle 17 Folien mit Notizen sind ganz gelesen. Notebooks, `nlp_utils`, `data/` und master sind unberührt.

Ausgangsstand war der gepushte Commit 7607260 („WIP: Pause“, drei kleine Doc-Änderungen von Opus), nicht e039335.

## Korrekturen in der Schlussprüfung

| Stelle | Vorher | Nachher | Grund |
|---|---|---|---|
| Ue4 Aufgabe 2; Gesamtübersicht §4 (A2, P5) | pro Klasse 0,241 | 0,240 | Part 4 Zelle 18 schreibt 0,240 (JSON 0,2405). Der Hinweis stand schon in `freigabe_part4.md` und war offen geblieben. `check_zahlen.py` findet solche Fälle nicht |
| Ue4 Aufgabe 3 (P6) | „Vorlesung 46“ | „Vorlesung Folie 46“ | Tippfehler, gemeint ist Folie 46 (OOV verwerfen) |
| Folien 4, 5 (Quellzeile); Frage 4 | „Vorlesung 1“ | „Vorlesung 2“ | Die Folien 74 bis 78 gehören zu Teil 2 (Preprocessing) von `12-IntroductionPreproc.pdf` |
| Folie 6 (Quellzeile); Fragen 5 und 11; Ue3-Kopf; Gesamtübersicht §3 | „Vorlesung 2“ bzw. Ordnername `02 - Language modeling` | „Vorlesung 3“ bzw. *3. Language Modeling* | Alle anderen Parts zählen nach Titelfolie und Dateiname (4 bis 7). Language Modeling ist dort Nummer 3, nur der Ordner heißt 02. Wer „Vorlesung 2, Folie 47“ nachschlägt, landet sonst im falschen Foliensatz |
| Gesamtübersicht Kopf; Prüfungsfragen Kopf | – | Zuordnung „Vorlesung n“ ↔ PDF | macht die Zählweise einmal ausdrücklich |
| Gesamtübersicht Kopf | „als Stichprobe … nachgeschlagen (Part 2, 4, 5, 6, 7)“ | Umfang der Prüfung und Verweis auf diese Datei | Der Satz stand schon im WIP-Commit; belegt ist er erst durch die Liste unten |
| Ue7 Aufgabe 3; Frage 10 | deutscher Satz in Anführungszeichen mit „Folie 85“ | Wortlaut der Folie („What makes a topic (model) good?“) plus eigene Aussage | Das Zitat stand so nicht auf der Folie |

PPTX mit dem System-Python neu gebaut (im nlp-Env fehlt `pptx`). Geändert haben sich nur drei Quellzeilen, die Grafiken sind bytegleich.

## Vorlesungsfolien nachgeschlagen (Text der PDFs, `pdftotext`)

Die PDFs haben eine Textebene. Nachgeschlagen wurde jede einzeln genannte Folie, bei Bereichen Anfang, Ende und Stichproben. Wo ein Doc eine bestimmte Aussage an eine Folie hängt, ist der ganze Folientext gelesen (Laplace-Formel 47, „common to use log“ 53, Makro/Mikro 62, „Is this a good model?“ 66, die vier Abhilfen auf 60, „all imports and setup at the top“ Lab 9). Folie 68 von `6-Representations` hat als Text nur „Embeddings are static“; als Bild zeigt sie einen `KeyError` für ein unbekanntes Wort, der OOV-Bezug stimmt also. `freigabe_part6.md` hatte diese Foliennummern noch nicht an der PDF prüfen können, das ist hiermit nachgeholt. Keine Abweichung.

- `12-IntroductionPreproc`: 62, 73 bis 78, 91. Lab: 2, 9, 16, 17. `2-Preprocessing_Summary`: Abschnitte 3.2, 4.1, 4.2, 5, 6.1 bis 6.4.
- `3-LanguageModeling`: 47 bis 49, 55, 56, 60, 62, 66. Lab: 2.
- `4-Classification1`: 37, 38, 46, 47, 50, 53, 59 bis 66. Lab: 2. Summary: 80/10/10.
- `5-Classification2`: 8, 15, 18 bis 21, 23, 24, 30, 31, 33, 39, 40, 46, 53, 54, 56, 59, 60. Lab: 2.
- `6-Representations`: 9, 15, 21, 27, 28, 36 bis 38, 50, 53, 61, 62, 64, 65, 68, 71 bis 73, 75, 77, 78. Lab: 2.
- `7-TopicModeling`: 21, 22, 36 bis 38, 45, 46, 65, 68, 73, 81, 82, 84, 85, 92, 93. Lab: 2.

## Prüfpunkte

| Punkt | Ergebnis | Beleg |
|---|---|---|
| S8.1 Vier Pflichtteile je Lab-Aufgabe | ja | 32 Aufgabenblöcke (Ue1 10, Ue3 5, Ue4 4, Ue5 5, Ue6 4, Ue7 4), jeder mit „Lösungsmöglichkeiten aus der Vorlesung“, „Was das bedeutet“, „Unsere Wahl und Ergebnis“. Wortlaut gegen die Lab-PDFs gelesen |
| S8 Pflichtinhalt je Doc | ja | Tabelle aus dem Playbook Zeile für Zeile abgehakt, u. a. `NUM`, Backoff/Kneser-Ney, `<UNK>`, 7,9 % gegen 8,1 %, Dropout/Augmentation, zwei Beispiele in Ue6, Tabelle der 15 Topics. „Ue1 behandelt Part 2“ steht. Kein `J(W) = 1,03`, kein Selbsttest-Absatz |
| S8.2 Zahlen | ja | `check_zahlen.py`: 1 765 Quellzahlen, 0 gemeldet. Zusätzlich rund 60 Kennzahlen von Hand vom JSON-Schlüssel zum Satz verglichen (Perplexitäten, Test-Werte aller Modelle, Val-Entscheidungen P5 bis P9 und V6 bis V9, NMI, c_v, K-Tabelle, 15 Topics, Zählungen Part 2). Abgeleitete Werte (2,5-mal, 0,023, 0,018, +0,011, 16 630, 24 809) nachgerechnet oder im Notebook gefunden |
| S8.3 Fachbegriffe erklärt | ja | Jedes Doc hat „Kurz erklärt“. Stichprobe Token, Lemma, Perplexität, Prior, Laplace, Makro-F1, Softmax, alpha, Embedding, Kosinus, Topic, c_v, NMI: alle bei der ersten Nennung erklärt |
| S8.4 Kein Folienbeispiel gerechnet | ja | Folie 30/31 und das Filmbeispiel werden nur zitiert; Ue4 und Ue5 sagen das ausdrücklich |
| S9 Gesamtübersicht | ja | Negativ-grep (`Folienbezug fehlt`, `nicht im Projekt`, `1,03`, `6,1e`, `results/part`) leer. Abhängigkeitskette mit sechs Dateien, je Part Aufgabentabelle und Prüftabelle, §10 nur noch `nltk.lm`, V9, N1, N9, Randwerte |
| S10 Präsentation | ja | `check()` leer. 17 Folien, 17 Notizen, Zeitmarken lückenlos 0:00 bis 20:00, danach Fragen bis 30:00. Sprecher wie in fd3d3bb (6 / 5 / 5 / alle). Kein „Lücke“, kein „fehlt uns ein Folienbezug“. Notizen und Titel der PPTX stimmen mit `stufe3_slides.json` überein |
| S10.5 G2 und G3 als Bild | ja | G2: nur die NLTK-Kette, 549 143 / 476 547 / 447 792 / 233 639. G3: 720,9 / 966,6 / 220,6 / 156,9, Achse „kleiner = besser“. Beschriftungen lesbar, nichts abgeschnitten |
| S11 Prüfungsfragen | ja | 13 Fragen, 11 bis 13 neu. Jeder Verweis „Folie n“ gegen die 17 Titel geprüft, alle treffen |
| S12 Konsistenz | ja | nach den Korrekturen erneut: `check_zahlen.py` 0 gemeldet, Altwerte-grep leer, `pytest` 22 von 22 |
| Reste in den Topics | ja | überall nur `amp` und `pty`, wie in `freigabe_part7.md` verlangt. `ltd` steht nur in Ue4 als Wort aus der manuellen Analyse von Part 4, das ist richtig |

## Hinweise (kein Freigabehindernis)

- **Folie 14 ohne Vorher-Nachher-Topic (Abweichung vom Playbook, akzeptiert):** Das Playbook wollte „13,7 % → 0 %“ durch ein Vorher-Nachher-Beispiel eines Topics ersetzen. Die Varianten A, B, C aus V3 haben verschiedene Wörterbücher (`Part7_Vorabpruefung.ipynb`, Zellen 9, 13, 16), und ihre Topics sind einander nicht zugeordnet; „dasselbe Topic vorher und nachher“ gibt es deshalb nicht als Messwert. Die Folie nennt stattdessen das Wörterbuch 6 522 → 5 307 und die Reste `amp` und `pty`. Der Zweck der Vorgabe (keine Kennzahl, die per Konstruktion 0 ist) ist erfüllt.
- **Rundung:** c_v 0,481 (JSON 0,4804967) und NMI 0,009 bei K = 30 (JSON 0,0084882) folgen dem Markdown von Part 7. Streng gerundet wären es 0,480 und 0,008. Die Korrektur gehört in Part 7, Zellen 7 und 24, und zieht dann Ue7, Gesamtübersicht, Folien 14/15 und G8 nach. Stand in `logs/S12_ausnahmen.md`.
- **`check_zahlen.py` ist ein schwacher Test:** Eine Zahl gilt als belegt, wenn sie zu irgendeiner Quellzahl passt, auch mal 100 oder durch 100; ganze Zahlen unter 1 000 prüft es nicht. Der Fehler 0,241 lief deshalb durch. Der Handvergleich oben ersetzt das für diesen Stand.
- **Vortragsdauer:** Die Notizen haben rund 1 700 Wörter, davon 1 630 in den 20 Minuten. Das sind etwa 82 Wörter je Minute und damit eher ruhig. Sicher zeigt es nur ein Probevortrag.
- **Offen, Entscheidung beim User:** N1 (Ethics-Lab), N9 (KI-Kennzeichnung).
- **Offen, nicht Teil dieses Schritts:** `Abschlussbericht.md`, `nltk.lm` (optional), V9 bei alpha 1,0.
