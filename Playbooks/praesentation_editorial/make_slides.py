"""Erzeugt slides.json: übernimmt Inhalte/Notizen der 17 Folien (stufe3_slides.json) und ergänzt Konzeptfolien (aus den Vorlesungs-Zusammenfassungen) und Part 8."""
import json, re
from pathlib import Path
H = Path(__file__).parent
old = {s["nr"]: s for s in json.loads((H.parents[0] / "praesentation" / "stufe3_slides.json").read_text(encoding="utf-8"))}


def notes(n, speaker=None):
    t = re.sub(r"^\[[^\]]*\]\s*", "", old[n]["notes"])
    return t


def S(sec, title, **kw):
    return dict(sec=sec, title=title, **kw)

SEC = ["Daten & Vorverarbeitung", "Sprachmodelle", "Klassifikation", "Neuronale Netze", "Repräsentationen", "Topic Modeling", "Retrospektive (Part 8)", "Fazit"]
slides = [
 S(0, "Wörter tragen das Rechtsgebiet, die Zitierrolle nur zum Teil", kind="title",
   bullets=["Abschlusspräsentation NLP · Gruppe 1F", "Rrecaj · Tahir-Sukumar · Dimitriadis", "Kaggle Legal Text Classification · Parts 2 bis 8 · 9. Dezember"],
   notes="Begrüßung. 20 Minuten, danach 10 Minuten Fragen. Roter Faden: Wir sagen vorher, wie ein Urteil einen anderen Fall zitiert, und messen, was Wörter dafür leisten. Part 8 ist unsere eigene Nachuntersuchung.", source=""),
 S(0, "Inhalt", kind="toc", notes="Kurzer Überblick: sieben Abschnitte, jeder Abschnitt beginnt mit dem Konzept aus der Vorlesung und endet mit unseren Zahlen. Unten auf jeder Folie zeigt der Fortschrittsbalken, wo wir stehen.", source=""),
 S(0, old[2]["title"], bullets=old[2]["bullets"], stat=["≈ 49 %", "der Texte gehören zur häufigsten Klasse cited"], notes=notes(2), source=old[2]["source"], who="Rrecaj"),
 S(0, old[3]["title"], bullets=[old[3]["bullets"][0], "1 014 Texte mit mehreren Labels entfernt (Duplikat-Schutz)", old[3]["bullets"][2]], chart="G1", notes=notes(3) + " Part 8 zeigt später: Die 1 014 Texte waren keine Annotationsfehler, derselbe Absatz zitiert verschiedene Fälle.", source=old[3]["source"] + "; Part 8, E1", who="Rrecaj"),
 S(0, old[4]["title"], bullets=old[4]["bullets"], chart="G2", notes=notes(4), source=old[4]["source"], who="Rrecaj"),
 S(0, old[5]["title"], bullets=old[5]["bullets"], stat=["3 statt 5", "Entitäten, wenn lower vor der Erkennung läuft"], notes=notes(5), source=old[5]["source"], who="Rrecaj"),
 S(1, old[6]["title"], bullets=old[6]["bullets"], chart="G3", notes=notes(6), source=old[6]["source"], who="Rrecaj"),
 S(2, "Klassifikation ordnet Texte vordefinierten Klassen zu", kind="cards", cards=[
   dict(tag="GENERATIV", head="Naive Bayes", lines=["Modelliert die Verteilung je Klasse: P(C|D) ∝ P(D|C) · P(C)", "Annahme: Wörter bedingt unabhängig", "Laplace-Glättung gegen Nullwahrscheinlichkeiten"]),
   dict(tag="DISKRIMINATIV", head="Logistische Regression", lines=["Lernt die Entscheidungsgrenze direkt (Maximum-Entropy)", "Sigmoid begrenzt die Ausgabe auf [0, 1]", "Training per Gradientenabstieg, Kreuzentropie"]),
   dict(tag="EVALUATION", head="Metriken", lines=["Accuracy, Precision, Recall, F1", "Confusion Matrix je Klasse", "Split Training, Validierung, Test (80/10/10)"])],
   strip=["Bag-of-Words", "Indexierung", "One-Hot", "Features von Hand"],
   notes="Konzept aus der Vorlesung: generative gegen diskriminative Klassifikatoren. Naive Bayes ist unser generativer, die logistische Regression unser diskriminativer Vertreter, den wir in Part 8 wiederverwenden. Features: Bag-of-Words über die 1 000 häufigsten Wörter.", source="Zusammenfassung Klassifikation im NLP; Vorlesung 4", who="Tahir-Sukumar"),
 S(2, old[7]["title"], bullets=old[7]["bullets"], chart="G4", notes=notes(7), source=old[7]["source"], who="Tahir-Sukumar"),
 S(2, old[8]["title"], bullets=old[8]["bullets"], stat=["2,5×", "Makro-F1 von Naive Bayes gegen „immer cited“ (0,223 zu 0,088)"], notes=notes(8), source=old[8]["source"], who="Tahir-Sukumar"),
 S(3, "Erst die Nicht-Linearität macht aus Neuronen ein Netz", kind="cards", cards=[
   dict(tag="NEURON", head="ŷ = g(w₀ + w · x)", lines=["Gewichte, Bias und Aktivierungsfunktion", "Sigmoid, tanh, ReLU", "Ohne Aktivierung: nur linear, wie logistische Regression"]),
   dict(tag="NETZ", head="Schichten", lines=["Eingabe, versteckte Schichten, Ausgabe mit Softmax", "Mit einer versteckten Schicht ist XOR lösbar", "Unser Netz: 1 000 → 128/64/128 → 7 Klassen"]),
   dict(tag="TRAINING", head="Kreuzentropie", lines=["Gradientenabstieg und Backpropagation", "Fallstricke: Overfitting, Distribution Shift, Spurious Correlations", "Gegenmittel: Dropout"])],
   strip=["One-Hot", "Bag-of-Words", "Transfer Learning"],
   notes="Konzept aus der Vorlesung Classification II: das künstliche Neuron, Aktivierungsfunktionen, Schichten, Softmax, Kreuzentropie, Backpropagation. Die drei Fallstricke Overfitting, Distribution Shift und Spurious Correlations begegnen uns in den nächsten Folien.", source="Zusammenfassung Classification II: Neuronale Netze; Vorlesung 5", who="Tahir-Sukumar"),
 S(3, old[9]["title"], bullets=old[9]["bullets"], chart="G6", notes=notes(9), source=old[9]["source"], who="Tahir-Sukumar"),
 S(3, old[10]["title"], bullets=old[10]["bullets"], chart="G10", notes=notes(10), source=old[10]["source"], who="Tahir-Sukumar"),
 S(3, "Netze führen beim Makro-F1, die Accuracy von „immer cited“ erreicht bis Part 6 keiner", bullets=old[11]["bullets"], chart="G5", notes=notes(11), source=old[11]["source"], who="Tahir-Sukumar"),
 S(4, "Text braucht Zahlen: von One-Hot über TF-IDF zu Embeddings", kind="cards", cards=[
   dict(tag="ONE-HOT", head="Das Problem", lines=["Hohe Dimensionalität und Sparsity", "Keine Semantik: movie und film sind orthogonal", "Unser Binärvektor: 1 000 Dimensionen"]),
   dict(tag="TF-IDF", head="TF(t,d) · IDF(t)", lines=["IDF(t) = log(N / nₜ) dämpft häufige Wörter", "Klassifikation und Ähnlichkeit per Kosinus", "Häufiges Baseline-Verfahren"]),
   dict(tag="WORD2VEC", head="Skip-Gram, 300 Dim.", lines=["Bedeutung aus dem Kontext (Firth, 1957)", "Dichte Vektoren fester Länge", "Grenzen: statisch (OOV), schwer interpretierbar, Bias"])],
   strip=["GloVe", "fastText", "Dokument-Embeddings", "BERT, GPT"],
   notes="Konzept aus der Vorlesung Representations: Warum Repräsentationen, TF-IDF, word2vec mit Skip-Gram, Einschränkungen, Erweiterungen GloVe und fastText. Bei uns wird ein Dokument als Mittelwert seiner Wort-Embeddings dargestellt.", source="Zusammenfassung Repräsentationen und Embeddings; Vorlesung 6", who="Dimitriadis"),
 S(4, old[12]["title"], bullets=old[12]["bullets"][:2] + [old[12]["bullets"][2], "Part 8: standardisierte Eingabe, alpha 1: Val-Makro-F1 0,302"], chart="G7", notes=notes(12) + " Part 8, E7: Auf standardisierten Vektoren kollabiert dasselbe Netz mit alpha 1 nicht mehr, Val-Makro-F1 im Mittel 0,302 statt 0,090. Die Ursache war also die Skala der Eingaben; Standardisieren wäre die bessere Abhilfe gewesen als alpha zu senken.", source=old[12]["source"] + "; Part 8, E7", who="Dimitriadis"),
 S(4, old[13]["title"], bullets=old[13]["bullets"], stat=["0,259", "Test-Makro-F1 mit word2vec (Binärvektoren 0,277, Naive Bayes 0,223)"], notes=notes(13), source=old[13]["source"], who="Dimitriadis"),
 S(5, "LDA: Dokumente sind Themenmischungen, Themen sind Wortverteilungen", kind="cards", cards=[
   dict(tag="GENERATIV", head="Das Modell", lines=["θ_d ~ Dirichlet(α) je Dokument", "Thema z ~ Multinomial(θ_d), dann Wort w ~ Multinomial(β_z)", "Unsupervised: keine Labels nötig"]),
   dict(tag="INFERENZ", head="Gibbs Sampling", lines=["Themen werden Wörtern zufällig zugewiesen", "Iterativ neu gezogen aus n_d,k und n_k,w", "Alternativ: Variational Inference"]),
   dict(tag="BEWERTUNG", head="Kein Ground Truth", lines=["Kohärenz der Top-Wörter (c_v, PMI, UMass)", "Visualisierung mit LDAvis", "Interpretierbarkeit bleibt subjektiv"])],
   strip=["LSI", "NMF", "K-Means auf Embeddings", "BERTopic"],
   notes="Konzept aus der Vorlesung Topic Modeling: LDA als generatives Modell, Inferenz per Gibbs Sampling, Bewertung über Kohärenz und LDAvis, Alternativen LSI, NMF, BERTopic. Wir nutzen gensim und pyLDAvis.", source="Zusammenfassung Topic Modeling und LDA; Vorlesung 7", who="Dimitriadis"),
 S(5, old[14]["title"], bullets=old[14]["bullets"], chart="G8", notes=notes(14), source=old[14]["source"], who="Dimitriadis"),
 S(5, old[15]["title"], bullets=old[15]["bullets"], chart="G9", notes=notes(15), source=old[15]["source"], who="Dimitriadis"),
 S(6, "Der Zufallssplit täuscht: Gruppiert fällt der Makro-F1 von 0,306 auf 0,194", bullets=["Die 1 014 „Widersprüche“ sind keine Fehler: derselbe Absatz zitiert verschiedene Fälle", "33,6 % der Test-Texte teilen mindestens die Hälfte ihrer 12-Wort-Abschnitte mit Train", "Gleiche Pipeline: zufällig 0,306, nach Urteil gruppiert 0,194"], chart="P1",
   notes="Part 8 ist unsere eigene Nachuntersuchung, keine Lab-Aufgabe, mit vorab festgelegtem Versuchsplan. Erstens: Von den 1 014 entfernten Texten zitieren 1 011 in jeder Zeile einen anderen Fall; kein Paar aus Text und zitiertem Fall hat zwei Labels. Das Label gehört zur Zitierbeziehung. Zweitens: Benachbarte Zeilen sind überlappende Ausschnitte desselben Urteils. Das ist der größte gemessene Einzeleffekt: Unsere Testzahlen aus Part 4 bis 6 sind deshalb wahrscheinlich zu optimistisch, die Rangfolge muss das nicht ändern.", source="Part 8, E1 (Docs/Part8_Retrospektive_Evaluation.md, Abschnitt 2.2 und 2.4)"),
 S(6, "Mehr Wörter und N-Gramme heben den Makro-F1 auf 0,353", bullets=["Val: LogReg 0,271 → 0,395 mit allen Wörtern und 1–3-Grammen", "Test-Accuracy 0,490, erstmals über „immer cited“ (0,447)", "Gruppierte CV: Vorsprung nur +0,03, aber in allen 5 Folds"], chart="P2",
   notes="Die stärkste Maßnahme in Part 8 ist die Repräsentation, nicht das Modell: Vokabular von 1 000 auf alle Wörter bringt plus 0,074, 1–3-Gramme plus 0,124 gegen die Referenz R0. Im retrospektiven Test erreicht A-FINAL 0,353, Naive Bayes 0,223, das Netz 0,277. Wichtig: Unter Gruppierung schrumpft der Vorsprung auf 0,235 gegen 0,206, bleibt aber in allen fünf Folds positiv. Lange N-Gramme erkennen teilweise überlappende Ausschnitte wieder.", source="Part 8, E3 (Abschnitt 3 und 12.1); Test einmal ausgeführt, retrospektiv"),
 S(6, "Vieles bringt nichts: Gewichtung, Preprocessing, Early Stopping, Themen", kind="grid", grid=[
   ["≤ 0,002", "Klassengewichtung und Oversampling; Undersampling −0,126"], ["+0,011", "größte Preprocessing-Differenz (Stemming), im Rauschen"], ["0,278", "Netz mit Early Stopping, vorher 0,277"],
   ["+0,004", "LDA-Themen als Zusatzmerkmal"], ["−0,033", "Kontextfenster ±50 um den Zielfall statt ganzer Text"], ["0,174", "Makro-F1 allein aus dem Fall-Titel: Wiedererkennung"]],
   notes="Alles, was wir zusätzlich geprüft haben, liegt im Rauschen oder schadet: Klassengewichtung und Oversampling verschieben nur zwischen Klassen, Undersampling wirft 95 Prozent der Daten weg. Preprocessing-Varianten, Early Stopping und LDA-Themen als Zusatzmerkmale bringen nichts Messbares. Der Kontext um den Zielfall hilft nicht, die Hypothese H2 ist nicht bestätigt. Der Titel allein erreicht 0,174, ein Teil der Leistung ist Wiedererkennung bekannter Fälle. Nicht ausgeführt wurden Transformer und die menschliche Annotation.", source="Part 8, E2, E4 bis E7 (Abschnitte 4 bis 8); Transformer und Annotation nicht ausgeführt"),
 S(7, "Gesamtfazit: Wörter erfassen die Zitierrolle nur zum Teil", bullets=["Beleg: fast gleiche Top-Wörter, Kosinus über 0,99, NMI 0,007", "Netze sind überangepasst: Train-Accuracy 0,97 bis 0,998, Test 0,38 bis 0,43", "Zufallssplit überschätzt: gruppiert 0,194 statt 0,306", "Gelernt: Rauschpegel messen, Makro-F1 melden, nach Urteil splitten, Test zuletzt"], stat=["0,353", "höchster Test-Makro-F1 (LogReg mit N-Grammen); Netze 0,295, Naive Bayes 0,223"],
   notes="Zusammenfassung: Die Wörter tragen vor allem das Rechtsgebiet. Die Zitierrolle erfassen N-Gramme nur zum Teil, der größte Gewinn kommt aus der Repräsentation, und ein Teil davon ist Wiedererkennung überlappender Ausschnitte. Der Rauschpegel der Seeds ist so groß wie viele Unterschiede. Methodisch gelernt: Makro-F1 melden, nach Urteil splitten, Test zuletzt.", source="Notebooks Part 4 bis 8; Gesamtübersicht Abschnitt 8; Part 8 Abschnitt 12", who="Dimitriadis"),
 S(7, "Vielen Dank, wir freuen uns auf Ihre Fragen", kind="end", stats=[["0,353","bester Test-Makro-F1"],["0,306 → 0,194","Zufalls- gegen gruppierten Split"],["0,302","word2vec, standardisiert"]], bullets=["Gruppe 1F: Rrecaj, Tahir-Sukumar, Dimitriadis", "Parts 2 bis 8: Daten, Sprachmodelle, Klassifikation, Embeddings, Topics, Retrospektive"],
   notes="Dank und Überleitung zu den Fragen. Prüfungsfragen und Antworten liegen in Docs/Pruefungsfragen_Praesentation.md und Docs/Part8_Pruefungsfragen_und_Antworten.md.", source=""),
]
# Sprachlicher Feinschliff an übernommenen Stichpunkten (Stufe 3)
FIX = {"Deshalb Makro-F1 als Maß, Accuracy allein täuscht": "Deshalb Makro-F1 als Maß: Accuracy allein täuscht",
       "Alle Accuracies unter 0,447 für „immer cited“": "Jede Accuracy liegt unter den 0,447 von „immer cited“"}
for sl in slides:
    sl["bullets"] = [FIX.get(b, b) for b in sl.get("bullets", [])] if "bullets" in sl else None
    if sl["bullets"] is None:
        del sl["bullets"]
# Entschlackung: Doppelpunkt-Titel, Verstärker und Ankündigungsfloskeln raus; zwei veraltete Verweise in den Notizen korrigiert
TITLE = {"Der Zufallssplit täuscht: Gruppiert fällt der Makro-F1 von 0,306 auf 0,194": "Nach Urteil gruppiert fällt der Makro-F1 von 0,306 auf 0,194",
         "Vieles bringt nichts: Gewichtung, Preprocessing, Early Stopping, Themen": "Gewichtung, Preprocessing, Early Stopping und Themen bringen nichts Messbares",
         "Text braucht Zahlen: von One-Hot über TF-IDF zu Embeddings": "Von One-Hot über TF-IDF zu Embeddings",
         "Gesamtfazit: Wörter erfassen die Zitierrolle nur zum Teil": "Wörter erfassen die Zitierrolle nur zum Teil",
         "Naive Bayes von Hand: Log-Form und Laplace sind Pflicht": "Naive Bayes von Hand braucht Log-Form und Laplace"}
NOTE = [("Dann der wichtige Schritt aus Part 4:", "Dann der Schritt aus Part 4:"),
        ("Das Diagramm zeigt den wichtigsten Befund:", "Das Diagramm zeigt:"),
        ("Wichtig: Unter Gruppierung", "Unter Gruppierung"),
        ("Entscheidend ist die Verteilung: cited", "cited"),
        (" Wie gut ist das Modell auf Test?", ""),
        ("Aber: Die Reihenfolge der Schritte ist nicht egal.", "Die Reihenfolge der Schritte ändert das Ergebnis."),
        ("Aber es lernt die Trainingsdaten", "Es lernt die Trainingsdaten"),
        ("nicht direkt mit Folie 11 vergleichbar", "nicht direkt mit Folie 14 vergleichbar"),
        ("Damit zum Gesamtfazit.", "Damit zu Part 8."),
        ("Kurzer Überblick: sieben Abschnitte, jeder Abschnitt beginnt mit dem Konzept aus der Vorlesung und endet mit unseren Zahlen.", "Sieben inhaltliche Abschnitte und das Fazit. Wo es eine Konzeptfolie gibt, steht sie vor unseren Zahlen."),
        ("Zusammenfassung: Die Wörter", "Die Wörter")]
for sl in slides:
    assert sl["title"] in TITLE or sl["title"] not in TITLE
    sl["title"] = TITLE.pop(sl["title"], sl["title"])
    for old_, new_ in NOTE:
        if old_ in sl["notes"]:
            sl["notes"] = sl["notes"].replace(old_, new_); NOTE = [n for n in NOTE if n[0] != old_]
assert not TITLE and not NOTE, (TITLE, NOTE)
(H / "slides.json").write_text(json.dumps(dict(sections=SEC, slides=slides), ensure_ascii=False, indent=1), encoding="utf-8")
print(len(slides))
