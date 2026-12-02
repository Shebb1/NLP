// Baut ../../results/Abschlusspraesentation_1F.pptx im Editorial-Design aus slides.json + grafiken/
// Aufruf: NODE_PATH=<pfad mit pptxgenjs> node build.js [ausgabe.pptx]
const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");
const D = JSON.parse(fs.readFileSync(path.join(__dirname, "slides.json"), "utf8"));
const OUT = process.argv[2] || path.join(__dirname, "..", "..", "results", "Abschlusspraesentation_1F.pptx");
const CREAM = "F5F0E6", INK = "1C1B19", TERRA = "B5532F", MUTED = "6F695C", CARD = "EDE6D6", TRACK = "D8D0BE";
const HEAD = "Cambria", BODY = "Calibri";
const N = D.slides.length, W = 13.333, MX = 0.6, CW = W - 2 * MX;
const SEC_WHO = ["Rrecaj", "Rrecaj", "Tahir-Sukumar", "Tahir-Sukumar", "Dimitriadis", "Dimitriadis", "N. N.", "Dimitriadis"];
const SEC_DESC = ["Aufgabe, Bereinigung, Vorverarbeitung", "Unigram, Bigram, Perplexität", "Naive Bayes, Metriken, Baseline", "Neuron, Training, Überanpassung", "One-Hot, TF-IDF, word2vec", "LDA, Kohärenz, Themen", "Gruppierter Split, N-Gramme, Nulleffekte", "Gesamtbild und Lehren"];

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.title = "Abschlusspräsentation NLP, Gruppe 1F";
pres.author = "Gruppe 1F";
pres.theme = { headFontFace: HEAD, bodyFontFace: BODY };

const secStart = D.sections.map((_, s) => D.slides.findIndex(x => x.sec === s));
const secCount = D.sections.map((_, s) => D.slides.filter(x => x.sec === s).length);
const pad2 = n => String(n).padStart(2, "0");
const pillW = t => Math.max(1.2, t.length * 0.105 + 0.55);

function pill(s, text, x, y, opts = {}) {
  const w = opts.w || pillW(text);
  s.addText(text.toUpperCase(), { x, y, w, h: 0.34, shape: pres.ShapeType.roundRect, rectRadius: 0.17, fill: { color: INK }, color: CREAM,
    fontFace: BODY, fontSize: 11, bold: true, charSpacing: 3, align: "center", valign: "middle", margin: 0, objectName: opts.name || "Pill" });
  return w;
}
function rule(s, y) { s.addShape(pres.ShapeType.line, { x: MX, y, w: CW, h: 0, line: { color: TERRA, width: 1.25 }, objectName: "Akzentlinie" }); }
function dot(s, x, y, d = 0.13) { s.addShape(pres.ShapeType.ellipse, { x, y, w: d, h: d, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Punkt" }); }
function star(s, x, y, d) { s.addShape(pres.ShapeType.star8, { x, y, w: d, h: d, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Stern" }); }

// Fortschritt: Spur mit einem Segment je Abschnitt (Breite proportional zur Folienzahl), Füllung bis zur aktuellen Folie
function progress(s, i) {
  const y = 6.62, gap = 0.05, total = CW - gap * (D.sections.length - 1);
  let x = MX;
  D.sections.forEach((name, k) => {
    const w = total * secCount[k] / N;
    s.addShape(pres.ShapeType.rect, { x, y, w, h: 0.045, fill: { color: TRACK }, line: { color: TRACK, width: 0 }, objectName: "Fortschritt Spur" });
    const done = Math.min(Math.max(i - secStart[k] + 1, 0), secCount[k]);
    if (done > 0) s.addShape(pres.ShapeType.rect, { x, y, w: w * done / secCount[k], h: 0.045, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Fortschritt Füllung" });
    if (done > 0 && done < secCount[k] + 1 && k === D.slides[i].sec) s.addShape(pres.ShapeType.ellipse, { x: x + w * done / secCount[k] - 0.07, y: y - 0.05, w: 0.14, h: 0.14, fill: { color: TERRA }, line: { color: CREAM, width: 1.5 }, objectName: "Fortschritt Marke" });
    x += w + gap;
  });
  const cur = D.slides[i].sec;
  s.addText([{ text: pad2(cur + 1) + "  ", options: { color: TERRA, bold: true } }, { text: D.sections[cur].toUpperCase(), options: { color: MUTED, bold: true } }],
    { x: MX, y: 6.7, w: 6, h: 0.25, fontFace: BODY, fontSize: 10, charSpacing: 2, margin: 0, objectName: "Fortschritt Abschnitt" });
  s.addText(`${pad2(i + 1)} / ${N}`, { x: W - MX - 2, y: 6.7, w: 2, h: 0.25, align: "right", fontFace: BODY, fontSize: 10, bold: true, color: MUTED, charSpacing: 2, margin: 0, objectName: "Fortschritt Zähler" });
}
function source(s, t) { if (t) s.addText("Quelle: " + t, { x: MX, y: 7.0, w: CW, h: 0.3, fontFace: BODY, fontSize: 10, color: MUTED, margin: 0, valign: "top", objectName: "Quelle" }); }

function frame(i, sl) {
  const s = pres.addSlide();
  s.background = { color: CREAM };
  pill(s, `${pad2(sl.sec + 1)}  ${D.sections[sl.sec]}`, MX, 0.4);
  s.addText(`${pad2(i + 1)} / ${N}`, { x: W - MX - 1.1, y: 0.4, w: 1.1, h: 0.34, shape: pres.ShapeType.roundRect, rectRadius: 0.17, line: { color: INK, width: 1 }, color: INK,
    fontFace: BODY, fontSize: 11, bold: true, charSpacing: 2, align: "center", valign: "middle", margin: 0, objectName: "Seitenzähler" });
  s.addText(sl.title, { x: MX, y: 0.95, w: CW, h: 1.25, fontFace: HEAD, fontSize: 34, bold: true, color: INK, valign: "top", margin: 0, objectName: "Titel" });
  rule(s, 2.3);
  progress(s, i); source(s, sl.source);
  s.addNotes((sl.who ? `Sprecher: ${sl.who}. ` : "") + sl.notes);
  return s;
}

// Aufzählung mit Terrakotta-Punkten; Höhe geschätzt aus der Zeilenzahl
function bullets(s, items, x, y, w, size = 20, maxY = 6.4) {
  const cpl = Math.floor(w * 72 / (size * 0.52));
  let cy = y;
  items.forEach(t => {
    const lines = Math.ceil(t.length / cpl), h = lines * size * 1.25 / 72;
    dot(s, x, cy + size * 0.5 / 72 - 0.04);
    s.addText(t, { x: x + 0.3, y: cy, w: w - 0.3, h, fontFace: BODY, fontSize: size, color: INK, valign: "top", margin: 0, objectName: "Stichpunkt" });
    cy += h + 0.2;
  });
  if (cy - 0.2 > maxY) console.warn("Stichpunkte laufen über:", items[0].slice(0, 30), cy);
}

function titleSlide(sl) {
  const s = pres.addSlide(); s.background = { color: CREAM };
  pill(s, "Abschlusspräsentation · NLP", MX, 0.6, { w: 3.4 });
  star(s, W - MX - 1.1, 0.5, 1.1);
  s.addText(sl.title, { x: MX, y: 1.6, w: 11.2, h: 2.4, fontFace: HEAD, fontSize: 54, bold: true, color: INK, valign: "top", margin: 0, objectName: "Titel" });
  rule(s, 4.25);
  sl.bullets.forEach((b, k) => { dot(s, MX, 4.7 + k * 0.55 + 0.09); s.addText(b, { x: MX + 0.3, y: 4.62 + k * 0.55, w: 10, h: 0.4, fontFace: k === 0 ? HEAD : BODY, fontSize: 20, bold: k === 0, color: INK, margin: 0, valign: "middle", objectName: "Titelzeile" }); });
  progress(s, 0);
  s.addNotes(sl.notes);
}

function tocSlide(i, sl) {
  const s = frame(i, sl);
  const colW = (CW - 0.6) / 2, rowH = 0.98;
  D.sections.forEach((name, k) => {
    const col = k < 4 ? 0 : 1, row = k % 4, x = MX + col * (colW + 0.6), y = 2.5 + row * rowH;
    dot(s, x, y + 0.1);
    s.addText(name.toUpperCase(), { x: x + 0.3, y, w: colW - 1.6, h: 0.3, fontFace: BODY, fontSize: 14, bold: true, charSpacing: 3, color: INK, margin: 0, valign: "top", objectName: "Inhalt Abschnitt" });
    s.addText(SEC_DESC[k] + "  ·  " + SEC_WHO[k], { x: x + 0.3, y: y + 0.32, w: colW - 1.6, h: 0.4, fontFace: HEAD, fontSize: 14, color: MUTED, margin: 0, valign: "top", objectName: "Inhalt Beschreibung" });
    const a = secStart[k] + 1, b = secStart[k] + secCount[k];
    s.addText(a === b ? pad2(a) : `${pad2(a)}–${pad2(b)}`, { x: x + colW - 1.3, y, w: 1.3, h: 0.34, align: "right", fontFace: HEAD, fontSize: 20, bold: true, color: TERRA, margin: 0, valign: "top", objectName: "Inhalt Seiten" });
    s.addShape(pres.ShapeType.line, { x, y: y + 0.82, w: colW, h: 0, line: { color: TRACK, width: 0.75 } });
  });
}

function contentSlide(i, sl) {
  const s = frame(i, sl);
  if (sl.chart) {
    bullets(s, sl.bullets, MX, 2.65, 5.3);
    s.addImage({ path: path.join(__dirname, "grafiken", sl.chart + ".png"), x: 6.5, y: 2.5, w: 6.23, h: 3.75, altText: sl.title });
  } else {
    bullets(s, sl.bullets, MX, 2.65, 6.1);
    s.addShape(pres.ShapeType.roundRect, { x: 7.3, y: 2.55, w: 5.43, h: 3.7, rectRadius: 0.12, fill: { color: CARD }, line: { color: CARD, width: 0 }, objectName: "Kennzahl Karte" });
    s.addText("KENNZAHL", { x: 7.65, y: 2.8, w: 4.7, h: 0.3, fontFace: BODY, fontSize: 11, bold: true, charSpacing: 3, color: MUTED, margin: 0, objectName: "Kennzahl Etikett" });
    s.addText(sl.stat[0], { x: 7.65, y: 3.2, w: 4.7, h: 1.4, fontFace: HEAD, fontSize: 72, bold: true, color: TERRA, margin: 0, valign: "middle", fit: "shrink", objectName: "Kennzahl" });
    s.addText(sl.stat[1], { x: 7.65, y: 4.8, w: 4.7, h: 1.2, fontFace: BODY, fontSize: 18, color: INK, margin: 0, valign: "top", objectName: "Kennzahl Text" });
  }
}

function cardsSlide(i, sl) {
  const s = frame(i, sl);
  const gap = 0.3, w = (CW - 2 * gap) / 3, y = 2.5, h = 3.2;
  sl.cards.forEach((c, k) => {
    const x = MX + k * (w + gap);
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD, width: 0 }, objectName: "Karte" });
    s.addText(c.tag, { x: x + 0.3, y: y + 0.22, w: w - 0.6, h: 0.25, fontFace: BODY, fontSize: 11, bold: true, charSpacing: 3, color: TERRA, margin: 0, objectName: "Karte Etikett" });
    s.addText(c.head, { x: x + 0.3, y: y + 0.5, w: w - 0.6, h: 0.45, fontFace: HEAD, fontSize: 20, bold: true, color: INK, margin: 0, valign: "middle", objectName: "Karte Titel" });
    bullets(s, c.lines, x + 0.3, y + 1.1, w - 0.6, 14, y + h - 0.1);
  });
  let px = MX;
  sl.strip.forEach(t => { px += pill(s, t, px, 5.9) + 0.15; });
}

function gridSlide(i, sl) {
  const s = frame(i, sl);
  const gap = 0.3, w = (CW - 2 * gap) / 3, h = 1.8;
  sl.grid.forEach((g, k) => {
    const x = MX + (k % 3) * (w + gap), y = 2.55 + Math.floor(k / 3) * (h + 0.2);
    s.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD, width: 0 }, objectName: "Kennzahl Karte" });
    s.addText(g[0], { x: x + 0.3, y: y + 0.15, w: w - 0.6, h: 0.85, fontFace: HEAD, fontSize: 40, bold: true, color: TERRA, margin: 0, valign: "middle", fit: "shrink", objectName: "Kennzahl" });
    s.addText(g[1], { x: x + 0.3, y: y + 1.0, w: w - 0.6, h: 0.7, fontFace: BODY, fontSize: 14, color: INK, margin: 0, valign: "top", objectName: "Kennzahl Text" });
  });
}

function endSlide(i, sl) {
  const s = pres.addSlide(); s.background = { color: CREAM };
  pill(s, "Fragen", MX, 0.6);
  star(s, W - MX - 1.1, 0.5, 1.1);
  s.addText(sl.title, { x: MX, y: 1.9, w: 11, h: 1.9, fontFace: HEAD, fontSize: 48, bold: true, color: INK, valign: "top", margin: 0, objectName: "Titel" });
  rule(s, 4.1);
  (sl.stats || []).forEach((st, k) => { const w = (CW - 0.6) / 3, x = MX + k * (w + 0.3);
    s.addShape(pres.ShapeType.roundRect, { x, y: 4.4, w, h: 1.25, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD, width: 0 }, objectName: "Kennzahl Karte" });
    s.addText(st[0], { x: x + 0.3, y: 4.5, w: w - 0.6, h: 0.65, fontFace: HEAD, fontSize: 30, bold: true, color: TERRA, margin: 0, valign: "middle", objectName: "Kennzahl" });
    s.addText(st[1], { x: x + 0.3, y: 5.15, w: w - 0.6, h: 0.35, fontFace: BODY, fontSize: 14, color: INK, margin: 0, objectName: "Kennzahl Text" }); });
  sl.bullets.slice(0, 1).forEach((b, k) => { dot(s, MX, 5.95 + k * 0.6 + 0.09); s.addText(b, { x: MX + 0.3, y: 5.87 + k * 0.6, w: 11, h: 0.4, fontFace: BODY, fontSize: 20, color: INK, margin: 0, valign: "middle", objectName: "Schlusszeile" }); });
  progress(s, i);
  s.addNotes(sl.notes);
}

D.slides.forEach((sl, i) => {
  ({ title: titleSlide, toc: tocSlide, cards: cardsSlide, grid: gridSlide, end: endSlide }[sl.kind] || contentSlide)(...(sl.kind === "title" ? [sl] : [i, sl]));
});
pres.writeFile({ fileName: OUT }).then(f => console.log("gespeichert:", f));
