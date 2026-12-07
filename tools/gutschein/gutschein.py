"""Tea-Rex-Gutschein als PDF (DIN lang quer, 2 Seiten: Vorderseite + Bedingungen).
Leere, ausfüllbare Vorlage:   python3 gutschein.py vorlage  ZIEL.pdf
Fertiger Gutschein:            python3 gutschein.py fertig ZIEL.pdf --nr TR-2026-001 --betrag 100 --fuer Sven --von "Mama Sandra" [--gruss "..."] [--datum 07.12.2026]
Braucht: playwright (Chromium), pymupdf."""
import argparse, base64, datetime, html, json, os, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from deco import SYMBOLS

def b64(p): return base64.b64encode(open(os.path.join(ROOT, p), "rb").read()).decode()

def render_html(v):
    e = lambda s: html.escape(s or "")
    font = lambda n, f, w=400: f'@font-face{{font-family:"{n}";src:url(data:font/woff2;base64,{b64("fonts/"+f)}) format("woff2");font-weight:{w}}}'
    betrag = f'{v["betrag"]} €' if v.get("betrag") else ""
    if v.get("mode") == "fertig" and not v.get("gruss"):
        gruss = '<p class="wish">Viel Spaß mit deinem neuen Tattoo!</p>'
    else:
        gruss = f'<p class="gruss" data-field="Gruß">{e(v.get("gruss"))}</p>'
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
{font("Sniglet","sniglet-400.woff2")}{font("Sniglet","sniglet-800.woff2",800)}{font("Cherry Bomb One","cherry-bomb-one.woff2")}{font("Pacifico","pacifico.woff2")}
@page{{size:210mm 99mm;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0}}
body{{font:10.5pt/1.35 "Sniglet",sans-serif;color:#3b1534}}
.page{{width:210mm;height:99mm;position:relative;overflow:hidden;page-break-after:always;background:#ffe4ef;
 background-image:radial-gradient(#ffc2db 1.6px,transparent 1.8px);background-size:7mm 7mm}}
.card{{position:absolute;inset:5mm;background:#fff7fa;border:2.2px solid #3b1534;border-radius:4mm 6mm 3.5mm 5.5mm/5.5mm 3.5mm 6mm 4mm;box-shadow:1.4mm 1.4mm 0 #3b1534}}
.tape{{position:absolute;width:24mm;height:6mm;background:rgba(255,224,102,.85);border-left:1px dashed rgba(59,21,52,.3);border-right:1px dashed rgba(59,21,52,.3);z-index:3}}
.st{{position:absolute;z-index:4}}
.left{{position:absolute;left:0;top:0;bottom:0;width:58mm;background:#ff7eb6;border-right:2.2px dashed #3b1534;border-radius:4mm 0 0 4mm/5.5mm 0 0 4mm;overflow:hidden}}
.left img{{position:absolute;left:50%;bottom:1mm;height:80mm;transform:translateX(-50%) rotate(-4deg)}}
.left .tag{{position:absolute;top:4mm;left:4mm;font:9pt "Cherry Bomb One";background:#fff7fa;border:1.6px solid #3b1534;border-radius:3mm;padding:.6mm 2.2mm;transform:rotate(-5deg)}}
.right{{position:absolute;left:62mm;right:5mm;top:3mm;bottom:3mm}}
h1{{margin:-1mm 0 0;font:400 30pt/1.45 "Pacifico";color:#ff7eb6;-webkit-text-stroke:1.3px #3b1534;text-shadow:.8mm .8mm 0 #3b1534}}
.sub{{margin:2mm 0 2mm;font-size:9.5pt}}
.wish{{margin:6mm 0 0 4mm;font:400 17pt "Pacifico";color:#ff7eb6;-webkit-text-stroke:.5px #3b1534;transform:rotate(-2deg)}}
.amount{{position:absolute;right:1mm;top:4mm;width:38mm;height:20mm;background:#ffe066;border:2.2px solid #3b1534;border-radius:3mm;box-shadow:1mm 1mm 0 #3b1534;transform:rotate(3deg);
 display:flex;align-items:center;justify-content:center;font:400 22pt "Cherry Bomb One"}}
.amount::before,.amount::after{{content:"";position:absolute;top:50%;width:5mm;height:5mm;margin-top:-2.5mm;border-radius:50%;background:#fff7fa;border:2.2px solid #3b1534}}
.amount::before{{left:-3.3mm;clip-path:inset(0 0 0 50%)}}.amount::after{{right:-3.3mm;clip-path:inset(0 50% 0 0)}}
.amount span{{display:block;width:100%;text-align:center}}
.amount small{{position:absolute;top:-4.2mm;left:2mm;font:8pt "Sniglet";background:#fff7fa;border:1.4px solid #3b1534;border-radius:2mm;padding:0 1.5mm}}
.row{{display:flex;align-items:flex-end;gap:2mm;margin-top:2.2mm}}
.row b{{font:400 10.5pt "Cherry Bomb One";width:11mm;flex:none}}
.line{{flex:1;border-bottom:1.6px solid #3b1534;min-height:7.2mm;font:800 13pt "Sniglet";padding:0 1mm .3mm;white-space:nowrap;overflow:hidden}}
.gruss{{margin:2.2mm 0 0;min-height:10mm;border:1.4px dashed #3b1534;border-radius:2mm;padding:1mm 2mm;font-size:10pt;background:#fff}}
.meta{{position:absolute;left:0;right:0;bottom:0;display:flex;gap:2.5mm}}
.meta div{{flex:1;background:#ffc2db;border:1.6px solid #3b1534;border-radius:2mm;padding:.6mm 2mm;font-size:7.5pt;line-height:1.15}}
.meta span{{display:block;font:800 10pt "Sniglet";min-height:4.6mm}}
.back .card{{padding:5mm 7mm}}
.back h2{{margin:1mm 0 2.5mm;font:400 16pt "Cherry Bomb One"}}
.cols{{display:flex;gap:7mm}}
.cols>div{{flex:1}}
ol,ul{{margin:0;padding-left:4.5mm;font-size:10.5pt}}
li{{margin-bottom:1.6mm}}
.foot{{position:absolute;left:7mm;right:7mm;bottom:4mm;display:flex;justify-content:space-between;align-items:center;font-size:9pt}}
.foot strong{{font:400 13pt "Pacifico";color:#ff7eb6;-webkit-text-stroke:.6px #3b1534}}
</style></head><body>{SYMBOLS}
<section class="page"><div class="card">
 <div class="left"><img src="data:image/webp;base64,{b64("tea-rex.webp")}" alt=""></div>
 <div class="right">
  <h1>Gutschein</h1>
  <p class="sub">für ein Tattoo bei Tea-Rex Tattoo</p>
  <div class="amount"><small>im Wert von</small><span data-field="Betrag">{e(betrag)}</span></div>
  <div class="row"><b>für</b><div class="line" data-field="Für">{e(v.get("fuer"))}</div></div>
  <div class="row"><b>von</b><div class="line" data-field="Von">{e(v.get("von"))}</div></div>
  {gruss}
  <div class="meta">
   <div>Nummer<span data-field="Nummer">{e(v.get("nr"))}</span></div>
   <div>ausgestellt am<span data-field="Ausgestellt am">{e(v.get("datum"))}</span></div>
   <div>gültig bis<span data-field="Gültig bis">{e(v.get("bis"))}</span></div>
  </div>
 </div>
</div>
<span class="tape" style="left:52mm;top:2mm;transform:rotate(-6deg)"></span>
<span class="tape" style="right:8mm;bottom:2mm;transform:rotate(4deg);background:rgba(166,232,207,.85)"></span>
<svg class="st" style="left:3mm;bottom:3mm;width:11mm;height:11mm"><use href="#d-heart"/></svg>
<svg class="st" style="left:57mm;bottom:6mm;width:7mm;height:7mm"><use href="#d-sparkle"/></svg>
</section>
<section class="page back"><div class="card">
 <div class="cols">
  <div><h2>So löst du ihn ein</h2><ol>
   <li>Auf <b>tea-rex-tattoo.github.io</b> eine Anfrage stellen.</li>
   <li>Die Gutscheinnummer dazuschreiben.</li>
   <li>Zum Termin den Gutschein mitbringen (ausgedruckt oder aufs Handy).</li>
  </ol></div>
  <div><h2>Gut zu wissen</h2><ul>
   <li>Gilt für alle Tattoos, Flash-Motive, die Anzahlung und Entwürfe.</li>
   <li>Restguthaben bleibt auf dem Gutschein.</li>
   <li>Keine Barauszahlung. Weiterverschenken erlaubt.</li>
   <li>Gültig bis zum Datum auf der Vorderseite.</li>
   <li>Beim Termin bitte volljährig sein.</li>
  </ul></div>
 </div>
 <div class="foot"><strong>Tea-Rex Tattoo</strong><span>Individuelle Körperkunst mit Augenzwinkern</span></div>
</div>
<span class="tape" style="left:12mm;top:2mm;transform:rotate(-4deg);background:rgba(255,194,219,.9)"></span>
<svg class="st" style="right:5mm;top:3mm;width:12mm;height:12mm"><use href="#d-star"/></svg>
<svg class="st" style="left:50%;margin-left:-6mm;bottom:5mm;width:12mm;height:12mm"><use href="#d-cup"/></svg>
</section></body></html>'''

JS = r'''
const {chromium}=require('playwright');
(async()=>{const [src,out,rects]=process.argv.slice(2);
const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);
const pageH=await p.evaluate(()=>document.querySelector('.page').getBoundingClientRect().height);
const r=await p.$$eval('[data-field]',els=>els.map(e=>{const b=e.getBoundingClientRect();return{name:e.dataset.field,x:b.x,y:b.y,w:b.width,h:b.height,big:e.closest('.amount')?1:0,meta:e.closest('.meta')?1:0,filled:e.textContent.trim()?1:0}}));
require('fs').writeFileSync(rects,JSON.stringify({pageH,r}));
await p.pdf({path:out,preferCSSPageSize:true,printBackground:true});await b.close()})();
'''

def build(mode, out, v):
    tmp = tempfile.mkdtemp()
    src = os.path.join(tmp, "g.html"); open(src, "w").write(render_html(v))
    js = os.path.join(tmp, "r.js"); open(js, "w").write(JS)
    rects = os.path.join(tmp, "r.json"); raw = os.path.join(tmp, "raw.pdf")
    subprocess.run(["node", js, src, raw, rects], check=True, cwd="/tmp")
    import pymupdf
    doc = pymupdf.open(raw)
    if True:
        R = json.load(open(rects)); k = 0.75
        for f in R["r"]:
            if mode == "fertig" and f["filled"]: continue
            wd = pymupdf.Widget(); wd.field_name = f["name"]; wd.field_label = f["name"]
            wd.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
            wd.rect = pymupdf.Rect(f["x"]*k, f["y"]*k, (f["x"]+f["w"])*k, (f["y"]+f["h"])*k)
            wd.text_color = (59/255, 21/255, 52/255); wd.border_width = 0; wd.border_color = None; wd.fill_color = None
            wd.text_font = "Helv"; wd.text_fontsize = 26 if f["big"] else (9 if f["meta"] else (0 if f["name"] == "Gruß" else 13))
            if f["big"]: wd.text_format = 0; wd.field_flags = 0
            if f["name"] == "Gruß": wd.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
            doc[0].add_widget(wd)
    doc.set_metadata({"title": "Tea-Rex Gutschein", "author": "Tea-Rex Tattoo"})
    doc.save(out, garbage=3, deflate=True)

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("mode", choices=["vorlage", "fertig"]); a.add_argument("out")
    for x in ("nr", "betrag", "fuer", "von", "gruss", "datum"): a.add_argument("--"+x, default="")
    o = a.parse_args()
    v = vars(o)
    if o.mode == "fertig":
        d = datetime.datetime.strptime(o.datum, "%d.%m.%Y") if o.datum else datetime.date.today()
        v["datum"] = d.strftime("%d.%m.%Y"); v["bis"] = f"31.12.{d.year+3}"
    build(o.mode, o.out, v)
