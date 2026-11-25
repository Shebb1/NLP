# S0 Kennzahlen alt (Auszug Zahlenabgleich aus pruefbericht_gesamtdokumente.md, Stand fd3d3bb)

## Zahlenabgleich (Auszug der geprueften Ketten, alle ok)
| Kette | Notebook-Output | Gesamtuebersicht | Folie | Frage |
|---|---|---|---|---|
| Bereinigung | 24 985 / 176 NaN / 24 809 / 6 889 / 1 014 / 16 906 (Part 4:Z5); 17 920 nur rechnerisch | ok | 3 | 3 |
| Part 3 | 721,7 / 964,5 / 219,7 / 157,9, 15,4 %, 2,37 %, λ=0,7 (Ngram:Z1) | ok | 6 | 5 |
| NB Val | Produkt 0,1826 (42,74 % Underflow), +0 0,0905, Log+Laplace 0,2453 (Part 4:Z23, Z25) | ok | 7 | 6 |
| NB Test | Acc 0,3117, F1 0,2234, immer cited 0,4474 / 0,0883, Verwechslung 124 | ok | 8 | 2 |
| Netz Test | 5 Seeds 0,4058 ± 0,0110 / 0,2773 ± 0,0139, 128/64 0,433 / 0,295 ± 0,010, Train 0,9979, 30,5 % / 59,0 % | ok | 9-11 | 7 |
| alpha Part 5 / Part 6 | 0,2779 / 0,2818 / 0,2959 / 0,3005; 0,2595 / 0,2588 / 0,2512 / 0,0905 | ok | 9, 12 | 7, 8 |
| word2vec Test | 0,3834 ± 0,0183 / 0,2587 ± 0,0130, 247 / 351, Kosinus 0,9947-0,9995 | ok | 13 | 9 |
| LDA | c_v K=2…30 0,354…0,492, Band 0,0226, K=15 0,4805, NMI 0,0069 / 0,0214, F1 0,154 / 0,090, Topics 0,662 / 0,604 / 0,35 | ok | 14, 15 | 10 |

