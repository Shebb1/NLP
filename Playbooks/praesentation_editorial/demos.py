"""Erzeugt die zwei interaktiven Offline-Demos für die Präsentation (reines HTML/SVG/JS, keine CDN, Daten eingebettet).

1. results/demos/lda_themenzahl.html  – K = 7 / 15 / 30 (die gespeicherten Part-7-Modelle), Kennzahlen aus part7_decisions.json,
   Themenkarte und Top-Wörter aus den pyLDAvis-Dateien, Relevanz-Regler lambda wie in pyLDAvis (Sievert & Shirley 2014).
2. results/demos/modellvergleich.html – Part 9: alle Modelle auf denselben 5 gruppierten Folds, Maß wählbar,
   Konfusionsmatrix je Modell, Werte je Fold, Vergleich zufälliger und gruppierter Split.
Nur gemessene Werte, nichts interpoliert. Aufruf aus diesem Ordner: python demos.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parents[2]
OUT = ROOT / "results" / "demos"
OUT.mkdir(parents=True, exist_ok=True)

STYLE = """
body{font-family:Segoe UI,Arial,sans-serif;background:#F4EFE6;color:#1C1B19;margin:0;padding:24px 36px}
h1{font-size:26px;margin:0 0 4px} .sub{color:#6B6458;margin-bottom:18px;font-size:14px}
.btn{border:1px solid #1C1B19;background:#fff;padding:7px 16px;margin:0 6px 6px 0;cursor:pointer;font-size:15px;border-radius:3px}
.btn.on{background:#B5532F;color:#fff;border-color:#B5532F}
.row{display:flex;gap:28px;align-items:flex-start;flex-wrap:wrap} .card{background:#fff;padding:14px 18px;border-radius:4px}
table{border-collapse:collapse;font-size:14px} td,th{padding:4px 9px;border-bottom:1px solid #E3DCCF;text-align:right}
th{color:#6B6458;font-weight:600} td:first-child,th:first-child{text-align:left}
.kpi{font-size:30px;font-weight:700;color:#B5532F} .muted{color:#6B6458;font-size:13px}
.back{position:fixed;right:24px;top:18px;color:#6B6458;font-size:13px}
"""


def page(title, sub, body, data, script):
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{title}</title><style>{STYLE}</style></head>
<body><div class="back">Zurück zur Präsentation: Alt+Tab</div>
<h1>{title}</h1><div class="sub">{sub}</div>{body}
<script>const D={json.dumps(data, ensure_ascii=False)};{script}</script></body></html>"""


# ------------------------------------------------------------------------------------------------ 1. LDA
def lda_demo():
    dec = json.loads((ROOT / "results/files/part7_decisions.json").read_text(encoding="utf-8"))
    kt = dec["results"]["k_table"]
    data = {"cv_kurve": dec["evidence"]["V8_c_v"], "rauschen": dec["seed_noise_c_v"], "K": {}}
    for k in ("7", "15", "30"):
        html = (ROOT / f"results/files/Part7_pyLDAvis_K{k}.html").read_text(encoding="utf-8")
        d = json.loads(re.search(r"var ldavis_el\w+_data = (\{.*?\});", html, re.S).group(1))
        ti, md = d["tinfo"], d["mdsDat"]
        terms = {}
        for term, cat, lp, ll in zip(ti["Term"], ti["Category"], ti["logprob"], ti["loglift"]):
            if cat != "Default":
                terms.setdefault(cat[5:], []).append([term, lp, ll])
        data["K"][k] = {"kenn": kt[k], "x": md["x"], "y": md["y"], "freq": md["Freq"], "id": md["topics"], "terms": terms}
    body = """
<div><button class="btn" data-k="7">K = 7</button><button class="btn" data-k="15">K = 15 (gewählt)</button><button class="btn" data-k="30">K = 30</button></div>
<div class="row" style="margin-top:12px">
 <div class="card"><div class="muted">Kohärenz c_v (Mittel über 3 Seeds)</div><div class="kpi" id="cv"></div>
  <table id="kenn"></table>
  <svg id="kurve" width="360" height="195"></svg>
  <div class="muted" style="max-width:360px">Kurve: c_v für alle gemessenen K (Part 7, V8). Band = Seed-Rauschen ±0,0226 um das Maximum.
  K = 15 ist das kleinste K im Rauschband; K = 30 liegt höher, ist davon aber nicht unterscheidbar.</div></div>
 <div class="card"><div class="muted">Themenkarte aus pyLDAvis (Kreisfläche = Anteil am Korpus). Thema anklicken.</div>
  <svg id="map" width="430" height="400"></svg></div>
 <div class="card" style="min-width:300px"><div class="muted">Top-Wörter von Thema <b id="tn"></b> · Relevanz λ = <b id="lv"></b></div>
  <input id="lam" type="range" min="0" max="1" step="0.1" value="0.6" style="width:280px">
  <div class="muted">λ = 1: häufigste Wörter im Thema · λ = 0: typischste Wörter (Lift)</div><table id="terms"></table></div>
</div>
<p class="muted">Quelle: results/files/part7_decisions.json (k_table, evidence.V8_c_v) und Part7_pyLDAvis_K7/15/30.html
 (dieselben gespeicherten Modelle). Keine Werte interpoliert. Die pyLDAvis-Originale brauchen Internet (d3 per CDN), diese Seite nicht.</p>"""
    script = r"""
let K='15', T=null;
const fmt=(v,d=3)=>(v===null||v===undefined)?'–':v.toFixed(d).replace('.',',');
function kurve(){const s=document.getElementById('kurve');const ks=Object.keys(D.cv_kurve).map(x=>+x.slice(2));
 const vs=Object.values(D.cv_kurve);const X=k=>30+k/30*310,Y=v=>170-(v-0.33)/0.18*150;let h='';
 const top=Math.max(...vs);h+=`<rect x="30" y="${Y(top+D.rauschen)}" width="310" height="${Y(top-D.rauschen)-Y(top+D.rauschen)}" fill="#B5532F" opacity=".12"/>`;
 h+=`<polyline fill="none" stroke="#6B6458" stroke-width="2" points="${ks.map((k,i)=>X(k)+','+Y(vs[i])).join(' ')}"/>`;
 ks.forEach((k,i)=>{const on=(''+k)===K;h+=`<circle cx="${X(k)}" cy="${Y(vs[i])}" r="${on?7:4}" fill="${on?'#B5532F':'#6B6458'}"/>`+
 `<text x="${X(k)}" y="188" font-size="11" text-anchor="middle">${k}</text>`});s.innerHTML=h+'<text x="2" y="12" font-size="11">c_v</text>';}
function karte(){const d=D.K[K],s=document.getElementById('map');let h='';const mx=Math.max(...d.x.map(Math.abs),...d.y.map(Math.abs))*1.25;
 d.id.forEach((t,i)=>{const cx=215+d.x[i]/mx*200,cy=200-d.y[i]/mx*190,r=Math.sqrt(d.freq[i])*6;const on=(''+t)===T;
 h+=`<g style="cursor:pointer" onclick="T='${t}';zeigen()"><circle cx="${cx}" cy="${cy}" r="${r}" fill="${on?'#B5532F':'#C9B79C'}" opacity=".75" stroke="#1C1B19"/>`+
 `<text x="${cx}" y="${cy+4}" font-size="12" text-anchor="middle">${t}</text></g>`});s.innerHTML=h;}
function woerter(){const lam=+document.getElementById('lam').value;document.getElementById('lv').textContent=fmt(lam,1);
 document.getElementById('tn').textContent=T+' ('+fmt(D.K[K].freq[D.K[K].id.indexOf(+T)],1)+' % der Wörter)';
 const ts=(D.K[K].terms[T]||[]).map(([w,lp,ll])=>[w,lam*lp+(1-lam)*ll,lp,ll]).sort((a,b)=>b[1]-a[1]).slice(0,12);
 document.getElementById('terms').innerHTML='<tr><th>Wort</th><th>log p(w|t)</th><th>Lift (log)</th></tr>'+ts.map(r=>`<tr><td>${r[0]}</td><td>${fmt(r[2],2)}</td><td>${fmt(r[3],2)}</td></tr>`).join('');}
function zeigen(){const k=D.K[K].kenn;document.getElementById('cv').textContent=fmt(k.c_v)+' ± '+fmt(k.c_v_std);
 document.getElementById('kenn').innerHTML=[['u_mass',k.u_mass,2],['Held-out-Bound (Val)',k.bound_va,2],['Themen je Dokument',k.topics_je_doc,2],
 ['Wortüberlappung der Themen',k['überlappung'],3],['NMI Themen ↔ Zitierrollen (Train)',k.nmi_klassen,4]].map(r=>`<tr><td>${r[0]}</td><td>${fmt(r[1],r[2])}</td></tr>`).join('');
 document.querySelectorAll('.btn').forEach(b=>b.classList.toggle('on',b.dataset.k===K));kurve();karte();woerter();}
document.querySelectorAll('.btn').forEach(b=>b.onclick=()=>{K=b.dataset.k;T=''+D.K[K].id[0];zeigen()});
document.getElementById('lam').oninput=woerter;T=''+D.K[K].id[0];zeigen();"""
    (OUT / "lda_themenzahl.html").write_text(page("LDA: Was ändert die Themenzahl K?", "Part 7 · drei tatsächlich trainierte Modelle (K = 7, 15, 30) auf unseren Urteilstexten", body, data, script), encoding="utf-8")


# ------------------------------------------------------------------------------------------------ 2. Modellvergleich
def modell_demo():
    k = json.loads((ROOT / "results/files/part9_decisions.json").read_text(encoding="utf-8"))
    mv = k["modellvergleich"]
    data = {"modelle": mv["modelle"], "folds": mv["je_fold"], "klassen": k["klassen"], "konfusion": mv["konfusion"],
            "split": k["split_vergleich"], "fold_info": k["folds"]}
    body = """
<div>Maß: <button class="btn on" data-m="macro_f1">Makro-F1</button><button class="btn" data-m="accuracy">Accuracy</button>
<button class="btn" data-m="macro_p">Makro-Precision</button><button class="btn" data-m="macro_r">Makro-Recall</button></div>
<div class="row" style="margin-top:12px">
 <div class="card"><div class="muted">Mittel über 5 gruppierte Folds, Punkte = einzelne Folds. Modell anklicken.</div><svg id="bars" width="600" height="390"></svg></div>
 <div class="card"><div class="muted">Konfusionsmatrix (alle Folds), Zeilen = wahr: <b id="mn"></b></div><table id="cm"></table>
  <div class="muted" style="margin-top:10px">F1 je Klasse</div><table id="pc"></table></div>
</div>
<div class="row" style="margin-top:16px"><div class="card"><div class="muted">Fold wählen</div><div id="fb"></div><table id="fi"></table></div>
 <div class="card"><div class="muted">Dieselbe Pipeline (TF-IDF 1–2-Gramme, LogReg), zwei Arten zu teilen (Part 8, E1)</div><table id="sp"></table></div></div>
<p class="muted">Quelle: results/files/part9_decisions.json, results/part9/ (Part9_Abschliessende_Validierung.ipynb). Folds: GroupKFold(5) auf Train+Val von Part 4,
Gruppen = Blöcke à 100 case_id, verbunden über identische Texte. Feste Konfigurationen aus Part 4 bis 8, Netze mit einem Seed je Fold.</p>"""
    script = r"""
let M='macro_f1', S='A-FINAL', F=0;
const fmt=(v,d=3)=>v.toFixed(d).replace('.',',');
function bars(){const s=document.getElementById('bars');const ms=D.modelle;const mx=Math.max(...ms.map(m=>m[M]),...D.folds.map(f=>f[M]))*1.1;
 const W=330,X=v=>240+v/mx*W;let h='';
 ms.forEach((m,i)=>{const y=12+i*41,v=m[M];const on=m.modell===S;
 h+=`<g style="cursor:pointer" onclick="S='${m.modell}';zeigen()"><text x="234" y="${y+16}" font-size="12.5" text-anchor="end" font-weight="${on?700:400}">${m.modell}</text>`+
 `<rect x="240" y="${y}" width="${v/mx*W}" height="24" fill="${on?'#B5532F':'#C9B79C'}"/><text x="${X(v)+8}" y="${y+16}" font-size="12">${fmt(v)}</text>`;
 D.folds.filter(f=>f.modell===m.modell).forEach(f=>{h+=`<circle cx="${X(f[M])}" cy="${y+12}" r="3" fill="#1C1B19"/>`});h+='</g>'});
 s.innerHTML=h;}
function cm(){document.getElementById('mn').textContent=S;const c=D.konfusion[S],k=D.klassen;
 let h='<tr><th></th>'+k.map(x=>`<th>${x.slice(0,5)}</th>`).join('')+'</tr>';
 c.forEach((r,i)=>{const t=Math.max(1,r.reduce((a,b)=>a+b,0));h+=`<tr><th>${k[i]}</th>`+r.map((v,j)=>`<td style="background:rgba(181,83,47,${(v/t).toFixed(2)});${i===j?'font-weight:700':''}">${v}</td>`).join('')+'</tr>'});
 document.getElementById('cm').innerHTML=h;const m=D.modelle.find(x=>x.modell===S);
 document.getElementById('pc').innerHTML=D.klassen.map(x=>`<tr><td>${x}</td><td>${fmt(m['f1_'+x])}</td></tr>`).join('');}
function folds(){document.getElementById('fb').innerHTML=D.fold_info.map((f,i)=>`<button class="btn ${i===F?'on':''}" onclick="F=${i};zeigen()">Fold ${i+1}</button>`).join('');
 const f=D.fold_info[F],r=D.folds.find(x=>x.modell===S&&x.fold===F);document.getElementById('fi').innerHTML=[['Trainingstexte',f.train],['Evaluationstexte',f.eval],['Gruppen im Eval-Teil',f.gruppen_eval],
 ['Eval-Texte mit ≥ 50 % Überlappung zum Train',fmt(f.anteil_ge_50*100,1)+' %'],[S+', Makro-F1 in diesem Fold',fmt(r.macro_f1)]].map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td></tr>`).join('');}
function split(){document.getElementById('sp').innerHTML='<tr><th>Split</th><th>Makro-F1</th><th>Accuracy</th><th>Test-Texte ≥ 50 % überlappend</th></tr>'+
 D.split.map(r=>`<tr><td>${r.split}</td><td>${fmt(r.macro_f1)}</td><td>${fmt(r.accuracy)}</td><td>${r.ueberlappung}</td></tr>`).join('');}
function zeigen(){document.querySelectorAll('[data-m]').forEach(b=>b.classList.toggle('on',b.dataset.m===M));bars();cm();folds();split();}
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{M=b.dataset.m;zeigen()});zeigen();"""
    (OUT / "modellvergleich.html").write_text(page("Alle Modelle auf denselben gruppierten Folds", "Part 9 · abschließender Vergleich unter korrigierter Evaluation", body, data, script), encoding="utf-8")


if __name__ == "__main__":
    lda_demo()
    if (ROOT / "results/files/part9_decisions.json").exists():
        modell_demo()
    print("geschrieben:", sorted(p.name for p in OUT.glob("*.html")))
