# S2 Abweichungen Part 3 gegen Stand fd3d3bb

Ursache: Korrektur in interp (bei ungesehenem Kontext volles Gewicht auf Unigram-Term) wirkt auch auf die Held-out-Auswahl von lambda.

| Groesse | alt | neu |
|---|---|---|
| lambda (beide Marker) | 0,7 | 0,8 (Held-out 0,7 gegen 0,8: 181,1 gegen 180,8, praktisch gleich) |
| Bigram interpoliert, Marker nein | 157,9 | 156,4 (Abweichung 1,5, mehr als die erste Nachkommastelle) |
| Bigram interpoliert, Marker ja (Headline) | 158,4 | 156,9 |
| Unigram, Marker ja (Headline) | 720,9 | 720,9 |
| uebrige Zeilen (Unigram MLE/Add-1, Bigram Add-1, Add-0,01) | 721,7 / 723,2 / 964,5 / 219,7 (nein); 720,9 / 722,4 / 966,6 / 220,6 (ja) | identisch |
| ungesehene Test-Bigramme | 15,4 % (nur Marker) | 15,4 % beide (15,36 % / 15,40 %) |
| Held-out-PPL bei lambda 0,7 (nein) | 182,4 | 180,5 |

Folgen: Folie 6 und Gesamtuebersicht (158,4 / 720,9) auf 156,9 / 720,9 aendern (S9, S10).
