#!/usr/bin/env python3
"""Genereert de complete goudprijs-site als statische HTML.
Gebruik:  python build.py 111.65            (prijs 24k in euro per gram)
          python build.py 111.65 "2 december 2026"
Pas DOMEIN aan naar je eigen domein voordat je live gaat."""
import sys, os, json, datetime, shutil

DOMEIN = "https://goudprijs.live"
SITE = "Goudprijs.live"
NAAM = "Goudprijs.live"
EMAIL = "info@goudprijs.live"   # zorg dat dit adres bestaat
ADSENSE_CLIENT = ""     # bijv. "ca-pub-1234567890123456", pas invullen na goedkeuring
COOKIEBANNER = True     # False als je de gratis toestemmingstool van Google (AdSense > Privacy en berichten) gebruikt
OZ = 31.1035
MAANDEN = ["januari","februari","maart","april","mei","juni","juli","augustus","september","oktober","november","december"]

P = float(sys.argv[1]) if len(sys.argv) > 1 else 111.65
try:
    from zoneinfo import ZoneInfo
    d = datetime.datetime.now(ZoneInfo("Europe/Amsterdam"))
except Exception:           # geen tijdzonedata beschikbaar: gebruik lokale tijd
    d = datetime.datetime.now()
STAND = sys.argv[2] if len(sys.argv) > 2 else f"{d.day} {MAANDEN[d.month-1]} {d.year}, {d.strftime('%H:%M')}"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")

def f(x, dec=2):
    s = f"{x:,.{dec}f}"
    return "€ " + s.replace(",", "X").replace(".", ",").replace("X", ".")
def g(x, dec=3):
    s = f"{x:,.{dec}f}".rstrip("0").rstrip(".")
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

KARAAT = {
 24: (999, "baren, munten en beleggingsgoud", "Puur goud is zacht en wordt daarom nauwelijks in sieraden verwerkt. Je vindt het vooral als goudbaar en als belegging."),
 22: (916, "gouden munten zoals de Krugerrand en sieraden uit onder meer India", "22 karaat is harder dan puur goud, maar heeft nog steeds een diepe, warmgele kleur."),
 18: (750, "luxe sieraden, horloges en trouwringen", "18 karaat is de standaard bij veel juweliers in het hogere segment. Het combineert veel goud met genoeg hardheid voor dagelijks gebruik."),
 14: (585, "de meeste sieraden die in Nederland worden verkocht", "14 karaat is verreweg het meest voorkomende gehalte bij Nederlandse sieraden, ringen en kettingen. Dat maakt het ook het gehalte waarvoor het vaakst naar de waarde wordt gezocht."),
 10: (417, "sieraden uit de Verenigde Staten", "10 karaat bevat iets meer dan 41% goud. Het is stevig en relatief goedkoop."),
 9:  (375, "Britse en Ierse sieraden", "9 karaat bevat 37,5% goud en wordt vooral in het Verenigd Koninkrijk gebruikt."),
 8:  (333, "goedkope sieraden en oudere stukken", "8 karaat bevat een derde goud. Het zit nog net boven de ondergrens waarbij iets in Europa als gouden sieraad mag worden verkocht."),
}
MUNTEN = [
 ("gouden-tientje-waarde","Gouden tientje","Gouden tientje",6.72,900,6.048,
  "Het gouden tientje is de Nederlandse gouden munt van 10 gulden, geslagen onder koningin Wilhelmina. Het is de bekendste gouden munt van Nederland en wordt veel gekocht en verkocht."),
 ("gouden-vijfje-waarde","Gouden vijfje","Gouden vijfje",3.36,900,3.024,
  "Het gouden vijfje is de gouden munt van 5 gulden. Het is half zo zwaar als een tientje en daardoor minder bekend, maar het bevat wel net zo goed fijn goud."),
 ("krugerrand-waarde","Krugerrand","Krugerrand 1 oz",33.93,916.7,OZ,
  "De Krugerrand uit Zuid-Afrika is de bekendste beleggingsmunt ter wereld. Eén munt van 1 troy ounce bevat precies 31,1035 gram fijn goud."),
 ("napoleon-20-francs-waarde","Napoleon 20 francs","Napoleon 20 francs",6.4516,900,5.806,
  "De gouden Napoleon van 20 francs is een Franse gouden munt die al lang als beleggingsmunt populair is. Er zijn veel varianten, met verschillende koppen en jaartallen."),
 ("gouden-soeverein-waarde","Gouden soeverein","Gouden soeverein",7.98805,916.7,7.322,
  "De gouden soeverein is een Britse gouden munt. Hij bevat ruim 7 gram fijn goud en is wereldwijd bekend. Sommige jaartallen zijn extra gewild bij verzamelaars."),
 ("gouden-dukaat-waarde","Gouden dukaat","Gouden dukaat",3.4909,983,3.431,
  "De gouden dukaat is een oude gouden munt met een zeer hoog goudgehalte van ongeveer 98,3%. In Nederland wordt nog steeds een gouden dukaat geslagen."),
]

CSS = """:root{--bg:#fbf9f3;--card:#fff;--tx:#1c1a14;--mut:#6b644f;--ac:#8f6a00;--hi:#f3e6b8;--bd:#e4dcc4;color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#15130d;--card:#1e1b12;--tx:#f0e9d4;--mut:#a89f84;--ac:#e2b947;--hi:#3a3115;--bd:#37301d}}
*{box-sizing:border-box}html{scroll-padding-top:70px}
body{margin:0;background:var(--bg);color:var(--tx);font:17px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--ac)}a:focus-visible,button:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
header{border-bottom:1px solid var(--bd);background:var(--card)}
.w{max-width:820px;margin:0 auto;padding:0 18px}
nav{display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;padding:14px 0}
nav .logo{font:700 1.15rem Georgia,"Times New Roman",serif;color:var(--tx);text-decoration:none;margin-right:auto}
nav a{font-size:.95rem;text-decoration:none;color:var(--mut)}nav a:hover{color:var(--ac)}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;line-height:1.2}
h1{font-size:clamp(1.8rem,5vw,2.5rem);margin:.9em 0 .3em}h2{font-size:1.35rem;margin:1.8em 0 .5em}
.lead{color:var(--mut);font-size:1.08rem;margin-top:0}
.price{background:var(--hi);border-radius:6px;padding:22px 24px;margin:20px 0}
.price .v{font:700 clamp(2.6rem,10vw,4rem)/1.05 Georgia,serif;color:var(--tx)}
.price .l{color:var(--mut);font-size:.95rem}
.ad{border:1px dashed var(--bd);color:var(--mut);text-align:center;padding:28px 10px;font-size:.85rem;margin:26px 0;min-height:110px}
.tw{overflow-x:auto;border:1px solid var(--bd);border-radius:6px;background:var(--card)}
table{border-collapse:collapse;width:100%;font-size:.97rem}
th,td{padding:10px 14px;text-align:right;white-space:nowrap;border-bottom:1px solid var(--bd)}
th:first-child,td:first-child{text-align:left}th{font-weight:600;color:var(--mut);font-size:.9rem}
tr:last-child td{border-bottom:0}td:first-child{font-weight:600}
.note{color:var(--mut);font-size:.9rem}
details{border-bottom:1px solid var(--bd);padding:10px 0}summary{cursor:pointer;font-weight:600}
.more{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}
.more a{display:block;padding:6px 12px;border:1px solid var(--bd);border-radius:999px;text-decoration:none;font-size:.92rem;background:var(--card)}
footer{margin-top:50px;border-top:1px solid var(--bd);padding:24px 0 40px;color:var(--mut);font-size:.9rem}
@media (prefers-reduced-motion:no-preference){a{transition:color .15s}}
"""

def _head_ads():
    if COOKIEBANNER:
        return '<script src="/consent.js" defer></script>'
    if ADSENSE_CLIENT:
        return ('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='
                + ADSENSE_CLIENT + '" crossorigin="anonymous"></script>')
    return ""
HEAD_ADS = _head_ads()
COOKIELINK = ' · <a href="#" id="cookie-instellingen">Cookie-instellingen</a>' if COOKIEBANNER else ""

CONSENT_JS = """(function(){
var KEY='gp_consent',CLIENT='__CLIENT__';
function load(){if(!CLIENT||window.__adsLoaded)return;window.__adsLoaded=1;
var s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';
s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+CLIENT;document.head.appendChild(s);}
function get(){try{return localStorage.getItem(KEY)}catch(e){return null}}
function set(v){try{localStorage.setItem(KEY,v)}catch(e){}}
function close(){var b=document.getElementById('cb');if(b)b.remove();}
function show(){close();var b=document.createElement('div');b.id='cb';b.className='cb';b.setAttribute('role','dialog');b.setAttribute('aria-label','Cookies');
b.innerHTML='<p>Wij gebruiken cookies voor advertenties via Google AdSense. Dat doen we alleen met jouw toestemming. <a href="/privacy.html">Lees meer</a></p><div><button type="button" id="cb-no">Weigeren</button> <button type="button" id="cb-yes" class="p">Accepteren</button></div>';
document.body.appendChild(b);
document.getElementById('cb-yes').onclick=function(){set('yes');close();load();};
document.getElementById('cb-no').onclick=function(){set('no');close();};}
var c=get();if(c==='yes')load();else if(c!=='no')show();
document.addEventListener('click',function(e){if(e.target&&e.target.id==='cookie-instellingen'){e.preventDefault();show();}});
})();
"""

CB_CSS = """
.cb{position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--card);border-top:1px solid var(--bd);padding:14px 18px;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:center;font-size:.92rem}
.cb p{margin:0;max-width:560px}.cb button{font:inherit;padding:8px 16px;border-radius:6px;border:1px solid var(--bd);background:var(--bg);color:var(--tx);cursor:pointer}
.cb button.p{background:var(--ac);color:var(--bg);border-color:var(--ac)}
.art li{margin:.3em 0}.byline{color:var(--mut);font-size:.9rem;margin-top:-.2em}
"""

def kslug(k): return f"goudprijs-{k}-karaat-per-gram.html"
PAGES = []  # (url, title)

def nav():
    return ('<header><div class="w"><nav aria-label="Hoofdmenu"><a class="logo" href="/">'+SITE+'</a>'
            '<a href="/">Per gram</a><a href="/'+kslug(14)+'">14 karaat</a><a href="/'+kslug(18)+'">18 karaat</a>'
            '<a href="/'+kslug(24)+'">24 karaat</a><a href="/gouden-tientje-waarde.html">Gouden tientje</a>'
            '<a href="/goudprijs-per-kilo.html">Per kilo</a></nav></div></header>')

def more(exclude=None):
    items = [("/", "Goudprijs per gram")]
    items += [("/"+kslug(k), f"{k} karaat") for k in KARAAT]
    items += [(f"/{m[0]}.html", m[1]) for m in MUNTEN]
    items += [("/goudprijs-per-kilo.html","Goudprijs per kilo"),("/goudprijs-per-ounce.html","Goudprijs per ounce")]
    items += [("/"+u, t) for u, t in ARTIKELEN]
    li = "".join(f'<li><a href="{u}">{t}</a></li>' for u, t in items if u != exclude)
    return f'<h2>Meer goudprijzen</h2><ul class="more">{li}</ul>'

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>"+"".join(f"<td>{c}</td>" for c in row)+"</tr>" for row in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def faq_html(faqs):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs)

def page(url, title, desc, h1, lead, label, value, body, faqs, home=False):
    PAGES.append(("/" + ("" if url == "index.html" else url), title))
    ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faqs]}
    canon = f"{DOMEIN}/" + ("" if url == "index.html" else url)
    html = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{HEAD_ADS}
</head>
<body>
{nav()}
<main class="w">
<h1>{h1}</h1>
<p class="lead">{lead}</p>
<div class="price"><div class="l">{label}</div><div class="v">{value}</div><div class="l">Stand: {STAND}</div></div>
{body}
<h2>Veelgestelde vragen</h2>
{faq_html(faqs)}
{more("/" + ("" if url == "index.html" else url))}
</main>
<footer><div class="w"><p><a href="/over-ons.html">Over ons</a> · <a href="/contact.html">Contact</a> · <a href="/privacy.html">Privacyverklaring</a>{COOKIELINK}</p>Bron: berekend uit de internationale goudprijs. Prijzen zijn indicatief en geen advies om te kopen of verkopen. Opkopers en juweliers hanteren een eigen marge.</div></footer>
</body>
</html>"""
    with open(os.path.join(OUT, url), "w", encoding="utf-8") as fh:
        fh.write(html)

STANDAARD_FAQ = [("Waarom betaalt een goudkoper minder dan de goudprijs?",
  "De goudprijs op deze pagina is de spotprijs voor puur goud. Een opkoper moet goud testen, smelten en doorverkopen en rekent daarvoor een marge. Vraag daarom altijd meerdere aanbieders om een bod.")]

def infopage(url, title, desc, h1, body):
    PAGES.append(("/" + url, title))
    html = f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {SITE}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMEIN}/{url}">
<link rel="stylesheet" href="/style.css">
{HEAD_ADS}
</head>
<body>
{nav()}
<main class="w">
<h1>{h1}</h1>
{body}
</main>
<footer><div class="w"><p><a href="/over-ons.html">Over ons</a> · <a href="/contact.html">Contact</a> · <a href="/privacy.html">Privacyverklaring</a>{COOKIELINK}</p>Prijzen zijn indicatief en geen advies om te kopen of verkopen.</div></footer>
</body>
</html>"""
    open(os.path.join(OUT, url), "w", encoding="utf-8").write(html)

ARTIKELEN = [
 ("goud-verkopen-waar-op-letten.html", "Goud verkopen: waar let je op?"),
 ("gehalte-sieraad-herkennen-stempel.html", "Gehalte van een gouden sieraad herkennen aan de stempel"),
 ("waarom-verandert-de-goudprijs.html", "Waarom verandert de goudprijs?"),
]

def artikel(url, h1, desc, body):
    titel = dict(ARTIKELEN)[url]
    infopage(url, titel, desc, h1, f'<p class="byline">Bijgewerkt: {STAND} · {SITE}</p>' + body)

def artikelen():
    p14 = P*14/24
    artikel("goud-verkopen-waar-op-letten.html", "Goud verkopen: waar let je op?",
      "Je goud verkopen zonder te veel te verliezen? Zo bepaal je de waarde, vergelijk je biedingen en herken je een eerlijk bod.",
      f"""<p class="lead">Oud goud verkopen is eenvoudig, maar de prijzen die kopers bieden lopen flink uiteen. Met een paar stappen weet je wat je goud waard is en kun je een bod goed beoordelen.</p>
<h2>1. Weet welk gehalte je hebt</h2>
<p>De waarde hangt af van het gehalte. Een sieraad van 14 karaat is veel minder waard per gram dan een van 18 karaat. Het gehalte staat meestal op een stempel in het sieraad. In ons artikel over <a href="/gehalte-sieraad-herkennen-stempel.html">het gehalte herkennen aan de stempel</a> lees je hoe dat werkt.</p>
<h2>2. Weeg het goud</h2>
<p>Gebruik een keukenweegschaal die op 0,1 gram nauwkeurig is. Weeg sieraden zonder stenen, want edelstenen en parels tellen niet mee als goud. Een ring met een steen weegt dus meer dan het goud erin.</p>
<h2>3. Reken de goudwaarde uit</h2>
<p>Vermenigvuldig het gewicht met de prijs per gram voor jouw karaat. Op {STAND} was dat voor 14 karaat ongeveer {f(p14)} per gram, dus 10 gram 14 karaat goud heeft een goudwaarde van ongeveer {f(p14*10)}. Bekijk de actuele prijzen op de <a href="/">goudprijs per gram</a> en op de pagina voor <a href="/goudprijs-14-karaat-per-gram.html">14 karaat</a> of <a href="/goudprijs-18-karaat-per-gram.html">18 karaat</a>.</p>
<h2>4. Vraag meerdere biedingen</h2>
<p>Een goudkoper betaalt altijd minder dan de goudwaarde, omdat hij het goud moet testen, smelten en doorverkopen. Hoeveel minder, verschilt per koper. Vraag daarom aan minstens drie aanbieders een bod en vergelijk het met jouw eigen berekening.</p>
<h2>5. Let op bij het bod</h2>
<ul class="art">
<li>Vraag op welke goudprijs en welk gehalte het bod is gebaseerd.</li>
<li>Laat je goud bij voorkeur voor je ogen wegen en testen.</li>
<li>Voel je niet onder druk gezet om meteen te beslissen. De goudprijs verandert elke dag, maar een dag wachten kost zelden veel.</li>
<li>Een serieuze koper vraagt om een legitimatiebewijs. Dat hoort bij de regels tegen witwassen.</li>
</ul>
<h2>Is het meer waard dan de goudwaarde?</h2>
<p>Dat kan. Antieke sieraden, merkjuwelen en zeldzame munten hebben soms een verzamelwaarde die hoger is dan het goud zelf. Laat zulke stukken eerst taxeren voordat je ze laat smelten.</p>""")

    rows = [[f"{m}", f"{k} karaat", f"{g(m/10,1)}%"] for k, (m, _, _) in KARAAT.items()]
    artikel("gehalte-sieraad-herkennen-stempel.html", "Gehalte van een gouden sieraad herkennen aan de stempel",
      "Zo lees je de stempel in een gouden sieraad: 585 is 14 karaat, 750 is 18 karaat. Met overzicht van alle gehaltes.",
      "<p class=\"lead\">Bijna elk gouden sieraad heeft een klein stempeltje dat het goudgehalte aangeeft. Als je weet waar je moet kijken, zie je binnen een minuut wat je hebt.</p>"
      "<h2>Waar zit de stempel?</h2>"
      "<p>Bij een ring staat hij aan de binnenkant van de band. Bij kettingen en armbanden zit hij op het slotje of op een klein plaatje bij het slot. Bij oorbellen vind je hem op de pen of op de achterkant. Gebruik een loep of de camera van je telefoon, want de cijfers zijn klein en soms versleten.</p>"
      "<h2>Wat betekenen de cijfers?</h2>"
      "<p>Het getal geeft aan hoeveel promille van het metaal goud is. 585 betekent 585 delen goud op 1.000, dus 58,5%. Dat is 14 karaat. Soms staat er in plaats daarvan het aantal karaat, bijvoorbeeld 14K.</p>"
      + table(["Stempel","Karaat","Goudgehalte"], rows)
      + "<p>Bekijk wat elk gehalte waard is op de <a href=\"/\">goudprijs per gram</a>.</p>"
      "<h2>Aanvullende tekens</h2>"
      "<p>Naast het gehalte staat vaak ook een merkteken of meesterteken van de maker. Dat zegt iets over de herkomst en soms over de leeftijd van het sieraad, maar niets over het gehalte.</p>"
      "<h2>Pas op voor verguld goud</h2>"
      "<p>Letters als GP, GEP, HGE of RGP wijzen erop dat het sieraad verguld is. Er zit dan maar een dun laagje goud op een ander metaal, en de goudwaarde is vrijwel nul. Een stempel als 925 duidt op zilver, niet op goud.</p>"
      "<h2>Geen stempel?</h2>"
      "<p>Dan kun je het gehalte niet zomaar zien. Sommige oudere of buitenlandse sieraden zijn nooit gestempeld, of de stempel is weggesleten. Een juwelier of goudkoper kan het gehalte met een test vaststellen. Een magneet bewijst niets: goud is niet magnetisch, maar veel nepmetalen ook niet.</p>")

    artikel("waarom-verandert-de-goudprijs.html", "Waarom verandert de goudprijs?",
      "Waarom stijgt en daalt de goudprijs? De belangrijkste factoren: dollar, rente, inflatie, onrust op de markten en vraag.",
      f"""<p class="lead">De prijs van goud beweegt de hele handelsdag door en ligt alleen stil als de markten dicht zijn. Een paar factoren bepalen vooral waar de prijs heen gaat.</p>
<h2>De dollar en de euro</h2>
<p>Goud wordt wereldwijd in dollars per troy ounce (31,1035 gram) verhandeld. De prijs in euro per gram hangt dus ook af van de koers tussen dollar en euro. Wordt de euro sterker ten opzichte van de dollar, dan daalt de goudprijs in euro, ook als de dollarprijs gelijk blijft.</p>
<h2>Rente</h2>
<p>Goud levert zelf geen rente of dividend op. Als de rente op spaargeld en obligaties stijgt, wordt goud ten opzichte daarvan minder aantrekkelijk. Als de rente daalt, juist meer.</p>
<h2>Inflatie</h2>
<p>Veel beleggers kopen goud als bescherming tegen koopkrachtverlies. Bij stijgende prijzen neemt de vraag naar goud daarom vaak toe.</p>
<h2>Onrust en onzekerheid</h2>
<p>Bij oorlog, politieke spanning of onrust op de beurzen kiezen beleggers vaak voor goud als veilige haven. Dat kan de prijs snel omhoog duwen. Als de spanning afneemt, kan de prijs ook weer dalen.</p>
<h2>Vraag en aanbod</h2>
<p>Centrale banken, beleggers, de sieradenindustrie en de techniek zorgen samen voor de vraag. Het aanbod komt uit mijnen en uit hergebruikt goud. Omdat er maar langzaam nieuw goud bij komt, kunnen verschuivingen in de vraag de prijs sterk beïnvloeden.</p>
<h2>Een voorbeeld uit de praktijk</h2>
<p>Begin 2026 kwam de goudprijs boven de 140 euro per gram. Op 1 november 2026 lag hij volgens GoldRepublic rond de 111,65 euro per gram. Zo zie je dat de prijs in een paar maanden flink kan bewegen, ook zonder dat goud zelf verandert.</p>
<h2>Wat betekent dit voor jou?</h2>
<p>Wil je goud verkopen, dan loont het om de prijs een tijdje te volgen. Bekijk de actuele <a href="/">goudprijs per gram</a> en lees in ons artikel <a href="/goud-verkopen-waar-op-letten.html">waar je op moet letten bij het verkopen van goud</a>. Niemand kan voorspellen waar de prijs heen gaat, dus dit is geen beleggingsadvies.</p>""")

def artikelen_index_html():
    li = "".join(f'<li><a href="/{u}">{t}</a></li>' for u, t in ARTIKELEN)
    return '<h2>Handig om te weten</h2><ul class="art">' + li + '</ul>'

def infopages():
    infopage("over-ons.html", "Over ons", f"Over {SITE}: wie wij zijn, waar de goudprijzen vandaan komen en hoe wij ze berekenen.",
      "Over ons",
      f"""<p class="lead">{SITE} laat zien wat goud waard is, in gewone taal en zonder gedoe.</p>
<h2>Wie wij zijn</h2>
<p>{SITE} is een Nederlandse website over de goudprijs. We merkten dat het lastig is om snel te zien wat een gram 14 karaat, een gouden tientje of een kilo goud waard is, en maakten daarom deze site.</p>
<h2>Wat je hier vindt</h2>
<p>De actuele goudprijs per gram in euro, voor puur goud en voor 8, 9, 10, 14, 18 en 22 karaat. Daarnaast de goudwaarde van bekende gouden munten zoals het gouden tientje, de Krugerrand en de Napoleon, en de prijs per kilo en per troy ounce.</p>
<h2>Hoe wij de prijzen berekenen</h2>
<p>De basis is de internationale goudprijs voor puur goud, omgerekend naar euro per gram. De prijs voor een lager karaat is het gehalte aan goud maal die prijs: 14 karaat is bijvoorbeeld 14/24 van de prijs van puur goud. Bij munten rekenen we met het gewicht aan fijn goud dat erin zit. Bij elke prijs staat de datum van de laatste stand.</p>
<h2>Wat je moet weten</h2>
<p>De prijzen op deze site zijn de waarde van het goud zelf (de spotprijs). Een goudkoper of juwelier rekent een marge en betaalt dus minder dan de prijs die je hier ziet. Munten worden vaak met een opslag verkocht. Wij verkopen of kopen zelf geen goud en geven geen beleggingsadvies. Vergelijk altijd meerdere aanbieders voordat je iets verkoopt.</p>
<h2>Een fout gevonden?</h2>
<p>Zie je een prijs die niet klopt, of mis je iets? Laat het ons weten via de <a href="/contact.html">contactpagina</a>.</p>""")
    infopage("contact.html", "Contact", f"Contact opnemen met {SITE}.", "Contact",
      f"""<p class="lead">Heb je een vraag, een opmerking of zie je een fout? Stuur ons een bericht.</p>
<p>E-mail: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p>We proberen binnen enkele werkdagen te reageren. Let op: wij kopen of verkopen zelf geen goud en kunnen geen persoonlijk advies geven over de verkoop van jouw goud.</p>""")
    infopage("privacy.html", "Privacyverklaring", f"Privacyverklaring van {SITE}: welke gegevens wij verzamelen en welke cookies er worden gebruikt.", "Privacyverklaring",
      f"""<p class="lead">Wij gaan zorgvuldig om met jouw gegevens. Hieronder lees je wat er gebeurt als je deze website bezoekt.</p>
<h2>Wie is verantwoordelijk</h2>
<p>{NAAM}, bereikbaar via <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Welke gegevens verzamelen wij</h2>
<p>Wij vragen je niet om een account of persoonsgegevens. Wanneer je ons mailt, gebruiken we je e-mailadres en bericht alleen om te antwoorden. De server waarop de site draait kan technische gegevens opslaan, zoals je IP-adres, browsertype en de pagina's die je bekijkt.</p>
<h2>Advertenties en cookies</h2>
<p>Deze website gebruikt Google AdSense om advertenties te tonen. Google en haar partners kunnen cookies of vergelijkbare technieken gebruiken om advertenties te tonen die bij je passen en om het bereik te meten. Dat gebeurt alleen als je daar toestemming voor geeft in onze cookiemelding. Je kunt je keuze op elk moment wijzigen. Meer informatie over hoe Google gegevens gebruikt vind je in het privacybeleid van Google.</p>
<h2>Jouw rechten</h2>
<p>Je mag ons vragen om inzage in je gegevens, om correctie of om verwijdering. Stuur daarvoor een e-mail naar {EMAIL}. Je kunt ook een klacht indienen bij de Autoriteit Persoonsgegevens.</p>
<h2>Wijzigingen</h2>
<p>We kunnen deze verklaring aanpassen. De meest recente versie staat altijd op deze pagina.</p>""")

def build():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    open(os.path.join(OUT, "style.css"), "w").write(CSS + CB_CSS)
    if COOKIEBANNER:
        open(os.path.join(OUT, "consent.js"), "w").write(CONSENT_JS.replace("__CLIENT__", ADSENSE_CLIENT))

    # Home: goudprijs per gram
    rows = [[f'<a href="/{kslug(k)}">{k} karaat</a>', str(v[0]), f(P*k/24), f(P*k/24*10)] for k, v in KARAAT.items()]
    body = ("<h2>Goudprijs per gram per karaat</h2>" + table(["Karaat","Gehalte","Per gram","Per 10 gram"], rows)
      + "<h2>Goudprijs per hoeveelheid en munt</h2>"
      + table(["Item","Fijn goud","Waarde"],
          [["1 gram","1 g",f(P)],["1 kilo","1.000 g",f(P*1000,0)],["1 troy ounce",g(OZ)+" g",f(P*OZ,0)]]
          + [[f'<a href="/{m[0]}.html">{m[2]}</a>', g(m[5])+" g", f(P*m[5])] for m in MUNTEN])
      + '<p class="note">Waarde op basis van de goudprijs en het gehalte aan fijn goud. Munten worden in de handel vaak met een opslag verkocht.</p>'
      + artikelen_index_html()
      + "<h2>Wat bepaalt de goudprijs per gram?</h2>"
      "<p>Goud wordt wereldwijd verhandeld in dollars per troy ounce (31,1035 gram). De prijs in euro per gram hangt daarom af van de internationale goudprijs en de wisselkoers tussen dollar en euro. Rente, inflatie en onrust op de markten hebben veel invloed op de koers.</p>"
      "<h2>Wat betekent karaat?</h2>"
      "<p>Karaat geeft aan hoeveel van een sieraad echt goud is. 24 karaat is puur goud. 18 karaat bevat 75% goud, 14 karaat 58,5% en 8 karaat 33,3%. Hoe lager het karaat, hoe lager de prijs per gram.</p>")
    faqs = [("Wat is de goudprijs per gram vandaag?", f"Op {STAND} is de prijs voor 1 gram puur goud (24 karaat) ongeveer {f(P)}."),
            ("Wat is 1 gram 14 karaat goud waard?", f"1 gram 14 karaat goud is op {STAND} ongeveer {f(P*14/24)} waard."),
            ("Wat is 1 gram 18 karaat goud waard?", f"1 gram 18 karaat goud is op {STAND} ongeveer {f(P*18/24)} waard.")] + STANDAARD_FAQ
    page("index.html", f"Goudprijs per gram vandaag: {f(P)} (24 karaat) | {SITE}",
         f"De goudprijs per gram is vandaag {f(P)} voor 24 karaat. Bekijk ook de prijs per gram voor 14, 18 en 22 karaat en voor gouden munten.",
         "Goudprijs per gram vandaag", "De actuele goudprijs in euro per gram, voor elk karaat en voor de bekendste gouden munten.",
         "Puur goud (24 karaat), per gram", f(P), body, faqs, home=True)

    # Karaatpagina's
    for k, (m, gebruik, extra) in KARAAT.items():
        p = P*k/24; pct = k/24*100
        body = (f"<h2>Wat is {k} karaat goud?</h2><p>{k} karaat goud bevat {g(pct,1)}% zuiver goud (gehalte {m}). {extra} Je vindt dit gehalte vooral bij {gebruik}.</p>"
          + f"<h2>Goudprijs {k} karaat per hoeveelheid</h2>"
          + table(["Gewicht","Waarde"], [[f"{x} gram", f(p*x)] for x in (1,2,5,10,20,50,100)])
          + f'<p class="note">De waarde is de goudwaarde van het metaal. Wat je bij verkoop krijgt, is lager door de marge van de koper.</p>'
          + f"<h2>Zo reken je het zelf uit</h2><p>De prijs voor {k} karaat is {k}/24 van de prijs van puur goud. Dat is {f(P)} × {k} ÷ 24 = {f(p)} per gram.</p>")
        faqs = [(f"Wat is 1 gram {k} karaat goud waard?", f"Op {STAND} is 1 gram {k} karaat goud ongeveer {f(p)} waard."),
                (f"Hoeveel goud zit er in {k} karaat?", f"{k} karaat goud bestaat voor {g(pct,1)}% uit puur goud."),
                (f"Wat is 10 gram {k} karaat goud waard?", f"10 gram {k} karaat goud is op {STAND} ongeveer {f(p*10)} waard.")] + STANDAARD_FAQ
        page(kslug(k), f"Goudprijs {k} karaat per gram: {f(p)} | {SITE}",
             f"1 gram {k} karaat goud is vandaag {f(p)} waard. Bekijk de goudprijs voor {k} karaat per gram, 10 gram en 100 gram.",
             f"Goudprijs {k} karaat per gram", f"Wat is {k} karaat goud waard? De prijs per gram en per hoeveelheid, berekend uit de actuele goudprijs.",
             f"{k} karaat goud, per gram", f(p), body, faqs)

    # Munten
    for slug, naam, kort, gew, geh, fijn, tekst in MUNTEN:
        w = P*fijn
        body = (f"<h2>Wat is de {naam.lower()} waard?</h2><p>{tekst}</p>"
          + "<h2>Gegevens</h2>" + table(["Eigenschap","Waarde"],
              [["Gewicht", g(gew,3)+" gram"],["Gehalte", g(geh,1)+"/1000"],["Fijn goud", g(fijn,3)+" gram"],["Goudwaarde", f(w)]])
          + "<h2>Goudwaarde en verkoopprijs</h2><p>De goudwaarde is het gewicht aan fijn goud keer de goudprijs per gram: "
            f"{g(fijn,3)} × {f(P)} = {f(w)}. Handelaren verkopen munten meestal met een opslag, en kopen ze met een afslag. Voor zeldzame jaartallen kan een verzamelaar meer betalen.</p>")
        faqs = [(f"Wat is een {naam.lower()} waard?", f"De goudwaarde van een {naam.lower()} is op {STAND} ongeveer {f(w)}."),
                (f"Hoeveel fijn goud zit er in een {naam.lower()}?", f"Er zit ongeveer {g(fijn,3)} gram fijn goud in, bij een totaalgewicht van {g(gew,3)} gram.")] + STANDAARD_FAQ
        page(f"{slug}.html", f"{naam} waarde: {f(w)} goudwaarde | {SITE}",
             f"Wat is een {naam.lower()} waard? De goudwaarde is vandaag {f(w)}. Bekijk gewicht, gehalte en fijn goud.",
             f"{naam} waarde", f"De actuele goudwaarde van de {naam.lower()}, berekend uit de goudprijs per gram.",
             f"Goudwaarde {naam.lower()}", f(w), body, faqs)

    # Kilo en ounce
    page("goudprijs-per-kilo.html", f"Goudprijs per kilo: {f(P*1000,0)} | {SITE}",
         f"1 kilo goud is vandaag {f(P*1000,0)} waard (24 karaat). Bekijk ook de prijs per kilo voor 18 en 14 karaat.",
         "Goudprijs per kilo", "Wat kost een kilo goud? De prijs voor puur goud en voor lagere karaten.",
         "1 kilo puur goud", f(P*1000,0),
         "<h2>Goudprijs per kilo per karaat</h2>" + table(["Karaat","Per kilo"], [[f"{k} karaat", f(P*k/24*1000,0)] for k in KARAAT])
         + "<h2>Goudbaren</h2><p>Een goudbaar van 1 kilo is een veelgebruikte maat bij beleggers en banken. Kleinere baren van 1, 10, 50 of 100 gram zijn toegankelijker, maar kosten per gram meestal meer.</p>",
         [("Wat kost een kilo goud?", f"Op {STAND} kost 1 kilo puur goud ongeveer {f(P*1000,0)}.")] + STANDAARD_FAQ)
    page("goudprijs-per-ounce.html", f"Goudprijs per ounce: {f(P*OZ,0)} | {SITE}",
         f"1 troy ounce goud is vandaag {f(P*OZ,0)} waard. Bekijk de goudprijs per ounce en per gram.",
         "Goudprijs per ounce", "De prijs van een troy ounce goud in euro, de standaardmaat in de goudhandel.",
         "1 troy ounce goud", f(P*OZ,0),
         "<h2>Wat is een troy ounce?</h2><p>Een troy ounce is 31,1035 gram. Dat is iets zwaarder dan de gewone ounce van 28,35 gram. Goud wordt altijd in troy ounces genoteerd, meestal in dollars.</p>"
         + table(["Hoeveelheid","Waarde"], [["1/10 ounce", f(P*OZ/10,0)],["1/4 ounce", f(P*OZ/4,0)],["1/2 ounce", f(P*OZ/2,0)],["1 ounce", f(P*OZ,0)]]),
         [("Hoeveel gram is een troy ounce?", "Een troy ounce is 31,1035 gram."),
          ("Wat kost een ounce goud?", f"Op {STAND} kost 1 troy ounce goud ongeveer {f(P*OZ,0)}.")] + STANDAARD_FAQ)

    infopages()
    artikelen()
    # robots + sitemap
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMEIN}/sitemap.xml\n")
    iso = d.date().isoformat()
    urls = "".join(f"<url><loc>{DOMEIN}{u}</loc><lastmod>{iso}</lastmod></url>\n" for u, _ in PAGES)
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
    print(f"{len(PAGES)} pagina's gebouwd in {OUT} (24k = {f(P)}, stand {STAND})")

build()
