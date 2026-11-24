# Stufe 1, Block A: Folien 1 bis 6 (Sprecher Rrecaj, ca. 6,5 min)

Alle Zahlen stehen wörtlich in `Docs/Gesamtuebersicht_Parts.md`. Vorlesungsbeispiele kommen nicht als Daten vor. Lücke (offen benannt): Zu Part 2 und Part 3 liegen keine Foliensätze vor, ein Folienbezug fehlt; zu Part 3 gibt es kein `Docs/`-Dokument.

---

## Folie 1

- **Nr:** 1
- **Titel:** Wörter tragen das Rechtsgebiet, nicht die Zitierrolle
- **Stichpunkte:**
  - Gruppe 1F: Rrecaj, Tahir-Sukumar, Dimitriadis
  - Datensatz: australische Gerichtsurteile, Kaggle Legal Text Classification
  - Parts 2 bis 7, jeweils Methode, Ergebnis, Entscheidung
  - Ablauf: Daten, Sprachmodelle, Klassifikation, Embeddings, Topics
- **Grafik:** keine
- **Sprechernotiz (ca. 85 Wörter):** Guten Tag, wir sind Gruppe 1F und arbeiten mit dem Kaggle-Datensatz zur Klassifikation juristischer Texte. Heute führen wir Sie durch die Parts 2 bis 7. Jeder Part folgt demselben Dreischritt: Methode, Ergebnis, Entscheidung. So können Sie die Parts direkt vergleichen. Über allem steht eine Beobachtung, die uns durch alle Teile begleitet hat: Die Wörter tragen das Rechtsgebiet, nicht die Zitierrolle. Ich beginne mit Motivation, Daten, Preprocessing und Sprachmodellen. Danach übernimmt Tahir-Sukumar mit den Klassifikatoren, und Dimitriadis schließt mit Embeddings, Topics und dem Fazit. Zuerst: Worum geht es überhaupt?
- **Quelle:** Praesentation_Playbook Abschnitt 1; Gesamtübersicht Abschnitt 8 (Kernerkenntnis 1)

---

## Folie 2

- **Nr:** 2
- **Titel:** Wir sagen voraus, wie ein Urteil andere Fälle zitiert
- **Stichpunkte:**
  - Text: `case_text`, Label: `case_outcome` (Zitierart)
  - 10 Klassen, ab Part 4 auf 7 reduziert
  - `cited` ist mit rund 49 % die häufigste Klasse
  - Daher zählt Makro-F1, Accuracy allein täuscht
- **Grafik:** keine
- **Sprechernotiz (ca. 95 Wörter):** Die Aufgabe: Gegeben ist der Text eines Urteils, das andere Fälle zitiert. Gesucht ist das Label case_outcome, also die Art, wie der Fall zitiert wird, zum Beispiel cited, referred to, applied oder followed. Das sind ursprünglich 10 Klassen, ab Part 4 arbeiten wir mit 7, weil drei Klassen zu selten sind. Wichtig ist die Verteilung: cited macht rund 49 Prozent der Rohdaten aus. Ein Modell, das immer cited sagt, sieht bei der Accuracy gut aus. Deshalb messen wir mit Makro-F1, das alle Klassen gleich gewichtet. Bevor wir modellieren, müssen wir die Daten aber erst einmal bereinigen.
- **Quelle:** Gesamtübersicht Abschnitt 2 (A3 Statistik), Abschnitt 4 (P4), Abschnitt 8

---

## Folie 3

- **Nr:** 3
- **Titel:** Bereinigung reduziert 24 985 Texte auf 16 906
- **Stichpunkte:**
  - 176 fehlende Texte, 7 064 Texte kommen mehrfach vor
  - 1 014 Texte tragen widersprüchliche Labels und fliegen raus
  - Sonst droht Leakage zwischen Train und Test
  - Split 80/10/10, Seed 42
- **Grafik:** G1
- **Sprechernotiz (ca. 95 Wörter):** Der Rohdatensatz hat 24 985 Zeilen. Zuerst filtern wir fehlende Texte und Duplikate, übrig bleiben 17 920 eindeutige Texte. Dann der entscheidende Schritt: 1 014 Texte kommen mit mehr als einem Label vor. Diese Widersprüche entfernen wir komplett, sonst könnte derselbe Text in Train und Test liegen, und die Ergebnisse wären geschönt. Am Ende stehen 16 906 Texte. Der Zufallssplit 80/10/10 mit Seed 42 gilt dann unverändert für alle späteren Parts. Wie wir diese Texte in Tokens umwandeln, zeige ich als Nächstes im Preprocessing.
- **Quelle:** Gesamtübersicht Abschnitt 2 (A2, A4), Abschnitt 4 (P2, P3), Abschnitt 10

---

## Folie 4

- **Nr:** 4
- **Titel:** Die Pipeline halbiert die Tokens, ohne Negationen zu verlieren
- **Stichpunkte:**
  - Roh: 549 143 Tokens; ohne Stoppwörter: 233 639
  - spaCy mit Lemma statt NLTK-WordNet
  - Negationen wie `not` bleiben erhalten
  - Test an 1 000 Texten, Funktionen in `nlp_utils/`
- **Grafik:** G2
- **Sprechernotiz (ca. 90 Wörter):** Part 2 ist das Preprocessing. An 1 000 Texten haben wir jeden Schritt einzeln gemessen. Rohtext hat 549 143 Tokens und 20 124 Wortformen. Nach Satzzeichen und Zahlen sinkt die Zahl, nach der Stoppwort-Entfernung sind es noch 233 639 Tokens. Mit spaCy und Lemma kommen wir auf 217 185 Tokens und 12 780 Typen. Wir haben spaCy statt NLTK-Lemmatisierung gewählt, weil WordNet ohne Wortart alles als Nomen behandelt. Negationen behalten wir bewusst, denn not entitled hat einen ganz anderen Sinn als entitled. Aber: Wann wir welchen Schritt ausführen, ist nicht egal.
- **Quelle:** Gesamtübersicht Abschnitt 2 (B2, Entscheidungen)

---

## Folie 5

- **Nr:** 5
- **Titel:** Die Reihenfolge der Schritte verändert das Ergebnis
- **Stichpunkte:**
  - Lower vor NER: `Court` verliert ORG, 2 statt 3 Entitäten
  - Zahlen vorher entfernt: Paragraphenverweise 2,1 → 0,0 je Text
  - Stoppwörter nach Lemma: 2 632 Tokens mehr entfernt
  - Feste Reihenfolge: Whitespace, Tokenisierung, Filter, Lemma, zuletzt lower
- **Grafik:** keine
- **Sprechernotiz (ca. 95 Wörter):** Wir haben fünf Reihenfolge-Experimente gemacht. Setzt man Kleinschreibung vor die Entitätenerkennung, verliert Court seine Organisations-Rolle, es bleiben 2 statt 3 Entitäten. Entfernt man Zahlen zu früh, verschwinden die Paragraphenverweise, von 2,1 pro Text auf 0,0. Und werden Stoppwörter erst nach der Lemmatisierung entfernt, fallen 2 632 Tokens mehr heraus. Daraus folgt unsere feste Reihenfolge: Whitespace, spaCy-Tokenisierung, Filter, Lemma, ganz zuletzt Kleinschreibung. Diese Funktion nutzen alle späteren Parts. Für das Sprachmodell in Part 3 weichen wir aber bewusst davon ab, dazu gleich mehr.
- **Quelle:** Gesamtübersicht Abschnitt 2 (B3 a bis e, Entscheidungen)

---

## Folie 6

- **Nr:** 6
- **Titel:** Das interpolierte Bigram schlägt das Unigram deutlich
- **Stichpunkte:**
  - Unigram 721,7; Bigram ohne Glättung ∞; Add-1 964,5
  - Interpoliert mit λ = 0,7: Perplexität 157,9
  - 15,4 % der Test-Bigramme sind im Training ungesehen
  - λ auf Held-out gewählt, Test blieb unberührt
- **Grafik:** G3
- **Sprechernotiz (ca. 100 Wörter):** Part 3 sind Unigram- und Bigram-Sprachmodelle, trainiert auf 2 400 von 3 000 Texten, getestet auf 600. Hier lassen wir Stoppwörter und Vollformen bewusst drin, denn feste Wendungen wie pursuant to oder accordance with sind der Inhalt. Das Unigram erreicht eine Perplexität von 721,7. Das Bigram ohne Glättung ist unendlich, weil 15,4 Prozent der Test-Bigramme im Training fehlen. Add-1 ist mit 964,5 sogar schlechter als das Unigram. Die lineare Interpolation mit lambda 0,7, gewählt auf einem Held-out-Teil des Trainings, liefert 157,9. Mit diesen Grundlagen übergebe ich an Tahir-Sukumar, der die Klassifikation mit Naive Bayes vorstellt.
- **Quelle:** Gesamtübersicht Abschnitt 3 (Ergebnistabelle, E1, E3); Lücke: kein Folienbezug, kein `Docs/`-Dokument zu Part 3
