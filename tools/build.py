import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deco import SYMBOLS, STICKERS
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
NAME = "Tea-Rex Tattoo"
BASE = "https://tea-rex-tattoo.github.io/"  # endgültige Adresse, für die Linkvorschau nötig
# Besucherzähler: eigener kleiner Dienst bei Netlify, Code in tools/zaehler/. None schaltet ihn ab.
ZAEHLER = "https://tea-rex-zaehler.netlify.app/z"
# Gutscheine: Start-Bonus. BONUS_BIS = None schaltet den Bonus ab.
BONUS_BIS = ("2027-01-31", "31. Januar 2027", 10, "€")  # (Datum, Text, Höhe, "%" oder "€")
NAV = [("index.html","Start"),("flash.html","Flash"),("gestochen.html","Gestochen"),("portfolio.html","Portfolio-Plätze"),("anfrage.html","Anfrage"),("preise.html","Preise & Ablauf"),("gutschein.html","Gutschein"),("faq.html","FAQ"),("kontakt.html","Kontakt")]
def zaehler():
    """Zählt Seitenaufrufe ohne Cookies. Übertragen wird nur der Name der Seite.
    Eigene Besuche nicht mitzählen: einmal BASE + "#ohne-mich" öffnen (nochmal öffnen = wieder zählen)."""
    if not ZAEHLER:
        return ""
    host = BASE.split("/")[2]
    return f'''<script>
(function(){{
  let aus=false;
  try{{
    aus=localStorage.getItem('ohne-mich')==='1';
    if(location.hash==='#ohne-mich'){{
      aus=!aus;
      if(aus)localStorage.setItem('ohne-mich','1');else localStorage.removeItem('ohne-mich');
      alert(aus?'Alles klar, deine eigenen Besuche werden auf diesem Gerät nicht mehr mitgezählt.':'Deine Besuche auf diesem Gerät zählen jetzt wieder mit.');
    }}
  }}catch(e){{}}
  if(aus||navigator.webdriver||location.hostname!=='{host}')return;
  const zaehl=()=>{{
    if(document.visibilityState!=='visible')return;
    document.removeEventListener('visibilitychange',zaehl);
    navigator.sendBeacon('{ZAEHLER}',(location.pathname.split('/').pop()||'index').replace('.html','').replace('portfolio','modelle'));
  }};
  document.addEventListener('visibilitychange',zaehl);zaehl();
}})();
</script>
'''

def page(fn, title, body):
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    html = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {NAME}</title>
<meta name="robots" content="noindex, nofollow">
<link rel="preload" href="fonts/pacifico.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/cherry-bomb-one.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css?v=26">
<meta name="theme-color" content="#ff7eb6">
<meta name="description" content="Individuelle Körperkunst mit Augenzwinkern. Kleines privates Tattoo-Studio in Mihla bei Eisenach, nur nach Termin.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{NAME}">
<meta property="og:description" content="Individuelle Körperkunst mit Augenzwinkern. Flash-Motive ansehen und Termin anfragen.">
<meta property="og:image" content="{BASE}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="de_DE">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="icon.png">
</head>
<body>
{SYMBOLS}
<header class="top">
  <a class="logo" href="index.html"><img src="logo-dino.webp" alt="" width="160" height="151">{NAME}</a>
  <nav class="desk">{nav}</nav>
  <details class="menu"><summary>Menü</summary><nav>{nav}</nav></details>
</header>
<div class="stage">
{STICKERS}
<main>
{body}
</main>
</div>
<script>
{{
  // Füll-Sticker an den Rändern, gleichmäßig über die ganze Seitenhöhe (nur breite Bildschirme)
  const st=document.querySelector('.stage'),SY=['star','candy','cloud','egg','heart','flower','sparkle','paw','cup'],DK=['skull','boltheart','studstar','brain','rock'];
  function fill(){{
    st.querySelectorAll('.st.fl').forEach(e=>e.remove());
    if(innerWidth<736)return;
    const ix=document.querySelector('.hero')!==null,H=st.offsetHeight,from=ix?300:600,to=H-240,step=ix?150:230;
    for(let y=from,i=0;y<to;y+=step,i++){{
      const sym=(ix&&i%3===1)?DK[(i/3|0)%DK.length]:SY[i%SY.length],left=i%2===0,r=((i*37)%30)-15,w=sym==='sparkle'?30:sym==='cloud'?84:54;
      st.insertAdjacentHTML('beforeend','<svg class="st fl" aria-hidden="true" focusable="false" style="width:'+w+'px;height:'+w+'px;top:'+(y+((i*53)%90))+'px;'+(left?'left:-'+(w*0.62|0):'right:-'+(w*0.62|0))+'px;transform:rotate('+r+'deg)"><use href="#d-'+sym+'"/></svg>');
    }}
  }}
  let t;const go=()=>{{clearTimeout(t);t=setTimeout(fill,150)}};
  addEventListener('load',go);addEventListener('resize',go);fill();
  if(window.ResizeObserver){{let h=st.offsetHeight;new ResizeObserver(()=>{{if(Math.abs(st.offsetHeight-h)>60){{h=st.offsetHeight;go()}}}}).observe(st)}}
}}
</script>
<footer>
  <p class="foot-doodle"><svg class="fd" aria-hidden="true"><use href="#d-cup"/></svg> <span>{NAME} · <span class="fs">Erst ein Tässchen. Dann ein bisschen Autsch.</span></span></p>
  <p><a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a></p>
</footer>
{zaehler()}</body>
</html>
'''
    import re as _re
    enc = lambda m: "".join(f"&#{ord(c)};" for c in m.group(0))
    html = _re.sub(r"mailto:[\w.+-]+@[\w.-]+|[\w.+-]+@[\w-]+\.[a-z]{2,}", enc, html)
    open(os.path.join(OUT, fn), "w").write(html)

page("index.html","Start",f'''<section class="hero"><svg class="hk hk1" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg><svg class="hk hk2" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="hk hk3" aria-hidden="true" focusable="false"><use href="#d-candy"/></svg><svg class="hk hk4" aria-hidden="true" focusable="false"><use href="#d-star"/></svg><svg class="hk hk5" aria-hidden="true" focusable="false"><use href="#d-cloud"/></svg><svg class="hk hk6" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="hk hk7" aria-hidden="true" focusable="false"><use href="#d-flower"/></svg><svg class="hk hk8" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg><svg class="hk hk9" aria-hidden="true" focusable="false"><use href="#d-egg"/></svg><svg class="hk hk10" aria-hidden="true" focusable="false"><use href="#d-skull"/></svg><svg class="hk hk11" aria-hidden="true" focusable="false"><use href="#d-boltheart"/></svg><svg class="hk hk12" aria-hidden="true" focusable="false"><use href="#d-rock"/></svg><svg class="hk hk13" aria-hidden="true" focusable="false"><use href="#d-brain"/></svg>
  <div>
    <span class="bubble">Hey du! Willkommen bei …</span>
    <h1>{NAME}</h1>
    <p class="slogan"><span>Erst ein Tässchen.</span> <span>Dann ein bisschen Autsch.</span></p>
    <p class="lead">Individuelle Körperkunst mit Augenzwinkern. Kleines privates Studio in Mihla bei Eisenach, nur nach Termin.</p>
    <a class="btn" href="anfrage.html">Anfrage stellen</a>
  </div>
  <img class="doodle wob" src="tea-rex.webp" width="395" height="700" alt="Kleiner grüner T-Rex in einem Teebeutel mit Schild „Tea Rex“">
</section>
<section class="haltung deko"><svg class="dk dk1" aria-hidden="true" focusable="false"><use href="#d-cup"/></svg><svg class="dk dk2" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg>
  <h2>Warum Tea-Rex?</h2>
  <p class="haltung-intro">Weil ich einen Ort wollte, an dem du dich wohlfühlst, lange bevor die Nadel summt.</p>
  <ul class="haltung-list">
    <li><svg class="lk lk1" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg>Hier darfst du alles fragen. Auch zum dritten Mal.</li>
    <li><svg class="lk lk2" aria-hidden="true" focusable="false"><use href="#d-star"/></svg>Dein Körper ist genau richtig, so wie er ist. Bewertet wird hier höchstens die Linie, nie du.</li>
    <li><svg class="lk lk3" aria-hidden="true" focusable="false"><use href="#d-skull"/></svg>Du musst nicht tough, tätowiert oder szenig sein. Ein T-Rex im Teebeutel ist das ja auch nicht.</li>
    <li><svg class="lk lk4" aria-hidden="true" focusable="false"><use href="#d-flower"/></svg>Vertrauen geht vor Show. Ich sag dir lieber ehrlich, was geht, als dir was vorzumachen.</li>
    <li><svg class="lk lk5" aria-hidden="true" focusable="false"><use href="#d-boltheart"/></svg>Ich nehm mir Zeit. Lieber eine Tasse Tee mehr als eine Linie zu schnell.</li>
  </ul>
  <div class="hyg-card"><svg class="hyg-st" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="hyg-st2" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg>
    <p class="hyg-title">Und ganz ohne Augenzwinkern: Hygiene</p>
    <p>Da bin ich pingelig. Nadeln, Handschuhe, Farbkappen und Folien sind Einwegmaterial und werden für jede Person frisch geöffnet. Die Nadeln kommen steril verpackt und werden nach dem Stechen direkt entsorgt. Liege, Arbeitsfläche und Geräte werden vor und nach jedem Termin desinfiziert, Maschine und Kabel stecken während der Sitzung in Schutzfolie. Deine Haut wird vor dem Stechen gründlich desinfiziert, und ich arbeite nach einem schriftlichen Hygieneplan.</p>
  </div>
  <p class="haltung-outro">Und wenn du zu mir kommst, dann weil es sich richtig anfühlt. Nicht weil es irgendwo am lautesten war. 💚</p>
  <p><a href="faq.html">Noch Fragen? Hier sind die häufigsten.</a></p>
</section>
<div class="kitschline" aria-hidden="true"><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-skull"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-candy"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-boltheart"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-flower"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg></div>
<section class="deko"><svg class="dk dk3" aria-hidden="true" focusable="false"><use href="#d-star"/></svg><svg class="dk dk4" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="dk dk5" aria-hidden="true" focusable="false"><use href="#d-skull"/></svg>
  <h2>Flash: noch zu haben</h2>
  <p>Fertige Motive, die schon gezeichnet sind und nur noch auf die passende Haut warten. Jedes wird nur einmal gestochen, und alles, was auf der Flash-Seite steht, ist noch frei: <a href="flash.html">zu den Flash-Motiven</a>.</p>
</section>
<div class="kitschline" aria-hidden="true"><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-studstar"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-candy"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-brain"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-flower"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-sparkle"/></svg><svg class="kl" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg></div>
<section class="deko"><svg class="dk dk6" aria-hidden="true" focusable="false"><use href="#d-candy"/></svg><svg class="dk dk7" aria-hidden="true" focusable="false"><use href="#d-heart"/></svg><svg class="dk dk8" aria-hidden="true" focusable="false"><use href="#d-rock"/></svg>
  <h2>Was zum Verschenken?</h2>
  <p>Ein Tattoo-Gutschein in Wunschhöhe, hübsch verpackt als PDF oder gedruckt: <a href="gutschein.html">Gutschein verschenken</a>.</p>
</section>''')

FLASH = [('teekaetzchen', 'Teekätzchen', 'ca. 5 × 5 cm<br>Black &amp; Grey 80 € · bunt 150 €'), ('kuschelkaktus', 'Kuschelkaktus', 'ca. 5 × 5 cm<br>Black &amp; Grey 80 € · bunt 150 €'), ('teegeist', 'Teegeist', 'ca. 5 × 5 cm<br>Black &amp; Grey 80 € · bunt 150 €'), ('schlafmuetze', 'Schlafmütze', 'ca. 5 × 5 cm<br>Black &amp; Grey 80 € · bunt 150 €'), ('miesepeter', 'Miesepeter', 'ca. 5 × 5 cm<br>Black &amp; Grey 80 € · bunt 150 €'), ('depresso', 'Depresso', 'ca. 8 cm<br>Black &amp; Grey 120 € · bunt 240 €'), ('pechvogel', 'Pechvogel', 'ca. 8 cm<br>Black &amp; Grey 120 € · bunt 240 €'), ('frosch-im-glas', 'Frosch im Glas', 'ca. 10 × 10 cm<br>Black &amp; Grey 220 € · bunt 400 €'), ('vollgas', 'Vollgas', 'ca. 10 × 10 cm<br>Black &amp; Grey 220 € · bunt 400 €'), ('augenblick', 'Augenblick', '<small>Liebe auf den ersten Blick</small><br>ca. 15 × 15 cm<br>nur Black &amp; Grey · 320 €'), ('panic-at-the-disco', 'Panic at the Disco', 'ca. 15 × 15 cm<br>nur Black &amp; Grey · 320 €'), ('ritterkaetzchen', 'Ritterkätzchen', 'ca. 15 × 15 cm<br>Black &amp; Grey 320 € · bunt 560 €'), ('montagmorgen', 'Montagmorgen', 'ca. 15 × 15 cm<br>Black &amp; Grey 320 € · bunt 560 €'), ('kein-kommentar', 'Kein Kommentar', '<small>zwei Finger sagen alles</small><br>ca. 15 × 15 cm<br>Black &amp; Grey<br><span class="nochda">280 € bis 28.02.2027, danach 320 €</span>'), ('trotzdem', 'Trotzdem', '<small>wächst einfach weiter</small><br>ca. 15 × 15 cm<br>Black &amp; Grey<br><span class="nochda">280 € bis 28.02.2027, danach 320 €</span>'), ('restglut', 'Restglut', '<small>abgebrannt ist was anderes</small><br>ca. 15 × 15 cm<br>Black &amp; Grey mit Orange<br><span class="nochda">280 € bis 28.02.2027, danach 320 €</span>'), ('kerzengerade', 'Kerzengerade', '<small>na ja, fast</small><br>ca. 15 × 15 cm<br>Black &amp; Grey mit Orange<br><span class="nochda">280 € bis 28.02.2027, danach 320 €</span>'), ('stichling', 'Stichling', 'ca. 20 × 20 cm<br>Black &amp; Grey 420 € · bunt 720 €<br><small>bunt ggf. in zwei Sitzungen</small>'), ('kopfkino', 'Kopfkino', 'ca. 15 × 25 cm<br>nur Black &amp; Grey · 480 €'), ('durchhalten', 'Durchhalten', '<small>Semikolon statt Punkt</small><br>ca. 15 × 25 cm<br>nur Black &amp; Grey · 480 €'), ('daemonenstunde', 'Dämonenstunde', '<small>Tee hilft. Meistens.</small><br>ca. 18 × 20 cm<br>nur Black &amp; Grey · 480 €'), ('rueckgrat', 'Rückgrat', '<small>nur noch Knochen, Kopf trotzdem oben</small><br>ca. 15 × 25 cm<br>Black &amp; Grey mit Rot · 480 €'), ('fleckenentferner', 'Fleckenentferner', '<small>hat leider noch nicht gewirkt</small><br>ca. 15 × 25 cm<br>nur Black &amp; Grey · 480 €'), ('herzstueck', 'Herzstück', '<small>gut verpackt, leicht stachelig</small><br>ca. 15 × 25 cm<br>Black &amp; Grey mit Rot · 520 €'), ('der-ausreisser', 'Der Ausreißer', '<small>hat sich irgendwie ins Studio verlaufen</small><br>ca. 15 × 25 cm<br>nur Black &amp; Grey · 480 €')]
# Geschlossene Tage im Website-Kalender (unabhängig vom Google-Kalender). Einfach Zeilen ergänzen.
SPERRTAGE = {
  "2026-12-24": "Sorry, hier ist Weihnachten 🎄",
  "2026-12-25": "Sorry, hier ist Weihnachten 🎄",
  "2026-12-26": "Sorry, hier ist Weihnachten 🎄",
  "2026-12-31": "Sorry, hier ist Silvester 🎆",
  "2027-01-01": "Neujahr, frohes Neues! 🍀",
}
# Flash-Gruppen (Reihenfolge innerhalb einer Gruppe = nach Größe). Der Ausreißer läuft immer ganz unten mit.
GRUPPEN = [
  ("nochda", "🩹 Noch da", "Leicht angekokelt. Sonst alles gut.", ["kein-kommentar","trotzdem","restglut","kerzengerade"]),
  ("suess", "🍬 Zuckersüß", "Karies-Gefahr. Aber nur für die Seele.", ["teekaetzchen","kuschelkaktus","teegeist","schlafmuetze","miesepeter","vollgas"]),
  ("macke", "🌀 Mit Macke", "Alles ganz normal hier. Fast.", ["depresso","pechvogel","frosch-im-glas","panic-at-the-disco","montagmorgen","stichling","kopfkino"]),
  ("wild", "🐾 Ganz schön wild", "Kratzen nicht. Versprochen.", ["ritterkaetzchen","augenblick","fleckenentferner"]),
  ("dunkel", "🖤 Dunkle Seite", "Für die Tage, an denen Tee nicht reicht. Fast.", ["daemonenstunde","durchhalten","rueckgrat","herzstueck"]),
]
EINZELGAENGER = ["der-ausreisser"]
# Reservierte Flash (Anzahlung da, noch kein Termin): Slug eintragen, z. B. {"augenblick"}. Bekommen Stempel „Reserviert“, Anfrage-Knopf verschwindet.
RESERVIERT = {"der-ausreisser"}
_FL = {f: (t, c) for f, t, c in FLASH}
_alle = sum((g[3] for g in GRUPPEN), []) + EINZELGAENGER
assert sorted(_alle) == sorted(_FL), "Jedes Flash muss genau in einer Gruppe stehen"
assert not (RESERVIERT - set(_FL)), "Unbekanntes Flash in RESERVIERT"
PFOTE = '<img class="pfote" src="pfote.webp" alt="" width="320" height="320">'
def flash_card(f):
    t, c = _FL[f]
    if f in RESERVIERT:
        return f'''  <figure class="card reserviert"><span class="stempel" aria-hidden="true">{PFOTE}<b>Reserviert</b></span><img src="flash/{f}.webp" alt="Flash-Motiv {t} (reserviert)" loading="lazy" width="600" height="600"><figcaption><strong>{t}</strong><br>{c}<br><em>Schon reserviert. Wer zu spät kommt …</em></figcaption></figure>'''
    return f'''  <figure class="card"><img src="flash/{f}.webp" alt="Flash-Motiv {t}" loading="lazy" width="600" height="600"><figcaption><strong>{t}</strong><br>{c}<br><a class="btn mini" href="anfrage.html?flash={f}#anfrage">Dieses Motiv anfragen</a></figcaption></figure>'''
flash_chips = '<button type="button" class="chip" data-g="alle" aria-pressed="true">Alle</button>' + "".join(f'<button type="button" class="chip" data-g="{g}" aria-pressed="false">{n}</button>' for g, n, _, _ in GRUPPEN)
flash_groups = "\n".join(f'''<section class="fgroup" data-g="{g}"><h2>{n}</h2>
<p class="fsub">{sub}</p>
<div class="grid">
{chr(10).join(flash_card(f) for f in fs)}
</div></section>''' for g, n, sub, fs in GRUPPEN)
flash_einzel = f'''<section class="fgroup" data-g="einzel"><h2>Einzelgänger</h2>
<div class="grid">
{chr(10).join(flash_card(f) for f in EINZELGAENGER)}
</div></section>'''
page("flash.html","Flash-Motive",f'''<h1>Flash-Motive</h1>
<p>Fertige Entwürfe. Jedes Motiv wird nur einmal gestochen. Wenn dir eins gefällt, tipp auf „Dieses Motiv anfragen“. Das Motiv steht dann schon im Formular.</p>
<p><strong>Andere Größe? Sag Bescheid.</strong> Fast alle Motive gehen auch größer oder kleiner, den Preis klären wir dann.</p>
<div class="chips" role="group" aria-label="Flash nach Art filtern">{flash_chips}</div>
{flash_groups}
{flash_einzel}
<script>
// „Noch da“-Preis läuft Ende Februar 2027 aus
if(new Date()>=new Date(2027,2,1))document.querySelectorAll('.nochda').forEach(e=>e.textContent='320 €');
document.querySelectorAll('.chip').forEach(b=>b.addEventListener('click',()=>{{
  const g=b.dataset.g;
  document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'));
  document.querySelectorAll('.fgroup').forEach(s=>{{s.hidden=!(g==='alle'||s.dataset.g===g||s.dataset.g==='einzel');}});
}}));
</script>''')

page("anfrage.html","Anfrage",('''<h1>Anfrage</h1>
<p>Erzähl mir kurz, was du dir vorstellst. Ich melde mich in der Regel innerhalb von 2 Tagen.</p>
<p class="note">Bitte schick hier <strong>keine Gesundheitsangaben</strong> (Allergien, Medikamente, Erkrankungen). Das besprechen wir persönlich vor dem Termin.</p>
<p class="note"><strong>Termine bis Mai 2027:</strong> Mo bis Fr ab 16:30 Uhr, Sa und So von 9 bis 18 Uhr.</p>
<section class="cal" aria-labelledby="cal-h">
  <h2 id="cal-h">Wunschtermin aussuchen</h2>
  <div class="cal-head">
    <button type="button" class="cal-nav" id="cal-prev" aria-label="Vorheriger Monat">‹</button>
    <strong id="cal-title" aria-live="polite"></strong>
    <button type="button" class="cal-nav" id="cal-next" aria-label="Nächster Monat">›</button>
  </div>
  <div class="cal-grid" id="cal-grid"></div>
  <div class="slots" id="cal-slots" hidden>
    <p class="slots-title" id="slots-title"></p>
    <div class="slot-list" id="slot-list"></div>
  </div>
  <p class="cal-legend"><span class="dot busy"></span> ausgebucht <span class="dot part"></span> teilweise belegt <span class="dot free"></span> frei <span class="dot zu"></span> geschlossen. Tipp auf einen Tag, dann such dir eine Uhrzeit aus. Das ist eine Anfrage, fest ist der Termin erst, wenn ich ihn bestätige.</p>
</section>
<script>
{
  // Uhrzeiten, die angeboten werden: Mo–Fr und Sa/So
  const WERKTAG=['16:30','17:00','17:30','18:00','18:30'];
  const WOCHENENDE=['09:00','09:30','10:00','10:30','11:00','11:30','12:00','12:30','13:00','13:30','14:00','14:30','15:00','15:30','16:00','16:30','17:00','17:30','18:00'];
  const grid=document.getElementById('cal-grid'),title=document.getElementById('cal-title');
  const box=document.getElementById('cal-slots'),stitle=document.getElementById('slots-title'),slist=document.getElementById('slot-list');
  const names=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];
  const wds=['So','Mo','Di','Mi','Do','Fr','Sa'];
  const now=new Date(),today=new Date(now);today.setHours(0,0,0,0);
  let view=new Date(today.getFullYear(),today.getMonth(),1),busy={},picked=null;
  const p2=n=>String(n).padStart(2,'0');
  const key=d=>d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate());
  const ZU=SPERRTAGE_JSON;
  const slotsFor=d=>(d.getDay()%6===0?WOCHENENDE:WERKTAG);
  function taken(d,t){
    const b=busy[key(d)];if(!b)return false;if(b==='ganz')return true;
    if(+d===+today&&t<=p2(now.getHours())+':'+p2(now.getMinutes()))return true;
    return b.some(([a,e])=>t>=a&&t<e);
  }
  function state(d){
    if(d<today)return 'past';
    if(ZU[key(d)])return 'zu';
    const sl=slotsFor(d),free=sl.filter(t=>!taken(d,t)&&!(+d===+today&&t<=p2(now.getHours())+':'+p2(now.getMinutes())));
    if(!free.length)return 'busy';
    return free.length<sl.length?'part':'free';
  }
  function draw(){
    title.textContent=names[view.getMonth()]+' '+view.getFullYear();
    let h=['Mo','Di','Mi','Do','Fr','Sa','So'].map(t=>'<span class="wd">'+t+'</span>').join('');
    const off=(view.getDay()+6)%7;for(let i=0;i<off;i++)h+='<span></span>';
    const days=new Date(view.getFullYear(),view.getMonth()+1,0).getDate();
    for(let d=1;d<=days;d++){const dt=new Date(view.getFullYear(),view.getMonth(),d),c=state(dt),k=key(dt);
      const sel=picked===k?' sel':'';
      if(c==='zu'){h+='<button type="button" class="day zu'+sel+'" data-k="'+k+'" aria-label="'+d+'. '+names[dt.getMonth()]+', geschlossen">'+d+'</button>';continue;}
      h+=(c==='free'||c==='part')
        ?'<button type="button" class="day '+c+sel+'" data-k="'+k+'" aria-label="'+d+'. '+names[dt.getMonth()]+(c==='part'?', teilweise belegt':', frei')+'">'+d+'</button>'
        :'<span class="day '+c+'"'+(c==='busy'?' title="ausgebucht"':'')+'>'+d+'</span>';}
    grid.innerHTML=h;
    document.getElementById('cal-prev').disabled=view<=new Date(today.getFullYear(),today.getMonth(),1);
  }
  function showDay(k){
    picked=k;draw();
    const [y,m,dd]=k.split('-').map(Number),d=new Date(y,m-1,dd);
    if(ZU[k]){stitle.textContent=wds[d.getDay()]+', '+dd+'. '+names[m-1]+': '+ZU[k];slist.innerHTML='';box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'nearest'});return;}
    stitle.textContent=wds[d.getDay()]+', '+dd+'. '+names[m-1]+': Uhrzeit wählen';
    slist.innerHTML=slotsFor(d).map(t=>taken(d,t)||(+d===+today&&t<=p2(now.getHours())+':'+p2(now.getMinutes()))
      ?'<span class="slot off" title="belegt">'+t+'</span>'
      :'<button type="button" class="slot" data-t="'+t+'">'+t+'</button>').join('');
    box.hidden=false;box.scrollIntoView({behavior:'smooth',block:'nearest'});
  }
  grid.addEventListener('click',e=>{const b=e.target.closest('button.day');if(b)showDay(b.dataset.k)});
  slist.addEventListener('click',e=>{
    const b=e.target.closest('button.slot');if(!b)return;
    const [y,m,dd]=picked.split('-').map(Number),d=new Date(y,m-1,dd);
    const text=wds[d.getDay()]+', '+p2(dd)+'.'+p2(m)+'.'+y+', '+b.dataset.t+' Uhr';
    slist.querySelectorAll('.slot').forEach(x=>x.classList.toggle('sel',x===b));
    const f=document.querySelector('iframe[data-tally-src]');
    if(f){const u=f.dataset.tallySrc.split('&termin=')[0]+'&termin='+encodeURIComponent(text);f.dataset.tallySrc=u;f.src=u;}
    const n=document.getElementById('picked');n.textContent='Dein Wunschtermin: '+text+'. Ist unten im Formular schon eingetragen.';n.hidden=false;
    document.getElementById('anfrage').scrollIntoView({behavior:'smooth'});
  });
  document.getElementById('cal-prev').onclick=()=>{view=new Date(view.getFullYear(),view.getMonth()-1,1);draw()};
  document.getElementById('cal-next').onclick=()=>{view=new Date(view.getFullYear(),view.getMonth()+1,1);draw()};
  draw();
  fetch('belegt.json',{cache:'no-store'}).then(r=>r.json()).then(a=>{
    if(Array.isArray(a)){busy={};a.forEach(x=>busy[x]='ganz')}else busy=a||{};draw()}).catch(()=>{});
}
</script>
<h2 id="anfrage">Deine Anfrage</h2>
<p class="hint">Gut zu wissen: Entwürfe und Bilder schicke ich mit Wasserzeichen. Ohne Wasserzeichen kosten sie 20 € (werden beim Termin angerechnet), damit mein Motiv nicht woanders gestochen wird.</p>
<p class="note" id="picked" hidden></p>
<p class="note" id="flash-hinweis" hidden></p>
<div class="note" id="gutschein-hinweis" hidden><p><strong>Du bestellst:</strong> <b></b>. Das steht schon im Feld „Wunschzeitraum“.</p>
<p>So füllst du den Rest aus: Bei <strong>Motiv</strong> schreibst du, für wen der Gutschein ist und von wem, gern mit kurzem Gruß. Dazu, ob du <strong>bar oder per Überweisung</strong> zahlst und ob du ihn <strong>als PDF oder gedruckt</strong> möchtest. Bei Körperstelle und Größe einfach „Gutschein“ eintragen.</p>
<p>Ich melde mich dann mit den Zahlungsdetails. Infos zu Gutscheinen: <a href="gutschein.html">Gutschein verschenken</a>.</p></div>
<div class="tally-wrap">
  <iframe data-tally-src="https://tally.so/embed/X5DG2L?alignLeft=1&amp;hideTitle=1&amp;transparentBackground=1&amp;dynamicHeight=1" loading="lazy" width="100%" height="1400" frameborder="0" marginheight="0" marginwidth="0" title="Anfrage Tea-Rex Tattoo"></iframe>
</div>
<p class="hint">Formular lädt nicht? <a href="https://tally.so/r/X5DG2L">Hier direkt öffnen</a>.</p>
<script>
{
  // Flash-Anfrage: ?flash=depresso füllt das Feld Motiv vor (verstecktes Tally-Feld motiv)
  const FL=FLASH_NAMEN,k=new URLSearchParams(location.search).get('flash');
  if(k&&FL[k]){
    const f=document.querySelector('iframe[data-tally-src]');
    if(f){const [a,b]=f.dataset.tallySrc.split('&termin=');f.dataset.tallySrc=a+'&motiv='+encodeURIComponent('Flash: '+FL[k])+(b!==undefined?'&termin='+b:'');}
    const n=document.getElementById('flash-hinweis');
    n.textContent='Du fragst das Flash „'+FL[k]+'“ an. Das steht schon im Feld „Motiv“. Schreib gern dazu, '+(['kein-kommentar','trotzdem','restglut','kerzengerade'].includes(k)?'':'ob Black & Grey oder bunt und ')+'wo es hin soll.';
    n.hidden=false;
  }
}
</script>
<script>
{
  // Portfolio-Anfrage: ?portfolio=1 füllt das Feld Motiv vor
  if(new URLSearchParams(location.search).get('portfolio')){
    const f=document.querySelector('iframe[data-tally-src]');
    if(f){const [a,b]=f.dataset.tallySrc.split('&termin=');f.dataset.tallySrc=a+'&motiv='+encodeURIComponent('Portfolio-Platz: ')+(b!==undefined?'&termin='+b:'');}
    const n=document.getElementById('flash-hinweis');
    n.textContent='Du willst einen Portfolio-Platz. Das steht schon im Feld „Motiv“, schreib deine Idee einfach dahinter.';
    n.hidden=false;
  }
}
</script>
<script>
{
  // Gutschein-Bestellung: ?gutschein=100 oder ?gutschein=wunsch
  const g=new URLSearchParams(location.search).get('gutschein');
  if(g){
    const B=GUTSCHEIN_BONUS,bonus=B&&new Date()<=new Date(B.bis+'T23:59:59');
    const n=parseInt(g,10),betrag=n>=50?n+' €':'Wunschbetrag (ab 50 €)';
    const wert=bonus?(n>=50?', Wert '+(n+B.plus)+' € mit Start-Bonus':', plus '+B.plus+' € Start-Bonus'):'';
    const text='Gutschein '+betrag+wert;
    const f=document.querySelector('iframe[data-tally-src]');
    if(f)f.dataset.tallySrc=f.dataset.tallySrc.split('&termin=')[0]+'&termin='+encodeURIComponent(text);
    const box=document.getElementById('gutschein-hinweis');
    box.querySelector('b').textContent=text;box.hidden=false;
    document.getElementById('picked').hidden=true;
  }
}
</script>
<script>
{
  const s=document.createElement('script');s.src='https://tally.so/widgets/embed.js';
  s.onload=()=>{if(window.Tally)Tally.loadEmbeds()};
  s.onerror=()=>document.querySelectorAll('iframe[data-tally-src]').forEach(f=>f.src=f.dataset.tallySrc);
  document.body.appendChild(s);
}
</script>''').replace('SPERRTAGE_JSON', __import__('json').dumps(SPERRTAGE, ensure_ascii=False)).replace('FLASH_NAMEN', __import__('json').dumps({f: t for f,t,c in FLASH}, ensure_ascii=False)).replace('GUTSCHEIN_BONUS', (__import__('json').dumps({'bis': BONUS_BIS[0], 'plus': BONUS_BIS[2]}) if BONUS_BIS and BONUS_BIS[3] == '€' else 'null')))

page("preise.html","Preise & Ablauf",'''<h1>Preise &amp; Ablauf</h1>
<h2>Preise</h2>
<ul class="list">
  <li>Mindestpreis: 80 €</li>
  <li>Flash-Motive: Festpreis, steht beim Motiv</li>
  <li>Eigene Motive: 80 € pro Stunde. Bei größeren Motiven gern Festpreis nach Absprache.</li>
  <li>Anzahlung: 50 €, wird mit dem Endpreis verrechnet. Wie du die Anzahlung zahlst, schreib ich dir mit der Terminbestätigung.</li>
</ul>
<h2>Flash-Motiv sichern</h2>
<p>Verliebt in ein Flash, aber noch keinen Termin im Kopf? Mit den 50 € Anzahlung gehört es dir, auch ohne Datum. Auf der Website bekommt es dann den Stempel „Reserviert“, damit niemand mehr sehnsüchtig davor steht.</p>
<ul class="list">
  <li>Innerhalb von 3 Monaten machen wir einen Termin aus.</li>
  <li>Steht nach 3 Monaten kein Termin, ist das Motiv wieder frei und deine 50 € Anzahlung verfällt.</li>
</ul>
<h2>Termine</h2>
<p class="note"><strong>Bis Mai 2027:</strong> Mo bis Fr ab 16:30 Uhr, Sa und So von 9 bis 18 Uhr.</p>
<h2>Ablauf</h2>
<ol class="steps">
  <li><strong>Anfrage</strong> über das Formular.</li>
  <li><strong>Rückmeldung</strong> von mir mit Preis und Terminvorschlag.</li>
  <li><strong>Bestätigung</strong>: Du leistest die Anzahlung, dann steht dein Termin.</li>
  <li><strong>Termin</strong>: Wir besprechen Gesundheitliches und den Entwurf vor Ort, dann wird gestochen.</li>
</ol>
<h2>Gut zu wissen</h2>
<ul class="list">
  <li>Nur ab 18, bitte Ausweis mitbringen.</li>
  <li>Absagen oder verschieben bis spätestens 24 Stunden vorher. Danach verfällt die Anzahlung.</li>
  <li>Krank? Sag so früh wie möglich Bescheid, dann verschieben wir einmal kostenlos und die Anzahlung bleibt stehen. Wer ohne Nachricht nicht kommt, verliert sie.</li>
  <li>Entwürfe und Bilder schicke ich dir mit Wasserzeichen. Ohne Wasserzeichen bekommst du sie für 20 €, die beim Termin angerechnet werden. So bleibt mein Motiv da, wo es hingehört: bei mir und dann auf dir. 😉</li>
  <li>Ausgeschlafen, gegessen, kein Alkohol.</li>
</ul>''')

bonus_box = ""; tickets = ""
def _wert(b):
    if not BONUS_BIS: return b
    _h, _art = BONUS_BIS[2], BONUS_BIS[3]
    return b + (b*_h//100 if _art == "%" else _h)
for _b in (50, 100, 150):
    _extra = f'<small class="bonus">→ <b>{_wert(_b)} € Wert</b></small>' if BONUS_BIS else ""
    tickets += f'<a class="voucher" href="anfrage.html?gutschein={_b}#anfrage">{_b} €{_extra}</a>'
if BONUS_BIS:
    _d, _t, _h, _art = BONUS_BIS
    _plus = f"{_h} %" if _art == "%" else f"{_h} €"
    tickets += f'<a class="voucher wish" href="anfrage.html?gutschein=wunsch#anfrage">Wunsch&shy;betrag<small>ab 50 €</small><small class="bonus">+ {_plus} Bonus</small></a>'
    bonus_box = f'''<p class="note bonus" data-bis="{_d}"><strong>Start-Bonus:</strong> Bis zum {_t} gibt es {_plus} obendrauf. Du zahlst 100 €, verschenkst {_wert(100)} €. Du zahlst 50 €, verschenkst {_wert(50)} €.</p>'''
else:
    tickets += '<a class="voucher wish" href="anfrage.html?gutschein=wunsch#anfrage">Wunsch&shy;betrag<small>ab 50 €</small></a>'
_bis = BONUS_BIS[0] if BONUS_BIS else "2000-01-01"
bonus_script = f"<script>{{if(new Date()>new Date('{_bis}T23:59:59'))document.querySelectorAll('.bonus').forEach(b=>b.remove())}}</script>"
page("gutschein.html","Gutschein verschenken",f'''<h1>Gutschein verschenken</h1>
<p class="lead">Jemand wünscht sich ein Tattoo, und du weißt nicht welches? Verschenk einfach Tea-Rex-Guthaben. Das Motiv sucht sich die beschenkte Person dann selbst aus.</p>
<div class="vouchers">{tickets}</div>
{bonus_box}
{bonus_script}
<h2>So läuft es</h2>
<ol class="steps">
  <li>Tipp oben auf einen Betrag. Du landest im Anfrageformular, dein Gutschein ist dort schon eingetragen.</li>
  <li>Ich melde mich innerhalb von 2 Tagen mit den Zahlungsdetails. Zahlen kannst du bar oder per Überweisung.</li>
  <li>Sobald bezahlt ist, bekommst du den Gutschein als PDF zum Ausdrucken oder gedruckt zum Abholen.</li>
</ol>
<h2>Gut zu wissen</h2>
<ul class="list">
  <li>Gültig 3 Jahre: bis zum 31. Dezember des dritten Jahres nach dem Kauf.</li>
  <li>Einlösbar für alle Tattoos bei {NAME}, auch für Flash-Motive, die Anzahlung und Entwürfe ohne Wasserzeichen.</li>
  <li>Was übrig bleibt, bleibt als Guthaben auf dem Gutschein.</li>
  <li>Keine Barauszahlung. Weiterverschenken ist erlaubt.</li>
  <li>Du hast es dir anders überlegt? Du kannst den Kauf innerhalb von 14 Tagen ohne Angabe von Gründen widerrufen. Eine kurze Nachricht oder Mail an <a href="mailto:kleinfranziska90@gmail.com">kleinfranziska90@gmail.com</a> reicht, dann bekommst du dein Geld zurück.</li>
  <li>Die beschenkte Person muss beim Termin volljährig sein.</li>
  <li>Einlösen: einfach eine <a href="anfrage.html">Anfrage</a> stellen und die Gutscheinnummer dazuschreiben.</li>
</ul>
<p><a class="btn" href="anfrage.html?gutschein=100#anfrage">Gutschein bestellen</a></p>''')

page("nachsorge.html","Nachsorge",'''<h1>Nachsorge</h1>
<p>Dein neues Tattoo bekommt bei mir eine <strong>Second Skin</strong> (Suprasorb F). Das ist eine Art Duschpflaster, unter dem die Haut feucht abheilt. So geht es weiter:</p>
<ol class="steps">
  <li><strong>Drauflassen:</strong> Die Second Skin bleibt 3 bis 5 Tage drauf.</li>
  <li><strong>Hände desinfizieren</strong>, bevor du ans Tattoo gehst.</li>
  <li><strong>Folie ablösen:</strong> Eine Ecke vorsichtig anheben und die Folie flach nach unten wegziehen, sodass Luft darunter kommt. Nicht wie ein normales Pflaster gegen den Strich abreißen, eher geschmeidig dehnen und abziehen.</li>
  <li><strong>Abspülen:</strong> Mit lauwarmem Wasser gründlich abspülen, bei Bedarf kurz mit pH-neutraler Seife waschen.</li>
  <li><strong>Trocken tupfen:</strong> Mit Küchenrolle, nicht mit dem Handtuch.</li>
  <li><strong>Eincremen:</strong> Ab jetzt regelmäßig. Sobald es spannt, juckt oder krabbelt, sofort Creme drauf.</li>
</ol>
<h2>Bis zur Abheilung vermeiden</h2>
<p>Das alles beeinflusst, wie schön dein Tattoo am Ende aussieht:</p>
<ul class="list">
  <li>Nicht baden, bis alles komplett abgeheilt ist, mindestens 2 Wochen.</li>
  <li>Schwimmbad und Sauna: 4 bis 6 Wochen meiden.</li>
  <li>Keine direkte Sonne in den ersten 4 Wochen.</li>
  <li>Solarium bestenfalls erst nach 6 Wochen.</li>
  <li>Strand- und Meerurlaub erst nach 6 Wochen.</li>
</ul>
<h2>Welche Creme?</h2>
<p>Ich empfehle die <strong>Pegasus Tattoo Creme</strong> oder die <strong>Hustle Butter</strong>. Welche dir besser gefällt, ist Geschmackssache.</p>
<p>Fragen? <a href="kontakt.html">Schreib mir.</a></p>''')


# Galerie gestochener Tattoos: Bild nach gestochen/ legen und hier eintragen (Datei, Text). Nur mit Foto-Freigabe der Kundschaft!
GESTOCHEN = [("blumen-leo.webp","Brave Blüten, wilder Rahmen. 🐆"), ("libellen.webp","Oben Ordnung, unten Chaos. Die Schatten fehlen noch, da müssen sich die zwei erst einigen. 🖤 Teil 2 folgt."), ("schweisser.webp","Schutzmaske auf, Funken frei. ⚡"), ("tea-rex-hand.webp","Der Chef höchstpersönlich. Noch frisch verpackt. ☕")]
if GESTOCHEN:
    _gal = '<div class="grid">' + "\n".join(f'<figure class="card"><img src="gestochen/{f}" alt="Gestochenes Tattoo: {t}" loading="lazy"><figcaption>{t}</figcaption></figure>' for f,t in GESTOCHEN) + '</div>'
else:
    _gal = """<div class="baustelle">
  <div class="bs-board">
    <div class="bs-stripes" aria-hidden="true"></div>
    <div class="bs-dino" aria-hidden="true"><svg class="bs-helm" viewBox="0 0 100 60"><path d="M10 48C10 22 28 8 50 8s40 14 40 40Z" fill="#ffd21f" stroke="#3b1534" stroke-width="4" stroke-linejoin="round"/><path d="M50 8v40M34 12c-4 10-5 22-5 36M66 12c4 10 5 22 5 36" fill="none" stroke="#3b1534" stroke-width="3"/><rect x="2" y="46" width="96" height="10" rx="5" fill="#ffd21f" stroke="#3b1534" stroke-width="4"/></svg><img src="logo-dino.webp" alt="" width="160" height="151"></div>
    <p class="bs-title">Baustelle!</p>
    <p class="bs-text">Hier wird gerade fleißig gebaut. Bald siehst du hier Tattoos, die schon unter der Haut sind.</p>
    <p class="bs-small">Ich frag erst nach, ob ich die Fotos zeigen darf. Gut Ding will Weile haben. 🦖☕</p>
    <div class="bs-stripes" aria-hidden="true"></div>
  </div>
  <svg class="bs-cone c1" viewBox="0 0 50 60" aria-hidden="true"><path d="M25 4 40 50H10Z" fill="#ff7eb6" stroke="#3b1534" stroke-width="3" stroke-linejoin="round"/><path d="M19 22h12M15 36h20" stroke="#fff" stroke-width="5"/><rect x="3" y="50" width="44" height="7" rx="3" fill="#ff7eb6" stroke="#3b1534" stroke-width="3"/></svg>
  <svg class="bs-cone c2" viewBox="0 0 50 60" aria-hidden="true"><path d="M25 4 40 50H10Z" fill="#ff7eb6" stroke="#3b1534" stroke-width="3" stroke-linejoin="round"/><path d="M19 22h12M15 36h20" stroke="#fff" stroke-width="5"/><rect x="3" y="50" width="44" height="7" rx="3" fill="#ff7eb6" stroke="#3b1534" stroke-width="3"/></svg>
</div>"""
page("gestochen.html","Gestochen",f'''<h1>Schon unter der Haut</h1>
<p>Beweisfotos: Die haben's überlebt, und die Tattoos auch.</p>
{_gal}
<p>Lust auf dein eigenes? <a href="flash.html">Flash-Motive ansehen</a> oder <a href="anfrage.html">Anfrage stellen</a>.</p>''')

page("portfolio.html","Portfolio-Plätze",'''<h1>Portfolio-Plätze</h1>
<p>Haut mit Lust auf ein Foto? Ich vergebe ein paar davon an alle, die sich von mir tätowieren lassen und ihr neues Tattoo danach auch vor die Kamera halten.</p>
<p class="note" id="aktion"><strong>Nur für kurze Zeit: bis 28. Februar 2027.</strong></p>
<h2>So läuft's</h2>
<ol class="steps">
  <li>Du meldest dich über den Knopf unten und schreibst, was du dir vorstellst und wo es hin soll.</li>
  <li>Wir besprechen Motiv und Termin.</li>
  <li>Erst ein Tässchen. Dann ein bisschen Autsch.</li>
  <li>Ich fotografiere dein Tattoo, frisch oder abgeheilt.</li>
</ol>
<h2>Das bekommst du dafür</h2>
<p class="note"><strong>Du zahlst nur das Material, ab 30 €.</strong> Ganz umsonst ist es nicht, aber die Arbeit bekommst du geschenkt. Gerechnet wird nach Größe und Co., deinen Betrag sage ich dir vor dem Termin.</p>
<p>Eine Anzahlung brauchst du für einen Portfolio-Platz nicht.</p>
<h2>Das solltest du wissen</h2>
<ul class="list">
  <li>Du bist mindestens 18.</li>
  <li>Die Fotos sind fester Teil des Deals. Das unterschreibst du vor dem Stechen. Ohne Unterschrift kein Portfolio-Preis.</li>
  <li>Fotografiert wird das Tattoo, ohne Gesicht und ohne Namen.</li>
  <li>Zeigen darf ich die Fotos auf dieser Website, in meiner Mappe und im WhatsApp-Status.</li>
</ul>
<p><a class="btn" href="anfrage.html?portfolio=1">Ich will einen Platz</a></p>
<script>
// Portfolio-Aktion läuft Ende Februar 2027 aus
if(new Date()>=new Date(2027,2,1)){document.getElementById('aktion').textContent='Die Portfolio-Plätze sind gerade zu.';document.querySelector('a[href="anfrage.html?portfolio=1"]').parentElement.hidden=true;}
</script>''')

# alte Adresse weiterleiten
open(os.path.join(OUT,"modelle.html"),"w",encoding="utf-8").write('<!doctype html><html lang="de"><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=portfolio.html"><title>Portfolio-Plätze · Tea-Rex Tattoo</title><p><a href="portfolio.html">Weiter zu den Portfolio-Plätzen</a></p></html>')

page("faq.html","FAQ",'''<h1>Häufige Fragen</h1>
<p>Die Fragen, die mir am meisten gestellt werden. Deine ist nicht dabei? <a href="kontakt.html">Frag einfach.</a></p>
<p class="note">Frisch gestochen? Alles zur Pflege steht Schritt für Schritt auf der Seite <a href="nachsorge.html"><strong>Nachsorge</strong></a>.</p>
<div class="faqs">
  <details class="faq"><summary>Tut das weh?</summary><p>Ein bisschen, ja. Die meisten beschreiben es als Kratzen oder Brennen, gut auszuhalten. Stellen mit dünner Haut nah am Knochen (Rippen, Fuß, Handgelenk) piksen mehr als Oberarm oder Wade. Wir machen Pausen, wann immer du eine brauchst.</p></details>
  <details class="faq"><summary>Was kostet ein Tattoo?</summary><p>Flash-Motive haben einen Festpreis, der direkt beim <a href="flash.html">Motiv</a> steht. Eigene Motive kosten 80 € pro Stunde, der Mindestpreis liegt bei 80 €. Bei größeren Motiven machen wir vorab einen Festpreis aus, sobald ich weiß, wie lange ich ungefähr brauche. So gibt es keine Überraschung.</p></details>
  <details class="faq"><summary>Warum muss ich eine Anzahlung leisten?</summary><p>Die 50 € Anzahlung macht deinen Termin fest und wird komplett mit dem Endpreis verrechnet. Ohne Anzahlung steht der Termin noch nicht.</p></details>
  <details class="faq"><summary>Kann ich absagen oder verschieben?</summary><p>Klar, bis spätestens 24 Stunden vorher. Danach verfällt die Anzahlung, weil ich den Termin so kurzfristig nicht mehr vergeben kann.</p></details>
  <details class="faq"><summary>Was, wenn ich krank werde?</summary><p>Dann bleib bitte zu Hause und kurier dich aus, krank tätowieren ist für keinen gut. Sag mir so früh wie möglich Bescheid, dann verschieben wir deinen Termin einmal kostenlos und deine Anzahlung bleibt stehen. Ein Attest brauche ich nicht, ich vertraue dir. Wer ohne Nachricht nicht kommt, verliert die Anzahlung.</p></details>
  <details class="faq"><summary>Ab welchem Alter tätowierst du?</summary><p>Nur ab 18, ohne Ausnahme. Bitte bring zum Termin deinen Ausweis mit.</p></details>
  <details class="faq"><summary>Wann hast du Termine?</summary><p>Bis Mai 2027 Montag bis Freitag ab 16:30 Uhr, Samstag und Sonntag von 9 bis 18 Uhr. Im <a href="anfrage.html">Kalender</a> siehst du, was noch frei ist, und kannst dir direkt eine Uhrzeit aussuchen.</p></details>
  <details class="faq"><summary>Kann ich meine eigene Idee mitbringen?</summary><p>Unbedingt! Beschreib sie im Anfrageformular und lade gern Bilder als Inspiration hoch. Ich zeichne daraus deinen Entwurf. Entwürfe schicke ich mit Wasserzeichen, ohne Wasserzeichen kosten sie 20 €, die beim Termin angerechnet werden.</p></details>
  <details class="faq"><summary>Bekommt noch jemand mein Flash-Motiv?</summary><p>Nein. Jedes Flash-Motiv wird nur ein einziges Mal gestochen. Wenn es weg ist, ist es weg.</p></details>
  <details class="faq"><summary>Kann ich mir ein Flash sichern, ohne schon einen Termin zu haben?</summary><p>Ja. Mit den 50 € Anzahlung ist das Motiv deins und bekommt auf der Website den Stempel „Reserviert“. Innerhalb von 3 Monaten machen wir dann einen Termin aus. Steht nach 3 Monaten kein Termin, ist das Motiv wieder frei und deine 50 € Anzahlung verfällt. Mehr dazu unter <a href="preise.html">Preise &amp; Ablauf</a>.</p></details>
  <details class="faq"><summary>Darf ich jemanden mitbringen?</summary><p>Klar! Eine Begleitung zum Händchenhalten oder Quatschen ist herzlich willkommen.</p></details>
  <details class="faq"><summary>Wie bereite ich mich vor?</summary><p>Ausgeschlafen kommen, vorher gut essen, genug trinken und am Tag davor keinen Alkohol. Die Stelle sollte keinen Sonnenbrand haben. Gesundheitliches wie Allergien oder Medikamente besprechen wir persönlich vor dem Termin.</p></details>
  <details class="faq"><summary>Wie pflege ich mein Tattoo danach?</summary><p>Du bekommst von mir eine Second Skin drauf, alles Weitere steht Schritt für Schritt auf der Seite <a href="nachsorge.html">Nachsorge</a>. Und wenn beim Heilen was komisch aussieht: schreib mir einfach.</p></details>
</div>
<p><a class="btn" href="anfrage.html">Anfrage stellen</a></p>''')

page("kontakt.html","Kontakt",'''<h1>Kontakt</h1>
<p>Für Terminanfragen bitte das <a href="anfrage.html">Anfrageformular</a> nutzen.</p>
<p>Für alles andere: <a href="mailto:kleinfranziska90@gmail.com">kleinfranziska90@gmail.com</a></p>
<p>Das Studio ist in Mihla bei Eisenach. Es ist privat, Besuche gibt es nur mit vereinbartem Termin. Mit der Terminbestätigung bekommst du alles, was du für den Weg brauchst.</p>''')

page("impressum.html","Impressum",'''<h1>Impressum</h1>
<p>Angaben gemäß § 5 DDG</p>
<p>Tea-Rex Tattoo<br>Inhaberin: Franziska Hartleb<br>Feldstr. 17<br>99831 Amt Creuzburg</p>
<p>E-Mail: <a href="mailto:kleinfranziska90@gmail.com">kleinfranziska90@gmail.com</a><br>Telefon: 0174 6836993</p>
<p>Umsatzsteuer: Kleinunternehmerin nach § 19 UStG, es wird keine Umsatzsteuer ausgewiesen.</p>
<p>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV: Franziska Hartleb, Anschrift wie oben.</p>
<p>Besuche nur mit vereinbartem Termin.</p>''')

page("datenschutz.html","Datenschutz",'''<h1>Datenschutz&shy;erklärung</h1>
<h2>Verantwortliche</h2>
<p>Franziska Hartleb, Tea-Rex Tattoo<br>Feldstr. 17, 99831 Amt Creuzburg<br>E-Mail: kleinfranziska90@gmail.com, Telefon: 0174 6836993</p>
<h2>Kurz gesagt</h2>
<ul class="list">
  <li>Keine Cookies, keine Werbung, keine Social-Media-Plugins. Ich zähle nur, wie oft die Seiten aufgerufen werden, nicht wer du bist.</li>
  <li>Die Schrift liegt auf dieser Website selbst, es wird keine Verbindung zu Google Fonts aufgebaut.</li>
  <li>Daten aus deiner Anfrage nutze ich nur, um dir zu antworten und deinen Termin zu planen.</li>
</ul>
<h2>Hosting</h2>
<p>Diese Website wird über GitHub Pages bereitgestellt (GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie deine IP-Adresse, Datum und Uhrzeit sowie Browser-Informationen, um die Seite auszuliefern und vor Angriffen zu schützen. Rechtsgrundlage ist mein berechtigtes Interesse an einer sicheren, funktionierenden Website (Art. 6 Abs. 1 lit. f DSGVO). Eine Übermittlung in die USA ist möglich. GitHub stützt sich dafür auf das EU-US Data Privacy Framework bzw. EU-Standardvertragsklauseln. Mehr dazu: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>
<h2>Besucherzähler</h2>
<p>Damit ich sehe, ob hier überhaupt jemand vorbeischaut, zähle ich die Seitenaufrufe mit einem eigenen kleinen Zähler. Er läuft bei Netlify (Netlify, Inc., San Francisco, USA). Der Zähler setzt keine Cookies und speichert bei dir nichts auf dem Gerät.</p>
<p>Gespeichert werden nur der Tag und welche Seite aufgerufen wurde. Damit der Aufruf ankommt, verarbeitet Netlify technisch bedingt deine IP-Adresse und Browser-Informationen, auch in Server-Protokollen und zum Schutz vor Missbrauch. In meiner Zählung landen sie nicht. Ich sehe nur Zahlen, nicht wer du bist. Eine Übermittlung in die USA ist möglich.</p>
<p>Rechtsgrundlage ist mein berechtigtes Interesse zu wissen, ob die Website genutzt wird (Art. 6 Abs. 1 lit. f DSGVO). Du kannst dem jederzeit widersprechen: Öffne einmal <a href="index.html#ohne-mich">diesen Link</a>, dann wirst du auf diesem Gerät nicht mehr mitgezählt. Dafür merkt sich dein Browser nur diese Einstellung. Mehr dazu: <a href="https://www.netlify.com/privacy/">Datenschutz bei Netlify</a>.</p>
<h2>Anfrageformular</h2>
<p>Das Anfrageformular wird über Tally bereitgestellt (Tally BV, Belgien). Die Daten werden in der EU gespeichert. Erfasst werden: Name, Kontaktweg (Handynummer oder E-Mail), Beschreibung des Motivs, Körperstelle, ungefähre Größe, Wunschzeitraum, die Bestätigung, dass du volljährig bist, sowie Bilder oder Videos, die du freiwillig als Vorlage hochlädst.</p>
<p>Bitte schick über das Formular keine Gesundheitsdaten. Die bespreche ich persönlich vor dem Termin.</p>
<p>Rechtsgrundlage ist die Anbahnung eines Vertrags auf deine Anfrage hin (Art. 6 Abs. 1 lit. b DSGVO). Mit Tally besteht ein Vertrag zur Auftragsverarbeitung. Mehr dazu: <a href="https://tally.so/help/gdpr">Tally und DSGVO</a>.</p>
<p>Das Formular ist auf der Anfrageseite eingebettet. Beim Aufruf dieser Seite lädt dein Browser es direkt von Tally, dabei wird technisch bedingt deine IP-Adresse an Tally übermittelt.</p>
<h2>Gutschein-Bestellung</h2>
<p>Gutscheine bestellst du über dasselbe Anfrageformular (siehe oben). Dabei erfasse ich: deinen Namen, deinen Kontaktweg (Handynummer oder E-Mail), den Betrag, die gewünschte Zahlungsart und wie der Gutschein zu dir kommen soll, sowie freiwillig den Namen der beschenkten Person und einen kurzen Gruß für den Gutschein.</p>
<p>Ich nutze die Angaben, um dir die Zahlungsdetails zu schicken, den Gutschein auszustellen und ihn später beim Einlösen zuzuordnen. Rechtsgrundlage ist der Kaufvertrag (Art. 6 Abs. 1 lit. b DSGVO). Bankdaten schicke ich dir erst nach der Bestellung direkt, sie stehen nicht auf der Website. Ausgestellte Gutscheine (Nummer, Betrag, Käufer, Restwert) bewahre ich auf, bis sie eingelöst oder abgelaufen sind, und Zahlungsbelege so lange, wie es das Steuerrecht verlangt.</p>
<h2>Fotos von Tattoos</h2>
<p>Fotos von Tattoos zeige ich nur mit deinem schriftlichen Einverständnis, ohne Gesicht und ohne Namen (Art. 6 Abs. 1 lit. a DSGVO). Du kannst es jederzeit für die Zukunft widerrufen, dann nehme ich die Fotos runter. Bei Portfolio-Plätzen sind die Fotos Teil der schriftlichen Vereinbarung zum Portfolio-Preis (Art. 6 Abs. 1 lit. b DSGVO).</p>
<h2>Speicherdauer</h2>
<p>Kommt kein Termin zustande, lösche ich deine Anfrage samt Vorlagen spätestens nach 6 Monaten. Kommt ein Termin zustande, bewahre ich die Angaben so lange auf, wie es für den Termin, die Nachsorge und gesetzliche Aufbewahrungspflichten (z. B. für Rechnungen) nötig ist.</p>
<h2>Terminkalender</h2>
<p>Der Kalender auf der Anfrageseite zeigt nur, an welchen Tagen schon ein Termin vergeben ist. Er enthält keine Namen, Uhrzeiten oder sonstigen Angaben. Die Daten liegen als Datei auf dieser Website. Beim Anschauen wird keine Verbindung zu Google oder anderen Diensten aufgebaut.</p>
<h2>Kontakt per E-Mail oder Telefon</h2>
<p>Wenn du mir schreibst oder mich anrufst, verwende ich deine Angaben nur, um dein Anliegen zu bearbeiten (Art. 6 Abs. 1 lit. b oder f DSGVO).</p>
<h2>Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch. Eine Einwilligung kannst du jederzeit widerrufen. Schreib mir dafür einfach eine E-Mail.</p>
<p>Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel beim Thüringer Landesbeauftragten für den Datenschutz und die Informationsfreiheit (TLfDI).</p>
<p>Stand: Dezember 2026</p>''')
