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
             bio="Michał tworzy autorskie tatuaże, w których szkicowa, rycinowa kreska spotyka się z mrocznym, graficznym zacięciem i motywami z pogranicza natury, fantasy i popkultury. Robi rozbudowane kompozycje na kończynach i surowe, kontrastowe projekty z wyrazistą czernią.",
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

FAQ = [
    ("Jak umówić się na tatuaż?", "Napisz do nas przez formularz na tej stronie. Opisz pomysł, miejsce na ciele i orientacyjny rozmiar, dołącz inspiracje. Możesz wskazać artystę albo zostawić wybór nam."),
    ("Ile kosztuje tatuaż?", "Cenę ustalamy indywidualnie. Zależy od wielkości, stopnia skomplikowania, miejsca na ciele i czasu pracy. Prześlij szczegóły pomysłu, a odpiszemy z wyceną."),
    ("Czy muszę wpłacić zadatek?", "Tak, rezerwacja terminu wymaga zadatku. Odliczamy go od końcowej ceny tatuażu. Szczegóły płatności dostaniesz przy rezerwacji."),
    ("Czy mogę zmienić lub odwołać termin?", "Tak, daj nam znać z odpowiednim wyprzedzeniem. Zasady przełożenia wizyty i zadatku przekazujemy przy rezerwacji."),
    ("Czy zrobicie tatuaż według mojego projektu?", "Tak, chętnie pracujemy z inspiracjami i pomysłami klientów. Każdy projekt konsultujemy i dopasowujemy tak, żeby dobrze wyglądał na skórze."),
    ("Czy zobaczę projekt przed sesją?", "Tak. Omawiamy go z Tobą przed rozpoczęciem sesji. Ewentualne zmiany ustalasz bezpośrednio z tatuatorem."),
    ("Czy robicie cover-upy?", "Tak, rozpatrujemy projekty zakrywające stare tatuaże. To, czy cover-up się uda, zależy od wyglądu, wielkości i stanu obecnego tatuażu. Prześlij nam jego zdjęcie."),
    ("Jak przygotować się do sesji?", "Wyśpij się, zjedz pełny posiłek i pij wodę. Załóż wygodne ubranie, które odsłoni tatuowane miejsce. Przed wizytą unikaj alkoholu i innych substancji odurzających."),
    ("Czy mogę przyjść z osobą towarzyszącą?", "Ustal to z nami wcześniej. Zależy nam na Twoim komforcie i dobrych warunkach pracy podczas sesji."),
    ("Jak pielęgnować świeży tatuaż?", "Po sesji dostaniesz od nas szczegółowe zalecenia. Trzymaj się ich, bo od tego zależy gojenie i końcowy wygląd tatuażu."),
    ("Czy wytatuujecie osobę poniżej 18 lat?", "Tatuujemy osoby od 16. roku życia, wyłącznie w obecności opiekuna prawnego."),
    ("Jak mogę zapłacić?", "Kartą, gotówką, BLIK-iem albo przelewem."),
]

STEPS = [
    ("Wiadomość", "Opisz pomysł w formularzu: co, gdzie na ciele, jaki rozmiar. Dołącz inspiracje."),
    ("Dobór artysty", "Wskaż osobę albo napisz „dobierzcie mi”. Odpiszemy z propozycją i pierwszą wyceną."),
    ("Projekt", "Rozmawiasz z artystą o wzorze i dopasowaniu do ciała. Zmiany ustalacie razem."),
    ("Termin i zadatek", "Rezerwujesz termin, wpłacasz zadatek. Odliczamy go od ceny tatuażu."),
    ("Sesja", "Przychodzisz wyspany, najedzony i w wygodnym ubraniu. Resztą zajmujemy się my."),
    ("Gojenie", "Dostajesz zalecenia pielęgnacji. Masz pytanie po kilku dniach? Napisz."),
]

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
}
def icon(n, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICON[n]}</svg>'

SUN = ('<svg class="sun" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="12.5"/>'
       '<g class="sun-rays">' + "".join(
           f'<path transform="rotate({a} 32 32)" d="M32 3.5l3 11h-6z"/>' for a in range(0, 360, 30)) +
       "</g></svg>")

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
<meta name="theme-color" content="#245A28">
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

def header(home=True):
    p = "" if home else "/"
    return f"""<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="hdr" data-hdr>
  <button class="hdr-menu" type="button" aria-expanded="false" aria-controls="menu" data-menu-open>
    <span class="burger" aria-hidden="true"><i></i><i></i></span><span class="hdr-menu-t">Menu</span>
  </button>
  <a class="hdr-logo" href="/" aria-label="NASZA Tattoo Shop, strona główna">
    <img src="/img/logo-nasza.svg" width="48" height="48" alt="" data-spin><span class="wordmark">nasza</span>
  </a>
  <a class="btn btn-sm hdr-cta" href="{p}#kontakt" data-magnetic><span>Opisz pomysł</span>{icon("arrow")}</a>
</header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu" hidden>
  <div class="menu-in">
    <div class="menu-top">
      <span class="eyebrow eyebrow-light">nasza / menu</span>
      <button class="menu-close" type="button" data-menu-close aria-label="Zamknij menu">{icon("x")}</button>
    </div>
    <nav class="menu-nav" aria-label="Główna">
      <ol>
        <li><a href="{p}#artysci" data-menu-img="horo-1"><span class="n">01</span>Artyści</a></li>
        <li><a href="{p}#studio" data-menu-img="studio-curiosity"><span class="n">02</span>Studio</a></li>
        <li><a href="{p}#jak" data-menu-img="studio-session"><span class="n">03</span>Jak to działa</a></li>
        <li><a href="{p}#inspiracje" data-menu-img="zlasu-1"><span class="n">04</span>Zainspiruj się</a></li>
        <li><a href="{p}#goscie" data-menu-img="ep47-3"><span class="n">05</span>Goście i PMU</a></li>
        <li><a href="{p}#faq" data-menu-img="studio-prints"><span class="n">06</span>FAQ</a></li>
        <li><a href="{p}#kontakt" data-menu-img="studio-machine"><span class="n">07</span>Kontakt</a></li>
      </ol>
    </nav>
    <figure class="menu-img" aria-hidden="true"><img src="/img/horo-1-640.webp" alt="" loading="lazy" data-menu-target></figure>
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
      <div><h2 class="ftr-h">Studio</h2><p>{S['street']}<br>{S['postal']} {S['city']}</p><p><a class="lnk" href="{S['maps']}" rel="noopener" target="_blank">Otwórz w Mapach Google{icon("arrow-ur","i i-s")}</a></p><p class="muted-l">{S['hours']}</p></div>
      <div><h2 class="ftr-h">Kontakt</h2><p><a class="lnk" href="tel:{S['phone_href']}">{S['phone']}</a><br><a class="lnk wrap" href="mailto:{S['email']}">{S['email']}</a></p><p class="muted-l">Najszybciej odpowiadamy na wiadomości z formularza.</p></div>
      <div><h2 class="ftr-h">Na skróty</h2><ul class="ftr-list"><li><a class="lnk" href="/#artysci">Artyści</a></li><li><a class="lnk" href="/#jak">Jak to działa</a></li><li><a class="lnk" href="/#inspiracje">Zainspiruj się</a></li><li><a class="lnk" href="/#faq">FAQ</a></li><li><a class="lnk" href="/polityka-prywatnosci/">Polityka prywatności</a></li></ul></div>
    </div>
  </div>
  <p class="ftr-word" aria-hidden="true"><span>nasza</span><img src="/img/logo-nasza.svg" alt="" width="200" height="200" data-spin></p>
  <div class="ftr-bot wrap-x">
    <p>© {datetime.date.today().year} {S['company']} · {S['street']}, {S['postal']} {S['city']} · NIP {S['nip']} · REGON {S['regon']} · KRS {S['krs']} · BDO {S['bdo']}</p>
    <p>Bezpieczna przestrzeń dla każdego, także dla osób LGBTQ+.</p>
  </div>
</footer>
<div class="cursor" aria-hidden="true"><span>Zobacz</span></div>
<div class="wipe" aria-hidden="true">{SUN}</div>"""

def lightbox():
    return f"""<dialog class="lb" data-lb aria-label="Podgląd pracy">
  <button class="lb-x" type="button" data-lb-close aria-label="Zamknij podgląd">{icon("x")}</button>
  <button class="lb-nav lb-prev" type="button" data-lb-prev aria-label="Poprzednia praca">{icon("left")}</button>
  <figure class="lb-fig"><img alt="" data-lb-img><figcaption data-lb-cap></figcaption></figure>
  <button class="lb-nav lb-next" type="button" data-lb-next aria-label="Następna praca">{icon("right")}</button>
</dialog>"""

def work_card(w, show_artist=True):
    wid, slug, style, spot, alt = w
    a = BY[slug]
    cap = f"{a['name']} · {STYLE_L[style]}"
    return (f'<li class="work" data-style="{style}" data-spot="{spot}" data-artist="{slug}">'
            f'<button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(wid)}-1200.webp" data-cap="{E(alt)}. {E(cap)}" data-cursor="view">'
            f'{pic(fbase(wid), alt, sizes="(min-width: 1024px) 24vw, (min-width: 615px) 33vw, 50vw")}'
            f'<span class="work-cap"><b>{E(a["name"])}</b><span>{STYLE_L[style]} · {SPOT_L[spot]}</span></span></button></li>')

# ---------------------------------------------------------------- index
def index():
    hero_imgs = ["studio-flash", "studio-session", "studio-curiosity", "studio-artist"]
    hero_caps = ["Ściana flashy w pracowni", "Sesja przy oknie", "Półki pełne rzeczy z podróży", "Przygotowanie stanowiska"]
    slides = "".join(
        f'<div class="hero-slide{" is-on" if i == 0 else ""}" data-slide>{pic(b, c, sizes="100vw", eager=(i == 0), cls="hero-pic")}</div>'
        for i, (b, c) in enumerate(zip(hero_imgs, hero_caps)))
    marquee = "".join(f'<span>{t}</span>{SUN}' for t in ["fineline", "mikrorealizm", "blackwork", "dark art", "dotwork", "rycina", "irezumi", "old school", "kolor", "cover-up", "liternictwo"])
    pills = '<button type="button" class="pill is-on" aria-pressed="true" data-filter="all">Wszystkie style</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-filter="{k}">{v}</button>' for k, v in STYLES)
    rows = ""
    for i, a in enumerate(ARTISTS):
        first = next((fbase(w[0]) for w in WORKS if w[1] == a["slug"]), None)
        rows += (f'<li class="ar" data-styles="{" ".join(a["styles"])}" data-img="{first or ""}">'
                 f'<a class="ar-a" href="/artysci/{a["slug"]}/">'
                 f'<span class="ar-n">{i+1:02d}</span>'
                 f'<span class="ar-thumb">{pic(first, a["name"], sizes="96px") if first else SUN}</span>'
                 f'<span class="ar-name">{E(a["name"])}</span>'
                 f'<span class="ar-tags">{E(a["tags"])}</span>'
                 f'<span class="ar-go">{icon("arrow")}</span></a></li>')
    steps = "".join(f'<li class="step reveal"><span class="step-n">{SUN}<b>{i+1}</b></span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS))
    works = "".join(work_card(w) for w in WORKS)
    fpills_style = '<button type="button" class="pill is-on" aria-pressed="true" data-g="style" data-v="all">Każdy styl</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-g="style" data-v="{k}">{v}</button>' for k, v in STYLES)
    fpills_spot = '<button type="button" class="pill is-on" aria-pressed="true" data-g="spot" data-v="all">Całe ciało</button>' + "".join(
        f'<button type="button" class="pill" aria-pressed="false" data-g="spot" data-v="{k}">{v}</button>' for k, v in SPOTS)
    faq = "".join(f'<details class="qa"><summary><span>{q}</span><i class="qa-x" aria-hidden="true">{icon("plus")}</i></summary><div class="qa-a"><p>{a}</p></div></details>' for q, a in FAQ)
    opts = "".join(f'<option value="{a["slug"]}">{E(a["name"])}</option>' for a in ARTISTS + [GUEST])
    sopts = "".join(f'<option value="{k}">{v}</option>' for k, v in STYLES)
    S = STUDIO
    ld = {
        "@context": "https://schema.org", "@type": "TattooParlor", "name": S["name"], "url": SITE + "/",
        "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo-nasza.svg",
        "telephone": "+48 " + S["phone"], "email": S["email"],
        "address": {"@type": "PostalAddress", "streetAddress": "Tęczowa 3/3", "postalCode": S["postal"], "addressLocality": "Wrocław", "addressCountry": "PL"},
        "paymentAccepted": "Karta, gotówka, BLIK, przelew",
        "parentOrganization": {"@type": "Organization", "name": S["company"], "taxID": S["nip"]},
    }
    ldfaq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    extra = (f'<link rel="preload" as="image" type="image/webp" imagesrcset="/img/studio-flash-640.webp 640w, /img/studio-flash-1200.webp 1200w, /img/studio-flash-1920.webp 1920w" imagesizes="100vw">'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
             f'<script type="application/ld+json">{json.dumps(ldfaq, ensure_ascii=False)}</script>')
    h = head("Studio tatuażu Wrocław | NASZA Tattoo Shop",
             "Studio tatuażu we wrocławskiej kamienicy. Fineline, mikrorealizm, blackwork, dotwork, irezumi i old school. Opisz pomysł, a dobierzemy artystę.",
             "/", extra=extra)
    return f"""{h}
<body class="home">
{header(True)}
<main id="tresc">

<section class="hero" aria-labelledby="hero-h" data-dark>
  <div class="hero-media" aria-hidden="false">{slides}</div>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-in wrap-x">
    <p class="eyebrow eyebrow-light hero-eye"><span class="dot"></span>Studio tatuażu · Wrocław</p>
    <h1 id="hero-h" class="hero-h"><span class="line"><span>Twój wzór.</span></span><span class="line"><em>Nasze miejsce.</em></span></h1>
    <p class="hero-p">Kamienica z wysokimi sufitami i kilkunastu artystów: od cienkiej linii po irezumi. Opisz pomysł, a my dobierzemy osobę, która zrobi go najlepiej.</p>
    <div class="hero-ctas">
      <a class="btn btn-sun" href="#kontakt" data-magnetic><span>Opisz swój pomysł</span>{icon("arrow")}</a>
      <a class="btn btn-ghost-l" href="#artysci"><span>Zobacz artystów</span></a>
    </div>
  </div>
  <div class="hero-meta wrap-x" aria-hidden="true">
    <span class="hero-count"><b data-count>01</b> / 0{len(hero_imgs)}</span>
    <span class="hero-cap" data-cap>{hero_caps[0]}</span>
  </div>
  <a class="hero-scroll" href="#studio" aria-label="Przewiń do sekcji Studio">
    <svg class="ring" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="ring" d="M60 60m-46 0a46 46 0 1 1 92 0a46 46 0 1 1-92 0"/></defs><text><textPath href="#ring">przewiń · nasze miejsce · przewiń · nasze miejsce ·</textPath></text></svg>
    {icon("arrow", "i hero-scroll-i")}
  </a>
  <script type="application/json" id="hero-caps">{json.dumps(hero_caps, ensure_ascii=False)}</script>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}{marquee}</div></div>

<section class="studio" id="studio" aria-labelledby="studio-h">
  <div class="wrap-x">
    <p class="eyebrow reveal"><span class="dot"></span>Studio</p>
    <h2 id="studio-h" class="statement reveal-words">Tworzą nas ludzie, dla których liczy się sztuka, swoboda i druga osoba na fotelu.</h2>
    <div class="studio-grid">
      <figure class="studio-a reveal-img" data-parallax="-0.06">{pic("studio-curiosity", "Ściana z ramkami, porcelaną i wachlarzem nad zieloną lamperią", sizes="(min-width: 820px) 55vw, 92vw")}</figure>
      <figure class="studio-b reveal-img" data-parallax="0.08">{pic("studio-session", "Tatuatorka przy pracy nad napisem na plecach klientki", sizes="(min-width: 820px) 28vw, 60vw")}</figure>
      <div class="studio-txt">
        <p class="lead reveal">Pracujemy w kamienicy z wysokimi sufitami i sztukaterią. Bez sztywnej, korporacyjnej atmosfery: przychodzisz porozmawiać o wzorze, a nie wypełnić zamówienie.</p>
        <ul class="facts">
          <li class="reveal"><h3>Najpierw rozmowa</h3><p>Każdy projekt zaczynamy od uważnej rozmowy o tym, co chcesz nosić na skórze.</p></li>
          <li class="reveal"><h3>Każdy jest mile widziany</h3><p>To bezpieczna, inkluzywna przestrzeń, przyjazna także osobom LGBTQ+.</p></li>
          <li class="reveal"><h3>Wiele estetyk pod jednym dachem</h3><p>Fineline, mikrorealizm, blackwork, japan style, old school i prace autorskie.</p></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="lamperia" aria-hidden="true"></div>
</section>

<section class="artists" id="artysci" aria-labelledby="artysci-h" data-dark>
  <div class="wrap-x">
    <div class="artists-head">
      <p class="eyebrow eyebrow-light reveal"><span class="dot"></span>Kto co robi</p>
      <h2 id="artysci-h" class="huge reveal">Artyści</h2>
    </div>
    <div class="pills reveal" role="group" aria-label="Filtruj artystów po stylu">{pills}</div>
    <div class="artists-grid">
      <figure class="ar-preview" aria-hidden="true"><div class="ar-preview-in" data-preview>{pic(fbase("horo-sho-1"), "", sizes="34vw")}</div><figcaption data-preview-cap>Najedź na nazwisko</figcaption></figure>
      <ol class="ar-list" data-ar-list>{rows}</ol>
    </div>
    <p class="ar-empty" data-ar-empty hidden>Nikt nie pasuje do tego filtra. Wybierz inny styl.</p>
    <div class="ar-pick reveal">
      <p>Nie wiesz, kogo wybrać? Opisz pomysł, a dobierzemy artystę za Ciebie.</p>
      <a class="btn btn-sun" href="#kontakt" data-pick="dobierz" data-magnetic><span>Dobierzcie mi artystę</span>{icon("arrow")}</a>
    </div>
  </div>
</section>

<section class="process" id="jak" aria-labelledby="jak-h">
  <div class="wrap-x">
    <p class="eyebrow reveal"><span class="dot"></span>Jak to działa</p>
    <h2 id="jak-h" class="h2 reveal">Od wiadomości do zagojonego tatuażu w sześciu krokach.</h2>
    <ol class="steps">{steps}</ol>
  </div>
</section>

<section class="inspire" id="inspiracje" aria-labelledby="insp-h">
  <div class="wrap-x">
    <div class="inspire-head">
      <div><p class="eyebrow reveal"><span class="dot"></span>Zainspiruj się</p>
      <h2 id="insp-h" class="h2 reveal">Prace naszych artystów, po stylu i miejscu na ciele.</h2></div>
      <p class="muted reveal">Kliknij pracę, żeby ją powiększyć. Pod każdą jest nazwisko autora.</p>
    </div>
    <div class="filters reveal">
      <div class="pills pills-dark" role="group" aria-label="Styl">{fpills_style}</div>
      <div class="pills pills-dark" role="group" aria-label="Miejsce na ciele">{fpills_spot}</div>
    </div>
    <ul class="works" data-works>{works}</ul>
    <p class="works-empty" data-works-empty hidden>Brak prac dla tego połączenia. Zmień filtr albo napisz do nas, na pewno coś wymyślimy.</p>
    <div class="works-more"><button class="btn btn-line" type="button" data-more><span>Pokaż więcej prac</span>{icon("plus")}</button></div>
  </div>
</section>

<section class="guests" id="goscie" aria-labelledby="goscie-h">
  <div class="wrap-x">
    <p class="eyebrow reveal"><span class="dot"></span>Goście i PMU</p>
    <h2 id="goscie-h" class="h2 reveal">U nas pracują też goście i specjalistka od makijażu permanentnego.</h2>
    <div class="duo">
      <a class="duo-card reveal" href="/artysci/episode-47/" data-cursor="view">
        <figure>{pic(fbase("episode-47-3"), "Popiersie w szkicowej kresce, praca Episode_47", sizes="(min-width: 820px) 44vw, 92vw")}</figure>
        <div class="duo-txt"><p class="eyebrow">Guest spot</p><h3>Episode_47</h3><p>Michał Bryniarski: szkicowa, rycinowa kreska, blackwork, fantasy i duże kompozycje. Terminy: [DO UZUPEŁNIENIA: daty pobytu].</p><span class="lnk-arrow">Zobacz prace {icon("arrow")}</span></div>
      </a>
      <a class="duo-card reveal" href="/artysci/kinga-oj/" data-cursor="view">
        <figure>{pic(fbase("kinga-oj-1"), "Brwi przed i po makijażu permanentnym", sizes="(min-width: 820px) 44vw, 92vw")}</figure>
        <div class="duo-txt"><p class="eyebrow">Makijaż permanentny</p><h3>Kinga OJ</h3><p>Makijaż permanentny brwi. [DO UZUPEŁNIENIA: zakres usług PMU i krótki opis]</p><span class="lnk-arrow">Zobacz efekty {icon("arrow")}</span></div>
      </a>
    </div>
  </div>
</section>

<section class="faq" id="faq" aria-labelledby="faq-h">
  <div class="wrap-x faq-grid">
    <div class="faq-side">
      <p class="eyebrow reveal"><span class="dot"></span>FAQ</p>
      <h2 id="faq-h" class="h2 reveal">Pytania przed pierwszą wizytą.</h2>
      <p class="muted reveal">Nie ma tu Twojego pytania? Napisz w formularzu, odpowiemy.</p>
    </div>
    <div class="qas">{faq}</div>
  </div>
</section>

<section class="contact" id="kontakt" aria-labelledby="kontakt-h" data-dark>
  <div class="wrap-x contact-grid">
    <div class="contact-side">
      <p class="eyebrow eyebrow-light reveal"><span class="dot"></span>Kontakt</p>
      <h2 id="kontakt-h" class="h2 h2-light reveal">Opisz swój pomysł.</h2>
      <p class="contact-lead reveal">Napisz, co chcesz zrobić, gdzie na ciele i w jakim rozmiarze. Odpiszemy z propozycją artysty i pierwszą wyceną.</p>
      <ul class="contact-list">
        <li>{icon("pin")}<span>{S['street']}<br>{S['postal']} {S['city']}<br><a class="lnk lnk-l" href="{S['maps']}" target="_blank" rel="noopener">Mapy Google{icon("arrow-ur","i i-s")}</a></span></li>
        <li>{icon("phone")}<a class="lnk lnk-l" href="tel:{S['phone_href']}">{S['phone']}</a></li>
        <li>{icon("mail")}<a class="lnk lnk-l wrap" href="mailto:{S['email']}">{S['email']}</a></li>
        <li>{icon("clock")}<span>{S['hours']}</span></li>
      </ul>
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
      <div class="f"><label for="f-idea">Co chcesz zrobić?</label><textarea id="f-idea" name="idea" rows="5" required minlength="10" maxlength="3000" aria-describedby="e-idea h-idea"></textarea><p class="f-hint" id="h-idea">Motyw, nastrój, czy to pierwszy tatuaż, cover-up albo kontynuacja większego projektu.</p><p class="f-err" id="e-idea"></p></div>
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

</main>
{lightbox()}
{footer()}
</body>
</html>"""

# ---------------------------------------------------------------- artist pages
def artist_page(a, nxt):
    ws = [w for w in WORKS if w[1] == a["slug"]]
    if a.get("pmu"):
        ws_html = "".join(
            f'<li class="work"><button class="work-btn" type="button" data-lb-open data-full="/img/{fbase(i)}-1200.webp" data-cap="{E(t)}" data-cursor="view">{pic(fbase(i), t, sizes="(min-width: 820px) 40vw, 92vw")}</button></li>'
            for i, t in PMU_WORKS)
        first = fbase(PMU_WORKS[0][0])
    else:
        ws_html = "".join(work_card(w) for w in ws)
        first = fbase(ws[0][0]) if ws else None
    ig = (f'<a class="lnk lnk-l ap-ig" href="{igurl(a["ig"])}" target="_blank" rel="noopener">{icon("ig")}@{E(a["ig"])}</a>'
          if a["ig"] else '<span class="ap-ig">Instagram: [DO UZUPEŁNIENIA]</span>')
    kind = "Guest spot" if a.get("guest") else ("Makijaż permanentny" if a.get("pmu") else "Artysta rezydent")
    chips = "".join(f'<li>{E(STYLE_L[s])}</li>' for s in a["styles"])
    hero_img = pic(first, f"Praca: {a['name']}", sizes="(min-width: 820px) 45vw, 92vw", eager="soft") if first else f'<div class="ap-noimg">{SUN}<p>Portfolio wkrótce. Zobacz prace na Instagramie.</p></div>'
    gallery = (f'<section class="ap-works wrap-x" aria-labelledby="ap-w-h"><h2 id="ap-w-h" class="h2">Prace</h2><ul class="works works-artist">{ws_html}</ul></section>'
               if ws_html else "")
    q = "" if a.get("pmu") else f'?artysta={a["slug"]}'
    title = f"{a['name']}{' (' + a['full'] + ')' if a['full'] != a['name'] else ''}: tatuaż Wrocław | NASZA" if not a.get("pmu") else "Makijaż permanentny Wrocław | Kinga OJ | NASZA"
    desc = (a["bio"][:150].rsplit(" ", 1)[0] + "…") if not a["bio"].startswith("[") else f"{a['name']} w studiu NASZA Tattoo Shop we Wrocławiu."
    nfirst = next((fbase(w[0]) for w in WORKS if w[1] == nxt["slug"]), None)
    h = head(title, desc, f"/artysci/{a['slug']}/")
    return f"""{h}
<body class="artist-page">
{header(False)}
<main id="tresc">
<section class="ap-hero" data-dark>
  <div class="ap-l">
    <p class="eyebrow eyebrow-light"><a class="lnk lnk-l" href="/#artysci">Artyści</a> / {kind}</p>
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
</main>
{lightbox()}
{footer()}
</body>
</html>"""

def privacy():
    h = head("Polityka prywatności | NASZA Tattoo Shop", "Polityka prywatności strony NASZA Tattoo Shop.", "/polityka-prywatnosci/")
    S = STUDIO
    return f"""{h}
<body class="doc-page">
{header(False)}
<main id="tresc" class="doc wrap-x">
<h1 class="h2">Polityka prywatności</h1>
<p class="muted">[DO UZUPEŁNIENIA: treść polityki prywatności przygotowana lub zatwierdzona przez prawnika. Poniżej tylko szkielet.]</p>
<h2>Administrator danych</h2><p>{S['company']}, {S['street']}, {S['postal']} {S['city']}, NIP {S['nip']}, KRS {S['krs']}. Kontakt: {S['email']}.</p>
<h2>Jakie dane zbieramy</h2><p>Dane z formularza: imię, e-mail, telefon (opcjonalnie), opis pomysłu i przesłane zdjęcia. [DO UZUPEŁNIENIA]</p>
<h2>Cel i podstawa</h2><p>Odpowiedź na zapytanie i przygotowanie wyceny. [DO UZUPEŁNIENIA: podstawa prawna, okres przechowywania]</p>
<h2>Pliki cookies</h2><p>Strona używa wyłącznie niezbędnych mechanizmów technicznych i nie stosuje analityki ani pikseli reklamowych. [DO UZUPEŁNIENIA, jeśli to się zmieni]</p>
<h2>Twoje prawa</h2><p>[DO UZUPEŁNIENIA]</p>
</main>
{footer()}
</body>
</html>"""

def notfound():
    h = head("Nie ma takiej strony | NASZA Tattoo Shop", "Strona nie istnieje.", "/404")
    return f"""{h}
<body class="doc-page">
{header(False)}
<main id="tresc" class="doc wrap-x nf"><span class="nf-sun">{SUN}</span><h1 class="h2">Tej strony tu nie ma.</h1><p>Może adres się zmienił. Wróć na stronę główną albo zobacz artystów.</p><p><a class="btn btn-sun" href="/"><span>Strona główna</span>{icon("arrow")}</a></p></main>
{footer()}
</body>
</html>"""

# ---------------------------------------------------------------- build
VER = datetime.datetime.now().strftime("%Y%m%d%H%M")
def build():
    if DIST.exists(): shutil.rmtree(DIST)
    shutil.copytree(SRC / "static", DIST)
    shutil.copytree(SRC / "css", DIST / "css")
    shutil.copytree(SRC / "js", DIST / "js")
    shutil.copytree(SRC / "fonts", DIST / "fonts")
    (DIST / "img").mkdir()
    for f in (SRC / "img").iterdir():
        if f.suffix in (".webp", ".jpg", ".svg", ".png"): shutil.copy(f, DIST / "img" / f.name)
    (DIST / "index.html").write_text(index(), encoding="utf-8")
    order = ARTISTS + [GUEST, PMU]
    for i, a in enumerate(order):
        d = DIST / "artysci" / a["slug"]; d.mkdir(parents=True)
        (d / "index.html").write_text(artist_page(a, order[(i + 1) % len(order)]), encoding="utf-8")
    d = DIST / "polityka-prywatnosci"; d.mkdir()
    (d / "index.html").write_text(privacy(), encoding="utf-8")
    (DIST / "404.html").write_text(notfound(), encoding="utf-8")
    urls = ["/", "/polityka-prywatnosci/"] + [f"/artysci/{a['slug']}/" for a in order]
    today = datetime.date.today().isoformat()
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
        "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls) + "</urlset>\n")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: {SITE}/sitemap.xml\n")
    print("ok:", len(urls), "stron")

def preview():
    """Kopia dist/ ze ścieżkami względnymi (podgląd jako artefakt, bez serwera)."""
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
