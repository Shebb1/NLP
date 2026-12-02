// Baut ../../results/Abschlusspraesentation_1F.pptx im Editorial-Design aus slides.json + grafiken/
// Aufruf: NODE_PATH=<pfad mit pptxgenjs und jszip> node build.js [ausgabe.pptx]
const JSZip = require("jszip");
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
const pillW = t => Math.max(1.1, t.length * 0.118 + 0.5);
// Geschützte Leerzeichen: Tausendergruppen, Prozent, "Part 8", "Seed 42", "[0, 1]" und "1–3-Gramme" brechen nicht um
const nb = t => String(t).replace(/(\d) (?=\d{3}(\D|$))/g, "$1\u00A0").replace(/(\d) %/g, "$1\u00A0%").replace(/\b(Parts?|Seed|Folie|Zelle|ca\.|alpha|K =|λ =) (?=[\d=])/g, "$1\u00A0")
  .replace(/\[0, 1\]/g, "[0,\u00A01]").replace(/= (\d)/g, "=\u00A0$1").replace(/(\d|N)-Gramm/g, "$1\u2011Gramm").replace(/Makro-F1/g, "Makro\u2011F1").replace(/Held-out/g, "Held\u2011out");
const Y = { pill: 0.42, title: 0.95, rule: 2.35, top: 2.65, bottom: 6.3, track: 6.6, source: 6.98 };

function pill(s, text, x, y, opts = {}) {
  const w = opts.w || pillW(text);
  s.addText(text.toUpperCase(), { x, y, w, h: 0.34, shape: pres.ShapeType.roundRect, rectRadius: 0.17, fill: { color: INK }, color: CREAM,
    fontFace: BODY, fontSize: 11, bold: true, charSpacing: 3, align: "center", valign: "middle", margin: 0, objectName: opts.name || "Pille" });
  return w;
}
const caps = (s, text, o) => s.addText(text.toUpperCase(), Object.assign({ fontFace: BODY, fontSize: 11, bold: true, charSpacing: 3, color: MUTED, margin: 0, valign: "middle", isTextBox: true }, o));
function rule(s, y) { s.addShape(pres.ShapeType.line, { x: MX, y, w: CW, h: 0, line: { color: TERRA, width: 1.25 }, objectName: "Akzentlinie" }); }
function dot(s, x, y, d = 0.13) { s.addShape(pres.ShapeType.ellipse, { x, y, w: d, h: d, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Punkt" }); }
function star(s, x, y, d) { s.addShape(pres.ShapeType.star8, { x, y, w: d, h: d, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Stern" }); }
function card(s, x, y, w, h, name = "Karte") { s.addShape(pres.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.1, fill: { color: CARD }, line: { color: CARD, width: 0 }, objectName: name }); }

// Fortschritt: ein Segment je Abschnitt (Breite proportional zur Folienzahl), gefüllt bis zur aktuellen Folie,
// darunter die Abschnittsnummern: erledigt in Tinte, aktuell in Terrakotta, kommend gedämpft
function progress(s, i) {
  const y = Y.track, gap = 0.06, total = CW - gap * (D.sections.length - 1), cur = D.slides[i].sec;
  let x = MX;
  D.sections.forEach((name, k) => {
    const w = total * secCount[k] / N;
    s.addShape(pres.ShapeType.rect, { x, y, w, h: 0.045, fill: { color: TRACK }, line: { color: TRACK, width: 0 }, objectName: "Fortschritt Spur" });
    const done = Math.min(Math.max(i - secStart[k] + 1, 0), secCount[k]);
    if (done > 0) s.addShape(pres.ShapeType.rect, { x, y, w: w * done / secCount[k], h: 0.045, fill: { color: TERRA }, line: { color: TERRA, width: 0 }, objectName: "Fortschritt Füllung" });
    if (k === cur) s.addShape(pres.ShapeType.ellipse, { x: Math.min(x + w * done / secCount[k], MX + CW) - 0.07, y: y - 0.0475, w: 0.14, h: 0.14, fill: { color: TERRA }, line: { color: CREAM, width: 1.5 }, objectName: "Fortschritt Marke" });
    s.addText(pad2(k + 1), { x, y: y + 0.11, w: Math.max(w, 0.3), h: 0.2, fontFace: BODY, fontSize: 9, bold: true, charSpacing: 2, color: k === cur ? TERRA : k < cur ? INK : "A39B8B", margin: 0, valign: "middle", isTextBox: true, objectName: "Fortschritt Abschnitt " + pad2(k + 1) });
    x += w + gap;
  });
}
function source(s, t) {
  if (t) s.addText([{ text: "QUELLE   ", options: { bold: true, charSpacing: 2, fontSize: 9 } }, { text: nb(t) }],
    { x: MX, y: Y.source, w: CW, h: 0.25, fontFace: BODY, fontSize: 10, color: MUTED, margin: 0, valign: "middle", isTextBox: true, objectName: "Quelle" });
}

function frame(i, sl) {
  const s = pres.addSlide();
  s.background = { color: CREAM };
  pill(s, `${pad2(sl.sec + 1)}  ${D.sections[sl.sec]}`, MX, Y.pill, { name: "Abschnitt" });
  s.addText(`${pad2(i + 1)} / ${N}`, { x: W - MX - 1.1, y: Y.pill, w: 1.1, h: 0.34, shape: pres.ShapeType.roundRect, rectRadius: 0.17, line: { color: INK, width: 1 }, color: INK,
    fontFace: BODY, fontSize: 11, bold: true, charSpacing: 2, align: "center", valign: "middle", margin: 0, objectName: "Seitenzähler" });
  s.addText(nb(sl.title), { x: MX, y: Y.title, w: CW, h: 1.25, fontFace: HEAD, fontSize: 32, bold: true, color: INK, valign: "top", margin: 0, isTextBox: true, objectName: "Titel" });
  rule(s, Y.rule);
  progress(s, i); source(s, sl.source);
  s.addNotes((sl.who ? `Sprecher: ${sl.who}. ` : "") + sl.notes);
  return s;
}

// Aufzählung als ein Textfeld mit echten Listenpunkten (Terrakotta-Punkt wird beim Speichern eingefärbt): gleichmäßige Abstände, in PowerPoint editierbar
function bullets(s, items, x, y, w, h, size = 20) {
  s.addText(items.map((t, k) => ({ text: nb(t), options: { bullet: { characterCode: "25CF", indent: size * 1.1 }, paraSpaceAfter: size * 0.7, breakLine: k < items.length - 1 } })),
    { x, y, w, h, fontFace: BODY, fontSize: size, color: INK, valign: "top", margin: 0, isTextBox: true, objectName: "Stichpunkte" });
}

// Titel- und Schlussfolie: erste Zeile fett, zweite Zeile mager, wie in der Vorlage
function bigTitle(s, text, y, size) {
  const k = text.indexOf(", "), a = text.slice(0, k + 1), b = text.slice(k + 2);
  s.addText([{ text: a, options: { bold: true, breakLine: true } }, { text: b, options: { bold: false } }],
    { x: MX, y, w: 11.4, h: size * 2.5 / 72, fontFace: HEAD, fontSize: size, color: INK, valign: "top", margin: 0, isTextBox: true, objectName: "Titel" });
}

function titleSlide(sl) {
  const s = pres.addSlide(); s.background = { color: CREAM };
  pill(s, "Abschlusspräsentation · NLP", MX, 0.6, { w: 3.5, name: "Anlass" });
  star(s, W - MX - 1.15, 0.45, 1.15);
  bigTitle(s, sl.title, 1.55, 54);
  rule(s, 4.05);
  sl.bullets.forEach((b, k) => { dot(s, MX, 4.45 + k * 0.55 + 0.135); s.addText(b, { x: MX + 0.3, y: 4.45 + k * 0.55, w: 10, h: 0.4, fontFace: k === 0 ? HEAD : BODY, fontSize: 20, bold: k === 0, color: INK, margin: 0, valign: "middle", isTextBox: true, objectName: "Titelzeile" }); });
  progress(s, 0);
  s.addNotes(sl.notes);
}

function tocSlide(i, sl) {
  const s = frame(i, sl);
  const colW = (CW - 0.7) / 2, rowH = 0.9;
  D.sections.forEach((name, k) => {
    const col = k < 4 ? 0 : 1, row = k % 4, x = MX + col * (colW + 0.7), y = Y.top + row * rowH;
    s.addText(pad2(k + 1), { x, y, w: 0.6, h: 0.62, fontFace: HEAD, fontSize: 24, bold: true, color: TERRA, margin: 0, valign: "middle", isTextBox: true, objectName: "Inhalt Nummer" });
    caps(s, name, { x: x + 0.7, y, w: colW - 2.0, h: 0.3, fontSize: 14, color: INK, objectName: "Inhalt Abschnitt" });
    s.addText([{ text: SEC_DESC[k] }, { text: "  ·  " + SEC_WHO[k], options: { italic: true } }], { x: x + 0.7, y: y + 0.32, w: colW - 0.7, h: 0.3, fontFace: HEAD, fontSize: 14, color: MUTED, margin: 0, valign: "middle", isTextBox: true, objectName: "Inhalt Beschreibung" });
    const a = secStart[k] + 1, b = secStart[k] + secCount[k];
    caps(s, "Folie " + (a === b ? pad2(a) : `${pad2(a)}–${pad2(b)}`), { x: x + colW - 1.6, y, w: 1.6, h: 0.3, align: "right", charSpacing: 2, objectName: "Inhalt Folien" });
    if (row < 3) s.addShape(pres.ShapeType.line, { x, y: y + 0.76, w: colW, h: 0, line: { color: TRACK, width: 0.75 }, objectName: "Trennlinie" });
  });
}

function contentSlide(i, sl) {
  const s = frame(i, sl), h = Y.bottom - Y.top;
  if (sl.chart) {
    bullets(s, sl.bullets, MX, Y.top + 0.05, 5.5, h);
    s.addImage({ path: path.join(__dirname, "grafiken", sl.chart + ".png"), x: 6.6, y: Y.top - 0.02, w: 6.13, h: 3.69, altText: sl.title, objectName: "Grafik" });
  } else {
    bullets(s, sl.bullets, MX, Y.top + 0.05, 6.2, h);
    const x = 7.3, w = W - MX - x;
    card(s, x, Y.top, w, h, "Kennzahl Karte");
    caps(s, "Kennzahl", { x: x + 0.4, y: Y.top + 0.4, w: w - 0.8, h: 0.25, color: TERRA, objectName: "Kennzahl Etikett" });
    s.addText(nb(sl.stat[0]), { x: x + 0.4, y: Y.top + 0.75, w: w - 0.8, h: 1.35, fontFace: HEAD, fontSize: 72, bold: true, color: TERRA, margin: 0, valign: "middle", isTextBox: true, objectName: "Kennzahl" });
    s.addText(nb(sl.stat[1]), { x: x + 0.4, y: Y.top + 2.25, w: w - 0.8, h: 1.1, fontFace: BODY, fontSize: 18, color: INK, margin: 0, valign: "top", isTextBox: true, objectName: "Kennzahl Text" });
  }
}

function cardsSlide(i, sl) {
  const s = frame(i, sl);
  const gap = 0.3, w = (CW - 2 * gap) / 3, y = Y.top, h = 3.05;
  sl.cards.forEach((c, k) => {
    const x = MX + k * (w + gap);
    card(s, x, y, w, h);
    caps(s, c.tag, { x: x + 0.3, y: y + 0.25, w: w - 0.6, h: 0.25, color: TERRA, objectName: "Karte Etikett" });
    s.addText(c.head, { x: x + 0.3, y: y + 0.55, w: w - 0.6, h: 0.45, fontFace: HEAD, fontSize: 20, bold: true, color: INK, margin: 0, valign: "middle", isTextBox: true, objectName: "Karte Titel" });
    bullets(s, c.lines, x + 0.3, y + 1.15, w - 0.6, h - 1.3, 14);
  });
  const py = y + h + 0.25;
  caps(s, "Weitere Begriffe", { x: MX, y: py, w: 1.85, h: 0.34, fontSize: 10, charSpacing: 2, objectName: "Begriffe Etikett" });
  let px = MX + 1.85;
  sl.strip.forEach(t => { px += pill(s, t, px, py, { name: "Begriff" }) + 0.15; });
}

function gridSlide(i, sl) {
  const s = frame(i, sl);
  const gap = 0.3, vgap = 0.25, w = (CW - 2 * gap) / 3, h = (Y.bottom - Y.top - vgap) / 2;
  sl.grid.forEach((g, k) => {
    const x = MX + (k % 3) * (w + gap), y = Y.top + Math.floor(k / 3) * (h + vgap);
    card(s, x, y, w, h, "Kennzahl Karte");
    s.addText(nb(g[0]), { x: x + 0.3, y: y + 0.15, w: w - 0.6, h: 0.8, fontFace: HEAD, fontSize: 40, bold: true, color: TERRA, margin: 0, valign: "middle", isTextBox: true, objectName: "Kennzahl" });
    s.addText(nb(g[1]), { x: x + 0.3, y: y + 0.98, w: w - 0.6, h: 0.6, fontFace: BODY, fontSize: 14, color: INK, margin: 0, valign: "top", isTextBox: true, objectName: "Kennzahl Text" });
  });
}

function endSlide(i, sl) {
  const s = pres.addSlide(); s.background = { color: CREAM };
  pill(s, "Fragen", MX, 0.6, { name: "Anlass" });
  star(s, W - MX - 1.15, 0.45, 1.15);
  bigTitle(s, sl.title, 1.55, 54);
  rule(s, 4.05);
  (sl.stats || []).forEach((st, k) => { const w = (CW - 0.6) / 3, x = MX + k * (w + 0.3);
    card(s, x, 4.35, w, 1.3, "Kennzahl Karte");
    s.addText(st[0], { x: x + 0.3, y: 4.47, w: w - 0.6, h: 0.65, fontFace: HEAD, fontSize: 30, bold: true, color: TERRA, margin: 0, valign: "middle", isTextBox: true, objectName: "Kennzahl" });
    s.addText(st[1], { x: x + 0.3, y: 5.12, w: w - 0.6, h: 0.35, fontFace: BODY, fontSize: 14, color: INK, margin: 0, valign: "middle", isTextBox: true, objectName: "Kennzahl Text" }); });
  sl.bullets.slice(0, 1).forEach(b => { dot(s, MX, 5.95 + 0.135); s.addText(b, { x: MX + 0.3, y: 5.95, w: 11, h: 0.4, fontFace: BODY, fontSize: 20, color: INK, margin: 0, valign: "middle", isTextBox: true, objectName: "Schlusszeile" }); });
  progress(s, i);
  s.addNotes(sl.notes);
}

D.slides.forEach((sl, i) => {
  ({ title: titleSlide, toc: tocSlide, cards: cardsSlide, grid: gridSlide, end: endSlide }[sl.kind] || contentSlide)(...(sl.kind === "title" ? [sl] : [i, sl]));
});

// Nachbearbeitung, die pptxgenjs nicht anbietet: Listenpunkte in Terrakotta, spitzerer Stern
(async () => {
  const zip = await JSZip.loadAsync(await pres.write({ outputType: "nodebuffer" }));
  for (const f of Object.keys(zip.files).filter(f => /^ppt\/slides\/slide\d+\.xml$/.test(f))) {
    let x = await zip.file(f).async("string");
    x = x.replace(/<a:buSzPct val="100000"\/><a:buChar char="&#x25CF;"\/>/g, `<a:buClr><a:srgbClr val="${TERRA}"/></a:buClr><a:buSzPct val="70000"/><a:buFont typeface="Arial"/><a:buChar char="&#x25CF;"/>`)
      .replace(/(<a:prstGeom prst="star8">)<a:avLst\/>/g, '$1<a:avLst><a:gd name="adj" fmla="val 26000"/></a:avLst>');
    zip.file(f, x);
  }
  const out = new JSZip(); // ohne Ordner-Einträge neu packen
  for (const f of Object.keys(zip.files).filter(f => !zip.files[f].dir)) out.file(f, await zip.file(f).async("nodebuffer"), { createFolders: false });
  fs.writeFileSync(OUT, await out.generateAsync({ type: "nodebuffer", compression: "DEFLATE" }));
  console.log("gespeichert:", OUT);
})();
