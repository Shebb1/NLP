# Part 9 – Leitfaden für die menschliche Gegenprüfung

**Status: vorbereitet, menschliche Durchführung erforderlich.** Es liegen keine ausgefüllten Bewertungen vor. Es werden keine Bewertungen erzeugt; die Auswertung (`nlp_utils.validation.evaluate_annotation`, Notebook Part 9, Abschnitt 8) bricht bei unvollständigen Vorlagen ab.

## Ziel
Klären, ob Menschen die Zitierrollen zuverlässig unterscheiden können und ob die Angabe des zitierten Falls dabei hilft. Das trennt Modellschwäche von Unschärfe der Klassen bzw. fehlender Zielfallinformation.

## Material
- `results/part8/annotation_bedingung1_ohne_zielfall.csv`: 60 Texte ohne Angabe des zitierten Falls.
- `results/part8/annotation_bedingung2_mit_zielfall.csv`: dieselben 60 Texte mit Angabe des zitierten Falls.
- Schlüssel (Datensatzlabels): erst **nach** beiden Bedingungen öffnen. Die Schlüsseldatei liegt seit Part 8 im Repository; für echte Verblindung vor der Annotation aus dem Arbeitsordner der Bewertenden entfernen.

## Rollen (unsere Lesart; der Datensatz liefert keine Richtlinie)
| Rolle | Bedeutung |
|---|---|
| applied | Regel des zitierten Falls wird auf den Sachverhalt angewendet. |
| followed | Dem zitierten Fall wird als Präjudiz gefolgt. |
| considered | Der Fall wird inhaltlich erwogen, ohne klar angewendet zu werden. |
| discussed | Der Fall wird ausführlich erörtert. |
| distinguished | Der Fall wird als nicht übertragbar abgegrenzt. |
| cited | Der Fall wird nur als Beleg genannt. |
| referred to | Der Fall wird beiläufig erwähnt. |

## Ablauf
1. Zwei Personen (A1, A2) bewerten unabhängig, ohne Absprache und ohne Modellvorhersagen.
2. Übung: vorab 5 Train-Texte (nicht unter den 60) gemeinsam besprechen; sie zählen nicht.
3. Gegenbalancierung: A1 beginnt mit Bedingung 1, A2 mit Bedingung 2; mindestens ein Tag Pause dazwischen.
4. Je Text: `rolle_*` (eine der 7 Rollen, englisch), `sicherheit_1bis5_*`, `mehrdeutig_ja_nein_*`, `begruendung_*`.
5. Dateien speichern, Notebook Part 9 ausführen.

## Auswertung (automatisch)
Übereinstimmung und Cohen's Kappa zwischen Personen und je Person gegen das Datensatzlabel, Konfusionsmatrizen, Einigkeit je Klasse, mittlere Sicherheit und Anteil „mehrdeutig“ je Bedingung. Bei ungleichen Klassen ist Kappa niedrig, auch wenn die Übereinstimmung hoch ist; daher beide Maße.

## Limitationen
Keine juristisch ausgebildeten Bewertenden; geringe Übereinstimmung beweist nicht, dass die Rollen fachlich ununterscheidbar sind. 60 Texte ergeben breite Unsicherheit.
