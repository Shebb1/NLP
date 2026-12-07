# Editorial-Präsentation (Stufe 3, Feinschliff)

Quellen: `slides.json` (aus `make_slides.py`, übernimmt Inhalte und Notizen aus `Playbooks/praesentation/stufe3_slides.json`), Konzeptfolien aus den Vorlesungs-Zusammenfassungen (Klassifikation, Neuronale Netze, Repräsentationen, Topic Modeling), Part 8 aus `Docs/Part8_Retrospektive_Evaluation.md`.
Bauen: `python charts.py && python make_slides.py && NODE_PATH=<node_modules mit pptxgenjs und jszip> node build.js` schreibt `results/Abschlusspraesentation_1F.pptx`.
Hinweis: Der Ordner „zsmf“ war in Repo und Projektordner nicht auffindbar und der Rechner nicht erreichbar; als Zusammenfassungen dienten die hochgeladenen Zusammenfassungs-PDFs.

## Umbau „mit und ohne cited“ (aktueller Stand der pptx)
Der Generator oben ist auf dem alten Stand (25 Folien). Die aktuelle Datei entsteht durch Umbau der Vorversion:
`python charts_ohne_cited.py && python umbau_ohne_cited.py <alte.pptx> results/Abschlusspraesentation_1F.pptx` (python-pptx).
Inhalte: `inhalte_ohne_cited.py`; Zahlen: `results/files/ohne_cited_kennzahlen.json` aus `results/Nachrechnung_ohne_cited.ipynb`.
Abschnitt 07 (Part 8) ist aufgelöst: N-Gramme und Nulleffekte unter 02, Split unter 03.

## Umstellung auf die gruppierte Basis (Part 9, aktueller Stand)
`python Playbooks/praesentation_editorial/charts_part9.py && python Playbooks/praesentation_editorial/umbau_part9.py` (aus der Repo-Wurzel) baut die Datei aus dem Stand nach PR 28 um: Hauptzahl überall gruppierte 5-fache CV, Zufallssplit nur zum Vergleich, mit/ohne cited gruppiert (Folie 31), Part-9-Folie im Deck-Design mit Paarvergleichen und Demo-Links (Folie 30). Zahlen: `results/part9/*.csv`.
