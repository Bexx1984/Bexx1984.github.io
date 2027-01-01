#!/usr/bin/env python3
"""Buduje wielostronicową wersję zalewskiaudio.com.

Źródło treści: _build/index_jednostronicowy.html (dawna strona w jednym pliku).
Wynik: index.html, uslugi.html, realizacje.html, muzyka.html, o-mnie.html,
kontakt.html, style.css, site.js w katalogu głównym repozytorium.
Folder _build nie jest publikowany (GitHub Pages/Jekyll pomija foldery z "_").
Uruchom: python3 _build/build.py
"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(ROOT, '_build', 'index_jednostronicowy.html'), encoding='utf-8').read()
LINES = SRC.split('\n')


def lines(a, b):
    """Wiersze a..b (numeracja od 1, włącznie)."""
    return '\n'.join(LINES[a - 1:b])


def between(s, start, end):
    i = s.index(start)
    j = s.index(end, i)
    return s[i:j + len(end)]


def L(pl, en):
    return f'<span class="pl">{pl}</span><span class="en">{en}</span>'


# ---------------------------------------------------------------- CSS
css_orig = SRC[SRC.index('<style>') + 7:SRC.index('</style>')]
css_ab = between(SRC, '<style>.ab{', '</style>')[7:-8]
css_over = SRC[SRC.index('</style><style>:root{--bg:#080808') + 15:]
css_over = css_over[:css_over.index('</style>')]

LIGHT = r"""
/* ===== jasny motyw 2027 ===== */
:root{color-scheme:light;--bg:#f4f0e8;--bg2:#fbf9f4;--bg3:#ebe5d9;--ink:#1b1a17;--mut:#5b574f;--line:#dcd5c8;--vio:#1b1a17;--vio2:#0d6b45;--gold:#0d6b45;--ok:#2fae74;--on:#fbf9f4;--green:#0d6b45;--green2:#128452;--dark:#161513}
body{background:var(--bg);color:var(--ink);font-size:17px;line-height:1.65}
::selection{background:#0d6b4533}
.band{border-top:0;padding-block:clamp(56px,8vw,112px)}
.band.alt{background:var(--bg3)}
.btn:hover,.btn:focus-visible{background:var(--ink);color:var(--on)}
.btn.solid{background:var(--green);border-color:var(--green);color:#fff}
.btn.solid:hover,.btn.solid:focus-visible{background:var(--green2);border-color:var(--green2);color:#fff}
:focus-visible{outline-color:var(--green)}
nav{background:color-mix(in srgb,var(--bg) 90%,transparent);border-bottom:1px solid var(--line)}
nav .wrap{min-height:72px}
nav a.l{color:var(--mut);font-weight:500;position:relative}
nav a.l[aria-current=page]{color:var(--ink)}
nav a.l[aria-current=page]::after{content:"";position:absolute;left:0;right:0;bottom:2px;height:2px;border-radius:2px;background:var(--green)}
.lang button[aria-pressed=true]{background:var(--ink);color:var(--on)}
.menu-btn{display:none;flex:none;width:44px;height:44px;border:1px solid var(--line);border-radius:12px;background:var(--bg2);color:var(--ink);cursor:pointer;place-items:center}
.menu-btn svg{width:22px;height:22px;stroke:currentColor;fill:none;stroke-width:2;stroke-linecap:round}
.mnav{display:none}
@media(max-width:980px){
 .menu-btn{display:grid}
 .mnav{position:absolute;left:0;right:0;top:100%;background:var(--bg2);border-bottom:1px solid var(--line);box-shadow:0 30px 50px -30px #0003;padding:8px clamp(16px,5vw,62px) 20px}
 nav.open .mnav{display:grid}
 .mnav a{display:flex;justify-content:space-between;align-items:center;padding:14px 2px;border-bottom:1px solid var(--line);text-decoration:none;font:600 20px 'Barlow Condensed',sans-serif;text-transform:uppercase;color:var(--ink)}
 .mnav a[aria-current=page]{color:var(--green)}
 .mnav a::after{content:"→";color:var(--green);font-family:Barlow}
 .mnav .btn{margin-top:16px;justify-content:center;font-size:16px}
 .mnav .btn::after{content:none}
 nav > .wrap > .btn.solid{display:none}
}
@media(max-width:420px){nav .wrap{gap:8px}.menu-btn{width:40px;height:40px}}
.hero{background:radial-gradient(ellipse 80% 70% at 70% 0%,#fff9ee,transparent 60%),linear-gradient(180deg,var(--bg),var(--bg3));padding-block:clamp(40px,6vw,84px) clamp(48px,6vw,88px)}
.rings g{stroke:var(--green)}
.avail{background:var(--bg2);color:var(--ink)}
.avail i{box-shadow:0 0 0 4px #2fae7433}
.tab{background:var(--bg2);color:var(--mut)}
.tab[aria-selected=true]{background:var(--ink);border-color:var(--ink);color:var(--on)}
.reel{border:0;box-shadow:0 40px 80px -40px #1b1a1766,0 2px 6px #1b1a1714;background:#000}
.chip{background:var(--bg2)}
.chip:hover,.chip:focus-visible{border-color:var(--ink)}
.strip{background:var(--bg2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.card{background:var(--bg2);border:1px solid var(--line);box-shadow:0 1px 2px #1b1a170d}
.card:hover{border-color:#b8b0a2;box-shadow:0 24px 50px -34px #1b1a174d}
.card .ic{background:#0d6b4514;border:1px solid #0d6b4540}
.card .ic svg{stroke:var(--green)}
.thumb{background:var(--bg3)}
.play{border-color:var(--ink);color:var(--ink)}
.play:hover,.play:focus-visible{background:var(--ink);color:var(--on)}
.bar{background:var(--line)}
.deliv div{background:var(--bg2)}
.pr{background:var(--bg2)}
.gcv,.demo .vid{border:0;box-shadow:0 30px 60px -36px #1b1a1766}
form.brief{background:var(--bg2);box-shadow:0 30px 60px -40px #1b1a1740}
.f input,.f select,.f textarea{background:#fff;color:var(--ink)}
.f input:focus,.f select:focus,.f textarea:focus{border-color:var(--green);box-shadow:0 0 0 3px #0d6b451f}
.ab{background:#fff}
.ab-sw{background:var(--bg3)}
.ab-sw button[aria-pressed=true]{background:var(--ink);color:var(--on)}
.about img{border:0;box-shadow:0 30px 60px -30px #1b1a1766}
footer{background:var(--dark);color:#b9b2a5;border-top:0;padding-block:clamp(40px,6vw,64px)}
footer a{color:#f1e8d8}
footer .wrap{gap:18px}
footer .fnav{display:flex;flex-wrap:wrap;gap:8px 22px}
footer .fnav a{text-decoration:none;font-weight:500}
footer .fnav a:hover{color:#3cc184}
footer .legal{font-size:13px;max-width:100ch}
/* nagłówek podstrony */
.phead{padding-block:clamp(48px,7vw,96px) clamp(24px,3vw,40px);background:radial-gradient(ellipse 80% 90% at 85% 0%,#fff9ee,transparent 60%),linear-gradient(180deg,var(--bg),var(--bg))}
.phead h1{font-size:clamp(44px,6.4vw,80px);line-height:.98;margin-bottom:18px;max-width:18ch}
.phead .lead{font-size:19px;margin-bottom:0}
.phead + .band{padding-top:clamp(24px,3vw,40px)}
/* kafelki na stronie głównej */
.tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.tile{display:flex;flex-direction:column;gap:10px;padding:26px;border-radius:18px;background:var(--bg2);border:1px solid var(--line);text-decoration:none;color:var(--ink);transition:transform .2s,box-shadow .2s,border-color .2s;min-height:230px}
.tile:hover,.tile:focus-visible{transform:translateY(-3px);border-color:#b8b0a2;box-shadow:0 30px 60px -36px #1b1a1759;outline:none}
.tile .no{font:600 13px Barlow;letter-spacing:.14em;color:var(--green)}
.tile h3{font-size:30px}
.tile p{margin:0;color:var(--mut);font-size:16px}
.tile .go{margin-top:auto;font-weight:600;display:flex;align-items:center;gap:8px}
.tile .go::after{content:"→";color:var(--green);transition:transform .2s}
.tile:hover .go::after{transform:translateX(4px)}
.tile.me{flex-direction:column}
.tile.me img{width:64px;height:64px;border-radius:50%;object-fit:cover}
@media(max-width:1060px){.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.tiles{grid-template-columns:1fr}.tile{min-height:0}}
/* pasek zachęty */
.ctaband{background:var(--green);color:#f1e8d8;border-radius:24px;padding:clamp(28px,5vw,56px);display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center;justify-content:space-between}
.ctaband h2{color:#fff;margin:0 0 6px;font-size:clamp(30px,4vw,48px)}
.ctaband p{margin:0;color:#d9eadf;max-width:56ch}
.ctaband .btn{background:#f1e8d8;border-color:#f1e8d8;color:#0b3d28}
.ctaband .btn:hover,.ctaband .btn:focus-visible{background:#fff;border-color:#fff;color:#0b3d28}
/* szkolenia i narzędzia */
.kv{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.kv div{background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:24px}
.kv h3{font-size:22px;margin-bottom:10px}
.kv ul{margin:0;padding:0;list-style:none;display:grid;gap:8px;color:var(--mut)}
.kv li{padding-left:18px;position:relative}
.kv li::before{content:"";position:absolute;left:0;top:.7em;width:8px;height:2px;background:var(--green)}
.kv b{color:var(--ink);font-weight:600}
@media(max-width:760px){.kv{grid-template-columns:1fr}}
.contact .big a:hover{color:var(--green)}
.band.ctab{padding-block:clamp(8px,2vw,24px) clamp(56px,7vw,96px)}
.band.alt + .band.ctab,.band.ctab:first-child{padding-top:clamp(48px,6vw,80px)}
nav a.l{font-size:16px}
"""

css = css_orig + '\n' + css_ab + '\n' + css_over + '\n' + LIGHT
open(os.path.join(ROOT, 'style.css'), 'w', encoding='utf-8').write(css.strip() + '\n')

# ---------------------------------------------------------------- JS
js_main = SRC[SRC.index('<script>\n{') + 8:]
js_main = js_main[:js_main.index('</script>')]
js_ab = SRC[SRC.index('<script>(()=>{const P=') + 8:]
js_ab = js_ab[:js_ab.index('</script>')]

# zabezpieczenia: każdy element może nie istnieć na danej podstronie
rep = [
    ("$('cues-film').innerHTML=cueHtml(film.slice(0,3),'film');\n$('cues-gry').innerHTML=cueHtml(gry,'gry');",
     "if($('cues-film'))$('cues-film').innerHTML=cueHtml(film.slice(0,3),'film');\nif($('cues-gry'))$('cues-gry').innerHTML=cueHtml(gry,'gry');"),
    ("const v=$('v');let cur='film';", "const v=$('v');let cur='film';if(v){"),
    ("document.addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;setReel(b.dataset.reel,+b.dataset.t,true);$('reel').scrollIntoView({behavior:'smooth',block:'start'});});",
     "document.addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(!b)return;setReel(b.dataset.reel,+b.dataset.t,true);$('reel').scrollIntoView({behavior:'smooth',block:'start'});});\n}"),
    ("$('feat').innerHTML=", "if($('feat'))$('feat').innerHTML="),
    ("$('watch').addEventListener", "if($('watch'))$('watch').addEventListener"),
    ("$('assets').innerHTML=", "if($('assets'))$('assets').innerHTML="),
    ("$('tracks').innerHTML=", "if($('tracks'))$('tracks').innerHTML="),
    ("$('pres').innerHTML=", "if($('pres'))$('pres').innerHTML="),
    ("all.forEach((x,i)=>{\n $('p'+i).addEventListener", "all.forEach((x,i)=>{\n if(!$('p'+i))return;\n $('p'+i).addEventListener"),
    ("$('copy').addEventListener", "if($('copy'))$('copy').addEventListener"),
    ("$('brief').addEventListener", "if($('brief'))$('brief').addEventListener"),
    # tytuł strony zależny od podstrony
    ("document.title=l==='en'?'Piotr Zalewski – composer and sound designer | music for film, ads and games':'Piotr Zalewski – kompozytor i sound designer | muzyka do filmu, reklamy i gier';",
     "{const h=document.documentElement;if(h.dataset.tpl)document.title=l==='en'?h.dataset.ten:h.dataset.tpl;}"),
]
for a, b in rep:
    assert a in js_main, a[:60]
    js_main = js_main.replace(a, b, 1)

js_menu = """
{const n=document.querySelector('nav'),b=document.getElementById('menuBtn');
if(n&&b){b.addEventListener('click',()=>{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}});
n.querySelectorAll('.mnav a').forEach(a=>a.addEventListener('click',()=>{n.classList.remove('open');b.setAttribute('aria-expanded','false')}));}}
"""
js = js_main.strip() + '\n' + js_menu + '\n' + js_ab.strip() + '\n'
open(os.path.join(ROOT, 'site.js'), 'w', encoding='utf-8').write(js)

# ---------------------------------------------------------------- strony
PAGES = [
    # plik, etykieta menu PL, EN
    ('index.html', 'Start', 'Home'),
    ('uslugi.html', 'Usługi', 'Services'),
    ('realizacje.html', 'Realizacje', 'Work'),
    ('muzyka.html', 'Muzyka', 'Music'),
    ('o-mnie.html', 'O mnie', 'About'),
    ('kontakt.html', 'Kontakt', 'Contact'),
]

MENU_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'


def nav(cur):
    items = ''.join(
        f'<a class="l" href="{f}"{" aria-current=\"page\"" if f == cur else ""}>{L(pl, en)}</a>\n'
        for f, pl, en in PAGES[1:])
    mitems = ''.join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == cur else ""}>{L(pl, en)}</a>'
        for f, pl, en in PAGES)
    return (
        '<nav aria-label="Menu"><div class="wrap">\n'
        '<a class="logo" href="index.html"><img src="logo-jasne.svg?v=1" alt="Zalewski Audio – Piotr Zalewski" width="183" height="43" class="logo-img">'
        f'<small>{L("kompozytor · sound designer", "composer · sound designer")}</small></a>\n'
        + items +
        f'<a class="btn solid" href="kontakt.html">{L("Wycena", "Get a quote")}</a>\n'
        '<div class="lang" role="group" aria-label="Język / Language"><button type="button" id="lpl" aria-pressed="true">PL</button><button type="button" id="len" aria-pressed="false">EN</button></div>\n'
        f'<button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu">{MENU_SVG}</button>\n'
        f'<div class="mnav" id="mnav">{mitems}<a class="btn solid" href="kontakt.html">{L("Opisz projekt – wycena w 24 h", "Describe your project – quote in 24 h")}</a></div>\n'
        '</div></nav>\n')


FOOT_LEGAL = between(SRC, '<div><span class="pl">Fragmenty filmów', '</span></div>')


def footer():
    links = ''.join(f'<a href="{f}">{L(pl, en)}</a>' for f, pl, en in PAGES)
    return (
        '<footer><div class="wrap">\n'
        '<img src="logo-3d.svg" alt="Zalewski Audio" width="235" height="70" loading="lazy" style="display:block">\n'
        f'<div class="fnav">{links}</div>\n'
        '<div><a href="mailto:zalewskiaudio@gmail.com">zalewskiaudio@gmail.com</a> · <a href="tel:+48884019628">+48 884 019 628</a> · '
        '<a href="https://soundcloud.com/bexx12">SoundCloud</a> · <a href="https://bexx1.bandcamp.com">Bandcamp</a> · <a href="https://www.youtube.com/@bexx1774">YouTube</a></div>\n'
        f'<div class="legal">{FOOT_LEGAL[5:-6]}</div>\n'
        '<div>© 2027 Piotr Zalewski · Bydgoszcz · zalewskiaudio.com</div>\n'
        '</div></footer>\n')


# JSON-LD: dzielimy na stronę główną i usługi (FAQ)
ld = json.loads(SRC[SRC.index('<script type="application/ld+json">') + 35:SRC.index('</script>')])
faq = [n for n in ld['@graph'] if n['@type'] == 'FAQPage'][0]
faq['@id'] = 'https://zalewskiaudio.com/uslugi.html#faq'
faq['url'] = 'https://zalewskiaudio.com/uslugi.html'
ld_home = {'@context': ld['@context'], '@graph': [n for n in ld['@graph'] if n['@type'] != 'FAQPage']}
for n in ld_home['@graph']:
    if n['@type'] == 'ProfessionalService':
        n['logo'] = 'https://zalewskiaudio.com/logo-jasne.svg'
ld_faq = {'@context': ld['@context'], '@graph': [faq]}

HEAD_FONTS = ('<link rel="preload" href="fonts/barlow-condensed-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
              '<link rel="preload" href="fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n')

OLD_HASH = """<script>(()=>{const m={'#uslugi':'uslugi.html','#proces':'uslugi.html#proces','#faq':'uslugi.html#faq','#realizacje':'realizacje.html','#gry':'realizacje.html#gry','#dema':'realizacje.html#dema','#o-mnie':'o-mnie.html','#muzyka':'muzyka.html','#ghostchop':'muzyka.html#ghostchop','#kontakt':'kontakt.html'};const t=m[location.hash];if(t)location.replace(t)})()</script>\n"""


def page(fname, title_pl, title_en, desc, body, ld_obj=None, extra_head=''):
    url = 'https://zalewskiaudio.com/' + ('' if fname == 'index.html' else fname)
    head = (
        '<!DOCTYPE html>\n'
        f'<html lang="pl" data-tpl="{title_pl}" data-ten="{title_en}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        f'<title>{title_pl}</title>\n<meta name="description" content="{desc}">\n'
        f'<link rel="canonical" href="{url}">\n<meta name="theme-color" content="#f4f0e8">\n'
        f'<meta property="og:type" content="website">\n<meta property="og:url" content="{url}">\n'
        f'<meta property="og:title" content="{title_pl}">\n<meta property="og:description" content="{desc}">\n'
        '<meta property="og:image" content="https://zalewskiaudio.com/og.jpg?v=3">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
        + HEAD_FONTS + extra_head +
        '<link rel="stylesheet" href="style.css?v=1">\n'
        + (f'<script type="application/ld+json">\n{json.dumps(ld_obj, ensure_ascii=False, indent=1)}\n</script>\n' if ld_obj else '')
        + '</head>\n<body>\n\n')
    html = head + nav(fname) + '\n<main>\n' + body + '\n</main>\n\n' + footer() + '<script src="site.js?v=1"></script>\n</body>\n</html>\n'
    open(os.path.join(ROOT, fname), 'w', encoding='utf-8').write(html)


def phead(eyebrow, h1, lead):
    return (f'<header class="phead"><div class="wrap">\n<div class="eyebrow">{eyebrow}</div>\n'
            f'<h1>{h1}</h1>\n<p class="lead">{lead}</p>\n</div></header>\n')


def ctaband(h2, p, btn, href='kontakt.html'):
    return (f'<section class="band ctab"><div class="wrap"><div class="ctaband"><div><h2>{h2}</h2><p>{p}</p></div>'
            f'<a class="btn" href="{href}">{btn}</a></div></div></section>\n')


CTA_DEFAULT = ctaband(L('Masz projekt?', 'Got a project?'),
                      L('Napisz, czego potrzebujesz i na kiedy. Odpowiadam w ciągu doby, ze stałą wyceną.',
                        'Tell me what you need and when. I reply within a day with a fixed quote.'),
                      L('Opisz projekt', 'Describe your project'))

# --- fragmenty ze starej strony
hero = lines(464, 493)
hero = hero.replace('<span class="pl">Przyjmuję zlecenia od stycznia 2027</span><span class="en">Taking projects from January 2027</span>',
                    L('Przyjmuję nowe zlecenia', 'Taking on new projects'))
hero = hero.replace('href="#kontakt"', 'href="kontakt.html"')
strip = lines(495, 498)
svc_sec = lines(500, 532)
real_sec = lines(534, 557)
about_sec = lines(559, 572)
proc_sec = lines(574, 589)
music_sec = lines(591, 596)
gc_sec = lines(598, 612)
faq_sec = lines(614, 630)
contact_sec = lines(632, 669)

# ---------------------------------------------------------------- index.html
tiles = (
    '<section class="band"><div class="wrap">\n'
    f'<div class="eyebrow">{L("Na stronie", "On this site")}</div>\n'
    f'<h2>{L("Wybierz, co chcesz zobaczyć", "Pick where to go")}</h2>\n'
    f'<p class="lead">{L("Wszystko podzieliłem na krótkie zakładki – bez długiego przewijania.", "Everything is split into short pages – no endless scrolling.")}</p>\n'
    '<div class="tiles">\n'
    f'<a class="tile" href="uslugi.html"><span class="no">01</span><h3>{L("Usługi", "Services")}</h3><p>{L("Film i reklama, audio do gier, podcasty, muzyka do bibliotek. Jak pracuję, formaty i prawa, FAQ.", "Film and ads, game audio, podcasts, library music. How I work, formats and rights, FAQ.")}</p><span class="go">{L("Zobacz usługi", "See services")}</span></a>\n'
    f'<a class="tile" href="realizacje.html"><span class="no">02</span><h3>{L("Realizacje", "Work")}</h3><p>{L("Sceny filmowe, spot reklamowy, redesign dźwięku gry i projekt audio w FMOD.", "Film scenes, an ad spot, a game sound redesign and an FMOD audio project.")}</p><span class="go">{L("Zobacz realizacje", "See the work")}</span></a>\n'
    f'<a class="tile" href="muzyka.html"><span class="no">03</span><h3>{L("Muzyka", "Music")}</h3><p>{L("Moje utwory jako Bexx i GHOST CHOP – darmowy sampler, który zbudowałem.", "My tracks as Bexx and GHOST CHOP – the free sampler I built.")}</p><span class="go">{L("Posłuchaj", "Listen")}</span></a>\n'
    f'<a class="tile me" href="o-mnie.html"><img src="piotr-zalewski.jpg" alt="" width="64" height="64" loading="lazy"><h3>{L("O mnie", "About")}</h3><p>{L("Kim jestem, skąd przyszedłem do muzyki filmowej, szkolenia i dyplom.", "Who I am, how I got into film music, training and diploma.")}</p><span class="go">{L("Poznaj mnie", "Meet me")}</span></a>\n'
    '</div>\n</div></section>\n')

home_body = hero + '\n\n' + strip + '\n\n' + tiles + CTA_DEFAULT
page('index.html',
     'Piotr Zalewski – kompozytor i sound designer | muzyka do filmu, reklamy i gier',
     'Piotr Zalewski – composer and sound designer | music for film, ads and games',
     'Piotr Zalewski – kompozytor i sound designer. Muzyka do filmu i reklamy, audio do gier (SFX, muzyka adaptacyjna, FMOD), obróbka podcastów, jingle i utwory do bibliotek muzyki. Showreele i szybka wycena.',
     home_body, ld_home, OLD_HASH)

# ---------------------------------------------------------------- uslugi.html
svc_inner = svc_sec
svc_inner = re.sub(r'<div class="eyebrow">.*?</div>\n<h2>.*?</h2>\n<p class="lead">.*?</p>\n', '', svc_inner, count=1, flags=re.S)
svc_head = phead(L('Usługi', 'Services'), L('W czym mogę pomóc', 'How I can help'),
                 L('Każde zlecenie zaczynam od briefu i krótkiego szkicu, żebyś usłyszał kierunek, zanim powstanie całość. Wycenę podaję z góry – bez niespodzianek na końcu.',
                   'Every project starts with a brief and a short sketch, so you hear the direction before the full piece is made. You get a fixed quote up front – no surprises at the end.'))
uslugi_body = (svc_head + svc_inner + '\n\n' + proc_sec.replace('class="band"', 'class="band alt"', 1) + '\n\n' + faq_sec + '\n\n' + CTA_DEFAULT)
page('uslugi.html', 'Usługi – muzyka do filmu, audio do gier, podcasty | Piotr Zalewski',
     'Services – film music, game audio, podcasts | Piotr Zalewski',
     'Muzyka do filmu i reklamy, audio do gier z projektem FMOD, obróbka podcastów i muzyka do bibliotek. Jak pracuję, formaty plików, prawa i najczęstsze pytania.',
     uslugi_body, ld_faq)

# ---------------------------------------------------------------- realizacje.html
reel_block = lines(486, 491)  # zakładki showreel + wideo + chipy
real = real_sec
real = real.replace('<section class="band" id="realizacje"><div class="wrap">\n'
                    '<div class="eyebrow"><span class="pl">Realizacje</span><span class="en">Selected work</span></div>\n', '')
real = real.replace('<h2><span class="pl">Film i reklama</span><span class="en">Film &amp; advertising</span></h2>',
                    '<section class="band alt" id="film"><div class="wrap">\n<h2><span class="pl">Film i reklama</span><span class="en">Film &amp; advertising</span></h2>', 1)
real = real.replace('\n<h3 class="sub" id="gry">', '\n</div></section>\n\n<section class="band" id="gry"><div class="wrap">\n<h2 class="h2sub">', 1)
real = real.replace('<span class="en">Game audio</span></h3>', '<span class="en">Game audio</span></h2>', 1)
real = real.replace('\n<h3 class="sub" id="dema">', '\n</div></section>\n\n<section class="band alt" id="dema"><div class="wrap">\n<h2>', 1)
real = real.replace('<span class="en">Style demos</span></h3>', '<span class="en">Style demos</span></h2>', 1)
real_head = phead(L('Realizacje', 'Selected work'), L('Muzyka pod obraz i dźwięk do gier', 'Music to picture and sound for games'),
                  L('Wybrane prace: sceny filmowe, spot reklamowy, redesign dźwięku gry i projekt audio w FMOD. Kliknij fragment, żeby obejrzeć go w showreelu.',
                    'Selected work: film scenes, an ad spot, a game sound redesign and an FMOD audio project. Click a piece to watch it in the reel.'))
real_body = (real_head + '<section class="band" id="showreel"><div class="wrap" id="reel">\n' + reel_block + '\n</div></section>\n\n'
             + real + '\n\n' + CTA_DEFAULT)
page('realizacje.html', 'Realizacje – showreel, film, reklama, gry | Piotr Zalewski',
     'Work – showreel, film, ads, games | Piotr Zalewski',
     'Showreele i wybrane realizacje Piotra Zalewskiego: muzyka do scen filmowych i reklamy, redesign dźwięku gry, projekt audio w FMOD i dema stylów.',
     real_body)

# ---------------------------------------------------------------- muzyka.html
mus = music_sec
mus = re.sub(r'<div class="eyebrow">.*?</div>\n<h2>.*?</h2>\n<p class="lead">.*?</p>\n', '', mus, count=1, flags=re.S)
mus_head = phead(L('Muzyka', 'Music'), L('Moje utwory i narzędzia', 'My tracks and tools'),
                 L('Fragmenty utworów elektronicznych, które wydaję jako Bexx – po 30 sekund. Pełne wersje są na SoundCloudzie i Bandcampie. Niżej GHOST CHOP, mój własny sampler.',
                   '30-second previews of the electronic music I release as Bexx. Full versions are on SoundCloud and Bandcamp. Below: GHOST CHOP, my own sampler.'))
mus_body = mus_head + mus + '\n\n' + gc_sec.replace('class="band"', 'class="band alt"', 1) + '\n\n' + CTA_DEFAULT
page('muzyka.html', 'Muzyka – Bexx i sampler GHOST CHOP | Piotr Zalewski',
     'Music – Bexx and the GHOST CHOP sampler | Piotr Zalewski',
     'Utwory elektroniczne Piotra Zalewskiego wydawane jako Bexx oraz GHOST CHOP – darmowy sampler do UK garage i oldschool rave (firmware VIBE FM, VST3/AU/CLAP).',
     mus_body)

# ---------------------------------------------------------------- o-mnie.html
ab = about_sec.replace('<section class="band" id="o-mnie">', '<section class="band phead-like" id="o-mnie">', 1)
ab = ab.replace('<h2><span class="pl">Cześć, tu Piotr</span><span class="en">Hi, I\'m Piotr</span></h2>',
                '<h1 class="abh1"><span class="pl">Cześć, tu Piotr</span><span class="en">Hi, I\'m Piotr</span></h1>', 1)
ab = ab.replace('href="#kontakt"', 'href="kontakt.html"').replace(' loading="lazy"', '')
kv = (
    '<section class="band alt"><div class="wrap">\n'
    f'<h2>{L("Szkolenia i warsztat", "Training and setup")}</h2>\n'
    '<div class="kv">\n'
    f'<div><h3>{L("Szkolenia", "Training")}</h3><ul>'
    f'<li><b>{L("Muzyka do filmu i seriali TV", "Music for Film &amp; TV")}</b> – {L("Skvot, 2026, prowadzący Marcin Gałażyn; dyplom z wyróżnieniem", "Skvot, 2026, taught by Marcin Gałażyn; diploma with distinction")}</li>'
    f'<li><b>Music &amp; Sound Design in Gamedev</b> – Skvot</li></ul>'
    f'<p style="margin:16px 0 0"><a class="btn" href="dyplom-muzyka-do-filmu.jpg" target="_blank" rel="noopener">{L("Zobacz dyplom", "View diploma")}</a></p></div>\n'
    f'<div><h3>{L("Narzędzia", "Tools")}</h3><ul>'
    '<li><b>FL Studio</b> – DAW</li><li><b>FMOD</b> – audio do gier / game audio middleware</li>'
    f'<li><b>Elektron</b> – {L("syntezatory", "synths")}</li><li><b>Neumann NDH 30 · Kali IN-5</b> – {L("odsłuch", "monitoring")}</li></ul></div>\n'
    '</div>\n</div></section>\n')
ab_css = '<style>.phead-like{background:radial-gradient(ellipse 80% 90% at 85% 0%,#fff9ee,transparent 60%)}.abh1{font-size:clamp(44px,6vw,76px);line-height:.98;margin-bottom:18px}</style>\n'
omnie_body = ab + '\n\n' + kv + CTA_DEFAULT
page('o-mnie.html', 'O mnie – Piotr Zalewski, kompozytor i sound designer z Bydgoszczy',
     'About – Piotr Zalewski, composer and sound designer from Poland',
     'Piotr Zalewski – tworzy muzykę od 2010 roku, absolwent kursu „Muzyka do filmu i seriali TV” (Skvot) z wyróżnieniem. Domowe studio w Bydgoszczy, praca zdalna po polsku i angielsku.',
     omnie_body, None, ab_css)

# ---------------------------------------------------------------- kontakt.html
con = contact_sec
con = re.sub(r'<div class="eyebrow">.*?</div>\n<h2>.*?</h2>\n<p class="lead">.*?</p>\n', '', con, count=1, flags=re.S)
con_head = phead(L('Kontakt', 'Contact'), L('Porozmawiajmy o Twoim projekcie', 'Let\'s talk about your project'),
                 L('Napisz, czego potrzebujesz i na kiedy. Odpowiadam w ciągu doby.', 'Tell me what you need and when. I reply within a day.'))
page('kontakt.html', 'Kontakt i wycena | Piotr Zalewski – muzyka i dźwięk',
     'Contact and quote | Piotr Zalewski – music and sound',
     'Kontakt z Piotrem Zalewskim: zalewskiaudio@gmail.com, +48 884 019 628. Krótki brief i stała wycena w ciągu doby.',
     con_head + con)

print('OK')
