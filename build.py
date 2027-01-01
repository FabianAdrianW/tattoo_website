# -*- coding: utf-8 -*-
"""NASZA Tattoo Shop: generator statycznej strony.
Uruchom: python3 build.py  ->  dist/
Treści (studio, artyści, prace, goście, PMU, FAQ, strona główna) są w content/*.json
i edytuje je panel Pages CMS (.pages.yml). Zdjęcia wgrane przez panel leżą w content/media/,
a build sam robi z nich wersje WebP/JPG w kilku rozmiarach.
"""
import json, shutil, html, pathlib, datetime, hashlib, re, unicodedata

ROOT = pathlib.Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
SITE = "https://naszatattooshop.pl"          # [DO UZUPEŁNIENIA: potwierdzić domenę]
UMAMI_ID = "984b1098-b7b0-4dff-a9e8-c779251bdf85"   # Umami Cloud (konto studia)
# data-domains wyłączone do czasu podpięcia domeny (na *.workers.dev też ma liczyć); po podpięciu można dodać filtr domen
SIZES = json.loads((SRC / "img/sizes.json").read_text())
E = html.escape

CONTENT = ROOT / "content"
CACHE = ROOT / ".cache" / "img"

STYLES = [
    ("fineline", "Fineline i mikrorealizm"),
    ("kolor", "Kolor"),
    ("blackwork", "Blackwork i dark art"),
    ("dotwork", "Dotwork i rycina"),
    ("japan", "Japońskie i irezumi"),
    ("oldschool", "Old school"),
]
SPOTS = [("reka", "Ręka"), ("noga", "Noga"), ("plecy", "Plecy"), ("klatka", "Klatka i obojczyk"),
         ("tulow", "Tułów i biodro"), ("dlon", "Dłoń")]
STYLE_L = dict(STYLES); SPOT_L = dict(SPOTS)

FAQ_GROUPS = [("umawianie", "Umawianie"), ("cena", "Cena i płatność"), ("sesja", "Sesja"), ("po-sesji", "Po sesji"), ("style", "Style i artyści")]

# ---------------------------------------------------------------- treści z panelu (content/*.json)
from PIL import Image as _I, ImageOps as _IO

def load(name):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))

def warn(msg):
    print("UWAGA:", msg)

def slugify(t):
    t = t.replace("ł", "l").replace("Ł", "L")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-") or "x"

def handle(v):
    """Instagram: przyjmuje 'nazwa', '@nazwa' albo pełny link."""
    v = (v or "").strip()
    v = re.sub(r"^https?://(www\.)?instagram\.com/", "", v).split("?")[0].strip("/")
    return v.lstrip("@")

# Zdjęcia: plik z content/media -> nazwa bazowa w /img/ (<baza>-640.webp, -1200.webp, -1200.jpg, opcj. -1920.webp).
# Zdjęcia przeniesione ze starej wersji strony są identyczne bajtowo z src/img/<baza>-1200.jpg,
# więc używamy gotowych plików bez ponownej kompresji. Nowe generujemy do .cache/img/.
_IMG, GENERATED = {}, set()

def _save(im, w_max, h_max, out, fmt, q):
    if out.exists(): return
    im = im.copy(); im.thumbnail((w_max, h_max), _I.LANCZOS)
    im.save(out, fmt, quality=q, **({"method": 6} if fmt == "WEBP" else {"optimize": True, "progressive": True}))

def img(path, big=False):
    """Zwraca nazwę bazową obrazu albo None, gdy pliku nie ma."""
    if not path: return None
    key = (path, big)
    if key in _IMG: return _IMG[key]
    rel = path.split("/media/", 1)[-1] if "/media/" in path else path.lstrip("/")
    f = CONTENT / "media" / rel
    if not f.is_file():
        warn(f"brak pliku zdjęcia {path}"); _IMG[key] = None; return None
    data = f.read_bytes()
    legacy = SRC / "img" / f"{f.stem}-1200.jpg"
    if legacy.exists() and legacy.read_bytes() == data:
        _IMG[key] = f.stem; return f.stem
    base = f"{slugify(f.stem)[:40]}-{hashlib.sha1(data).hexdigest()[:8]}"
    CACHE.mkdir(parents=True, exist_ok=True)
    with _I.open(f) as im:
        im = _IO.exif_transpose(im).convert("RGB")
        _save(im, 640, 10000, CACHE / f"{base}-640.webp", "WEBP", 80)
        _save(im, 1200, 1600, CACHE / f"{base}-1200.webp", "WEBP", 82)
        _save(im, 1200, 1600, CACHE / f"{base}-1200.jpg", "JPEG", 84)
        names = [f"{base}-640.webp", f"{base}-1200.webp", f"{base}-1200.jpg"]
        if big:
            _save(im, 1920, 1920, CACHE / f"{base}-1920.webp", "WEBP", 80); names.append(f"{base}-1920.webp")
    GENERATED.update(names)
    _IMG[key] = base; return base

_o = load("opinie.json") if (CONTENT / "opinie.json").exists() else {}
REVIEWS = [r for r in (_o.get("reviews") or []) if (r.get("text") or "").strip()]
RATING = (_o.get("rating") or "").strip()

_s = load("studio.json")
STUDIO = dict(_s)
STUDIO["ig"] = handle(_s.get("ig"))
STUDIO["phone_href"] = "+48" + re.sub(r"\D", "", _s["phone"])[-9:]
STUDIO["maps"] = "https://www.google.com/maps/search/?api=1&query=" + "+".join(
    (_s["name"] + " " + re.sub(r"^ul\.\s*", "", _s["street"]).split("/")[0] + " " + _s["city"]).split())

WORKS, WORK_IMG, ALLW = [], {}, {}  # ALLW[slug]: wszystkie prace (pełna galeria na profilu)
_used = set()

def person(d, **kw):
    slug = slugify(d.get("name", ""))
    while slug in _used: slug += "-2"
    _used.add(slug)
    a = dict(slug=slug, name=d.get("name", "").strip(), full=(d.get("full_name") or d.get("name", "")).strip(),
             ig=handle(d.get("instagram")), styles=[s for s in d.get("styles") or [] if s in STYLE_L],
             tags=d.get("tags", ""), bio=d.get("bio", ""), spec=d.get("specialty", ""), **kw)
    n = k = 0
    ALLW[slug] = []
    for w in d.get("works") or []:
        base = img(w.get("image"))
        if not base: continue
        k += 1; alt = (w.get("alt") or "").strip() or f"Tatuaż: {a['name']}"
        if w.get("featured", True):
            if w.get("style") not in STYLE_L or w.get("spot") not in SPOT_L:
                warn(f"{a['name']}: wyróżniona praca {w.get('image')} bez stylu albo miejsca na ciele, będzie tylko w pełnej galerii")
            else:
                n += 1; wid = f"{slug}-{n}"
                WORKS.append((wid, slug, w["style"], w["spot"], alt)); WORK_IMG[wid] = base
        aw = f"{slug}-a{k}"; WORK_IMG[aw] = base
        ALLW[slug].append((aw, alt, w.get("style") if w.get("style") in STYLE_L else None, bool((w.get("alt") or "").strip())))
    return a

ARTISTS = [person(d) for d in load("artysci.json").get("artists", []) if not d.get("hidden")]
GUESTS = []
for d in load("goscie.json").get("guests", []):
    if d.get("hidden"): continue
    g = person(d, guest=True, term=(d.get("term") or "").strip(), home_line=d.get("home_line", ""))
    g["home_image"] = img(d.get("home_image"))
    GUESTS.append(g)
GUEST = GUESTS[0] if GUESTS else None

_p = load("pmu.json")
PMU = person(dict(_p, styles=[], works=[]), pmu=True)
PMU_WORKS = []
for i, w in enumerate(_p.get("works") or []):
    base = img(w.get("image"))
    if base:
        wid = f"{PMU['slug']}-{len(PMU_WORKS) + 1}"; WORK_IMG[wid] = base
        PMU_WORKS.append((wid, (w.get("alt") or "").strip() or "Makijaż permanentny brwi"))
# zdjęcie na górze: osobne (np. sama połowa „po” z kolażu przed/po), inaczej pierwsza praca
PMU_COVER = None
if (_cb := img(_p.get("cover"))):
    WORK_IMG[f"{PMU['slug']}-cover"] = _cb
    PMU_COVER = (f"{PMU['slug']}-cover", (_p.get("cover_alt") or "").strip() or "Makijaż permanentny brwi")

def fbase(work_id):
    return WORK_IMG[work_id]

ALL = ARTISTS + GUESTS + [PMU]
BY = {a["slug"]: a for a in ALL}

_FG = dict(FAQ_GROUPS)
FAQ = [(q.get("group"), q.get("q", "").strip(), q.get("a", "").strip()) for q in load("faq.json").get("items", [])
       if q.get("group") in _FG and q.get("q")]

_h = load("strona-glowna.json")
HERO = [(b, s.get("alt", "")) for s in _h.get("hero", []) if (b := img(s.get("image"), big=True))]
STRIP = [(b, s.get("alt", "")) for s in _h.get("strip", []) if (b := img(s.get("image"), big=True))]
_by_img = {}
for w in WORKS: _by_img.setdefault(WORK_IMG[w[0]], w[0])
TEASER = []
for pth in _h.get("gallery", []):
    b = img(pth)
    if b in _by_img: TEASER.append(_by_img[b])
    elif b: warn(f"zdjęcie {pth} z galerii strony głównej nie jest przypisane do żadnej pracy, pomijam")


# układ mozaiki: b = 2×2, t = wysoki, w = szeroki, n = zwykły (to samo w main.js)
PAT = ["b", "n", "t", "n", "n", "w", "n", "t", "n", "b", "n", "n", "w", "n"]

# ---------------------------------------------------------------- helpers
ICON = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "arrow-ur": '<path d="M7 17L17 7M8 7h9v9"/>',
 "x": '<path d="M18 6L6 18M6 6l12 12"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "ig": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1 1 .4 1.9.7 2.8a2 2 0 01-.5 2.1L8 9.9a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.8.7a2 2 0 011.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0116 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "left": '<path d="M15 18l-6-6 6-6"/>', "right": '<path d="M9 18l6-6-6-6"/>',
 "upload": '<path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4M17 8l-5-5-5 5M12 3v12"/>',
 "check": '<path d="M20 6L9 17l-5-5"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
 "down": '<path d="M12 5v14M6 13l6 6 6-6"/>',
}
def icon(n, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICON[n]}</svg>'

SUN = ('<svg class="sun" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="12.5"/>'
       '<g class="sun-rays">' + "".join(
           f'<path transform="rotate({a} 32 32)" d="M32 3.5l3 11h-6z"/>' for a in range(0, 360, 30)) +
       "</g></svg>")

def pl(n, one, few, many):
    if n == 1: return one
    return few if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14 else many

_DIM = {}
def ipath(fn):
    return CACHE / fn if fn in GENERATED else SRC / "img" / fn

def dim(fn):
    if fn not in _DIM:
        with _I.open(ipath(fn)) as im: _DIM[fn] = im.size
    return _DIM[fn]

def pic(base, alt, sizes="(min-width: 820px) 40vw, 92vw", cls="", eager=False, ratio=None):
    W, H = dim(f"{base}-1200.jpg")
    ws = [640, 1200] + ([1920] if ipath(f"{base}-1920.webp").exists() else [])
    srcset = ", ".join(f"/img/{base}-{x}.webp {dim(f'{base}-{x}.webp')[0]}w" for x in ws)
    load = ('fetchpriority="high"' if eager is True else 'decoding="async"') if eager else 'loading="lazy" decoding="async"'
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    return (f'<picture class="{cls}"{st}><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img src="/img/{base}-1200.jpg" width="{W}" height="{H}" alt="{E(alt)}" {load}></picture>')

def igurl(h): return f"https://www.instagram.com/{h}/"
_DAYS = {"pon": "Monday", "wt": "Tuesday", "śr": "Wednesday", "czw": "Thursday", "pt": "Friday", "sob": "Saturday", "nd": "Sunday"}
def opening_hours(txt):
    """„pon.–pt. 10:00–17:00” z content/studio.json -> openingHoursSpecification. Inny zapis = brak pola."""
    m = re.fullmatch(r"\s*(\w+)\.?(?:\s*[–-]\s*(\w+)\.?)?\s+(\d{1,2}:\d{2})\s*[–-]\s*(\d{1,2}:\d{2})\s*", txt or "")
    if not m or m[1] not in _DAYS or (m[2] and m[2] not in _DAYS): return None
    keys = list(_DAYS); a, b = keys.index(m[1]), keys.index(m[2] or m[1])
    if b < a: return None
    return {"@type": "OpeningHoursSpecification", "dayOfWeek": [_DAYS[k] for k in keys[a:b + 1]], "opens": m[3].zfill(5), "closes": m[4].zfill(5)}
def works_of(slug): return [w for w in WORKS if w[1] == slug]
WBY = {w[0]: w for w in WORKS}

def head(title, desc, path, og="/img/og.jpg", extra=""):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0A0B0A">
<meta name="color-scheme" content="light dark">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta property="og:site_name" content="NASZA Tattoo Shop">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preload" href="/fonts/fraunces-latin-full-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css?v={VER}">
<script src="/js/main.js?v={VER}" defer></script>
<script defer src="https://cloud.umami.is/script.js" data-website-id="{UMAMI_ID}"></script>
{extra}
</head>"""

MENU = [("/artysci/", "Artyści", "horo-1"), ("/galeria/", "Galeria", "zlasu-1"), ("/#studio", "Studio", "studio-curiosity"),
        ("/goscie/", "Goście", "ep47-3"), ("/pmu/", "PMU", WORK_IMG[PMU_COVER[0]] if PMU_COVER else "kinga-1"), ("/vouchery/", "Vouchery", "studio-merch"),
        ("/faq/", "FAQ", "studio-prints"), ("/#kontakt", "Kontakt", "studio-machine")]

def voucher_card(live=False):
    """Voucher w barwach studia (podgląd na stronie głównej i na /vouchery/)."""
    a = ' data-vc-amount' if live else ''
    n = ' data-vc-name' if live else ''
    return (f'<div class="vc" aria-hidden="true"><span class="vc-glow"></span>'
            f'<span class="vc-top"><img src="/img/logo-nasza.svg" width="40" height="40" alt=""><span class="vc-word">nasza</span><span class="vc-kind">Voucher</span></span>'
            f'<span class="vc-sun">{SUN}</span>'
            f'<span class="vc-amount"><span class="vc-num"{a}></span><span class="vc-cur">zł</span></span>'
            f'<span class="vc-for"><span class="vc-l">Dla</span><span class="vc-name"{n}></span></span>'
            f'<span class="vc-foot">NASZA Tattoo Shop · Tęczowa 3/3 · Wrocław</span></div>')

def header(cur=""):
    items = "".join(
        f'<li><a href="{h}" data-menu-img="{img}"{" aria-current=page" if h == cur else ""}>{t}</a></li>'
        for i, (h, t, img) in enumerate(MENU))
    return f"""<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="hdr" data-hdr>
  <button class="hdr-menu" type="button" aria-expanded="false" aria-controls="menu" data-menu-open>
    <span class="burger" aria-hidden="true"><i></i><i></i></span><span class="hdr-menu-t">Menu</span>
  </button>
  <a class="hdr-logo" href="/" aria-label="NASZA Tattoo Shop, strona główna">
    <img src="/img/logo-nasza.svg" width="48" height="48" alt="" data-spin><span class="wordmark">nasza</span>
  </a>
  <a class="btn btn-sm hdr-cta" href="/#kontakt" data-magnetic><span>Opisz pomysł</span>{icon("arrow")}</a>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="menu-in">
    <div class="menu-top">
      <button class="menu-logo-btn" type="button" data-menu-close aria-label="Zamknij menu"><img class="menu-logo" src="/img/logo-nasza.svg" width="40" height="40" alt=""></button>
      <button class="menu-close" type="button" data-menu-close aria-label="Zamknij menu">{icon("x")}</button>
    </div>
    <nav class="menu-nav" aria-label="Główna"><ol>{items}</ol></nav>
    <div class="menu-foot">
      <a href="tel:{STUDIO['phone_href']}">{icon("phone")}{STUDIO['phone']}</a>
      <a href="mailto:{STUDIO['email']}">{icon("mail")}<span class="wrap">{STUDIO['email']}</span></a>
      <span>{icon("pin")}{STUDIO['street']}, {STUDIO['city']}</span>
    </div>
  </div>
</div>"""

def footer():
    S = STUDIO
    return f"""<footer class="ftr">
  <div class="ftr-top wrap-x">
    <div class="ftr-cta">
      
      <p class="ftr-big">Napisz, co chcesz zrobić. <em>Dobierzemy artystę.</em></p>
      <a class="btn btn-sun" href="/#kontakt" data-magnetic><span>Opisz swój pomysł</span>{icon("arrow")}</a>
    </div>
    <div class="ftr-cols">
      <div class="ftr-c ftr-c-contact"><h2 class="ftr-h">Kontakt</h2>
        <ul class="ftr-ct">
          <li><a href="tel:{S['phone_href']}" aria-label="Zadzwoń: {S['phone']}"><span class="ftr-ic">{icon("phone")}</span><span class="ftr-ct-t">{S['phone']}</span></a></li>
          <li><a href="mailto:{S['email']}" aria-label="Napisz: {S['email']}"><span class="ftr-ic">{icon("mail")}</span><span class="ftr-ct-t wrap">{S['email']}</span></a></li>
          <li><a href="{igurl(S['ig'])}" target="_blank" rel="noopener" aria-label="Instagram @{S['ig']}"><span class="ftr-ic">{icon("ig")}</span><span class="ftr-ct-t">@{S['ig']}</span></a></li>
        </ul></div>
      <div class="ftr-c"><h2 class="ftr-h">Studio</h2>
        <a class="ftr-addr lnk" href="{S['maps']}" rel="noopener" target="_blank">{icon("pin","i i-s")}<span>{S['street']}, {S['postal']} {S['city']}</span>{icon("arrow-ur","i i-s")}</a>
        <p class="ftr-hours">{icon("clock","i i-s")}<span>{S['hours']}</span></p></div>
      <div class="ftr-c ftr-nav"><h2 class="ftr-h">Na skróty</h2><ul class="ftr-list"><li><a class="lnk" href="/artysci/">Artyści</a></li><li><a class="lnk" href="/galeria/">Galeria</a></li><li><a class="lnk" href="/goscie/">Goście</a></li><li><a class="lnk" href="/pmu/">PMU</a></li><li><a class="lnk" href="/vouchery/">Vouchery</a></li><li><a class="lnk" href="/faq/">FAQ</a></li><li><a class="lnk" href="/tatuaz-fineline-wroclaw/">Fineline</a></li><li><a class="lnk" href="/mikrorealizm-wroclaw/">Mikrorealizm</a></li><li><a class="lnk" href="/tatuaz-japonski-irezumi-wroclaw/">Irezumi</a></li><li><a class="lnk" href="/polityka-prywatnosci/">Polityka prywatności</a></li></ul></div>
      <ul class="ftr-mini"><li><a class="lnk" href="/faq/">FAQ</a></li><li><a class="lnk" href="/vouchery/">Vouchery</a></li><li><a class="lnk" href="/polityka-prywatnosci/">Polityka prywatności</a></li></ul>
    </div>
  </div>
  <p class="ftr-word" aria-hidden="true"><span>nasza</span><img src="/img/logo-nasza.svg" alt="" width="200" height="200" data-spin></p>
  <div class="ftr-bot wrap-x">
    <p>© {datetime.date.today().year} {S['company']} · {S['street']}, {S['postal']} {S['city']} · NIP {S['nip']} · REGON {S['regon']} · KRS {S['krs']} · BDO {S['bdo']}</p>
    <p>Bezpieczna przestrzeń dla każdego, także dla osób LGBTQ+.</p>
  </div>
</footer>
<div class="cursor" aria-hidden="true"><span>Zobacz</span></div>
<div class="wipe" aria-hidden="true"><img src="/img/logo-nasza.svg" alt="" width="64" height="64"></div>"""

def gallery_order():
    order = {a["slug"]: i for i, a in enumerate(ALL)}
    return sorted(WORKS, key=lambda w: (int(w[0].rsplit("-", 1)[1]), order[w[1]]))

def lb_data(keys):
    """Lista prac dla podglądu, gdy na stronie widać tylko część: g = cała galeria, a = wszystkie prace każdego artysty."""
    out = {}
    if "g" in keys:
        out["g"] = [[f"/img/{fbase(w[0])}-1200.webp", w[1], w[4], STYLE_L[w[2]], cap_of(w)] for w in gallery_order()]
    if "a" in keys:
        out["a"] = {slug: [[f"/img/{fbase(i)}-1200.webp", slug, t if ha else "", STYLE_L[st] if st else "",
                            (t + ". " if ha else "") + BY[slug]["name"] + (" · " + STYLE_L[st] if st else "")]
                           for i, t, st, ha in ws] for slug, ws in ALLW.items() if ws}
    if not out: return ""
    js = json.dumps(out, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/json" data-lb-data>{js}</script>'

def lightbox(data=""):
    names = E(json.dumps({a["slug"]: a["name"] for a in ALL}, ensure_ascii=False))
    return f"""<dialog class="lb" data-lb data-names="{names}" aria-label="Podgląd pracy">{data}
  <div class="lb-bg" aria-hidden="true"><img alt="" data-lb-bg></div>
  <button class="lb-x" type="button" data-lb-close aria-label="Zamknij podgląd">{icon("x")}</button>
  <div class="lb-main">
    <button class="lb-nav lb-prev" type="button" data-lb-prev aria-label="Poprzednia praca">{icon("left")}</button>
    <figure class="lb-fig"><div class="lb-stage" data-lb-stage><img alt="" data-lb-img draggable="false"></div><figcaption><span data-lb-cap></span><span class="lb-n" data-lb-n></span></figcaption></figure>
    <button class="lb-nav lb-next" type="button" data-lb-next aria-label="Następna praca">{icon("right")}</button>
    <p class="lb-hint">Kliknij zdjęcie, żeby przybliżyć</p>
  </div>
  <aside class="lb-side" data-lb-side>
    <a class="lb-artist" href="/artysci/" data-lb-artist><span class="lb-eb">Artysta</span><b data-lb-aname></b></a>
    <p class="lb-title" data-lb-title></p>
    <p class="lb-meta"><span data-lb-style></span><span class="lb-n" data-lb-n2></span></p>
    <a class="btn btn-sun lb-cta" href="/#kontakt" data-lb-cta hidden><span>Chcę coś w tym stylu</span>{icon("arrow")}</a>
    <div class="lb-more" data-lb-more hidden><p class="lb-more-h">Więcej od <span data-lb-mname></span></p><ul class="lb-more-g" data-lb-more-g></ul>
      <a class="lnk-arrow lb-prof" href="/artysci/" data-lb-prof>Profil artysty {icon("arrow")}</a></div>
    <a class="lb-nexta" href="/artysci/" data-lb-nexta hidden><span class="lb-eb">Następny artysta</span><span class="lb-nexta-row"><span class="lb-nexta-img"><img alt="" data-lb-nexta-img></span><b data-lb-nexta-name></b>{icon("arrow")}</span></a>
  </aside>
  <div class="lb-strip" data-lb-stripw><ol class="lb-strip-l" data-lb-strip></ol></div>
</dialog>"""

def page(body_cls, h, main, cur="", lb=True, lbdata=()):
    return f"""{h}
<body class="{body_cls}">
{header(cur)}
<main id="tresc">
{main}
</main>
{lightbox(lb_data(lbdata)) if lb else ""}
{footer()}
</body>
</html>"""

def cap_of(w):
    wid, slug, style, spot, alt = w
    return f"{alt}. {BY[slug]['name']} · {STYLE_L[style]}"

def work_card(w):
    """Praca bez kadrowania (masonry na profilu artysty)."""
    wid, slug, style, spot, alt = w
    a = BY[slug]
    return (f'<li class="work"><button class="work-btn" type="button" data-lb-open data-a="{slug}" data-t="{E(alt)}" data-s="{STYLE_L[style]}" data-full="/img/{fbase(wid)}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
            f'{pic(fbase(wid), alt, sizes="(min-width: 820px) 25vw, 50vw")}'
            f'<span class="work-cap"><b>{E(a["name"])}</b><span>{STYLE_L[style]} · {SPOT_L[spot]}</span></span></button></li>')

def tile(w, k, eager=False, lbset=""):
    """Kafel mozaiki (galeria pełnej szerokości)."""
    wid, slug, style, spot, alt = w
    s = PAT[k % len(PAT)]
    sz = "(min-width: 820px) 50vw, 100vw" if s in ("b", "w") else "(min-width: 820px) 25vw, 50vw"
    return (f'<li class="tile s-{s}" data-style="{style}" data-spot="{spot}" data-artist="{slug}">'
            f'<button class="tile-btn" type="button" data-lb-open{f' data-lb-set="{lbset}"' if lbset else ""} data-a="{slug}" data-t="{E(alt)}" data-s="{STYLE_L[style]}" data-full="/img/{fbase(wid)}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
            f'{pic(fbase(wid), alt, sizes=sz, eager="soft" if eager else False)}'
            f'<span class="tile-cap"><b>{E(BY[slug]["name"])}</b><span>{STYLE_L[style]} · {SPOT_L[spot]}</span></span></button></li>')

def qa(q, a):
    return f'<details class="qa"><summary><span>{q}</span><i class="qa-x" aria-hidden="true">{icon("plus")}</i></summary><div class="qa-a"><p>{a}</p></div></details>'

# ---------------------------------------------------------------- index
# ---------------------------------------------------------------- opinie (strona główna)
def rv_rays():
    """Pięć promieni słońca z logo zamiast gwiazdek; ostatni wypełniony w 90% (ocena 4,9)."""
    ray = "M100 8l8 34-8-5-8 5z"
    out = []
    for k, a in enumerate((-64, -32, 0, 32, 64)):
        fill = ' fill="url(#rv-part)"' if k == 4 else ""
        out.append(f'<g transform="rotate({a} 100 104)"><path class="rv-ray" style="--i:{k}" d="{ray}"{fill}/></g>')
    return ('<svg class="rv-rays" viewBox="0 0 200 80" aria-hidden="true" focusable="false"><defs>'
            '<linearGradient id="rv-part" gradientUnits="userSpaceOnUse" x1="0" y1="42" x2="0" y2="8">'
            '<stop offset=".9" stop-color="currentColor"/><stop offset=".9" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'
            + "".join(out) + "</svg>")

def reviews_home():
    if not (RATING and REVIEWS): return ""
    a, _, b = RATING.partition(",")
    num = E(a) + (f'<span class="rv-comma">,</span>{E(b)}' if b else "")
    url = (_o.get("url") or "").strip()
    cnt = E((_o.get("count_label") or "opinie").strip()) + " w Google"
    cap = (f'<a class="rv-cap lnk" href="{E(url)}" target="_blank" rel="noopener">{cnt}{icon("arrow-ur","i i-s")}</a>'
           if url else f'<p class="rv-cap">{cnt}</p>')
    def by(r):
        ctx = (r.get("context") or "").strip()
        return (f'<span class="rv-name">{E((r.get("author") or "").strip() or "Opinia z Google")}</span>'
                + (f'<span class="rv-ctx">{E(ctx)}</span>' if ctx else ""))
    items = "".join(
        f'<li class="rv-q" style="--d:{min(k, 3) * 90}ms"><figure><blockquote lang="{E(r.get("lang") or "pl")}"><p class="rv-text">{E(r["text"].strip())}</p></blockquote>'
        f'<figcaption class="rv-by">{by(r)}</figcaption></figure></li>'
        for k, r in enumerate(REVIEWS))
    nav = (f'<div class="rv-nav" data-rv-nav><button class="rv-btn" type="button" data-rv-prev aria-label="Poprzednie opinie">{icon("left")}</button>'
           f'<button class="rv-btn" type="button" data-rv-next aria-label="Następne opinie">{icon("right")}</button></div>') if len(REVIEWS) > 3 else ""
    return f"""
<section class="rv" id="opinie" aria-labelledby="rv-h">
  <div class="wrap-x">
    <div class="rv-head">
      <div class="rv-score reveal">
        <div class="rv-mark-num">{rv_rays()}<h2 class="rv-num" id="rv-h"><span class="sr">Ocena w Google: </span>{num}<span class="sr"> na 5</span></h2></div>
        {cap}
      </div>
      {nav}
    </div>
    <ul class="rv-track" data-rv-track aria-label="Wybrane opinie z Google">{items}</ul>
  </div>
</section>
"""

def index():
    slides = "".join(
        f'<div class="hero-slide{" is-on" if i == 0 else ""}" data-slide>{pic(b, c, sizes="100vw", eager=("soft" if i == 0 else False), cls="hero-pic")}</div>'
        for i, (b, c) in enumerate(HERO))

    strip = (f'<li class="ss ss-room">{pic("studio-room", "Jasna sala w kamienicy: tatuatorka przy oknie, ściana z grafikami i deskorolkami", sizes="(min-width: 820px) 25vw, 70vw")}</li>'
             + "".join(f'<li class="ss">{pic(b, t, sizes="(min-width: 820px) 25vw, 70vw")}</li>' for b, t in STRIP))
    cards = ""
    for i, a in enumerate(ARTISTS):
        ws = [(fbase(w[0]), w[4] if a["name"] in w[4] else f'{w[4]} – {a["name"]}') for w in works_of(a["slug"])]
        if ws:
            media = pic(*ws[0], sizes="(min-width: 820px) 26vw, 75vw")
            if len(ws) > 1: media += pic(*ws[1], sizes="(min-width: 820px) 26vw, 75vw", cls="card-alt")
        else:
            media = f'<span class="card-sun">{SUN}</span>'
        cards += (f'<li class="card cf-card" data-name="{E(a["name"])}"><a class="card-a" href="/artysci/{a["slug"]}/" data-cursor="view" data-cursor-t="Profil">'
                  f'<span class="card-img" aria-hidden="true">{media}</span>'
                  f'<span class="card-go" aria-hidden="true">{icon("arrow-ur")}</span>'
                  f'<span class="card-txt"><span class="card-name">{E(a["name"])}</span><span class="card-tags">{E(a["tags"])}</span></span></a></li>')
    cards += (f'<li class="card cf-card card-pick" data-name="Dobierzemy artystę"><a class="card-a" href="#kontakt" data-pick="dobierz">'
              f'<span class="card-sun">{SUN}</span><span class="card-txt"><span class="card-name">Nie wiesz, kogo wybrać?</span>'
              f'<span class="card-tags">Opisz pomysł, dobierzemy osobę za Ciebie.</span></span><span class="card-go" aria-hidden="true">{icon("arrow")}</span></a></li>')


    teaser = "".join(tile(WBY[w], k, eager=True, lbset="g") for k, w in enumerate(TEASER))
    teaser += (f'<li class="tile s-n tile-more"><a href="/galeria/" class="tile-more-a"><span class="tile-more-n">Cała galeria</span>{icon("arrow")}</a></li>')

    opts = "".join(f'<option value="{a["slug"]}">{E(a["name"])}</option>' for a in ARTISTS + GUESTS) + \
           f'<option value="{PMU["slug"]}">{E(PMU["name"])} (makijaż permanentny)</option>'
    sopts = "".join(f'<option value="{k}">{v}</option>' for k, v in STYLES)
    S = STUDIO
    guest_home = ""
    if GUEST:
        gimg = GUEST["home_image"] or next((fbase(w[0]) for w in works_of(GUEST["slug"])), None)
        galt = next((w[4] for w in works_of(GUEST["slug"]) if fbase(w[0]) == gimg), "Tatuaż")
        guest_home = f"""<section class="also also-guest" aria-labelledby="also-g-h">
  <div class="also-head wrap-x"><h2 id="also-g-h" class="h2 reveal">Goście</h2></div>
  <div class="split split-home split-one">
    <a class="split-p" href="/goscie/" data-cursor="view">
      {pic(gimg, f'{galt} – {GUEST["name"]}', sizes="100vw") if gimg else ""}
      
      <span class="split-name">{E(GUEST["name"])}</span>
      <span class="split-line">{E(GUEST["home_line"])}</span>
      <span class="lnk-arrow split-go">Goście studia {icon("arrow")}</span><span class="split-btn" aria-hidden="true">{icon("arrow-ur")}</span>
    </a>
  </div>
</section>
"""
    ld = {
        "@context": "https://schema.org", "@type": "TattooParlor", "name": S["name"], "url": SITE + "/",
        "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo-nasza.svg",
        "telephone": "+48 " + S["phone"], "email": S["email"], "sameAs": [igurl(S["ig"])],
        "address": {"@type": "PostalAddress", "streetAddress": "Tęczowa 3/3", "postalCode": S["postal"], "addressLocality": "Wrocław", "addressCountry": "PL"},
        "paymentAccepted": "Karta, gotówka, BLIK, przelew",
        "parentOrganization": {"@type": "Organization", "name": S["company"], "taxID": S["nip"]},
    }
    if hours := opening_hours(S["hours"]): ld["openingHoursSpecification"] = hours
    hb = HERO[0][0]
    hero_set = ", ".join(f"/img/{hb}-{x}.webp {x}w" for x in (640, 1200, 1920) if ipath(f"{hb}-{x}.webp").exists())
    extra = ('<link rel="preload" as="image" type="image/webp" href="/video/hero-poster.webp" media="(min-width: 1024px)" fetchpriority="high">'
             '<link rel="preload" as="image" type="image/webp" href="/video/hero-m-poster.webp" media="(max-width: 1023px)" fetchpriority="high">'
             '<script>try{if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&!sessionStorage.getItem("intro")&&!sessionStorage.getItem("wipe")){'
             'var h=document.documentElement,x=0;h.classList.add("has-intro");sessionStorage.setItem("intro","1");'
             'window.__introEnd=function(){if(x)return;x=1;h.classList.add("intro-out");setTimeout(function(){h.classList.remove("has-intro","intro-out")},700)};'
             'setTimeout(window.__introEnd,1200)}}catch(e){}</script>'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    h = head("Studio tatuażu Wrocław | NASZA Tattoo Shop",
             "Studio tatuażu we wrocławskiej kamienicy. Fineline, mikrorealizm, blackwork, dotwork, irezumi i old school. Opisz pomysł, a dobierzemy artystę.",
             "/", extra=extra)
    main = f"""
<div class="intro" aria-hidden="true"><img src="/img/logo-nasza.svg" alt="" width="64" height="64"></div>
<section class="hero" aria-labelledby="hero-h" data-dark>
  <div class="hero-media">
    {slides}
    <picture class="hero-first" aria-hidden="true"><source media="(min-width: 1024px)" type="image/webp" srcset="/video/hero-poster.webp" width="1280" height="720"><source type="image/webp" srcset="/video/hero-m-poster.webp"><img src="/video/hero-m-poster.jpg" alt="" width="540" height="960" fetchpriority="high"></picture>
    <video class="hero-video" autoplay muted loop playsinline preload="auto" aria-hidden="true" disablepictureinpicture><source media="(min-width: 1024px)" src="/video/hero.mp4" type="video/mp4"><source src="/video/hero-m.mp4" type="video/mp4"></video>
  </div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-in wrap-x">
    
    <h1 id="hero-h" class="hero-h"><span class="line"><span>Twój wzór.</span></span><span class="line"><em>Nasze miejsce.</em></span></h1>
    <p class="hero-p">Kamienica z wysokimi sufitami i kilkunastu artystów: od cienkiej linii po irezumi. Opisz pomysł, a my dobierzemy osobę, która zrobi go najlepiej.</p>
    <div class="hero-ctas">
      <a class="btn btn-sun" href="#kontakt" data-magnetic><span>Opisz swój pomysł</span>{icon("arrow")}</a>
      <a class="btn btn-ghost-l" href="/artysci/"><span>Zobacz artystów</span></a>
    </div>
  </div>
</section>

<section class="studio" id="studio" aria-labelledby="studio-h">
  <div class="wrap-x">
    
    <h2 id="studio-h" class="statement reveal-words">Tworzą nas ludzie, dla których liczy się sztuka, swoboda i druga osoba na fotelu.</h2>
  </div>
  <div class="studio-grid">
    <figure class="studio-a reveal" data-parallax="-0.04">{pic("studio-room", "Jasna sala w kamienicy: tatuatorka przy oknie, ściana z grafikami i deskorolkami", sizes="(min-width: 820px) 60vw, 100vw")}</figure>
    <div class="studio-txt">
      <p class="lead reveal">Pracujemy w kamienicy z wysokimi sufitami i sztukaterią. Bez sztywnej, korporacyjnej atmosfery: przychodzisz porozmawiać o wzorze, a nie wypełnić zamówienie.</p>
      <ul class="facts">
        <li class="reveal"><h3>Najpierw rozmowa</h3><p>Każdy projekt zaczynamy od uważnej rozmowy o tym, co chcesz nosić na skórze.</p></li>
        <li class="reveal"><h3>Każdy jest mile widziany</h3><p>To bezpieczna, inkluzywna przestrzeń, przyjazna także osobom LGBTQ+.</p></li>
        <li class="reveal"><h3>Wiele estetyk pod jednym dachem</h3><p>Fineline, mikrorealizm, blackwork, japan style, old school i prace autorskie.</p></li>
      </ul>
    </div>
  </div>
  <div class="ss-wrap" data-edges>
    <ul class="studio-strip" data-strip data-cursor="view" data-cursor-t="Przeciągnij" aria-label="Zdjęcia ze studia">{strip}</ul>
    <button class="edge edge-prev" type="button" data-strip-prev aria-label="Poprzednie zdjęcia">{icon("left")}</button>
    <button class="edge edge-next" type="button" data-strip-next aria-label="Następne zdjęcia">{icon("right")}</button>
    <div class="crew-bar ss-bar" aria-hidden="true"><i data-strip-bar></i></div>
  </div>
</section>

<section class="crew" id="artysci" aria-labelledby="artysci-h" data-dark>
  <div class="crew-head wrap-x">
    <div>
      
      <h2 id="artysci-h" class="huge reveal">Artyści</h2>
    </div>
    <div class="crew-ctrl reveal">
      <a class="btn btn-ghost-l" href="/artysci/"><span>Wszyscy artyści</span>{icon("arrow")}</a>
    </div>
  </div>
  <div class="cf" data-cf role="region" aria-roledescription="karuzela" aria-label="Artyści studia">
    <ul class="cf-track" data-cf-track>{cards}</ul>
    <button class="edge cf-prev" type="button" data-cf-prev aria-label="Poprzedni artysta">{icon("left")}</button>
    <button class="edge cf-next" type="button" data-cf-next aria-label="Następny artysta">{icon("right")}</button>
    <div class="cf-dots" data-cf-dots></div>
    <p class="sr" aria-live="polite" data-cf-live></p>
  </div>
</section>

<section class="gal" aria-labelledby="gal-h">
  <div class="gal-head wrap-x">
    <div>
    <h2 id="gal-h" class="h2 reveal">Prace z naszych foteli.</h2></div>
    <a class="btn btn-line reveal" href="/galeria/"><span>Cała galeria</span>{icon("arrow")}</a>
  </div>
  <ul class="mosaic" data-mosaic>{teaser}</ul>
</section>

<section class="vt" aria-labelledby="vt-h" data-dark>
  <div class="vt-in wrap-x">
    <div class="vt-txt">
      
      <h2 id="vt-h" class="vt-h reveal">Voucher na <em>tatuaż.</em></h2>
      <a class="btn btn-sun reveal" href="/vouchery/" data-magnetic><span>Kup voucher</span>{icon("arrow")}</a>
    </div>
    <a class="vt-card-a reveal" href="/vouchery/" aria-label="Kup voucher" data-tilt>{voucher_card()}</a>
  </div>
</section>

{guest_home}
<section class="also also-pmu" aria-labelledby="also-p-h">
  <div class="also-head wrap-x"><h2 id="also-p-h" class="h2 reveal">PMU</h2></div>
  <div class="split split-home split-one">
    <a class="split-p split-pmu" href="/pmu/" data-cursor="view">
      {pic(fbase((PMU_COVER or PMU_WORKS[0])[0]), f'{(PMU_COVER or PMU_WORKS[0])[1]} – {PMU["name"]}', sizes="100vw") if PMU_WORKS or PMU_COVER else ""}
      
      <span class="split-name">{E(PMU["name"])}</span>
      <span class="split-line">{E(PMU["tags"][:1].upper() + PMU["tags"][1:].rstrip("."))}.</span>
      <span class="lnk-arrow split-go">Zobacz efekty {icon("arrow")}</span><span class="split-btn" aria-hidden="true">{icon("arrow-ur")}</span>
    </a>
  </div>
</section>

{reviews_home()}
<section class="contact" id="kontakt" aria-labelledby="kontakt-h" data-dark>
  <div class="wrap-x contact-grid">
    <div class="contact-side">
      
      <h2 id="kontakt-h" class="h2 h2-light reveal">Opisz swój pomysł.</h2>
      <ul class="contact-list">
        <li>{icon("pin")}<span>{S['street']}<br>{S['postal']} {S['city']}<br><a class="lnk lnk-l" href="{S['maps']}" target="_blank" rel="noopener">Mapy Google{icon("arrow-ur","i i-s")}</a></span></li>
        <li>{icon("phone")}<a class="lnk lnk-l" href="tel:{S['phone_href']}">{S['phone']}</a></li>
        <li>{icon("mail")}<a class="lnk lnk-l wrap" href="mailto:{S['email']}">{S['email']}</a></li>
        <li>{icon("ig")}<a class="lnk lnk-l" href="{igurl(S['ig'])}" target="_blank" rel="noopener">@{S['ig']}</a></li>
        <li>{icon("clock")}<span>{S['hours']}</span></li>
      </ul>
      <a class="faq-link" href="/faq/"><span>FAQ</span>{icon("arrow-ur")}</a>
    </div>
    <form class="form" data-form action="/api/zapytanie" method="post" enctype="multipart/form-data" novalidate>
      <div class="f-row f-2">
        <div class="f"><label for="f-name">Imię</label><input id="f-name" name="name" type="text" autocomplete="given-name" required maxlength="80" aria-describedby="e-name"><p class="f-err" id="e-name"></p></div>
        <div class="f"><label for="f-email">E-mail</label><input id="f-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="160" aria-describedby="e-email"><p class="f-err" id="e-email"></p></div>
      </div>
      <div class="f-row f-2">
        <div class="f"><label for="f-phone">Telefon <span class="opt">(opcjonalnie)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" maxlength="30"></div>
        <div class="f"><label for="f-artist">Artysta</label><select id="f-artist" name="artist"><option value="dobierz">Dobierzcie mi artystę</option>{opts}</select></div>
      </div>
      <div class="f"><label for="f-idea">Co chcesz zrobić?</label><textarea id="f-idea" name="idea" rows="5" required minlength="10" maxlength="3000" placeholder="Motyw, miejsce na ciele, rozmiar. Czy to pierwszy tatuaż albo cover-up?" aria-describedby="e-idea"></textarea><p class="f-err" id="e-idea"></p></div>
      <div class="f-row f-3">
        <div class="f"><label for="f-spot">Miejsce na ciele</label><input id="f-spot" name="spot" type="text" maxlength="80" placeholder="np. przedramię"></div>
        <div class="f"><label for="f-size">Rozmiar</label><input id="f-size" name="size" type="text" maxlength="40" placeholder="np. 8 × 12 cm"></div>
        <div class="f"><label for="f-style">Styl</label><select id="f-style" name="style"><option value="">Nie wiem jeszcze</option>{sopts}</select></div>
      </div>
      <div class="f">
        <span class="f-label" id="l-files">Inspiracje <span class="opt">(do 3 zdjęć)</span></span>
        <label class="drop" for="f-files" data-drop>{icon("upload")}<span data-drop-t>Przeciągnij zdjęcia albo kliknij, żeby wybrać</span></label>
        <input id="f-files" class="sr" name="files" type="file" accept="image/*" multiple aria-labelledby="l-files" aria-describedby="e-files">
        <ul class="thumbs" data-thumbs></ul><p class="f-err" id="e-files"></p>
      </div>
      <div class="f f-check"><input id="f-age" name="age" type="checkbox" value="tak" required aria-describedby="e-age"><label for="f-age">Mam ukończone 18 lat albo przyjdę z opiekunem prawnym (od 16 lat).</label><p class="f-err" id="e-age"></p></div>
      <div class="f f-check"><input id="f-rodo" name="rodo" type="checkbox" value="tak" required aria-describedby="e-rodo"><label for="f-rodo">Zgadzam się na przetwarzanie moich danych w celu odpowiedzi na zapytanie. <a class="lnk" href="/polityka-prywatnosci/" target="_blank">Polityka prywatności</a></label><p class="f-err" id="e-rodo"></p></div>
      <div class="hp" aria-hidden="true"><label for="f-company">Firma</label><input id="f-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
      <input type="hidden" name="t" data-t>
      <div class="f-send">
        <button class="btn btn-sun btn-wide" type="submit" data-submit data-magnetic><span data-submit-t>Wyślij zapytanie</span>{icon("arrow")}</button>
        <p class="f-status" role="status" aria-live="polite" data-status></p>
      </div>
      <div class="f-ok" data-ok hidden tabindex="-1">
        <span class="f-ok-sun">{SUN}</span>
        <h3>Dzięki, mamy Twoją wiadomość.</h3>
        <p>Przejrzymy pomysł, dobierzemy artystę i odpiszemy na podany e-mail. Zwykle zajmuje to do dwóch dni roboczych.</p>
        <button class="btn btn-line btn-line-l" type="button" data-again><span>Wyślij kolejne zapytanie</span></button>
      </div>
    </form>
  </div>
</section>
"""
    return page("home", h, main, cur="/", lbdata=("g", "a"))

# ---------------------------------------------------------------- /artysci/
def collage(a, flip):
    ws = works_of(a["slug"])[:3]
    if not ws:
        ig = f'<a class="lnk" href="{igurl(a["ig"])}" target="_blank" rel="noopener">@{E(a["ig"])}</a>' if a["ig"] else "Instagramie"
        return f'<div class="collage collage-empty">{SUN}<p>Zdjęcia prac wkrótce. Na razie zajrzyj na {ig}.</p></div>'
    sizes = ["(min-width: 820px) 40vw, 70vw", "(min-width: 820px) 26vw, 45vw", "(min-width: 820px) 18vw, 35vw"]
    figs = ""
    for k, w in enumerate(ws):
        figs += (f'<figure class="m m{k+1}" data-parallax="{[0, 0.06, -0.05][k]}"><button type="button" data-lb-open data-lb-set="a" data-a="{w[1]}" data-t="{E(w[4])}" data-s="{STYLE_L[w[2]]}" data-full="/img/{fbase(w[0])}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
                 f'{pic(fbase(w[0]), w[4], sizes=sizes[k])}</button></figure>')
    return f'<div class="collage n{len(ws)}">{figs}</div>'

def artists_page():
    n = len(ARTISTS)
    ix = "".join(
        f'<li data-styles="{" ".join(a["styles"])}"><a href="#{a["slug"]}" data-img="{fbase(works_of(a["slug"])[0][0]) if works_of(a["slug"]) else ""}">{E(a["name"])}</a></li>'
        for i, a in enumerate(ARTISTS))
    pills = '<button type="button" class="pill is-on" aria-pressed="true" data-filter="all">Wszystkie style</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-filter="{k}">{v}</button>' for k, v in STYLES)
    chs = ""
    for i, a in enumerate(ARTISTS):
        dark, flip = i % 2 == 1, i % 2 == 1
        chips = "".join(f'<li>{E(STYLE_L[s])}</li>' for s in a["styles"])
        ig = (f'<a class="ig-pill" href="{igurl(a["ig"])}" target="_blank" rel="noopener">{icon("ig")}@{E(a["ig"])}</a>' if a["ig"]
              else '<span class="ig-pill ig-none">Instagram: [DO UZUPEŁNIENIA]</span>')
        full = f'<p class="ch-full">{E(a["full"])}</p>' if a["full"] != a["name"] else ""
        nw = len(ALLW.get(a["slug"]) or works_of(a["slug"]))
        chs += f"""
<article class="ch{" is-dark" if dark else ""}{" flip" if flip else ""}" id="{a["slug"]}" data-lb-group data-styles="{" ".join(a["styles"])}"{" data-dark" if dark else ""} aria-labelledby="ch-{a["slug"]}">
  <div class="ch-in">
    <p class="ch-top"><span>{E(a["tags"])}</span></p>
    <h2 class="ch-name" id="ch-{a["slug"]}"><a href="/artysci/{a["slug"]}/">{E(a["name"])}</a></h2>
    <div class="ch-media">{collage(a, flip)}</div>
    <div class="ch-txt">
      {full}
      <p class="ch-bio">{E(a["bio"])}</p>
      <ul class="chips">{chips}</ul>
      {ig}
      <div class="ch-btns">
        <a class="btn {"btn-sun" if dark else "btn-dark"}" href="/?artysta={a["slug"]}#kontakt" data-magnetic><span>Zapytaj o termin</span>{icon("arrow")}</a>
        <a class="lnk-arrow" href="/artysci/{a["slug"]}/">Profil{f" i {nw} {pl(nw, 'praca', 'prace', 'prac')}" if nw else ""} {icon("arrow")}</a>
      </div>
    </div>
  </div>
</article>"""
    h = head("Tatuatorzy we Wrocławiu: artyści NASZA Tattoo Shop",
             "Poznaj artystów studia NASZA we Wrocławiu: fineline, mikrorealizm, blackwork, dotwork, irezumi i old school. Zobacz prace i zapytaj o termin.",
             "/artysci/")
    main = f"""
<section class="cp-hero" data-dark aria-labelledby="cp-h">
  <div class="wrap-x">
    
    <h1 class="cp-h" id="cp-h">Artyści</h1>
    <nav class="ix" aria-label="Lista artystów"><ol>{ix}</ol></nav>
  </div>
  <figure class="ix-float" aria-hidden="true" data-ix-float><img alt=""></figure>
</section>
<div class="cp-filter"><div class="pills" role="group" aria-label="Filtruj artystów po stylu">{pills}</div></div>
<div data-chapters>{chs}</div>
<p class="cp-empty wrap-x" data-cp-empty hidden>Nikt nie pasuje do tego filtra. Wybierz inny styl.</p>
<section class="cp-more">
  <a class="cp-more-a" href="/goscie/" data-cursor="view">
    
    <span class="cp-more-t">Goście studia {icon("arrow")}</span>
  </a>
</section>
"""
    return page("crew-page", h, main, cur="/artysci/", lbdata=("a",))

# ---------------------------------------------------------------- /galeria/
def gallery_page():
    ws = gallery_order()
    tiles = "".join(tile(w, k, eager=k < 8) for k, w in enumerate(ws))
    n, na = len(WORKS), len({w[1] for w in WORKS})
    fs = '<button type="button" class="pill is-on" aria-pressed="true" data-g="style" data-v="all">Każdy styl</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-g="style" data-v="{k}">{v}</button>' for k, v in STYLES)
    fp = "".join(f'<option value="{k}">{v}</option>' for k, v in SPOTS)
    ao = "".join(f'<option value="{a["slug"]}">{E(a["name"])}</option>' for a in ARTISTS + GUESTS if works_of(a["slug"]))
    h = head("Galeria tatuaży | NASZA Tattoo Shop Wrocław",
             "Prace artystów studia NASZA: fineline, kolor, blackwork, dotwork, irezumi i old school. Filtruj po stylu, miejscu na ciele i artyście.",
             "/galeria/")
    main = f"""
<div data-dark>
<section class="g-hero" aria-labelledby="g-h">
  
  <h1 class="g-h" id="g-h">Galeria</h1>
  <p class="g-meta"><span data-g-count>{n} {pl(n, "praca", "prace", "prac")}</span> · {na} {pl(na, "osoba", "osoby", "osób")}</p>
</section>
<div class="g-filters">
  <div class="pills g-styles" role="group" aria-label="Styl">{fs}</div>
  <div class="g-row">
    <label class="g-sel"><span class="sr">Miejsce na ciele</span><select data-g-spot><option value="all">Całe ciało</option>{fp}</select></label>
    <label class="g-sel"><span class="sr">Artysta</span><select data-g-artist><option value="all">Każdy artysta</option>{ao}</select></label>
  </div>
</div>
<ul class="mosaic mosaic-full" data-gallery>{tiles}</ul>
<p class="g-empty" data-g-empty hidden>Brak prac dla tego połączenia. Zmień filtr albo napisz do nas, na pewno coś wymyślimy.</p>
<section class="g-cta">
  <p class="g-cta-t">Podoba Ci się czyjaś kreska?</p>
  <a class="btn btn-sun" href="/#kontakt" data-magnetic><span>Opisz swój pomysł</span>{icon("arrow")}</a>
</section>
</div>
"""
    return page("dark-page gallery-page", h, main, cur="/galeria/")

# ---------------------------------------------------------------- /goscie/ i /pmu/
def person_hero(cover, alt, eyebrow, name, hid, full="", h="h2", pos="50% 30%", first=True, pos_d=None):
    fl = f'<p class="ph-full">{E(full)}</p>' if full and full != name else ""  # u gości: pełne imię · termin
    return (f'<section class="ph" data-dark aria-labelledby="{hid}" style="--ph-pos:{pos};--ph-pos-d:{pos_d or pos}">'
            f'<div class="ph-media">{pic(fbase(cover), alt, sizes="100vw", eager=True if first else False)}</div>'
            f'<div class="ph-cap wrap-x">'
            f'<{h} class="ph-name" id="{hid}">{E(name)}</{h}>{fl}</div></section>')

def guests_page():
    secs = ""
    for k, g in enumerate(GUESTS):
        gws = works_of(g["slug"])
        if not gws:
            warn(f"gość {g['name']} nie ma żadnej pracy, pomijam na /goscie/"); continue
        cover = gws[0][0]
        gw = "".join(work_card(w) for w in gws if w[0] != cover)
        gchips = "".join(f'<li>{E(STYLE_L[s])}</li>' for s in g["styles"])
        secs += person_hero(cover, f'Praca: {g["name"]}', "Guest spot", g["name"], f'g-{g["slug"]}', " · ".join(x for x in (g["full"] if g["full"] != g["name"] else "", g["term"]) if x),
                            h="h2", pos=g.get("cover_pos", "50% 22%"), first=k == 0) + f"""
<section class="gp gp-guest gp-after" id="{g["slug"]}" data-lb-group aria-label="{E(g["name"])}: opis i prace" data-dark>
  <div class="gp-in wrap-x">
    <div class="gp-txt">
      <p class="gp-bio gp-bio-1">{E(g["bio"])}</p>
      <ul class="chips">{gchips}</ul>
      <a class="ig-pill" href="{igurl(g["ig"])}" target="_blank" rel="noopener">{icon("ig")}@{E(g["ig"])}</a>
      <div class="ch-btns">
        <a class="btn btn-sun" href="/?artysta={g["slug"]}#kontakt" data-magnetic><span>Zapytaj o termin</span>{icon("arrow")}</a>
        <a class="lnk-arrow" href="/artysci/{g["slug"]}/">Pełny profil {icon("arrow")}</a>
      </div>
    </div>
    <ul class="works gp-works">{gw}</ul>
  </div>
</section>"""
    h = head("Guest spot: artyści gościnni | NASZA Tattoo Shop Wrocław",
             "Artyści gościnni w studiu NASZA Tattoo Shop we Wrocławiu. Zobacz prace i zapytaj o wolny termin guest spotu.",
             "/goscie/")
    if not secs:
        secs = (f'<section class="doc wrap-x nf" data-dark><span class="nf-sun">{SUN}</span><h2 class="h2">Teraz nie gościmy nikogo.</h2>'
                f'<p>O kolejnych guest spotach informujemy na <a class="lnk" href="{igurl(STUDIO["ig"])}" target="_blank" rel="noopener">Instagramie</a>.</p></section>')
    main = '<h1 class="sr">Goście studia: guest spot</h1>' + secs + """
<section class="cp-more">
  <a class="cp-more-a" href="/artysci/" data-cursor="view">
    
    <span class="cp-more-t">Artyści studia """ + icon("arrow") + """</span>
  </a>
</section>
"""
    return page("guests-page", h, main, cur="/goscie/")

def pmu_page():
    p = PMU
    pw = "".join(
        f'<li class="work"><button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(i)}-1200.webp" data-cap="{E(t)}" data-cursor="view">{pic(fbase(i), t, sizes="(min-width: 820px) 45vw, 100vw")}</button></li>'
        for i, t in (PMU_WORKS if PMU_COVER else PMU_WORKS[1:]))
    h = head("Makijaż permanentny brwi Wrocław | NASZA Tattoo Shop",
             "Makijaż permanentny brwi w studiu NASZA Tattoo Shop we Wrocławiu. Zobacz efekty przed i po, zapytaj o wolny termin.",
             "/pmu/")
    cov = PMU_COVER or (PMU_WORKS[0] if PMU_WORKS else None)
    top = (person_hero(cov[0], cov[1], "Makijaż permanentny", p["name"], "pmu-h", h="h1", pos="50% 0%", pos_d="50% 0%")
           if cov else f'<h1 class="sr" id="pmu-h">{E(p["name"])}: makijaż permanentny</h1>')
    main = top + f"""
<section class="gp gp-pmu gp-after" id="{p["slug"]}" data-lb-group aria-label="{E(p["name"])}: opis i efekty">
  <div class="gp-in wrap-x">
    <div class="gp-txt">
      <p class="gp-bio gp-bio-1">{E(p["bio"])}</p>
      <div class="ch-btns">
        <a class="btn btn-dark" href="/?artysta={p["slug"]}#kontakt" data-magnetic><span>Zapytaj o makijaż permanentny</span>{icon("arrow")}</a>
      </div>
    </div>
    <ul class="works gp-works gp-ba">{pw}</ul>
  </div>
</section>
"""
    return page("pmu-page", h, main, cur="/pmu/")

# ---------------------------------------------------------------- /vouchery/
def vouchers_page():
    S = STUDIO
    mail = f"mailto:{S['email']}?subject=Voucher"
    h = head("Voucher na tatuaż Wrocław | NASZA Tattoo Shop",
             "Voucher na tatuaż w studiu NASZA we Wrocławiu, w formie elektronicznej albo papierowej. Zamów przez formularz, mailowo albo u artysty.",
             "/vouchery/")
    main = f"""
<section class="vp" data-dark aria-labelledby="vp-h">
  <div class="vp-in wrap-x">
    <div class="vp-side">
      
      <h1 class="vp-h" id="vp-h">Voucher na <em>tatuaż.</em></h1>
      <div class="vp-card" data-tilt>{voucher_card(live=True)}</div>
      <div class="vp-alt">
        <a class="vp-alt-a" href="{mail}">{icon("mail")}<span><b>Napisz maila</b><span class="wrap">{S['email']}</span></span>{icon("arrow-ur", "i vp-alt-go")}</a>
        <p class="vp-alt-p">Albo zapytaj swojego artystę w studiu.</p>
      </div>
    </div>
    <form class="form vform" data-vform action="/api/voucher" method="post" novalidate>
      <div class="f"><label for="v-recipient">Imię i nazwisko osoby obdarowanej</label><input id="v-recipient" name="recipient" type="text" autocomplete="off" required maxlength="120" aria-describedby="e-recipient" data-vc-in="name"><p class="f-err" id="e-recipient"></p></div>
      <div class="f"><label for="v-amount">Kwota</label><div class="f-suffix"><input id="v-amount" name="amount" type="number" inputmode="numeric" min="1" max="100000" step="1" required aria-describedby="e-amount" data-vc-in="amount"><span aria-hidden="true">zł</span></div><p class="f-err" id="e-amount"></p></div>
      <div class="f-row f-2">
        <div class="f"><label for="v-phone">Numer telefonu</label><input id="v-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required minlength="9" maxlength="30" aria-describedby="e-phone"><p class="f-err" id="e-phone"></p></div>
        <div class="f"><label for="v-email">E-mail</label><input id="v-email" name="email" type="email" autocomplete="email" inputmode="email" required maxlength="160" aria-describedby="e-email"><p class="f-err" id="e-email"></p></div>
      </div>
      <fieldset class="f seg-f">
        <legend class="f-label">Forma vouchera</legend>
        <div class="seg" data-seg>
          <label class="seg-o"><input type="radio" name="form" value="elektroniczny" checked><span class="seg-b">{icon("mail")}<b>Elektroniczny</b></span></label>
          <label class="seg-o"><input type="radio" name="form" value="papierowy"><span class="seg-b">{icon("pin")}<b>Papierowy</b></span></label>
          <i class="seg-ind" aria-hidden="true"></i>
        </div>
      </fieldset>
      <div class="addr" data-addr>
        <div class="addr-in">
          <p class="f-label addr-t">Adres do wysyłki</p>
          <div class="f"><label for="v-street">Ulica, numer domu i mieszkania</label><input id="v-street" name="street" type="text" autocomplete="street-address" required maxlength="120" aria-describedby="e-street" disabled><p class="f-err" id="e-street"></p></div>
          <div class="f-row f-pc">
            <div class="f"><label for="v-postal">Kod pocztowy</label><input id="v-postal" name="postal" type="text" autocomplete="postal-code" inputmode="numeric" required pattern="\\d{{2}}-?\\d{{3}}" maxlength="6" placeholder="00-000" aria-describedby="e-postal" disabled><p class="f-err" id="e-postal"></p></div>
            <div class="f"><label for="v-city">Miasto</label><input id="v-city" name="city" type="text" autocomplete="address-level2" required maxlength="80" aria-describedby="e-city" disabled><p class="f-err" id="e-city"></p></div>
          </div>
        </div>
      </div>
      <div class="f f-check"><input id="v-rodo" name="rodo" type="checkbox" value="tak" required aria-describedby="e-rodo"><label for="v-rodo">Zgadzam się na przetwarzanie moich danych w celu realizacji zamówienia vouchera. <a class="lnk" href="/polityka-prywatnosci/" target="_blank">Polityka prywatności</a></label><p class="f-err" id="e-rodo"></p></div>
      <div class="hp" aria-hidden="true"><label for="v-company">Firma</label><input id="v-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
      <input type="hidden" name="t" data-t>
      <div class="f-send">
        <button class="btn btn-sun btn-wide" type="submit" data-submit data-magnetic><span data-submit-t>Zamów voucher</span>{icon("arrow")}</button>
        <p class="f-status" role="status" aria-live="polite" data-status></p>
      </div>
      <div class="f-ok" data-ok hidden tabindex="-1">
        <span class="f-ok-sun">{SUN}</span>
        <h3>Dzięki, mamy zamówienie.</h3>
        <p>Odezwiemy się na podany e-mail albo telefon, żeby potwierdzić szczegóły vouchera.</p>
        <button class="btn btn-line btn-line-l" type="button" data-again><span>Zamów kolejny voucher</span></button>
      </div>
    </form>
  </div>
</section>
"""
    return page("voucher-page", h, main, cur="/vouchery/", lb=False)

# ---------------------------------------------------------------- strony stylów (landingi pod frazy)
STYLE_PAGES = [
    dict(path="/tatuaz-fineline-wroclaw/", chip="Fineline", h1="Tatuaż fineline we Wrocławiu",
         title="Tatuaż fineline Wrocław | NASZA Tattoo Shop",
         desc="Fineline we Wrocławiu: delikatne tatuaże cienką linią w studiu NASZA przy ul. Tęczowej. Zobacz artystów i prace, opisz pomysł, dobierzemy osobę.",
         intro="Fineline to tatuaż cienką, precyzyjną linią: drobne wzory, ornamenty, motywy botaniczne i delikatne ilustracje. W studiu NASZA robi go we Wrocławiu kilka osób, każda z własnym charakterem kreski. Poniżej wybrani artyści i ich prace. Opisz pomysł, a dobierzemy tę osobę, której styl najlepiej pasuje do wzoru.",
         pick=lambda a: "fineline" in a["styles"] or "fineline" in (a["tags"] + " " + a["spec"]).lower() or "fine line" in a["spec"].lower(),
         works=lambda w: w[2] == "fineline"),
    dict(path="/mikrorealizm-wroclaw/", chip="Mikrorealizm", h1="Mikrorealizm we Wrocławiu",
         title="Mikrorealizm tatuaż Wrocław | NASZA Tattoo Shop",
         desc="Mikrorealizm we Wrocławiu: drobne, szczegółowe tatuaże czarno-białe i w kolorze. Poznaj artystów studia NASZA, obejrzyj prace i zapytaj o termin.",
         intro="Mikrorealizm to realistyczny tatuaż w małej skali, w którym liczy się każdy detal. W studiu NASZA we Wrocławiu robią go artyści o różnym charakterze: od czarno-białych, delikatnych prac po ilustracyjne i kolorowe. Poniżej ich opisy i prace. Napisz, co chcesz wytatuować, a wskażemy osobę najbliższą Twojemu pomysłowi.",
         pick=lambda a: "mikrorealizm" in (a["tags"] + " " + a["spec"]).lower(),
         works=lambda w: w[2] in ("fineline", "kolor")),
    dict(path="/tatuaz-japonski-irezumi-wroclaw/", chip="Irezumi", h1="Tatuaż japoński i irezumi we Wrocławiu",
         title="Irezumi, tatuaż japoński Wrocław | NASZA Tattoo Shop",
         desc="Irezumi i tatuaż japoński we Wrocławiu: rękawy i duże kompozycje w studiu NASZA. Zobacz prace artystów i zapytaj o termin.",
         intro="Irezumi to tradycyjny tatuaż japoński, zwykle planowany jako duża kompozycja dopasowana do ciała. W studiu NASZA we Wrocławiu irezumi robi Horo Sho, a motywy z japońskiej tradycji także USMY. Poniżej ich opisy i prace. Opisz pomysł i miejsce na ciele, a wrócimy z propozycją artysty i terminu.",
         pick=lambda a: "japan" in a["styles"],
         works=lambda w: w[2] == "japan"),
]

def style_artists(sp):
    return sorted([a for a in ARTISTS if sp["pick"](a)], key=lambda a: "irezumi" not in a["tags"].lower())

def style_works(sp):
    """Do 12 prac na stronę stylu; praca pokazana na wcześniejszej stronie nie powtarza się na następnej."""
    used = set()
    for s in STYLE_PAGES:
        # po jednej pracy od każdego artysty w rundzie, żeby nikt nie zajął całej siatki
        pools = [[w for w in works_of(a["slug"]) if s["works"](w) and w[0] not in used] for a in style_artists(s)]
        ws = [p[i] for i in range(max(map(len, pools), default=0)) for p in pools if i < len(p)][:12]
        if s is sp:
            return ws
        used.update(w[0] for w in ws)

def style_page(sp):
    artists = style_artists(sp)
    first_s = lambda t: (re.split(r"(?<=[.!?])\s", t.strip())[0] if t else "")
    ws = style_works(sp)
    first = fbase(ws[0][0]) if ws else None
    hero_img = pic(first, ws[0][4], sizes="(min-width: 820px) 50vw, 100vw", eager="soft") if first else ""
    cards = "".join(
        f'<li class="cp-style-a"><a class="lnk-arrow sp-al" href="/artysci/{a["slug"]}/"><span class="sp-an">{E(a["name"])}</span>{icon("arrow")}</a>'
        f'<p class="sp-at">{E(a["tags"])}</p><p class="sp-ab">{E(first_s(a["bio"]))}</p></li>' for a in artists)
    works_html = "".join(work_card(w) for w in ws)
    others = "".join(f'<li><a href="{o["path"]}">{E(o["h1"])}</a></li>' for o in STYLE_PAGES if o is not sp)
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "NASZA Tattoo Shop", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": sp["h1"], "item": SITE + sp["path"]}]}
    h = head(sp["title"], sp["desc"], sp["path"], extra=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    main = f"""
<section class="ap-hero" data-dark>
  <div class="ap-l">
    <h1 class="ap-name sp-name">{E(sp["h1"])}</h1>
    <p class="ap-bio">{E(sp["intro"])}</p>
    <a class="btn btn-sun" href="/#kontakt" data-magnetic><span>Opisz swój pomysł</span>{icon("arrow")}</a>
  </div>
  <figure class="ap-r">{hero_img}</figure>
</section>
<section class="wrap-x sp-sec" aria-labelledby="sp-a"><h2 id="sp-a" class="h2">Kto to robi w studiu</h2><ul class="cp-style-list">{cards}</ul></section>
<section class="ap-works" aria-labelledby="sp-w"><h2 id="sp-w" class="h2 wrap-x">Prace</h2><div data-lb-group><ul class="works works-artist">{works_html}</ul></div></section>
<section class="wrap-x sp-sec sp-more" aria-labelledby="sp-o"><h2 id="sp-o" class="h2">Inne style</h2><ul class="sp-pills">{others}<li><a href="/galeria/">Cała galeria</a></li><li><a href="/vouchery/">Voucher na tatuaż</a></li></ul></section>
"""
    return page("artist-page", h, main, lbdata=("a",))

# ---------------------------------------------------------------- /faq/
def faq_page():
    nav = "".join(f'<li><a href="#{k}" data-fq-link="{k}">{t}<span>{sum(1 for g, *_ in FAQ if g == k)}</span></a></li>' for k, t in FAQ_GROUPS)
    groups = ""
    for k, t in FAQ_GROUPS:
        items = "".join(qa(q, a) for g, q, a in FAQ if g == k)
        groups += f'<section class="fq-group" id="{k}" aria-labelledby="fq-{k}"><h2 id="fq-{k}">{t}</h2><div class="qas">{items}</div></section>'
    ldfaq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for g, q, a in FAQ]}
    h = head("FAQ: pytania o tatuaż | NASZA Tattoo Shop Wrocław",
             "Jak umówić się na tatuaż, ile kosztuje, czy trzeba wpłacić zadatek, jak przygotować się do sesji i dbać o tatuaż. Odpowiedzi studia NASZA.",
             "/faq/", extra=f'<script type="application/ld+json">{json.dumps(ldfaq, ensure_ascii=False)}</script>')
    main = f"""
<section class="fq-hero wrap-x" aria-labelledby="fq-h">
  
  <h1 class="fq-h" id="fq-h">Pytania</h1>
  <div class="fq-search">
    {icon("search")}
    <label class="sr" for="fq-q">Szukaj w pytaniach</label>
    <input id="fq-q" type="search" placeholder="Szukaj, np. zadatek" autocomplete="off" data-faq-search>
  </div>
</section>
<div class="fq-grid wrap-x">
  <nav class="fq-nav" aria-label="Kategorie pytań"><ul>{nav}</ul></nav>
  <div class="fq-body">
    {groups}
    <p class="fq-empty" data-fq-empty hidden>Nic nie znaleźliśmy. Napisz do nas, odpowiemy.</p>
  </div>
</div>
<section class="fq-cta" data-dark>
  <div class="wrap-x fq-cta-in">
    <p class="fq-cta-t">Nie ma tu Twojego pytania?</p>
    <a class="btn btn-sun" href="/#kontakt" data-magnetic><span>Zapytaj w formularzu</span>{icon("arrow")}</a>
  </div>
</section>
"""
    return page("faq-page", h, main, cur="/faq/", lb=False)

# ---------------------------------------------------------------- profil artysty
def artist_page(a, nxt):
    ws = works_of(a["slug"])
    if a.get("pmu"):
        ws_html = "".join(
            f'<li class="work"><button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(i)}-1200.webp" data-cap="{E(t)}" data-cursor="view">{pic(fbase(i), t, sizes="(min-width: 820px) 40vw, 92vw")}</button></li>'
            for i, t in PMU_WORKS)
        first = fbase(PMU_COVER[0]) if PMU_COVER else fbase(PMU_WORKS[0][0])  # zdjęcie "po": brwi na pierwszym planie
    else:
        ws_html = "".join(work_card(w) for w in ws)
        first = fbase(ws[0][0]) if ws else None
    ig = (f'<a class="ig-pill" href="{igurl(a["ig"])}" target="_blank" rel="noopener">{icon("ig")}@{E(a["ig"])}</a>'
          if a["ig"] else '<span class="ig-pill ig-none">Instagram: [DO UZUPEŁNIENIA]</span>')
    kind = "Guest spot" if a.get("guest") else ("Makijaż permanentny" if a.get("pmu") else "Artysta rezydent")
    back = ("/goscie/", "Goście") if a.get("guest") else (("/pmu/", "PMU") if a.get("pmu") else ("/artysci/", "Artyści"))
    pages = {sp["chip"]: sp["path"] for sp in STYLE_PAGES if sp["pick"](a)}  # linki do stron stylów
    labels = []
    for st in a["styles"]:
        split = [k for k in ("Fineline", "Mikrorealizm") if k in pages] if st == "fineline" else []
        labels += split or [STYLE_L[st]]  # "Fineline i mikrorealizm" rozbite, żeby każda strona miała swój link
    labels += [k for k in pages if not any(k.lower() in x.lower() for x in labels)]
    link = lambda x: next((v for k, v in pages.items() if k.lower() in x.lower()), None)
    chips = "".join(f'<li><a href="{link(x)}">{E(x)}</a></li>' if link(x) else f'<li>{E(x)}</li>' for x in labels)
    hero_img = pic(first, f"Praca: {a['name']}", sizes="(min-width: 820px) 50vw, 100vw", eager="soft") if first else f'<div class="ap-noimg">{SUN}<p>Portfolio wkrótce. Zobacz prace na Instagramie.</p></div>'
    nfirst = next((fbase(w[0]) for w in WORKS if w[1] == nxt["slug"]), None)
    allw = [] if a.get("pmu") else ALLW.get(a["slug"], [])
    na = len(allw)
    full = ""
    if na > len(ws):
        cells = "".join(
            f'<li class="aw" style="--i:{min(k, 23)}"><button class="aw-btn" type="button" data-lb-open data-a="{a["slug"]}" data-t="{E(t) if ha else ''}" data-s="{STYLE_L[st] if st else ''}" data-full="/img/{fbase(i)}-1200.webp" data-cap="{E(t) + ". " if ha else ""}{E(a["name"])}{" · " + STYLE_L[st] if st else ""}" data-cursor="view">'
            f'{pic(fbase(i), t, sizes="(min-width: 1280px) 16vw, (min-width: 820px) 20vw, 33vw")}</button></li>'
            for k, (i, t, st, ha) in enumerate(allw))
        full = (f'<div class="ap-more wrap-x"><button class="ap-toggle" type="button" aria-expanded="false" aria-controls="ap-all" data-ap-toggle>'
                f'<span class="ap-toggle-t" data-open-t="Zwiń galerię">Wszystkie prace</span><span class="ap-toggle-n">{na}</span>{icon("arrow")}</button></div>'
                f'<div class="ap-all" id="ap-all" data-lb-group hidden><ul class="aw-grid">{cells}</ul></div>')
    nx = (f' data-next-href="/artysci/{nxt["slug"]}/" data-next-name="{E(nxt["name"])}"'
          + (f' data-next-img="/img/{nfirst}-640.webp"' if nfirst else "")) if not a.get("pmu") else ""
    gallery = (f'<section class="ap-works"{nx} aria-labelledby="ap-w-h"><h2 id="ap-w-h" class="h2 wrap-x">{"Wybrane prace" if full else "Prace"}</h2>'
               f'<div data-lb-group><ul class="works works-artist">{ws_html}</ul></div>{full}</section>'
               if ws_html else "")
    q = f'?artysta={a["slug"]}'
    title = f"{a['name']}{' (' + a['full'] + ')' if a['full'] != a['name'] else ''}: tatuaż Wrocław | NASZA" if not a.get("pmu") else "Makijaż permanentny Wrocław | Kinga OJ | NASZA"
    desc = (a["bio"][:150].rsplit(" ", 1)[0] + "…") if not a["bio"].startswith("[") else f"{a['name']} w studiu NASZA Tattoo Shop we Wrocławiu."
    h = head(title, desc, f"/artysci/{a['slug']}/")
    main = f"""
<section class="ap-hero" data-dark>
  <div class="ap-l">
    <p class="eyebrow eyebrow-light"><a class="lnk lnk-l" href="{back[0]}">{back[1]}</a> / {kind}</p>
    {f'<p class="ap-full">{E(a["full"])}</p>' if a['full'] != a['name'] else ''}
    <h1 class="ap-name">{E(a['name'])}</h1>
    {ig}
    <p class="ap-bio">{E(a['bio'])}</p>
    <ul class="chips">{chips}</ul>
    <p class="ap-spec"><b>Specjalizacja:</b> {E(a['spec'])}</p>
    <a class="btn btn-sun" href="/{q}#kontakt" data-magnetic><span>Zapytaj o termin</span>{icon("arrow")}</a>
  </div>
  <figure class="ap-r{' ap-r-pmu' if a.get('pmu') else ''}">{hero_img}</figure>
</section>
{gallery}
<a class="next wrap-x" href="/artysci/{nxt['slug']}/" data-cursor="view">
  <span class="eyebrow">Następny artysta</span>
  <span class="next-name">{E(nxt['name'])} {icon("arrow")}</span>
  {('<span class="next-img" aria-hidden="true">' + pic(nfirst, "", sizes="20vw") + '</span>') if nfirst else ''}
</a>
"""
    return page("artist-page", h, main)

def privacy():
    h = head("Polityka prywatności | NASZA Tattoo Shop", "Polityka prywatności strony NASZA Tattoo Shop.", "/polityka-prywatnosci/")
    S = STUDIO
    main = f"""<div class="doc wrap-x">
<h1 class="h2">Polityka prywatności</h1>
<p class="muted">[DO UZUPEŁNIENIA: treść polityki prywatności przygotowana lub zatwierdzona przez prawnika. Poniżej tylko szkielet.]</p>
<h2>Administrator danych</h2><p>{S['company']}, {S['street']}, {S['postal']} {S['city']}, NIP {S['nip']}, KRS {S['krs']}. Kontakt: {S['email']}.</p>
<h2>Jakie dane zbieramy</h2><p>Dane z formularza: imię, e-mail, telefon (opcjonalnie), opis pomysłu i przesłane zdjęcia. [DO UZUPEŁNIENIA]</p>
<h2>Cel i podstawa</h2><p>Odpowiedź na zapytanie i przygotowanie wyceny. [DO UZUPEŁNIENIA: podstawa prawna, okres przechowywania]</p>
<h2>Pliki cookies</h2><p>Strona używa wyłącznie niezbędnych mechanizmów technicznych i nie stosuje analityki ani pikseli reklamowych. [DO UZUPEŁNIENIA, jeśli to się zmieni]</p>
<h2>Twoje prawa</h2><p>[DO UZUPEŁNIENIA]</p>
</div>"""
    return page("doc-page", h, main, lb=False)

def notfound():
    h = head("Nie ma takiej strony | NASZA Tattoo Shop", "Strona nie istnieje.", "/404")
    main = f'<div class="doc wrap-x nf"><span class="nf-sun">{SUN}</span><h1 class="h2">Tej strony tu nie ma.</h1><p>Może adres się zmienił. Wróć na stronę główną albo zobacz artystów.</p><p><a class="btn btn-sun" href="/"><span>Strona główna</span>{icon("arrow")}</a> <a class="btn btn-line" href="/artysci/"><span>Artyści</span></a></p></div>'
    return page("doc-page", h, main, lb=False)

# ---------------------------------------------------------------- /llms.txt
def llms_txt():
    """Opis studia dla asystentów AI, składany z content/*.json. Pola z [DO UZUPEŁNIENIA] są pomijane."""
    S = STUDIO
    ok = lambda t: bool(t) and "[DO UZUPE" not in t
    def artist(a):
        styles = ", ".join(STYLE_L[s] for s in a["styles"])
        desc = ". ".join(x.rstrip(". ") for x in (a["spec"] or a["tags"], f"Style: {styles}" if styles else "") if x)
        full = f' ({a["full"]})' if a["full"] != a["name"] else ""
        return f'- [{a["name"]}{full}]({SITE}/artysci/{a["slug"]}/): {desc}.'
    out = [f'# {S["name"]}', "",
           f'> Studio tatuażu we Wrocławiu. Fineline i mikrorealizm, blackwork, dotwork, irezumi, old school i tatuaż w kolorze, a także makijaż permanentny brwi i vouchery. Studio przyjazne także osobom LGBTQ+.', "",
           "Każdy projekt zaczyna się od rozmowy. Można opisać pomysł w formularzu na stronie, a studio dobierze artystę.", "",
           "## Kontakt", "",
           f'- Adres: {S["street"]}, {S["postal"]} {S["city"]}',
           f'- Telefon: {S["phone"]}', f'- E-mail: {S["email"]}',
           f'- Instagram: {igurl(S["ig"])}', f'- Zapytanie o termin: {SITE}/#kontakt']
    if ok(S["hours"]): out.append(f'- Godziny otwarcia: {S["hours"].strip()}')
    out += [f'- Firma: {S["company"]}, NIP {S["nip"]}', "", "## Artyści", ""] + [artist(a) for a in ARTISTS]
    if GUESTS: out += ["", "## Goście (guest spot)", ""] + [artist(a) for a in GUESTS]
    out += ["", "## Strony", "",
            f"- [Artyści]({SITE}/artysci/): prace i opisy osób tatuujących w studiu",
            f"- [Galeria]({SITE}/galeria/): prace z filtrami po stylu, miejscu na ciele i artyście",
            f'- [Makijaż permanentny]({SITE}/pmu/): {PMU["name"]}, {PMU["tags"].rstrip(".")}',
            *[f"- [{sp['h1']}]({SITE}{sp['path']}): artyści i prace w tym stylu" for sp in STYLE_PAGES],
            f"- [Vouchery]({SITE}/vouchery/): voucher na tatuaż, elektroniczny albo papierowy",
            f"- [FAQ]({SITE}/faq/): umawianie, cena i płatność, sesja, pielęgnacja"]
    for k, t in FAQ_GROUPS:
        items = [(q, a) for g, q, a in FAQ if g == k and ok(a)]
        if not items: continue
        out += ["", f"## FAQ: {t}", ""] + [f"- **{q}** {a}" for q, a in items]
    return "\n".join(out) + "\n"

# ---------------------------------------------------------------- build
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
# CSP (style-src 'self') blokuje atrybuty style="…", więc zamieniamy je na klasy z regułami w style.css
INLINE_CSS = {}
def _destyle(html_):
    import re, hashlib
    def tag(m):
        t = m.group(0)
        sm = re.search(r'\sstyle="([^"]*)"', t)
        decl = sm.group(1).strip().rstrip(";")
        cls = "x-" + hashlib.md5(decl.encode()).hexdigest()[:7]
        INLINE_CSS[cls] = decl
        t = t[:sm.start()] + t[sm.end():]
        cm = re.search(r'\sclass="([^"]*)"', t)
        if cm: return t[:cm.start(1)] + (cm.group(1) + " " + cls).strip() + t[cm.end(1):]
        return re.sub(r'^(<[\w-]+)', rf'\1 class="{cls}"', t)
    return re.sub(r'<[\w-]+\s[^<>]*\sstyle="[^"]*"[^<>]*>', tag, html_)

def write(rel, html_):
    if rel.endswith(".html"): html_ = _destyle(html_)
    p = DIST / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(html_, encoding="utf-8")

def build():
    if DIST.exists(): shutil.rmtree(DIST)
    shutil.copytree(SRC / "static", DIST)
    shutil.copytree(SRC / "css", DIST / "css")
    shutil.copytree(SRC / "js", DIST / "js")
    shutil.copytree(SRC / "fonts", DIST / "fonts")
    (DIST / "img").mkdir()
    for f in (SRC / "img").iterdir():
        if f.suffix in (".webp", ".jpg", ".svg", ".png"): shutil.copy(f, DIST / "img" / f.name)
    for fn in GENERATED: shutil.copy(CACHE / fn, DIST / "img" / fn)
    write("index.html", index())
    write("artysci/index.html", artists_page())
    write("galeria/index.html", gallery_page())
    write("goscie/index.html", guests_page())
    write("pmu/index.html", pmu_page())
    write("vouchery/index.html", vouchers_page())
    write("faq/index.html", faq_page())
    for sp in STYLE_PAGES: write(sp["path"].strip("/") + "/index.html", style_page(sp))
    order = ARTISTS + GUESTS + [PMU]
    for i, a in enumerate(order):
        write(f"artysci/{a['slug']}/index.html", artist_page(a, order[(i + 1) % len(order)]))
    write("polityka-prywatnosci/index.html", privacy())
    write("404.html", notfound())
    urls = ["/", "/artysci/", "/galeria/", "/goscie/", "/pmu/", "/vouchery/", "/faq/", "/polityka-prywatnosci/"] + [sp["path"] for sp in STYLE_PAGES] + [f"/artysci/{a['slug']}/" for a in order]
    today = datetime.date.today().isoformat()
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: {SITE}/sitemap.xml\n")
    write("llms.txt", llms_txt())
    with open(DIST / "css/style.css", "a", encoding="utf-8") as f:  # podwójna klasa = przewaga nad regułami komponentów, jak dawny style=""
        f.write("\n/* wygenerowane z atrybutów style= (CSP) */\n" + "".join(f".{c}.{c}{{{d}}}" for c, d in sorted(INLINE_CSS.items())) + "\n")
    print("ok:", len(urls), "stron")

def preview():
    """Kopia dist/ ze ścieżkami względnymi (podgląd bez serwera)."""
    import re
    P = ROOT / "dist-preview"
    if P.exists(): shutil.rmtree(P)
    shutil.copytree(DIST, P)
    for f in P.rglob("*.html"):
        depth = len(f.relative_to(P).parts) - 1
        pre = "../" * depth
        t = f.read_text(encoding="utf-8")
        def fix(m):
            url = m.group(2)
            if url.startswith("//"): return m.group(0)
            path, sep, rest = re.match(r"([^?#]*)([?#]?)(.*)", url).groups()
            if path.endswith("/") or path == "": path = path + "index.html"
            return m.group(1) + pre + path.lstrip("/") + sep + rest
        t = re.sub(r'((?:href|src|action)=")(/[^"]*)', fix, t)
        t = re.sub(r'((?:srcset|imagesrcset)=")([^"]*)', lambda m: m.group(1) + re.sub(r'(^|, )/', lambda k: k.group(1) + pre, m.group(2)), t)
        t = t.replace('<html lang="pl">', f'<html lang="pl" data-base="{pre or "./"}">')
        f.write_text(t, encoding="utf-8")
    css = P / "css/style.css"; css.write_text(css.read_text().replace("url(/fonts/", "url(../fonts/"))
    print("preview ok")

if __name__ == "__main__":
    import sys
    build()
    if "--preview" in sys.argv: preview()
