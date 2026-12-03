# -*- coding: utf-8 -*-
"""NASZA Tattoo Shop: generator statycznej strony.
Uruchom: python3 build.py  ->  dist/
Dane artystów i prac są w tym pliku (ARTISTS, WORKS). Zdjęcia w src/img/.
"""
import json, shutil, html, pathlib, datetime

ROOT = pathlib.Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
SITE = "https://naszatattooshop.pl"          # [DO UZUPEŁNIENIA: potwierdzić domenę]
SIZES = json.loads((SRC / "img/sizes.json").read_text())
E = html.escape

STUDIO = {
    "name": "NASZA Tattoo Shop",
    "street": "ul. Tęczowa 3/3", "postal": "53-601", "city": "Wrocław",
    "phone": "728 359 567", "phone_href": "+48728359567",
    "email": "naszakosmiczna@gmail.com",
    "ig": "nasza_tattoo_shop",
    "company": "CADI TATTOO sp. z o.o.", "nip": "8971950814", "regon": "541168456",
    "krs": "0001161633", "bdo": "000003923",
    "hours": "[DO UZUPEŁNIENIA: godziny otwarcia]",
    "instagram": "",  # [DO UZUPEŁNIENIA: profil IG studia]
    "maps": "https://www.google.com/maps/search/?api=1&query=NASZA+Tattoo+Shop+Tęczowa+3+Wrocław",
}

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

ARTISTS = [
    dict(slug="cadi", name="Cadi", full="Klaudia Kindrat", ig="cadi_tattoo", styles=["fineline", "blackwork"],
         tags="fineline · mikrorealizm · freehand",
         bio="Specjalizuje się w delikatnym fineline i czarno-białym mikrorealizmie. Tworzy autorskie projekty i prace metodą freehand. W jej portfolio dominują płynne kompozycje inspirowane naturą. Stawia na miękkie cieniowanie i dopasowanie wzoru do anatomii, dzięki czemu tatuaże wyglądają lekko.",
         spec="fine line, mikrorealizm, black & grey, autorskie projekty, freehand, motywy botaniczne i zwierzęce"),
    dict(slug="sliwka", name="Śliwka", full="Martyna Śliwka", ig="sliwka.tattoo", styles=["fineline"],
         tags="mikrorealizm · cienka linia · black & grey",
         bio="Robi delikatny, czarno-biały mikrorealizm i cienką kreskę. Najdrobniejszy szczegół ma u niej swoje miejsce. Prace wyróżnia miękkie cieniowanie i lekkość: na skórze wyglądają jak precyzyjne, miniaturowe szkice.",
         spec="mikrorealizm, fineline, black & grey"),
    dict(slug="z-lasu", name="Z Lasu", full="Adam", ig="z_lasu_tattoo", styles=["kolor", "fineline"],
         tags="mikrorealizm · kolor · natura",
         bio="Adam robi delikatny, ilustracyjny mikrorealizm z wyczuciem detalu i koloru. Motywy wzięte prosto z natury mieszają się u niego z odniesieniami do malarstwa, muzyki i popkultury. Pracuje lekką kreską, bez ciężkich konturów.",
         spec="mikrorealizm, tatuaż ilustracyjny, motywy botaniczne i przyrodnicze, kolor, delikatna kreska"),
    dict(slug="usmy", name="USMY", full="USMY", ig="usmyvuitton", styles=["oldschool", "japan"],
         tags="old school · motywy japońskie · rękawy",
         bio="Robi wyraziste tatuaże w klasycznym duchu old schoolu oraz motywy z japońskiej tradycji i popkultury. Dobrze czuje się w małych projektach i w dużych, spójnych formach. Rękawy i rozbudowane kompozycje na tułowiu i plecach to jego specjalność.",
         spec="traditional / old school, motywy japońskie, duże formy"),
    dict(slug="nessie", name="Nessie", full="Nessie", ig="nessie.ttts", styles=["oldschool", "blackwork", "dotwork"],
         tags="old school · blackwork · duże formy",
         bio="Łączy tradycyjny old school z odważnym blackworkiem i motywami organicznymi oraz graficznymi. Robi wyraziste kompozycje i duże formy, a czasem nieszablonowe, kolorowe akcenty. Stawia na swobodny klimat i bezpieczną, otwartą atmosferę podczas sesji.",
         spec="traditional old school, blackwork, motywy organiczne i graficzne, duże formy, kolorowe akcenty"),
    dict(slug="alex-watala", name="Alex Watala", full="Alex Watala", ig="alexwatala89", styles=["blackwork"],
         tags="blackwork · dark art · surrealizm",
         bio="Robi mroczne, ekspresyjne tatuaże w estetyce blackworku i grafiki. Mocna czerń spotyka się u niej ze szkicową kreską. Dominują kontrasty, surrealistyczne portrety, motywy fantasy i detale inspirowane sztuką oraz naturą.",
         spec="blackwork, tatuaż graficzny i szkicowy, dark art, realizm surrealistyczny, fantasy i gothic"),
    dict(slug="horo-sho", name="Horo Sho", full="Horo Sho", ig="horo.sho1", styles=["japan"],
         tags="irezumi · duże kompozycje",
         bio="Specjalizuje się w tradycyjnym tatuażu japońskim (irezumi). Tworzy duże kompozycje dopasowane do anatomii: smoki, maski hannya, chryzantemy, piwonie i liście klonu na tle fal i chmur. Stawia na wyrazistą linię, tradycyjne cieniowanie i głęboki kolor.",
         spec="Japanese traditional, irezumi, rękawy, nogawki, kompozycje na klatce"),
    dict(slug="kita", name="Kita", full="Kita", ig="_kitattoo_", styles=["dotwork", "blackwork"],
         tags="dark art · rycina · dotwork",
         bio="Łączy dark art i estetykę ryciny z precyzyjnym dotworkiem, czerpiąc z natury i mitologii. W jej pracach pojawiają się zwierzęta, czaszki, kwiaty i baśniowo-mroczne motywy. Stawia na detal, fakturę i kontrast, a wzór układa się naturalnie na ciele.",
         spec="natura, mitologia, dotwork, rycina"),
    dict(slug="si-dyk", name="Si_dyk", full="Dawid Sidyk", ig="si_dyk", styles=["fineline", "dotwork", "blackwork"],
         tags="mikrorealizm · dotwork · portrety",
         bio="Łączy mikrorealizm i dotwork z wyrazistą, często mroczniejszą estetyką. Robi dynamiczne kompozycje i detale z pogranicza sztuki dawnej oraz abstrakcji: portrety, zwierzęta, liternictwo. Stawia na kontrast i głębię, a projekty dopasowuje do anatomii.",
         spec="mikrorealizm, dotwork, motywy zwierzęce i portretowe, liternictwo"),
    dict(slug="marchewa", name="Marchewa", full="Marchewa", ig="", styles=["blackwork", "fineline"],
         tags="[DO UZUPEŁNIENIA: style]",
         bio="[DO UZUPEŁNIENIA: opis Marchewy, 60–80 słów: co robi, z czego czerpie, na co stawia]",
         spec="[DO UZUPEŁNIENIA]"),
]
GUEST = dict(slug="episode-47", name="Episode_47", full="Michał Bryniarski", ig="__episode47", styles=["blackwork"],
             tags="ilustracja · szkic · blackwork", guest=True,
             bio="Autorskie tatuaże szkicową, rycinową kreską. Motywy z natury, fantasy i popkultury w mrocznym, graficznym wydaniu. Duże kompozycje na rękach i nogach, mocna czerń i kontrast.",
             spec="tatuaż ilustracyjny i szkicowy, blackwork, botanika i zwierzęta, fantasy / dark, duże kompozycje")
PMU = dict(slug="kinga-oj", name="Kinga OJ", full="Kinga OJ", ig="", styles=[], tags="makijaż permanentny brwi", pmu=True,
           bio="[DO UZUPEŁNIENIA: opis Kingi OJ i zakres usług PMU]", spec="makijaż permanentny")

# prace: id, artysta, styl, miejsce, opis (alt)
WORKS = [
    ("cadi-1", "cadi", "fineline", "tulow", "Lilia w czarno-białym mikrorealizmie na biodrze"),
    ("cadi-2", "cadi", "blackwork", "plecy", "Ornamentalny blackwork na całych plecach"),
    ("cadi-3", "cadi", "blackwork", "plecy", "Ten sam ornament na plecach w plenerze"),
    ("sliwka-1", "sliwka", "fineline", "reka", "Miniaturowy koń trojański w mikrorealizmie"),
    ("sliwka-2", "sliwka", "fineline", "reka", "Pszczoła w czarno-białym mikrorealizmie"),
    ("sliwka-3", "sliwka", "fineline", "reka", "Pęknięty miecz w cienkiej linii na przedramieniu"),
    ("z-lasu-1", "z-lasu", "kolor", "noga", "Kolorowy bukiet polnych kwiatów z trzmielem na łydce"),
    ("z-lasu-2", "z-lasu", "kolor", "reka", "Kolorowa butelka z płomieniem na ramieniu"),
    ("z-lasu-3", "z-lasu", "kolor", "reka", "Stos książek ze świecą i filiżanką w kolorze"),
    ("kita-1", "kita", "dotwork", "reka", "Czaszka kota w dotworku na ramieniu"),
    ("kita-2", "kita", "dotwork", "reka", "Czaszka przebita strzałami w stylu ryciny"),
    ("kita-3", "kita", "dotwork", "klatka", "Ptaki i borówki na obojczykach"),
    ("alex-watala-1", "alex-watala", "blackwork", "reka", "Motyl z twarzą w skrzydłach na przedramieniu"),
    ("alex-watala-2", "alex-watala", "blackwork", "noga", "Chrząszcz i kolczasta kula w blackworku"),
    ("alex-watala-3", "alex-watala", "blackwork", "reka", "Mroczne kwiaty płynące przez bark i ramię"),
    ("horo-sho-1", "horo-sho", "japan", "reka", "Rękaw irezumi ze smokiem, falami i kwiatami wiśni"),
    ("horo-sho-2", "horo-sho", "japan", "klatka", "Rękaw z maską hannya i kontur drugiego rękawa"),
    ("horo-sho-3", "horo-sho", "japan", "klatka", "Dwa rękawy irezumi i klatka piersiowa"),
    ("nessie-1", "nessie", "dotwork", "reka", "Mandala w dotworku z odciskiem łapy"),
    ("nessie-2", "nessie", "oldschool", "reka", "Kolorowe słońce z chmurami i napisem"),
    ("nessie-3", "nessie", "blackwork", "reka", "Jednolity blackout na przedramieniu"),
    ("si-dyk-1", "si-dyk", "fineline", "reka", "Sarna w celowniku z gotyckim ornamentem"),
    ("si-dyk-2", "si-dyk", "blackwork", "noga", "Szkielet w kapeluszu z kosą na udzie"),
    ("si-dyk-3", "si-dyk", "blackwork", "tulow", "Biegnący pies rozmyty w czerni na biodrze"),
    ("marchewa-1", "marchewa", "blackwork", "reka", "Gotycki ornament na barku i ramieniu"),
    ("marchewa-2", "marchewa", "fineline", "dlon", "Drobne róże i gałązki na palcach"),
    ("episode-47-1", "episode-47", "blackwork", "tulow", "Graficzna postać z mackami na boku"),
    ("episode-47-2", "episode-47", "blackwork", "reka", "Surrealistyczny motyw w czerni na przedramieniu"),
    ("episode-47-3", "episode-47", "blackwork", "reka", "Popiersie w szkicowej kresce na ramieniu"),
]
PMU_WORKS = [("kinga-oj-1", "Brwi przed i po makijażu permanentnym"), ("kinga-oj-2", "Brwi przed i po zabiegu, metoda włoskowa")]

# mapowanie plików (nazwy w src/img z etapu przygotowania zdjęć)
FILEMAP = {"z-lasu": "zlasu", "alex-watala": "alex", "horo-sho": "horo", "si-dyk": "sidyk", "episode-47": "ep47", "kinga-oj": "kinga"}
def fbase(work_id):
    slug, n = work_id.rsplit("-", 1)
    return f"{FILEMAP.get(slug, slug)}-{n}"

ALL = ARTISTS + [GUEST, PMU]
BY = {a["slug"]: a for a in ALL}

FAQ_GROUPS = [("umawianie", "Umawianie"), ("cena", "Cena i płatność"), ("sesja", "Sesja"), ("po-sesji", "Po sesji")]
FAQ = [
    ("umawianie", "Jak umówić się na tatuaż?", "Napisz do nas przez formularz na stronie. Opisz pomysł, miejsce na ciele i orientacyjny rozmiar, dołącz inspiracje. Możesz wskazać artystę albo zostawić wybór nam."),
    ("umawianie", "Czy zrobicie tatuaż według mojego projektu?", "Tak, chętnie pracujemy z inspiracjami i pomysłami klientów. Każdy projekt konsultujemy i dopasowujemy tak, żeby dobrze wyglądał na skórze."),
    ("umawianie", "Czy zobaczę projekt przed sesją?", "Tak. Omawiamy go z Tobą przed rozpoczęciem sesji. Ewentualne zmiany ustalasz bezpośrednio z tatuatorem."),
    ("umawianie", "Czy robicie cover-upy?", "Tak, rozpatrujemy projekty zakrywające stare tatuaże. To, czy cover-up się uda, zależy od wyglądu, wielkości i stanu obecnego tatuażu. Prześlij nam jego zdjęcie."),
    ("umawianie", "Czy mogę zmienić lub odwołać termin?", "Tak, daj nam znać z odpowiednim wyprzedzeniem. Zasady przełożenia wizyty i zadatku przekazujemy przy rezerwacji."),
    ("cena", "Ile kosztuje tatuaż?", "Cenę ustalamy indywidualnie. Zależy od wielkości, stopnia skomplikowania, miejsca na ciele i czasu pracy. Prześlij szczegóły pomysłu, a odpiszemy z wyceną."),
    ("cena", "Czy muszę wpłacić zadatek?", "Tak, rezerwacja terminu wymaga zadatku. Odliczamy go od końcowej ceny tatuażu. Szczegóły płatności dostaniesz przy rezerwacji."),
    ("cena", "Jak mogę zapłacić?", "Kartą, gotówką, BLIK-iem albo przelewem."),
    ("sesja", "Jak przygotować się do sesji?", "Wyśpij się, zjedz pełny posiłek i pij wodę. Załóż wygodne ubranie, które odsłoni tatuowane miejsce. Przed wizytą unikaj alkoholu i innych substancji odurzających."),
    ("sesja", "Czy mogę przyjść z osobą towarzyszącą?", "Ustal to z nami wcześniej. Zależy nam na Twoim komforcie i dobrych warunkach pracy podczas sesji."),
    ("sesja", "Czy wytatuujecie osobę poniżej 18 lat?", "Tatuujemy osoby od 16. roku życia, wyłącznie w obecności opiekuna prawnego."),
    ("po-sesji", "Jak pielęgnować świeży tatuaż?", "Po sesji dostaniesz od nas szczegółowe zalecenia. Trzymaj się ich, bo od tego zależy gojenie i końcowy wygląd tatuażu."),
]


# układ mozaiki: b = 2×2, t = wysoki, w = szeroki, n = zwykły (to samo w main.js)
PAT = ["b", "n", "t", "n", "n", "w", "n", "t", "n", "b", "n", "n", "w", "n"]
TEASER = ["horo-sho-1", "z-lasu-1", "sliwka-2", "alex-watala-3", "kita-1", "si-dyk-1", "cadi-1", "nessie-2", "episode-47-3", "kita-3"]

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

from PIL import Image as _I
_DIM = {}
def dim(fn):
    if fn not in _DIM:
        with _I.open(SRC / "img" / fn) as im: _DIM[fn] = im.size
    return _DIM[fn]

def pic(base, alt, sizes="(min-width: 820px) 40vw, 92vw", cls="", eager=False, ratio=None):
    W, H = dim(f"{base}-1200.jpg")
    ws = [640, 1200] + ([1920] if (SRC / "img" / f"{base}-1920.webp").exists() and base.startswith("studio") else [])
    srcset = ", ".join(f"/img/{base}-{x}.webp {dim(f'{base}-{x}.webp')[0]}w" for x in ws)
    load = ('fetchpriority="high"' if eager is True else 'decoding="async"') if eager else 'loading="lazy" decoding="async"'
    st = f' style="aspect-ratio:{ratio}"' if ratio else ""
    return (f'<picture class="{cls}"{st}><source type="image/webp" srcset="{srcset}" sizes="{sizes}">'
            f'<img src="/img/{base}-1200.jpg" width="{W}" height="{H}" alt="{E(alt)}" {load}></picture>')

def igurl(h): return f"https://www.instagram.com/{h}/"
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
{extra}
</head>"""

MENU = [("/artysci/", "Artyści", "horo-1"), ("/galeria/", "Galeria", "zlasu-1"), ("/#studio", "Studio", "studio-curiosity"),
        ("/goscie/", "Goście", "ep47-3"), ("/pmu/", "PMU", "kinga-1"), ("/vouchery/", "Vouchery", "studio-merch"),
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
      <p class="eyebrow eyebrow-light">Masz pomysł?</p>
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
      <div class="ftr-c ftr-nav"><h2 class="ftr-h">Na skróty</h2><ul class="ftr-list"><li><a class="lnk" href="/artysci/">Artyści</a></li><li><a class="lnk" href="/galeria/">Galeria</a></li><li><a class="lnk" href="/goscie/">Goście</a></li><li><a class="lnk" href="/pmu/">PMU</a></li><li><a class="lnk" href="/vouchery/">Vouchery</a></li><li><a class="lnk" href="/faq/">FAQ</a></li><li><a class="lnk" href="/polityka-prywatnosci/">Polityka prywatności</a></li></ul></div>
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

def lightbox():
    return f"""<dialog class="lb" data-lb aria-label="Podgląd pracy">
  <button class="lb-x" type="button" data-lb-close aria-label="Zamknij podgląd">{icon("x")}</button>
  <button class="lb-nav lb-prev" type="button" data-lb-prev aria-label="Poprzednia praca">{icon("left")}</button>
  <figure class="lb-fig"><img alt="" data-lb-img><figcaption data-lb-cap></figcaption></figure>
  <button class="lb-nav lb-next" type="button" data-lb-next aria-label="Następna praca">{icon("right")}</button>
</dialog>"""

def page(body_cls, h, main, cur="", lb=True):
    return f"""{h}
<body class="{body_cls}">
{header(cur)}
<main id="tresc">
{main}
</main>
{lightbox() if lb else ""}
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
    return (f'<li class="work"><button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(wid)}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
            f'{pic(fbase(wid), alt, sizes="(min-width: 820px) 25vw, 50vw")}'
            f'<span class="work-cap"><b>{E(a["name"])}</b><span>{STYLE_L[style]} · {SPOT_L[spot]}</span></span></button></li>')

def tile(w, k, eager=False):
    """Kafel mozaiki (galeria pełnej szerokości)."""
    wid, slug, style, spot, alt = w
    s = PAT[k % len(PAT)]
    sz = "(min-width: 820px) 50vw, 100vw" if s in ("b", "w") else "(min-width: 820px) 25vw, 50vw"
    return (f'<li class="tile s-{s}" data-style="{style}" data-spot="{spot}" data-artist="{slug}">'
            f'<button class="tile-btn" type="button" data-lb-open data-full="/img/{fbase(wid)}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
            f'{pic(fbase(wid), alt, sizes=sz, eager="soft" if eager else False)}'
            f'<span class="tile-cap"><b>{E(BY[slug]["name"])}</b><span>{STYLE_L[style]} · {SPOT_L[spot]}</span></span></button></li>')

def qa(q, a):
    return f'<details class="qa"><summary><span>{q}</span><i class="qa-x" aria-hidden="true">{icon("plus")}</i></summary><div class="qa-a"><p>{a}</p></div></details>'

# ---------------------------------------------------------------- index
def index():
    hero_imgs = ["studio-flash", "studio-room", "studio-corner", "studio-room-3"]
    hero_caps = ["Ściana flashy w pracowni", "Sesja przy oknie", "Narożnik z grafikami i lustrem", "Przygotowanie stanowiska"]
    slides = "".join(
        f'<div class="hero-slide{" is-on" if i == 0 else ""}" data-slide>{pic(b, c, sizes="100vw", eager=(i == 0), cls="hero-pic")}</div>'
        for i, (b, c) in enumerate(zip(hero_imgs, hero_caps)))

    STRIP = [("studio-window", "Okno z zieloną zasłoną i ściana flashy w słońcu"),
             ("studio-room-2", "Sala z wachlarzem na ścianie i stanowiskiem przy oknie"),
             ("studio-sketch", "Tatuator rysuje wzór markerem na ramieniu klienta"),
             ("studio-session", "Tatuatorka przy pracy nad napisem na plecach klientki"),
             ("studio-corner", "Narożnik z grafikami, lustrem i zieloną lamperią"),
             ("studio-light", "Stanowisko z lampą przy zielonej ścianie"),
             ("studio-curiosity", "Ściana z ramkami, porcelaną i wachlarzem"),
             ("studio-work", "Tatuator przy pracy nad ramieniem klientki"),
             ("studio-session-2", "Sesja przy ścianie pełnej kolorowych flashy"),
             ("studio-merch", "Naklejki i breloki z logo studia na drewnianej desce")]
    strip = "".join(f'<li class="ss">{pic(b, t, sizes="(min-width: 820px) 25vw, 70vw")}</li>' for b, t in STRIP)
    cards = ""
    for i, a in enumerate(ARTISTS):
        ws = [fbase(w[0]) for w in works_of(a["slug"])]
        if ws:
            media = pic(ws[0], "", sizes="(min-width: 820px) 26vw, 75vw")
            if len(ws) > 1: media += pic(ws[1], "", sizes="(min-width: 820px) 26vw, 75vw", cls="card-alt")
        else:
            media = f'<span class="card-sun">{SUN}</span>'
        cards += (f'<li class="card cf-card" data-name="{E(a["name"])}"><a class="card-a" href="/artysci/{a["slug"]}/" data-cursor="view" data-cursor-t="Profil">'
                  f'<span class="card-img" aria-hidden="true">{media}</span>'
                  f'<span class="card-go" aria-hidden="true">{icon("arrow-ur")}</span>'
                  f'<span class="card-txt"><span class="card-name">{E(a["name"])}</span><span class="card-tags">{E(a["tags"])}</span></span></a></li>')
    cards += (f'<li class="card cf-card card-pick" data-name="Dobierzemy artystę"><a class="card-a" href="#kontakt" data-pick="dobierz">'
              f'<span class="card-sun">{SUN}</span><span class="card-txt"><span class="card-name">Nie wiesz, kogo wybrać?</span>'
              f'<span class="card-tags">Opisz pomysł, dobierzemy osobę za Ciebie.</span></span><span class="card-go" aria-hidden="true">{icon("arrow")}</span></a></li>')


    teaser = "".join(tile(WBY[w], k, eager=True) for k, w in enumerate(TEASER))
    teaser += (f'<li class="tile s-n tile-more"><a href="/galeria/" class="tile-more-a"><span class="tile-more-n">Cała galeria</span>{icon("arrow")}</a></li>')

    opts = "".join(f'<option value="{a["slug"]}">{E(a["name"])}</option>' for a in ARTISTS + [GUEST]) + \
           f'<option value="{PMU["slug"]}">{E(PMU["name"])} (makijaż permanentny)</option>'
    sopts = "".join(f'<option value="{k}">{v}</option>' for k, v in STYLES)
    S = STUDIO
    ld = {
        "@context": "https://schema.org", "@type": "TattooParlor", "name": S["name"], "url": SITE + "/",
        "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo-nasza.svg",
        "telephone": "+48 " + S["phone"], "email": S["email"], "sameAs": [igurl(S["ig"])],
        "address": {"@type": "PostalAddress", "streetAddress": "Tęczowa 3/3", "postalCode": S["postal"], "addressLocality": "Wrocław", "addressCountry": "PL"},
        "paymentAccepted": "Karta, gotówka, BLIK, przelew",
        "parentOrganization": {"@type": "Organization", "name": S["company"], "taxID": S["nip"]},
    }
    extra = (f'<link rel="preload" as="image" type="image/webp" imagesrcset="/img/studio-flash-640.webp 640w, /img/studio-flash-1200.webp 1200w, /img/studio-flash-1920.webp 1920w" imagesizes="100vw">'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    h = head("Studio tatuażu Wrocław | NASZA Tattoo Shop",
             "Studio tatuażu we wrocławskiej kamienicy. Fineline, mikrorealizm, blackwork, dotwork, irezumi i old school. Opisz pomysł, a dobierzemy artystę.",
             "/", extra=extra)
    main = f"""
<section class="hero" aria-labelledby="hero-h" data-dark>
  <div class="hero-media">{slides}</div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-in wrap-x">
    <p class="eyebrow eyebrow-light hero-eye"><span class="dot"></span>Studio tatuażu · Wrocław</p>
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
    <p class="eyebrow reveal"><span class="dot"></span>Studio</p>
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
      <p class="eyebrow eyebrow-light reveal"><span class="dot"></span>Ludzie studia</p>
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
    <div><p class="eyebrow reveal"><span class="dot"></span>Galeria</p>
    <h2 id="gal-h" class="h2 reveal">Prace z naszych foteli.</h2></div>
    <a class="btn btn-line reveal" href="/galeria/"><span>Cała galeria</span>{icon("arrow")}</a>
  </div>
  <ul class="mosaic" data-mosaic>{teaser}</ul>
</section>

<section class="vt" aria-labelledby="vt-h" data-dark>
  <div class="vt-in wrap-x">
    <div class="vt-txt">
      <p class="eyebrow eyebrow-light reveal"><span class="dot"></span>Na prezent</p>
      <h2 id="vt-h" class="vt-h reveal">Voucher na <em>tatuaż.</em></h2>
      <a class="btn btn-sun reveal" href="/vouchery/" data-magnetic><span>Kup voucher</span>{icon("arrow")}</a>
    </div>
    <a class="vt-card-a reveal" href="/vouchery/" aria-label="Kup voucher" data-tilt>{voucher_card()}</a>
  </div>
</section>

<section class="also also-guest" aria-labelledby="also-g-h">
  <div class="also-head wrap-x"><p class="eyebrow reveal"><span class="dot"></span>Guest spot</p><h2 id="also-g-h" class="h2 reveal">Goście</h2></div>
  <div class="split split-home split-one">
    <a class="split-p" href="/goscie/" data-cursor="view">
      {pic(fbase("episode-47-3"), "", sizes="100vw")}
      <span class="eyebrow eyebrow-light">Guest spot</span>
      <span class="split-name">Episode_47</span>
      <span class="split-line">Szkicowa kreska, mocna czerń, duże kompozycje.</span>
      <span class="lnk-arrow split-go">Goście studia {icon("arrow")}</span><span class="split-btn" aria-hidden="true">{icon("arrow-ur")}</span>
    </a>
  </div>
</section>

<section class="also also-pmu" aria-labelledby="also-p-h">
  <div class="also-head wrap-x"><p class="eyebrow reveal"><span class="dot"></span>Makijaż permanentny</p><h2 id="also-p-h" class="h2 reveal">PMU</h2></div>
  <div class="split split-home split-one">
    <a class="split-p split-pmu" href="/pmu/" data-cursor="view">
      {pic(fbase("kinga-oj-1"), "", sizes="100vw")}
      <span class="eyebrow eyebrow-light">Makijaż permanentny</span>
      <span class="split-name">Kinga OJ</span>
      <span class="split-line">Makijaż permanentny brwi.</span>
      <span class="lnk-arrow split-go">Zobacz efekty {icon("arrow")}</span><span class="split-btn" aria-hidden="true">{icon("arrow-ur")}</span>
    </a>
  </div>
</section>

<section class="contact" id="kontakt" aria-labelledby="kontakt-h" data-dark>
  <div class="wrap-x contact-grid">
    <div class="contact-side">
      <p class="eyebrow eyebrow-light reveal"><span class="dot"></span>Kontakt</p>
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
    return page("home", h, main, cur="/")

# ---------------------------------------------------------------- /artysci/
def collage(a, flip):
    ws = works_of(a["slug"])[:3]
    if not ws:
        ig = f'<a class="lnk" href="{igurl(a["ig"])}" target="_blank" rel="noopener">@{E(a["ig"])}</a>' if a["ig"] else "Instagramie"
        return f'<div class="collage collage-empty">{SUN}<p>Zdjęcia prac wkrótce. Na razie zajrzyj na {ig}.</p></div>'
    sizes = ["(min-width: 820px) 40vw, 70vw", "(min-width: 820px) 26vw, 45vw", "(min-width: 820px) 18vw, 35vw"]
    figs = ""
    for k, w in enumerate(ws):
        figs += (f'<figure class="m m{k+1}" data-parallax="{[0, 0.06, -0.05][k]}"><button type="button" data-lb-open data-full="/img/{fbase(w[0])}-1200.webp" data-cap="{E(cap_of(w))}" data-cursor="view">'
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
        nw = len(works_of(a["slug"]))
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
    <p class="eyebrow eyebrow-light"><span class="dot"></span>nasza / artyści</p>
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
    <span class="eyebrow">Też u nas</span>
    <span class="cp-more-t">Goście studia {icon("arrow")}</span>
  </a>
</section>
"""
    return page("crew-page", h, main, cur="/artysci/")

# ---------------------------------------------------------------- /galeria/
def gallery_page():
    order = {a["slug"]: i for i, a in enumerate(ALL)}
    ws = sorted(WORKS, key=lambda w: (int(w[0].rsplit("-", 1)[1]), order[w[1]]))
    tiles = "".join(tile(w, k, eager=k < 8) for k, w in enumerate(ws))
    n, na = len(WORKS), len({w[1] for w in WORKS})
    fs = '<button type="button" class="pill is-on" aria-pressed="true" data-g="style" data-v="all">Każdy styl</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-g="style" data-v="{k}">{v}</button>' for k, v in STYLES)
    fp = "".join(f'<option value="{k}">{v}</option>' for k, v in SPOTS)
    ao = "".join(f'<option value="{a["slug"]}">{E(a["name"])}</option>' for a in ARTISTS + [GUEST] if works_of(a["slug"]))
    h = head("Galeria tatuaży | NASZA Tattoo Shop Wrocław",
             "Prace artystów studia NASZA: fineline, kolor, blackwork, dotwork, irezumi i old school. Filtruj po stylu, miejscu na ciele i artyście.",
             "/galeria/")
    main = f"""
<div data-dark>
<section class="g-hero" aria-labelledby="g-h">
  <p class="eyebrow eyebrow-light"><span class="dot"></span>nasza / galeria</p>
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
GUESTS = [GUEST]

def person_hero(cover, alt, eyebrow, name, hid, full="", h="h2", pos="50% 30%", first=True, pos_d=None):
    fl = f'<p class="ph-full">{E(full)}</p>' if full and full != name else ""
    return (f'<section class="ph" data-dark aria-labelledby="{hid}" style="--ph-pos:{pos};--ph-pos-d:{pos_d or pos}">'
            f'<div class="ph-media">{pic(fbase(cover), alt, sizes="100vw", eager=True if first else False)}</div>'
            f'<div class="ph-cap wrap-x"><p class="eyebrow eyebrow-light"><span class="dot"></span>{eyebrow}</p>'
            f'<{h} class="ph-name" id="{hid}">{E(name)}</{h}>{fl}</div></section>')

def guests_page():
    secs = ""
    for k, g in enumerate(GUESTS):
        cover = g.get("cover") or works_of(g["slug"])[0][0]
        gw = "".join(work_card(w) for w in works_of(g["slug"]) if w[0] != cover)
        gchips = "".join(f'<li>{E(STYLE_L[s])}</li>' for s in g["styles"])
        secs += person_hero(cover, f'Praca: {g["name"]}', "Guest spot", g["name"], f'g-{g["slug"]}', g["full"],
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
    main = '<h1 class="sr">Goście studia: guest spot</h1>' + secs + """
<section class="cp-more">
  <a class="cp-more-a" href="/artysci/" data-cursor="view">
    <span class="eyebrow">Na stałe u nas</span>
    <span class="cp-more-t">Artyści studia """ + icon("arrow") + """</span>
  </a>
</section>
"""
    return page("guests-page", h, main, cur="/goscie/")

def pmu_page():
    p = PMU
    pw = "".join(
        f'<li class="work"><button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(i)}-1200.webp" data-cap="{E(t)}" data-cursor="view">{pic(fbase(i), t, sizes="(min-width: 820px) 45vw, 100vw")}</button></li>'
        for i, t in PMU_WORKS[1:])
    h = head("Makijaż permanentny brwi Wrocław | NASZA Tattoo Shop",
             "Makijaż permanentny brwi w studiu NASZA Tattoo Shop we Wrocławiu. Zobacz efekty przed i po, zapytaj o wolny termin.",
             "/pmu/")
    main = person_hero(PMU_WORKS[0][0], PMU_WORKS[0][1], "Makijaż permanentny", p["name"], "pmu-h", h="h1", pos="50% 40%", pos_d="50% 74%") + f"""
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
      <p class="eyebrow eyebrow-light"><span class="dot"></span>nasza / vouchery</p>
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
  <p class="eyebrow"><span class="dot"></span>nasza / FAQ</p>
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
        first = fbase(PMU_WORKS[0][0])
    else:
        ws_html = "".join(work_card(w) for w in ws)
        first = fbase(ws[0][0]) if ws else None
    ig = (f'<a class="ig-pill" href="{igurl(a["ig"])}" target="_blank" rel="noopener">{icon("ig")}@{E(a["ig"])}</a>'
          if a["ig"] else '<span class="ig-pill ig-none">Instagram: [DO UZUPEŁNIENIA]</span>')
    kind = "Guest spot" if a.get("guest") else ("Makijaż permanentny" if a.get("pmu") else "Artysta rezydent")
    back = ("/goscie/", "Goście") if a.get("guest") else (("/pmu/", "PMU") if a.get("pmu") else ("/artysci/", "Artyści"))
    chips = "".join(f'<li>{E(STYLE_L[s])}</li>' for s in a["styles"])
    hero_img = pic(first, f"Praca: {a['name']}", sizes="(min-width: 820px) 50vw, 100vw", eager="soft") if first else f'<div class="ap-noimg">{SUN}<p>Portfolio wkrótce. Zobacz prace na Instagramie.</p></div>'
    gallery = (f'<section class="ap-works" aria-labelledby="ap-w-h"><h2 id="ap-w-h" class="h2 wrap-x">Prace</h2><ul class="works works-artist">{ws_html}</ul></section>'
               if ws_html else "")
    q = f'?artysta={a["slug"]}'
    title = f"{a['name']}{' (' + a['full'] + ')' if a['full'] != a['name'] else ''}: tatuaż Wrocław | NASZA" if not a.get("pmu") else "Makijaż permanentny Wrocław | Kinga OJ | NASZA"
    desc = (a["bio"][:150].rsplit(" ", 1)[0] + "…") if not a["bio"].startswith("[") else f"{a['name']} w studiu NASZA Tattoo Shop we Wrocławiu."
    nfirst = next((fbase(w[0]) for w in WORKS if w[1] == nxt["slug"]), None)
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
  <figure class="ap-r">{hero_img}</figure>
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

# ---------------------------------------------------------------- build
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
def write(rel, html_):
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
    write("index.html", index())
    write("artysci/index.html", artists_page())
    write("galeria/index.html", gallery_page())
    write("goscie/index.html", guests_page())
    write("pmu/index.html", pmu_page())
    write("vouchery/index.html", vouchers_page())
    write("faq/index.html", faq_page())
    order = ARTISTS + [GUEST, PMU]
    for i, a in enumerate(order):
        write(f"artysci/{a['slug']}/index.html", artist_page(a, order[(i + 1) % len(order)]))
    write("polityka-prywatnosci/index.html", privacy())
    write("404.html", notfound())
    urls = ["/", "/artysci/", "/galeria/", "/goscie/", "/pmu/", "/vouchery/", "/faq/", "/polityka-prywatnosci/"] + [f"/artysci/{a['slug']}/" for a in order]
    today = datetime.date.today().isoformat()
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: {SITE}/sitemap.xml\n")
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
