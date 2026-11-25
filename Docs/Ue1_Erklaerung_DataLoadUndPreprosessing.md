# Part 2 erklärt: Data loading und Preprocessing

**Ue1 behandelt Part 2.** (Die Doc-Nummern zählen Übungen, nicht Parts: `Ue1` = Part 2, `Ue3` = Part 3, `Ue4` bis `Ue7` = Part 4 bis 7.)

- **Notebook:** `results/Part2_Data_loading_Preprocessing.ipynb` (Zellnummern unten sind die Indizes in diesem Notebook). Hilfsfunktionen: `nlp_utils/loading.py`, `nlp_utils/preprocessing.py`.
- **Foliensätze:** `12-IntroductionPreproc` (Vorlesung, Folien 62 bis 91), `12-IntroductionPreproc_Lab` (Aufgaben, Folien 2, 16, 17), `2-Preprocessing_Summary`.
- **Entscheidungsdatei:** `results/files/part2_decisions.json` (Seed, Zählungen, Preprocessing-Defaults, Hash von `preprocessing.py`). Part 3, 4, 6 und 7 lesen sie.
- **Daten:** Kaggle *legal-text-classification-dataset* (australische Gerichtsurteile, die andere Fälle zitieren), Text `case_text`, Label `case_outcome`. Nur dieser Datensatz wird verwendet, Beispiele aus den Folien nie.
- **Übernommen aus dem Vorgänger:** nichts, Part 2 ist der Anfang. Part 2 gibt weiter: Dateipfad, Spalten, Seed 42, die drei Preprocessing-Varianten (`standard`, `lm`, `orig`), die Zählungen.

> Grundregel der Reihe: Alle Zahlen stehen in einem Notebook-Output oder in der `partX_decisions.json`. Eine Zahl hier ohne Fundstelle wäre ein Fehler.

## Kurz erklärt: die Fachbegriffe dieses Parts
- **Token:** ein Stück Text, das als Einheit zählt, meist ein Wort oder ein Satzzeichen. „need not recount“ sind drei Tokens.
- **Vokabular (Typen):** die Menge der *verschiedenen* Tokens. 1 000 Tokens können nur 300 Typen sein, wenn Wörter oft wiederkehren.
- **Stoppwörter:** sehr häufige Funktionswörter (`the`, `of`, `to`), die kaum Inhalt tragen.
- **Stemming:** Wörter auf einen Wortstamm kürzen (`appellants` → `appel`), nach festen Regeln, schnell, aber oft unlesbar.
- **Lemmatisierung:** Wörter auf ihre Grundform bringen (`was` → `be`, `cases` → `case`), mit Wörterbuch und Wortart (POS), lesbar, aber langsamer. Das Ergebnis heißt **Lemma**.
- **POS-Tagging:** jedem Wort die Wortart zuordnen (Nomen, Verb, …). **NER:** Eigennamen erkennen (Person, Organisation, …).
- **Encoding:** die Zeichenkodierung einer Datei (z. B. UTF-8). Falsch gelesen entstehen kaputte Zeichen.
- **Label-Rauschen / Leakage:** Widersprüchliche Labels für denselben Text sind Rauschen. Liegt derselbe Text in Train und Test, verrät das Training die Lösung (Leakage), und das Testergebnis wird zu gut.

---

## Teil A: Data loading (Lab-Folie 16)

### Aufgabe 1 (L1): pandas, NLTK und spaCy installieren
**Lösungsmöglichkeiten aus der Vorlesung:** Die Folie 16 verlangt nur die Installation der drei Bibliotheken. Wo man sie installiert (`conda`, `pip`, Umgebungsdatei), ist offen. Gewählt wird nach der Projektumgebung.
**Was das bedeutet:** pandas ist die Bibliothek für Tabellen (DataFrames). NLTK ist ein Werkzeugkasten mit Tokenizer, Stoppwortliste, Stemmern und WordNet-Lemmatizer. spaCy ist eine moderne Bibliothek mit trainiertem Sprachmodell: ein Aufruf liefert Tokens, Lemmata, Wortarten und Eigennamen. Keine der drei gehört zu Python selbst, und NLTK und spaCy brauchen Zusatzdaten (`punkt_tab`, `stopwords`, `wordnet`, bzw. das Modell `en_core_web_sm`), sonst bricht das Notebook früh ab.
**Unsere Wahl und Ergebnis:** Installation über `environment.yml` und `pyproject.toml`, im Notebook nur Import und Download der Zusatzdaten (Zelle 2). Versionen im Output: pandas 3.0.6, NLTK 3.10.3, spaCy 3.8.16, Modell `en_core_web_sm` 3.8.0 (`part2_decisions.json`, Schlüssel `spacy_model`). Alle Imports stehen oben in Zelle 2 („all imports and setup at the top“, Lab-Folie 9).

### Aufgabe 2 (L2): Datensatz mit pandas laden und erkunden
**Lösungsmöglichkeiten aus der Vorlesung:** Die Vorlesung nennt die Kodierung als eigenen Schritt (Folie 73, Summary 3.2): zuerst lesen, dann Sichtprüfung auf kaputte Zeichen. Laden selbst ist `pd.read_csv`, bei Fehlern mit anderer `encoding`.
**Was das bedeutet:** Erkunden heißt Form (`shape`), Spaltentypen (`info`), Lücken (`isna`), Duplikate (`duplicated`) und Stichproben (`sample`) ansehen, bevor man rechnet.
**Unsere Wahl und Ergebnis:** `load_dataset` (Wrapper um `pd.read_csv`, Zellen 4 und 6). Die Datei hat **24 985 Zeilen und 4 Spalten** (`case_id`, `case_outcome`, `case_title`, `case_text`). Nur `case_text` hat Lücken: **176 NaN** (0,7 %). Ganze Zeilen sind nie doppelt (`dup_rows` = 0), weil `case_id` sie unterscheidet.
Encoding-Sichtprüfung (Zelle 7, Schlüssel `counts`): Die CSV lässt sich als UTF-8 ohne Fehler lesen, **kein Ersatzzeichen** (U+FFFD, 0 Texte). Aber **5 772 Zeilen** (**3 713** der eindeutigen Texte) enthalten `&amp;` und 1 152 (858 eindeutige) ein `&#`: HTML-Reste, die später als Token `amp` ins Vokabular geraten (Part 7 benennt das).

### Aufgabe 3 (L3): Statistiken berechnen („consider what would be interesting“)
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Die Lab-Folie lässt offen, was interessant ist. Naheliegend: Label-Verteilung (`value_counts(normalize=True)`), Textlängen (`str.len`, `str.split`, `describe`), Länge je Label (`groupby`), Vokabular (`collections.Counter`), kürzeste und leere Texte.
**Was das bedeutet:** Jede dieser Zahlen steuert eine spätere Entscheidung: Die Label-Verteilung bestimmt das Maß (Makro-F1), die Länge die Frage nach dem Kürzen, die Duplikate den Split.
**Unsere Wahl und Ergebnis (Zellen 10 und 12, Diagramme in Zelle 12):**
- **Stark unbalanciert:** `cited` 48,9 %, `referred to` 17,5 %, `applied` 9,8 %, `followed` 9,0 %; `related`, `affirmed`, `approved` je unter 0,5 % (108 bis 113 Beispiele). „Immer `cited`“ hätte schon 49 % Accuracy (Anteil richtiger Vorhersagen).
- **Länge rechtsschief:** Median 244 Wörter, Mittel 455, Maximum 22 466. **249** Texte haben über 20 000 Zeichen. Je Label liegen die Mediane von `discussed` (416), `considered` (342) und `applied` (329) etwa doppelt so hoch wie die von `cited` (218) und `referred to` (214): Die Länge trennt die Klassen nur schwach.
- **Vokabular:** 11,3 Mio. Tokens, 135 504 verschiedene Wörter, 47 580 (35 %) kommen nur einmal vor. Häufigste Wörter: `the`, `of`, `to`. Keine leeren Texte, der kürzeste hat 17 Wörter.
- **Eindeutige Texte:** nach NaN- und Duplikatentfernung **17 920**. Davon tragen **1 014** verschiedene Labels (derselbe Absatz zitiert mehrere Fälle mit unterschiedlichem Ausgang).
- Zählweise: `describe_dataset` meldet 7 064 „doppelte Texte“. Das sind überzählige *Zeilen* inklusive der 175 überzähligen NaN-Zeilen. Ohne NaN sind es 6 889 überzählige Zeilen (24 809 − 17 920). Die 1 014 sind dagegen *verschiedene Texte* mit Label-Konflikt. Die Einheiten dürfen nicht vermischt werden.

### Aufgabe 4 (L4): Auf Text reduzieren
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Spalten wegwerfen und nur den Text behalten; dabei NaN, Leerzeichen, zu kurze Texte und Duplikate entfernen oder behalten.
**Was das bedeutet:** Für Sprachmodelle und Themenmodelle will man jeden Text einmal. Für Klassifikation braucht man Text *und* Label zeilengleich.
**Unsere Wahl und Ergebnis (Zelle 15):** `filter_text(df, "case_text")` führt `dropna`, `strip`, Mindestlänge und `drop_duplicates` aus: **24 985 → 17 920** Texte, der Index bleibt erhalten (Rückweg zur Tabelle). Für Klassifikation `filter_text(df, TEXT_COL, drop_duplicates=False, label_col=LABEL_COL)`: **24 985 → 24 809** Zeilen mit zwei Spalten. Warnung (Zelle 16): Der Default wirft Duplikate weg und liefert kein Label, bei Texten mit mehreren Labels bliebe zufällig das erste. Part 4 bereinigt deshalb selbst.

### Aufgabe 5 (L5): Wiederverwendbare Lade- und Filterfunktionen
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Code in jedem Notebook kopieren oder in ein Modul auslagern.
**Was das bedeutet:** Ein Modul wird einmal getestet und überall importiert, Kopien driften auseinander.
**Unsere Wahl und Ergebnis (Zelle 15, `print(inspect.getsource(filter_text))` zeigt den Funktionskörper):** `nlp_utils/loading.py` mit `list_files`, `load_dataset`, `describe_dataset`, `filter_text` und `update_decisions`. Tests in `tests/test_loading.py`. Spätere Labs schreiben `from nlp_utils import load_dataset, filter_text`.

---

## Teil B: Preprocessing (Lab-Folie 17)

### Aufgabe 6 (L6): Methoden der Vorlesung zusammenfassen
**Lösungsmöglichkeiten aus der Vorlesung (Zelle 17, Tabelle mit Folie und Zelle):**
- **Encoding** prüfen (Folie 73, Summary 3.2). **Stoppwörter** entfernen oder behalten (Folien 74 bis 75, Summary 5). **Tokenisierung** (Folie 76, Summary 4.1). **Stemming oder Lemmatisierung** (Folie 77, Summary 4.2).
- **Task-specific** (URLs, `@user`, `#hashtag`, Emoji, Tippfehler; Folie 78).
- **Kleinschreibung, Satzzeichen, Sonderzeichen** (Summary 6.1 bis 6.3); **Zahlen** löschen oder durch einen Platzhalter `NUM` ersetzen (Summary 6.4).
**Was das bedeutet:** Jede Methode verkleinert das Vokabular und macht Texte vergleichbarer, aber jede wirft auch Information weg (z. B. Zahlen in Paragraphenverweisen).
**Unsere Wahl und Ergebnis:** Alle Methoden werden angewendet, außer „Task-specific“: Rechtstexte haben keine `@user` oder Hashtags, die Entsprechungen sind Fundstellen (`[2001] FCA 12`), Paragraphen (`s 12(b)`) und Eigennamen. `NUM` als Platzhalter wurde nicht gewählt, weil Paragraphenverweise sonst ihre Nummer verlören.
**Eigene Ergänzungen** (nicht auf den Folien, in Zelle 17 so markiert): Whitespace-Normalisierung (begründet durch viele Umbrüche in den Urteilen), Negationen behalten (`not`, `no`, `without`, `neither`; begründet durch Ergebnis (c) in Zelle 30), `12(b)` zusammensetzen (Ergebnis (a) und (e)), Snowball neben Porter.

### Aufgabe 7 (L7): In NLTK und spaCy finden und Schritt für Schritt anwenden
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) NLTK: `word_tokenize`, `stopwords`, `PorterStemmer`, `WordNetLemmatizer`. spaCy: ein Aufruf `nlp(text)` mit Attributen `is_punct`, `like_num`, `is_stop`, `lemma_`, `pos_`, `ents`.
**Was das bedeutet:** NLTK-Schritte lassen sich einzeln aufrufen und messen. spaCy bringt mehr in einem Modell mit, auch die Wortart, die für das Lemma wichtig ist.
**Unsere Wahl und Ergebnis (Zellen 19 bis 24, Stichprobe von 1 000 der 17 920 Texte, Seed 42; spaCy auf allen Texten wäre zu langsam):**

| NLTK-Schritt | Tokens | Vokabular |
|---|---|---|
| 1 roh (`word_tokenize`) | 549 143 | 20 124 |
| 2 klein | 549 143 | 18 132 |
| 3 ohne Satzzeichen | 476 547 | 18 098 |
| 4 ohne Zahlen | 447 792 | 14 385 |
| 5 ohne Stoppwörter | 233 639 | 14 256 |
| 6a Porter-Stamm | 233 639 | 9 844 |
| 6b WordNet-Lemma | 233 639 | 13 003 |

spaCy-Kette: roh 549 280 / 18 016, ohne Satzzeichen 476 888, ohne Zahlen 448 718, ohne Stoppwörter 217 185 / 15 005, mit Lemma **217 185 / 12 780**.
Was man sieht: Zahlen sind viele seltene Typen (Vokabular −21 % in Schritt 4). Stoppwörter halbieren die Tokenzahl (−48 %), das Vokabular kaum, weil es nur ca. 130 Typen sind. Stemming verkleinert am stärksten. WordNet ohne Wortart behandelt alles als Nomen und ist schwächer als spaCy. Die Tabellen sind nur grob vergleichbar: andere Stoppwortliste (**NLTK 198, spaCy 326 Wörter**) und andere Tokenisierung. NER macht Fehler auf Rechtstext: `AC` und `ALR` als ORG, `LJ` als PERSON, weil das Modell auf Nachrichten trainiert ist.

### Aufgabe 8 (L8): Wie die Reihenfolge das Ergebnis beeinflusst
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Jeder Schritt kann vor oder nach einem anderen stehen. Wir testen fünf Paare, jedes an einer Stelle aus `case_text` (Zellen 26 bis 29, Auswertung Zelle 30). Das Beispiel ist jeweils der erste Satz der Stichprobe, an dem der Effekt wirklich auftritt.
**Was das bedeutet:** Die Reihenfolge ist keine Geschmacksfrage: Wer zu früh löscht, zerstört, was ein späterer Schritt braucht.
**Unsere Wahl und Ergebnis:**
- **(a) Satzzeichen vor oder nach der Tokenisierung** (Text 17031): Vorher entfernt werden aus `p.` das Token `p`, aus `A.B.C.` `abc`, aus `K.B.` `kb`; danach entfernt bleiben `p.`, `a.b.c`, `k.b` als Einheit. Außerdem werden aus 2 Sätzen 1, weil die Satzgrenze fehlt.
- **(b) Kleinschreibung vor NER/POS** (Text 17412): Mit Originalschreibung findet spaCy **5** Entitäten, nach `lower()` nur **3**; `Goldberg J` (PERSON) und `Guidelines` (ORG) gehen verloren, und `Commissioner` wird zu NOUN statt PROPN.
- **(c) Stoppwörter vor oder nach dem Lemma:** nach dem Lemma geprüft fallen 2 632 Tokens mehr weg (214 422 gegen 211 790), vor allem Formen von `say`, `give`, `take`, `have`.
- **(d) Stemming gegen Lemma:** Stemming liefert `studi`, `appel`, `applic`, `author` für `authority`. WordNet macht `was` zu `wa`, spaCy zu `be`.
- **(e) Zahlen vor der Mustererkennung entfernen:** Paragraphenverweise pro Text 2,12 → 0,0. Das Muster verlangt Ziffern, das Ergebnis ist also **per Konstruktion 0** und dient nur als Kontrolle.
**Folgerung:** erst auf dem Originaltext tokenisieren, dann filtern, dann normalisieren, zuletzt kleinschreiben.

### Aufgabe 9 (L9): Analyse, wo nützlich und wo schädlich
**Lösungsmöglichkeiten aus der Vorlesung:** Die Methoden aus Aufgabe 6, jede gegen den Zweck abwägen.
**Was das bedeutet:** Es gibt kein „bestes“ Preprocessing, nur eines pro Zweck.
**Unsere Wahl und Ergebnis (Tabelle in Zelle 31):** Whitespace-Normalisierung hilft immer. Kleinschreibung, Satzzeichen- und Zahlenentfernung helfen bei Bag-of-Words (Wortzählungen ohne Reihenfolge) und TF-IDF, schaden aber bei NER, Abkürzungen und Zitaten. Stoppwörter weg hilft bei TF-IDF und Themenmodellen, schadet bei Negation (`not entitled`), deshalb bleiben Negationen. Stemming ist schnell, aber unlesbar; Lemmatisierung lesbar, aber langsamer. Transformer-Modelle (z. B. BERT) bekommen den Rohtext und nur eine Whitespace-Normalisierung.

### Aufgabe 10 (L10): Wiederverwendbare Preprocessing-Methode
**Lösungsmöglichkeiten aus der Vorlesung:** (keine feste Vorgabe der Folien, eigene Auswahl) Eine feste Pipeline oder eine konfigurierbare Funktion mit abschaltbaren Schritten.
**Was das bedeutet:** Spätere Parts brauchen unterschiedliche Varianten (Sprachmodell: Stoppwörter bleiben; Embeddings: Originalformen). Schalter statt Kopien halten das konsistent.
**Unsere Wahl und Ergebnis (Zellen 32 bis 34, `inspect.getsource(preprocess)` zeigt die Funktion):** `preprocess` und `preprocess_series` in `nlp_utils/preprocessing.py`, jeder Schritt abschaltbar. Feste Reihenfolge nach Aufgabe 8: Whitespace → spaCy-Tokenisierung → Filter (Stoppwörter über das Lemma, Negationen bleiben) → Lemma oder Snowball-Stamm → zuletzt klein. Defaults laut `pipeline_default`: klein, ohne Satzzeichen, Zahlen behalten, ohne Stoppwörter, Negationen behalten, Lemma, kein Stemming. `lemmatize` und `stem` gleichzeitig ergibt einen `ValueError`. Tests: `tests/test_preprocessing.py`.
Auf 200 Texten: nur Tokenisierung 105 148 Tokens / 8 309 Typen; Standard **47 272 / 6 222**; ohne Zahlen 41 653 / 5 000; Stemming statt Lemma 47 272 / 5 376.
Beispiele aus `case_text`: In Text 17412 bleibt `not` stehen, mit Stemming wird `unfairness` zu `unfair`. In Text 16585 zerlegt spaCy `Section 30(3)` in `30(3` und `)`, `preprocess` setzt es zu `30(3)` zusammen.
**Eigene Ergänzung:** die Negationsliste, das Zusammensetzen von `12(b)` und der Whitespace-Schritt (siehe Aufgabe 6).

### Übergabe an die folgenden Parts (Zelle 36)
`files/part2_decisions.json` enthält Seed 42, die Zählungen (24 985 / 176 / 17 920 / 1 014 / 249), die Defaults, die drei Varianten (`standard`, `lm`, `orig`), den SHA-256 von `preprocessing.py` (Part 4 prüft ihn, damit die Token-Caches zur Funktion passen) und die Stichprobenzahlen oben. **Der Split bleibt in Part 4** (`load_part4_splits`): Er setzt die Label-Bereinigung voraus, die dort stattfindet.
