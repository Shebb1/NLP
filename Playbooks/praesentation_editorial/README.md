# Editorial-Präsentation (Stufe 3, Feinschliff)

Quellen: `slides.json` (aus `make_slides.py`, übernimmt Inhalte und Notizen aus `Playbooks/praesentation/stufe3_slides.json`), Konzeptfolien aus den Vorlesungs-Zusammenfassungen (Klassifikation, Neuronale Netze, Repräsentationen, Topic Modeling), Part 8 aus `Docs/Part8_Retrospektive_Evaluation.md`.
Bauen: `python charts.py && python make_slides.py && NODE_PATH=<node_modules mit pptxgenjs und jszip> node build.js` schreibt `results/Abschlusspraesentation_1F.pptx`.
Hinweis: Der Ordner „zsmf“ war in Repo und Projektordner nicht auffindbar und der Rechner nicht erreichbar; als Zusammenfassungen dienten die hochgeladenen Zusammenfassungs-PDFs.

## Umbau „mit und ohne cited“ (aktueller Stand der pptx)
Der Generator oben ist auf dem alten Stand (25 Folien). Die aktuelle Datei entsteht durch Umbau der Vorversion:
`python charts_ohne_cited.py && python umbau_ohne_cited.py <alte.pptx> results/Abschlusspraesentation_1F.pptx` (python-pptx).
Inhalte: `inhalte_ohne_cited.py`; Zahlen: `results/files/ohne_cited_kennzahlen.json` aus `results/Nachrechnung_ohne_cited.ipynb`.
Abschnitt 07 (Part 8) ist aufgelöst: N-Gramme und Nulleffekte unter 02, Split unter 03.
