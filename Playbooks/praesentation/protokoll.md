# Ausführungsprotokoll (24.11.)

| Stufe | Modell | Ergebnis |
|---|---|---|
| 1 Entwurf | Sonnet 5.5 (3 Subagenten parallel, Block A/B/C) | `stufe1_blockA.md` (Folie 1–6), `stufe1_blockB.md` (7–11), `stufe1_blockC.md` (12–17) |
| 2 Überarbeitung | Opus 5.5 | `stufe2_slides.json`. Korrigiert: selbst gerechneter Faktor „halbiert“ (Folie 4), nicht belegte Seed-Streuung (Folie 13), falsche Übergabe in Notiz (Folie 11), G5 nur noch auf Folie 11, Val-statt-Test-Hinweis (Folie 15) |
| 3 Review | Fable (claude-fable-5-2) | `stufe3_review.md`, `stufe3_slides.json`. Korrigiert u. a.: Duplikatzahl auf Folie 3 passend zu G1 (6 889), Split gilt für Part 4–7, Titel Folie 4 passend zu G2, roter Faden auf Folie 8 und 16 belegt, „Zitierrolle“ einheitlich |

## Nacharbeit in der Hauptsitzung
- Offener Fable-Befund „Ergebnisfolien ohne Grafik“: neue Grafik G10 (Train- gegen Test-Accuracy, Part 5 und 6, Zahlen aus Gesamtübersicht Abschn. 5/6) auf Folie 10. Folie 8 und 13 bleiben ohne Grafik, weil Part 4 und Part 6 schon G4 bzw. G7 haben und der Text dort aus Kernzahlen besteht.
- Folie 10 Titel grammatisch korrigiert.
- Achsenbeschriftung G1–G4 entzerrt.
- Bewusst offen gelassen: Vorsprung 0,023 auf Folie 9 (Quelle nennt 0,023; aus den gerundeten Werten ergäbe sich 0,022). Rauschband in G8 nicht eingezeichnet, steht als Zahl im Stichpunkt.

## Prüfung
- `build_pptx.py` prüft automatisch: ≤ 4 Stichpunkte, ≤ 12 Wörter je Stichpunkt, ≤ 45 Wörter je Folie, Titel ≤ 12 Wörter → eingehalten.
- Gerendert über PowerPoint (PNG-Export 1280 × 720), alle 17 Folien gesichtet: kein Textüberlauf, Grafiken lesbar, je Part mindestens eine Grafik (G1–G10).
- Sprechernotizen 82 bis 98 Wörter je Folie; Zeitmarken 0:00 bis 20:00.
