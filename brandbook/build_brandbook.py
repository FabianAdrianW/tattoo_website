# -*- coding: utf-8 -*-
"""Buduje NASZA_Brand_Book_v1.html (PEŁNY, 32 rozdziały)."""
import html, json, pathlib

ROOT = pathlib.Path(__file__).parent
I = "assets/images/"

def table(rows, head=("Wymaganie", "Konsekwencja wykonawcza")):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def fig(src, cap, cls="", pos="50% 50%"):
    return f'<figure class="ph {cls}"><img src="{I}{src}" alt="{html.escape(cap)}" loading="lazy" style="object-position:{pos}"><figcaption>{cap}</figcaption></figure>'

def copy(label, text):
    return f'<div class="copy"><div class="copy-h"><span>{label}</span><button type="button" class="cp" aria-label="Kopiuj: {label}">Kopiuj</button></div><p>{text}</p></div>'

PART = {}
CH = []
def ch(part, kicker, title, lead, body, rows=None, head=None):
    CH.append(dict(part=part, kicker=kicker, title=title, lead=lead, body=body,
                   rows=rows, head=head))

# ---------------- STRATEGIA ----------------
ch("Strategia", "STRATEGIA / FUNDAMENT", "Ciepłe miejsce dla poważnej sztuki",
 "NASZA to studio tatuażu w kamienicy na wrocławskim Starym Mieście. Kilkunastu artystów o różnych estetykach pracuje tu według jednego standardu rozmowy i jakości.",
 f"""
<div class="hero-line"><p class="kick">Hasło</p><p class="big">Twój wzór. <em>Nasze miejsce.</em></p>
<p class="kick">Zdanie marki</p><p>Wychodzisz z tatuażem, który jest naprawdę Twój, zrobionym w miejscu, w którym od początku czułeś się u siebie.</p></div>
<p>Nazwa mówi to wprost: „nasza” znaczy wspólna. Logo pokazuje słońce z twarzą, czyli ciepło, przy którym siada się razem. Strategia wyciąga z tych dwóch rzeczy wszystkie decyzje: ton, kolory, zdjęcia i to, jak strona prowadzi klienta do zapisu.</p>
""" + table([
 ("Cel istnienia: żeby tatuaż robiło się tam, gdzie sztuka jest na serio, a człowiek czuje się swobodnie.", "Każda strona i post pokazuje prace i ludzi. Usługa nigdy nie występuje sama."),
 ("Misja: dobrać każdej osobie artystę i projekt, które do niej pasują, i spokojnie przeprowadzić ją przez proces.", "Formularz z opcją „Dobierzcie mi artystę”. Proces opisany w sześciu krokach."),
 ("Wizja: kamienica, do której przychodzi się po tatuaż i wraca dla ludzi.", "Sekcje o studiu, guest spotach i wydarzeniach. Zdjęcia wnętrza na równi z pracami."),
 ("Obietnica: Twój wzór. Nasze miejsce.", "Hero strony, stopka, voucher, wizytówka, podpis e-mail."),
 ("Rola marki: gospodarz wielu artystów pod jednym dachem.", "Wspólne zasady (zadatek, konsultacja, pielęgnacja) podane raz, przy wszystkich artystach."),
], head=("Poziom i definicja", "Konsekwencja wykonawcza")))

ch("Strategia", "STRATEGIA / ARCHETYP I DUSZA", "Twórca, który przyjmuje jak u siebie",
 "Archetyp główny to Twórca, wspierający to Towarzysz. Z tej pary wynikają ton, zdjęcia, kolor i ruch na stronie.",
 """
<div class="cols2">
<div class="card"><p class="kick">Główny: Twórca</p><p>Źródło (S): „liczy się przede wszystkim sztuka”, prace autorskie i freehand, ściany pełne flashy, rycin i grafik. Obietnica: dopracowana rzecz na lata.</p><p class="muted">Cień: perfekcjonizm i dystans artysty. Unikamy go, pokazując artystów przy pracy i opisując proces prostym językiem.</p></div>
<div class="card"><p class="kick">Wspierający: Towarzysz</p><p>Źródło (S): nazwa „nasza”, „brak sztywnej, korporacyjnej atmosfery”, przestrzeń przyjazna osobom LGBTQ+, „świetna energia podczas sesji”.</p><p class="muted">Cień: nijakość. Unikamy go wyrazistym portfolio i konkretnym stylem przy każdym nazwisku.</p></div>
</div>
<p>Konkurencja we Wrocławiu stoi głównie na Buntowniku (czerń, agresywne nazwy) i na Władcy (prestiż, wyższa półka). Ciepły Twórca to wolne miejsce na mapie (B, zob. rozdział 04).</p>
<h3>Dusza marki</h3>
<ul class="list">
<li><b>Metafora:</b> słońce. Ciepło, światło na pracy, krąg ludzi wokół.</li>
<li><b>Świat zdjęć:</b> realne wnętrze kamienicy, biała ściana nad zieloną lamperią, ciepłe światło lamp, prace w dziennym świetle.</li>
<li><b>Stały element w kadrze:</b> zieleń lamperii albo róż słońca (butelka, poduszka, ramka). Na zdjęciach prac: kadr bez obcych logotypów.</li>
<li><b>Motyw graficzny:</b> cięte promienie i kropki ze słońca. Wracają w etykietach, hoverach, separatorach sekcji i loaderze.</li>
<li><b>Schemat sekcji:</b> etykieta z kropką → nagłówek szeryfem → krótki tekst → jedno wezwanie do działania. Na całej stronie forma „Ty”.</li>
<li><b>Test duszy:</b> zasłoń logo na trzech zrzutach strony. Zieleń z różem, szeryf Fraunces i zdjęcia z kamienicy mają wystarczyć, żeby poznać NASZA.</li>
</ul>
""", [
 ("Ton: konkretny, ciepły, bez żargonu", "Teksty krótkie, w drugiej osobie, z odpowiedzią na pytanie klienta w pierwszym zdaniu."),
 ("Zdjęcia: prawdziwe wnętrze i prawdziwe prace", "Zero stocku. Każda praca podpisana nazwiskiem artysty."),
 ("Kolor: zieleń i róż z logo na papierze", "Tło Wapno, akcent Lamperia, wyróżnienia Słońce. Czerń tylko jako Tusz w tekście i Noc w galerii."),
 ("Typografia: szeryf z charakterem", "Fraunces z osiami SOFT i WONK nawiązuje do ręcznie ciętych liter logo."),
 ("Ruch: spokojny, ciepły", "Wschody (reveal od dołu), obrót promieni o kilka stopni. Bez szarpania i bez parallaxy na całe tło."),
 ("Słowa zakazane", "„profesjonalizm” bez dowodu, „pasja”, „najwyższa jakość”, „salon”, „unikatowy”."),
], head=("Archetyp → obszar", "Konsekwencja"))

ch("Strategia", "STRATEGIA / LUDZIE", "Zespół: kto stoi za NASZA",
 "Studio prowadzi spółka CADI TATTOO sp. z o.o. Marka jest wspólna, ale klient wybiera konkretną osobę, więc artyści są na stronie z imienia lub pseudonimu.",
 """
<div class="tw"><table><thead><tr><th>Artysta</th><th>Instagram</th><th>Style</th></tr></thead><tbody>
<tr><td>Klaudia Kindrat (Cadi)</td><td>@cadi_tattoo</td><td>fineline, mikrorealizm black &amp; grey, freehand, botanika i zwierzęta</td></tr>
<tr><td>Martyna Śliwka</td><td>@sliwka.tattoo</td><td>mikrorealizm, cienka linia, black &amp; grey</td></tr>
<tr><td>Adam (Z Lasu)</td><td>@z_lasu_tattoo</td><td>mikrorealizm ilustracyjny, kolor, natura</td></tr>
<tr><td>USMY</td><td>@usmyvuitton</td><td>traditional / old school, motywy japońskie, rękawy i plecy</td></tr>
<tr><td>Nessie</td><td>@nessie.ttts</td><td>old school i blackwork, motywy organiczne i graficzne, duże formy</td></tr>
<tr><td>Alex Watala</td><td>@alexwatala89</td><td>blackwork, dark art, surrealistyczne portrety, gothic</td></tr>
<tr><td>Horo Sho</td><td>@horo.sho1</td><td>irezumi, duże kompozycje japońskie</td></tr>
<tr><td>Kita</td><td>@_kitattoo_</td><td>dark art, rycina, dotwork, mitologia</td></tr>
<tr><td>Dawid Sidyk</td><td>@si_dyk</td><td>mikrorealizm, dotwork, portrety, liternictwo</td></tr>
<tr><td>Marchewa</td><td>brak w materiałach</td><td>do uzupełnienia (folder w artystach i w PMU)</td></tr>
<tr><td>Kinga OJ (PMU)</td><td>brak w materiałach</td><td>makijaż permanentny, opis do uzupełnienia</td></tr>
<tr><td>Michał Bryniarski (Episode_47), guest spot</td><td>@__episode47</td><td>ilustracja i szkic, blackwork, fantasy / dark, duże kompozycje</td></tr>
</tbody></table></div>
<p class="muted">Hipoteza H: właścicielką jest Klaudia „Cadi” Kindrat (nazwa spółki). Do potwierdzenia, czy ma być przedstawiona jako założycielka.</p>
""", [
 ("Każdy artysta ma kartę: zdjęcie pracy, imię, 2–3 style, IG", "Komponent ArtistCard; filtr po stylu na stronie."),
 ("Opisy w jednym schemacie i jednej długości", "60–80 słów: co robi, z czego czerpie, na co stawia. Lista stylów osobno."),
 ("Guest spot oddzielony od rezydentów", "Sekcja „Goście” z datami pobytu."),
 ("PMU jako osobna usługa", "Podstrona PMU z własnym formularzem i FAQ."),
])

ch("Strategia", "STRATEGIA / MIEJSCE NA RYNKU", "Wrocław: czerń, prestiż i jedno wolne miejsce",
 "Desk research objął 17 marek. Większość mówi językiem buntu albo prestiżu. NASZA może zająć pozycję ciepłego studia z mocnym portfolio i dużą rozpiętością stylów.",
 """
<div class="tw"><table><thead><tr><th>Marka</th><th>Pozycja publiczna</th><th>Archetyp (D)</th><th>Funkcja do przeniesienia</th></tr></thead><tbody>
<tr><td>Czarne Złoto</td><td>autorskie projekty, wyższa półka</td><td>Twórca / Władca</td><td>portfolio jako główny argument</td></tr>
<tr><td>Voice of Ink</td><td>duże studio, realizm, kolor</td><td>Bohater</td><td>podział na artystów i style</td></tr>
<tr><td>Redberry</td><td>jasne wnętrze, rośliny, fineline</td><td>Niewinny / Opiekun</td><td>odczarowanie „mrocznego salonu”</td></tr>
<tr><td>Clean Fun</td><td>old school, tradycja</td><td>Władca</td><td>jasna deklaracja stylu</td></tr>
<tr><td>Dziarczyńcy</td><td>rodzinna atmosfera</td><td>Towarzysz</td><td>ciepło zespołu</td></tr>
<tr><td>Bez Litości</td><td>5,0 przy 463 opiniach</td><td>Buntownik</td><td>opinie jako dowód</td></tr>
<tr><td>RightStuff</td><td>ornamental, handpoke, zapisy przez social</td><td>Twórca</td><td>zapis przez IG i e-mail</td></tr>
<tr><td>Amber Tattoo</td><td>475 prac w portfolio</td><td>Władca / Mędrzec</td><td>filtrowane portfolio</td></tr>
<tr><td>Kos Tattoo</td><td>oznaczone jako LGBTQ friendly</td><td>Towarzysz</td><td>jawna deklaracja inkluzywności</td></tr>
<tr><td>Lunatyk (Warszawa, referencja klienta)</td><td>wideo w hero, inspiracje po stylu i miejscu</td><td>Mag</td><td>„Zainspiruj się”, vouchery</td></tr>
</tbody></table></div>
<p>Pełna lista z Omerta, 71 INK, BRUT, Nów, Szelma, Lewa Ręka, Stoneheads i Breslau TattRoom: plik 02_research.md.</p>
<p><b>Co mówią o NASZA katalogi (B):</b> 4,9 przy 164 opiniach (TatScout), 5. miejsce w zestawieniu RankingPRO 2026 z etykietą „Profesjonalizm i cover-upy” i uwagą, że telefonicznie bywa trudno się dodzwonić. Strona przenosi więc pierwszy kontakt do formularza.</p>
""", [
 ("Wyróżnik 1: rozpiętość stylów w jednym miejscu", "Filtr stylów na stronie głównej, nie dopiero w zakładce."),
 ("Wyróżnik 2: kamienica z charakterem", "Zdjęcia wnętrza w hero i w sekcji „Studio”."),
 ("Wyróżnik 3: bezpieczna przestrzeń dla każdego", "Zasada zapisana w sekcji „Studio” i w stopce, bez tęczowego dekoru."),
 ("Słabość publiczna: telefon", "Główne CTA prowadzi do formularza; telefon jako drugi kanał z informacją o godzinach."),
])

ch("Strategia", "STRATEGIA / KULTURA", "Jak się tu pracuje",
 "Wartości są krótkie, bo mają działać przy kasie, w DM-ie i przy fotelu.",
 """
<div class="values">
<div><b>sztuka</b><span>na serio</span></div><div><b>swoboda</b><span>bez pozy</span></div><div><b>ludzie</b><span>wszyscy</span></div>
<div><b>rozmowa</b><span>uważna</span></div><div><b>detal</b><span>do końca</span></div><div><b>gościnność</b><span>jak u siebie</span></div>
</div>
<p>Zasada bezpieczeństwa (S): przestrzeń jest inkluzywna i przyjazna osobom LGBTQ+. Na stronie piszemy o tym zwykłym zdaniem w sekcji o studiu i w regulaminie. Nie robimy z tego kampanii ani dekoracji.</p>
""", [
 ("Rozmowa przed wzorem", "Konsultacja jest częścią procesu, nie dodatkiem."),
 ("Swoboda w sesji", "Osoba towarzysząca po wcześniejszym ustaleniu (FAQ)."),
 ("Wszyscy są mile widziani", "Formularz bez pól o płci; pole „Jak mamy się do Ciebie zwracać?” opcjonalne."),
 ("Detal do końca", "Instrukcja pielęgnacji po sesji i kontakt po zagojeniu."),
])

ch("Strategia", "STRATEGIA / OFERTA", "Co można tu zrobić",
 "Oferta jest prosta. Trudność dla klienta leży w wyborze artysty, więc oferta jest pogrupowana po stylach i formach.",
 """
<div class="cols3">
<div class="card"><p class="kick">Tatuaż autorski</p><p>Projekt od artysty lub na podstawie inspiracji klienta. Wycena indywidualna.</p></div>
<div class="card"><p class="kick">Duże formy</p><p>Rękawy, plecy, nogawki, klatka. Konsultacja i plan kilku sesji (Horo Sho, USMY, Nessie, Episode_47).</p></div>
<div class="card"><p class="kick">Cover-up</p><p>Ocena po zdjęciu obecnego tatuażu (S, FAQ).</p></div>
<div class="card"><p class="kick">PMU</p><p>Makijaż permanentny, osobna ścieżka zapisu (Kinga OJ).</p></div>
<div class="card"><p class="kick">Guest spot</p><p>Artyści gościnni w wybranych terminach.</p></div>
<div class="card"><p class="kick">Voucher</p><p>H: do potwierdzenia, czy studio sprzedaje vouchery.</p></div>
</div>
<h3>Mapa stylów na stronie</h3>
<p>Fineline i mikrorealizm · Black &amp; grey · Kolor i natura · Blackwork i dark art · Dotwork i rycina · Japońskie i irezumi · Old school / traditional · Liternictwo.</p>
<p><b>Zasady (S, FAQ):</b> cena ustalana indywidualnie, zadatek przy rezerwacji odliczany od ceny, tatuaż od 16 lat w obecności opiekuna prawnego, płatność kartą, gotówką, BLIK-iem lub przelewem.</p>
""", [
 ("Brak cennika", "Na stronie: „od czego zależy cena” + formularz wyceny."),
 ("Zadatek", "Opisany w procesie (krok 4) i w FAQ, bez kwot do decyzji właścicieli."),
 ("Wiek", "Informacja w FAQ i w formularzu (checkbox „mam ukończone 18 lat / przyjdę z opiekunem”)."),
])

ch("Strategia", "STRATEGIA / OBSŁUGA", "Obietnica w sześciu krokach",
 "Obietnica „nasze miejsce” sprawdza się albo nie w kontakcie: jak szybko ktoś odpisze, czy wyjaśni zadatek, czy zapyta o samopoczucie przed sesją.",
 """
<ol class="steps">
<li><b>Wiadomość.</b> Formularz: pomysł, miejsce na ciele, rozmiar, inspiracje, artysta albo „dobierzcie mi”.</li>
<li><b>Dobór artysty.</b> Studio wskazuje osobę i odpisuje z pierwszą wyceną lub pytaniami.</li>
<li><b>Konsultacja i projekt.</b> Rozmowa o wzorze i dopasowaniu do ciała. Zmiany ustalane z artystą.</li>
<li><b>Zadatek i termin.</b> Zadatek odliczany od ceny. Zasady przełożenia przekazane przy rezerwacji.</li>
<li><b>Sesja.</b> Wskazówki: sen, posiłek, woda, wygodne ubranie, bez alkoholu.</li>
<li><b>Gojenie i kontakt.</b> Instrukcja pielęgnacji na kartce i w e-mailu, pytanie o efekt po kilku tygodniach.</li>
</ol>
""", [
 ("Odpowiedź na formularz", "Cel D: do 2 dni roboczych; autoodpowiedź z tym terminem."),
 ("Jeden ton w e-mailu i DM", "Szablony w rozdziale 24."),
 ("Gojenie", "Karta pielęgnacji w brandingu (rozdział 16)."),
])

# ---------------- KOMUNIKACJA ----------------
ch("Komunikacja", "KOMUNIKACJA / OPOWIEŚĆ", "Opowieść marki",
 "Wersje do skopiowania w trzech długościach.",
 copy("1 zdanie", "NASZA Tattoo Shop to studio tatuażu w kamienicy na wrocławskim Starym Mieście, gdzie kilkunastu artystów robi wszystko od mikrorealizmu po irezumi.") +
 copy("3 zdania", "NASZA Tattoo Shop to studio tatuażu we wrocławskiej kamienicy z wysokimi sufitami i sztukaterią. Pracuje tu zespół artystów o bardzo różnych stylach: fineline, mikrorealizm, blackwork, japan style, old school i prace autorskie. Napisz, co chcesz zrobić, a dobierzemy osobę i przeprowadzimy Cię przez cały proces.") +
 copy("5 zdań", "NASZA Tattoo Shop tworzą ludzie, dla których liczy się sztuka, swoboda i dobra atmosfera. Studio mieści się w kamienicy na Starym Mieście, z białymi ścianami, zieloną lamperią i półkami pełnymi rzeczy, które artyści przynieśli z podróży i z pracowni. W jednym miejscu spotykają się mikrorealizm, cienka linia, odważny blackwork, irezumi, old school i projekty graficzne. Każdy wzór zaczyna się od rozmowy, a przestrzeń jest bezpieczna dla każdego, także dla osób LGBTQ+. Przychodzisz po tatuaż, który jest naprawdę Twój."),
 [("Opowieść w każdym kanale ta sama", "Bio IG, Google, strona i voucher używają tych wersji bez przeróbek.")])

ch("Komunikacja", "KOMUNIKACJA / TONE OF VOICE", "Jak mówimy",
 "Ciepło, konkretnie, swobodnie. Forma „Ty”. Odpowiedź w pierwszym zdaniu, szczegóły potem.",
 """
<div class="cols3">
<div class="card yes"><p class="kick">TAK</p><p>ciepły · konkretny · swobodny</p></div>
<div class="card no"><p class="kick">NIE</p><p>korporacyjny · mroczno-agresywny · przesłodzony</p></div>
<div class="card"><p class="kick">Reguła</p><p>Pytanie klienta → konkretna odpowiedź → co dalej</p></div>
</div>
""" + table([
 ("Profesjonalne studio z wieloletnim doświadczeniem", "10 artystów, każdy z własnym stylem, w jednej kamienicy na Starym Mieście"),
 ("Zapraszamy do kontaktu!", "Napisz, co chcesz zrobić. Dobierzemy artystę."),
 ("Oferujemy tatuaże w każdym stylu", "Od mikrorealizmu po irezumi: zobacz, kto co robi"),
 ("Salon tatuażu", "Studio"),
 ("Nasza pasja to Twój tatuaż", "Rozmawiamy, zanim cokolwiek narysujemy"),
], head=("Zamiast", "Piszemy")) +
 "<p><b>Słowa zakazane:</b> profesjonalizm (bez dowodu), pasja, najwyższa jakość, unikatowy, salon, emoji w nagłówkach, wykrzykniki w CTA.</p>",
 None)

ch("Komunikacja", "KOMUNIKACJA / KIERUNEK KREATYWNY", "Kamienica, słońce, ściana flashy",
 "Kierunek łączy trzy rzeczy, które już istnieją: logo, wnętrze i prace artystów. Nie dokładamy obcej estetyki.",
 '<div class="gal3">' + fig("studio-curiosity-wall.jpg", "Ściana kuriozów nad lamperią", pos="40% 40%") + fig("studio-flash-wall.jpg", "Flashe japońskie: portfolio na ścianie") + fig("studio-prints.jpg", "Grafiki i ryciny: druk jako materiał") + "</div>" +
 "<p>Strona ma wyglądać jak spokojna galeria w tej kamienicy: dużo papieru (Wapno), zielony pas lamperii, prace w dużym formacie z podpisem. Ciemne sekcje (Noc) tylko dla galerii prac, żeby tusz i kolor mocniej świeciły.</p>",
 [("Układ „lamperia”", "Sekcje jasne z zielonym pasem u dołu; przejście do ciemnej galerii przez pas Lamperii."),
  ("Prace jak w galerii", "Duże kadry, podpis: artysta, styl, miejsce na ciele."),
  ("Dekor z logo", "Promienie i kropki; żadnych czaszek ani płomieni jako ozdobników.")])

# ---------------- WIZUALNE ----------------
ch("System wizualny", "SYSTEM / LOGOTYP", "Słońce z twarzą",
 "Logo istnieje i zostaje bez zmian: słońce z twarzą w ręcznie ciętej kresce, napis „nasza” po łuku. Brand book porządkuje wersje i zasady użycia.",
 """
<div class="logos">
<figure class="lg" style="background:var(--wapno)"><img src="assets/images/logo-nasza.svg" alt="Logo podstawowe"><figcaption>Podstawowe · na Wapnie</figcaption></figure>
<figure class="lg" style="background:var(--noc)"><img src="assets/images/logo-nasza.svg" alt="Logo na ciemnym"><figcaption>Na Nocy</figcaption></figure>
<figure class="lg" style="background:var(--lamperia)"><img src="assets/images/logo-inverse.svg" alt="Logo odwrócone"><figcaption>Odwrócone · na Lamperii</figcaption></figure>
<figure class="lg" style="background:var(--bialy)"><img src="assets/images/logo-mono-tusz.svg" alt="Logo monochromatyczne"><figcaption>Monochrom · Tusz</figcaption></figure>
</div>
<p><b>Pole ochronne:</b> szerokość jednego promienia słońca (ok. 1/8 średnicy) z każdej strony. <b>Minimalny rozmiar:</b> 32 px na ekranie (favicon: samo słońce bez napisu), 15 mm w druku.</p>
<p><b>Wordmark tekstowy</b> w nawigacji: „nasza” w Fraunces SOFT 100 WONK 1, małymi literami, obok znaku. Nazwa w tekście: NASZA Tattoo Shop.</p>
<p class="muted">Pliki źródłowe w Drive: SVG, PNG, PNG bez tła, PDF do druku, .af (Affinity). Wersje kolorystyczne w assets/images.</p>
""", [
 ("Nie zmieniamy kształtu ani kolorów logo podstawowego", "Warianty tylko z tej strony."),
 ("Nie kładziemy logo na zdjęciach z drobnym wzorem", "Na zdjęciach: wersja na pasie Lamperii albo w nawigacji."),
 ("Favicon", "Samo słońce, 32 i 180 px, tło Lamperia."),
])

PAL = [("Lamperia","#245A28","akcent główny","zieleń logo i lamperii: dom, kamienica"),
       ("Słońce","#F1B7C1","akcent drugi","róż słońca: ciepło, czułość"),
       ("Wapno","#F4EFE6","papier, tło","ściana kamienicy, papier rysunku"),
       ("Tusz","#16211A","tekst","tusz z nutą zieleni"),
       ("Kurz","#5F5B50","tekst pomocniczy","ciepła szarość"),
       ("Biel","#FFFFFF","karty, formularze","czystość, sterylność"),
       ("Noc","#0E1711","ciemne tło galerii","noc pod słońcem")]
sw = '<div class="pal">' + "".join(f'<div class="sw"><div class="chip" style="background:{h}"></div><b>{n}</b><code>{h}</code><span>{r}</span><span class="muted">{m}</span></div>' for n,h,r,m in PAL) + "</div>"
ch("System wizualny", "SYSTEM / PALETA I KONTRAST", "Zieleń, róż i papier",
 "Paleta pochodzi z pliku SVG logo (#245A28, #F1B7C1) i ze ściany studia. Wszystkie pary tekst/tło spełniają WCAG AA.",
 sw + table([
 ("Tusz na Wapnie","14,48 : 1","AA, AAA"),("Lamperia na Wapnie","7,14 : 1","AA, AAA"),("Kurz na Wapnie","5,92 : 1","AA"),
 ("Wapno na Lamperii","7,14 : 1","AA, AAA"),("Słońce na Lamperii","4,78 : 1","AA"),("Słońce na Tuszu","9,70 : 1","AA, AAA"),
 ("Wapno na Nocy","15,95 : 1","AA, AAA"),("Biel na Lamperii","8,18 : 1","AA, AAA"),("Kurz na Bieli","6,78 : 1","AA"),
 ], head=("Para", "Kontrast", "Wynik")) +
 "<p><b>Proporcje:</b> Wapno 60%, Tusz 15%, Lamperia 15%, Noc 5%, Słońce do 5%. Róż nigdy jako tło dużych sekcji i nigdy jako kolor tekstu na Wapnie (1,5 : 1).</p>",
 None)

ch("System wizualny", "SYSTEM / KROJE", "Fraunces i Hanken Grotesk",
 "Szeryf z miękkimi, lekko „krzywymi” literami odpowiada ręcznie ciętej kresce logo. Grotesk trzyma porządek w tekście i interfejsie.",
 """
<div class="typo">
<div class="ts"><span class="tl">Display</span><span style="font-family:var(--font-display);font-size:var(--fs-display);line-height:.95;font-variation-settings:'SOFT' 100,'WONK' 1;font-weight:500">Twój wzór.</span></div>
<div class="ts"><span class="tl">H1</span><span style="font-family:var(--font-display);font-size:var(--fs-h1);line-height:1;font-weight:500">Nasze miejsce</span></div>
<div class="ts"><span class="tl">H2</span><span style="font-family:var(--font-display);font-size:var(--fs-h2);line-height:1.05;font-weight:500">Kto co robi</span></div>
<div class="ts"><span class="tl">H3</span><span style="font-family:var(--font-display);font-size:var(--fs-h3);font-style:italic">Mikrorealizm i cienka linia</span></div>
<div class="ts"><span class="tl">Body</span><span style="font-size:var(--fs-body);line-height:1.6;max-width:60ch">Napisz, co chcesz zrobić, gdzie na ciele i w jakim rozmiarze. Dobierzemy artystę i odpiszemy z propozycją terminu.</span></div>
<div class="ts"><span class="tl">Label</span><span style="font-size:var(--fs-label);letter-spacing:var(--tracking-label);text-transform:uppercase;font-weight:700">Artyści / Fineline</span></div>
</div>
""", [
 ("Fraunces: nagłówki, cytaty, podpisy prac (italic)", "Licencja SIL OFL 1.1 (Undercase Type). Osie: opsz, wght 300–600, SOFT 100, WONK 1."),
 ("Hanken Grotesk: tekst, UI, etykiety", "Licencja SIL OFL 1.1. Wagi 400, 500, 600, 700."),
 ("Polskie znaki", "Oba kroje mają latin-ext; ładujemy podzbiory latin i latin-ext."),
 ("Etykiety", "Uppercase, tracking 0,14 em, 12 px, waga 700."),
])

ch("System wizualny", "SYSTEM / GRAMATYKA KOMPOZYCJI", "Siatka, rytm, lamperia",
 "Jedna siatka 12 kolumn, jeden promień narożnika i jeden schemat sekcji.",
 """
<ul class="list">
<li>Siatka: 12 kolumn, max szerokość treści 1280 px, margines boczny clamp(20px, 5vw, 72px).</li>
<li>Rytm pionowy: sekcje 96–160 px na desktopie, 64–96 px na telefonie.</li>
<li>Promień: 3 px dla kart i zdjęć, pigułka (999 px) tylko dla przycisków i filtrów.</li>
<li>Linie: 1 px w kolorze <code>--line</code> na papierze, <code>--line-dark</code> na Nocy.</li>
<li>Pas lamperii: 10–16 px zieleni na dole sekcji jasnych przed sekcją ciemną; w druku 10 mm.</li>
<li>Schemat sekcji: etykieta z kropką → H2 → lead (max 60 znaków w wierszu) → jedno CTA.</li>
<li>Zdjęcia prac: 4:5 w siatkach, 3:2 dla wnętrza, 9:16 dla wideo na telefonie.</li>
</ul>
""", [("Jedno CTA na sekcję", "Drugie działanie tylko jako link tekstowy."),
      ("Asymetria", "Zdjęcie 7 kolumn + tekst 5 kolumn, naprzemiennie w kolejnych sekcjach.")])

ch("System wizualny", "SYSTEM / ART DIRECTION", "Zdjęcia: kamienica i skóra",
 "Wszystkie zdjęcia są prawdziwe: archiwum studia i portfolio artystów. Nie generujemy wizerunków ludzi i nie używamy stocku.",
 '<div class="gal4">' + fig("studio-session.jpg","Sesja: artystka przy pracy",pos="50% 30%") + fig("work-zlasu-meadow.jpg","Z Lasu · kolor i natura") + fig("work-sliwka-horse.jpg","Śliwka · mikrorealizm") + fig("work-alex-butterfly.jpg","Alex Watala · surrealizm") + "</div>" +
 table([
 ("Sesja (wnętrze, ludzie przy pracy)","Pokazać atmosferę i bezpieczeństwo","ciepło, swoboda","Odbiorca wie, jak wygląda wizyta"),
 ("Praca na skórze (4:5)","Dowód umiejętności artysty","precyzja, styl","Odbiorca rozpoznaje styl i autora"),
 ("Wnętrze (3:2)","Wyróżnik kamienicy","charakter, gościnność","Odbiorca chce tu przyjść"),
 ("Detal (maszynka, tusze, flash)","Rzemiosło","dbałość","Odbiorca ufa procesowi"),
 ], head=("Kadr","Zadanie","Sygnał (influence)","Test (impact)")) +
 "<p><b>Gramatyka:</b> ciepłe światło lamp albo dzienne z okna, biała ściana i zielona lamperia w tle, skóra w naturalnym kolorze bez filtrów, praca wyostrzona i w całości w kadrze, bez obcych logotypów i bez tekstu. Na zdjęciach z klientami: zgoda na publikację.</p>" +
 "<p><b>Do dorobienia (sesja 1 dzień):</b> portret każdego artysty przy stanowisku na tle lamperii, 3 ujęcia wejścia do kamienicy, 6 detali (tusze, flash, rośliny), krótkie pionowe wideo 6–10 s do hero.</p>",
 None)

ch("System wizualny", "SYSTEM / DRUK", "Papier, który zostaje w kieszeni",
 "Druk jest mały, ale klient zabiera go do domu: wizytówka, karta pielęgnacji, voucher, naklejka.",
 """
<div class="cols3">
<div class="card"><p class="kick">Wizytówka 85×55</p><p>Awers: słońce na Lamperii. Rewers: Wapno, nazwa, adres, IG, QR do formularza. Papier niepowlekany 350 g.</p></div>
<div class="card"><p class="kick">Karta pielęgnacji A6</p><p>Instrukcja gojenia, numer i e-mail, imię artysty do wpisania ręcznie. Fraunces w tytule, Hanken w treści.</p></div>
<div class="card"><p class="kick">Voucher DL</p><p>Koperta w kolorze Słońce, karta Wapno, tłoczenie lub złocenie słońca (H: jeśli vouchery będą w ofercie).</p></div>
<div class="card"><p class="kick">Naklejka Ø 50</p><p>Logo podstawowe, do pakowania folii i na laptopy klientów.</p></div>
<div class="card"><p class="kick">Szyld w bramie</p><p>Emaliowana tabliczka lub szyba: słońce + „NASZA tattoo shop · piętro, nr lokalu”.</p></div>
<div class="card"><p class="kick">Druk w studiu</p><p>Regulamin i zasady bezpieczeństwa w ramce, w tym samym układzie co strona.</p></div>
</div>
""", [("Kolory druku", "Odpowiedniki Pantone i CMYK dla Lamperii i Słońca dobieramy na wzorniku przed pierwszym drukiem (H). Proof obowiązkowy."),
      ("Pliki", "PDF do druku z Drive + spady 3 mm.")])

ch("System wizualny", "SYSTEM / ŚRODOWISKO CYFROWE", "Strona: wizytówka, która zbiera zapisy",
 "Strona ma dwa zadania: pokazać artystów tak, żeby klient wybrał, i zebrać zapytanie w formularzu.",
 """
<h3>Mapa strony</h3>
<ol class="steps">
<li><b>Hero.</b> Pętla wideo z kamienicy (plik „NASZA TATTOO SHOP COLOR.MP4”), hasło, CTA „Opisz swój pomysł”, drugi link „Zobacz artystów”.</li>
<li><b>Artyści.</b> Siatka kart z filtrem stylu. Hover: druga praca, imię i style wjeżdżają od dołu.</li>
<li><b>Studio.</b> Kamienica, zasady, bezpieczna przestrzeń. Zdjęcia wnętrza.</li>
<li><b>Jak to działa.</b> Sześć kroków procesu.</li>
<li><b>Zainspiruj się.</b> Galeria po stylu i po miejscu na ciele (wzorzec z Lunatyka).</li>
<li><b>Goście i PMU.</b> Guest spot z datami, osobna ścieżka PMU.</li>
<li><b>FAQ.</b> Akordeon z treścią z Drive.</li>
<li><b>Formularz.</b> Pomysł, miejsce, rozmiar, zdjęcia inspiracji, artysta lub „dobierzcie mi”, kontakt, wiek.</li>
<li><b>Stopka.</b> Adres studia, mapa, godziny, IG, dane spółki.</li>
</ol>
<p><b>SEO lokalne:</b> „studio tatuażu Wrocław”, „tatuaż Stare Miasto Wrocław”, „mikrorealizm Wrocław”, „irezumi Wrocław”, „cover-up Wrocław”. Dane strukturalne TattooParlor, Person dla artystów, FAQPage.</p>
""", [("Główna konwersja: formularz", "CTA w nawigacji, w hero, przy każdym artyście i w stopce."),
      ("Wydajność", "LCP < 2,5 s: plakat wideo jako obraz, wideo leniwie, zdjęcia AVIF/WebP."),
      ("Dostępność", "WCAG 2.2 AA, focus widoczny (obrys Słońce 2 px), prefers-reduced-motion.")])

ch("System wizualny", "SYSTEM / SOCIAL MEDIA", "Instagram jako przedłużenie ściany",
 "Każdy artysta ma własne konto. Konto studia zbiera to w jedną opowieść o miejscu.",
 """
<ul class="list">
<li>Siatka konta studia: na przemian praca artysty (4:5) i kadr z kamienicy. Co 9 postów karta tekstowa na Wapnie (zasady, terminy, guest spot).</li>
<li>Podpis pracy: „[styl] · [miejsce na ciele] · @artysta”. Bez hasztagowej ściany: maks. 5 tagów (#tatuazwroclaw, #wroclawtattoo, styl).</li>
<li>Relacje: wyróżnione „Artyści”, „Jak to działa”, „FAQ”, „Gojenie”, „Goście”.</li>
<li>Bio: „Studio tatuażu w kamienicy na Starym Mieście · fineline → irezumi · zapisy przez formularz ↓”.</li>
</ul>
""", [("Jeden szablon okładki relacji", "Słońce w kole na Lamperii, podpis Hanken uppercase."),
      ("Repost prac artystów", "Zawsze z oznaczeniem autora w pierwszej linii.")])

ch("System wizualny", "SYSTEM / INTERFEJS I RUCH", "Animacje: dopracowane i ciche",
 "Klient prosił o dużo efektów przy zachowaniu porządku. Wszystkie ruchy wynikają z jednego obrazu: słońce wschodzi i świeci na pracę.",
 table([
 ("Nawigacja przy przewijaniu","Przezroczysta nad hero; po 80 px tło Wapno 92% z blur 12 px, cień 1 px linii, wysokość z 88 na 64 px","320 ms, --ease"),
 ("Aktywny link w menu","Pod linkiem trzy krótkie promienie rosną od środka","180 ms"),
 ("Hover karty artysty","Zdjęcie przechodzi na drugą pracę (crossfade + skala 1,03), pasek z imieniem i stylami wjeżdża od dołu, kropka-słońce obraca się o 12°","320 ms"),
 ("Hover przycisku","Tło Lamperia, strzałka przesuwa się o 4 px, lekki efekt magnesu (maks. 6 px)","180 ms"),
 ("Wejście sekcji","„Wschód”: zdjęcie odsłania się maską koła od dołu, tekst unosi się o 16 px z opacity","600 ms, stagger 60 ms"),
 ("Filtr stylów","Pigułki; wybrana dostaje tło Lamperia; karty przestawiają się animacją FLIP","320 ms"),
 ("Kursor (desktop)","Mała kropka Słońce podąża za kursorem; nad zdjęciem pracy rośnie do koła z napisem „Zobacz”","120 ms lerp"),
 ("Loader / przejście stron","Słońce z logo obraca się raz o 45° i znika","600 ms"),
 ("FAQ","Akordeon, znak plus obraca się w x, wysokość animowana","320 ms"),
 ("Reduced motion","Wszystko powyżej zastąpione zmianą opacity 120 ms; wideo zatrzymane na plakacie","system"),
 ], head=("Element","Zachowanie","Czas")),
 [("Żadnej parallaxy całego tła ani scroll-jackingu", "Ruch tylko w elementach, które klient dotyka lub które właśnie wchodzą."),
  ("Stany", "default, hover, focus-visible, active, disabled dla każdego komponentu interaktywnego.")])

# ---------------- REPUTACJA I MARKETING ----------------
ch("Reputacja i marketing", "REPUTACJA / OPINIE", "4,9 to kapitał",
 "Według TatScout NASZA ma 4,9 przy 164 opiniach. Strona i social pokazują to spokojnie, z cytatami za zgodą autorów.",
 "<p>Na stronie: pasek „4,9 · ponad 160 opinii w Google” z linkiem do profilu, 3–5 cytatów krótszych niż 25 słów, z imieniem i stylem tatuażu. Liczby aktualizujemy co kwartał (H: sprawdzić aktualny stan w Google przed publikacją).</p>",
 [("Nie publikujemy opinii bez zgody", "Cytaty zbieramy przez krótką prośbę po zagojeniu."),
  ("Liczby z datą", "Pod paskiem: „stan na [miesiąc rok]”.")])

ch("Reputacja i marketing", "REPUTACJA / STANDARD ODPOWIEDZI", "Jak odpowiadamy",
 "Na każdą opinię odpowiadamy w ciągu 3 dni, imiennie, w tonie marki.",
 copy("Odpowiedź na opinię pozytywną", "Dzięki, [imię]! Przekażemy [artyście]. Pokaż się, jak się zagoi, chętnie zobaczymy efekt.") +
 copy("Odpowiedź na opinię krytyczną", "[Imię], dziękujemy, że o tym napisałeś. Przykro nam, że [konkret]. Napisz do nas na naszakosmiczna@gmail.com, porozmawiamy o tym, co możemy zrobić.") +
 copy("Odpowiedź na pytanie o cenę w DM", "Cena zależy od rozmiaru, miejsca na ciele i stopnia szczegółów. Wyślij nam zdjęcie inspiracji, miejsce i orientacyjny rozmiar przez formularz, odpiszemy z wyceną."),
 [("Spory i reklamacje", "Zawsze przenosimy do e-maila, nie dyskutujemy publicznie.")])

ch("Reputacja i marketing", "MARKETING / DYSTRYBUCJA ZNACZENIA", "Gdzie żyje „nasze miejsce”",
 "Każdy kanał przenosi tę samą obietnicę innym środkiem.",
 table([
 ("Strona","wybór artysty + formularz","zapytania z formularza"),
 ("Google Business","adres, zdjęcia wnętrza, opinie","telefony, trasy, wejścia na stronę"),
 ("Instagram studia","prace + kamienica + zasady","zapytania DM przekierowane do formularza"),
 ("Instagram artystów","portfolio indywidualne","oznaczenia @naszatattooshop (H: handle)"),
 ("Guest spoty","nowi odbiorcy z miast gości","zapisy na terminy gości"),
 ("Druk w studiu","karta pielęgnacji, wizytówka","powroty i polecenia"),
 ], head=("Kanał","Co niesie","Miara")), None)

ch("Reputacja i marketing", "MARKETING / PLAN 90 DNI", "Uruchomienie",
 "Plan zakłada, że strona startuje na początku przyszłego kwartału.",
 """
<ol class="steps">
<li><b>Tydzień 1–2.</b> Potwierdzenie adresu, godzin, opisów Marchewy i Kingi OJ, zgód artystów na publikację prac.</li>
<li><b>Tydzień 2–4.</b> Sesja zdjęciowa (portrety artystów, wnętrze, wideo hero). Budowa strony.</li>
<li><b>Tydzień 5.</b> Start strony, aktualizacja Google Business (zdjęcia, link do formularza, kategorie stylów).</li>
<li><b>Tydzień 6–12.</b> Cykl IG „Kto co robi” (1 artysta tygodniowo), zbieranie 5 cytatów z opinii, pierwszy guest spot na stronie.</li>
</ol>
""", None)

ch("Reputacja i marketing", "MATERIAŁY / GOTOWE KOMUNIKATY", "Kopiuj i wklej",
 "Teksty gotowe do użycia w kanałach.",
 copy("Hero", "Twój wzór. Nasze miejsce. Studio tatuażu w kamienicy na wrocławskim Starym Mieście. Kilkunastu artystów, od mikrorealizmu po irezumi.") +
 copy("CTA", "Opisz swój pomysł") +
 copy("Bio Instagram", "Studio tatuażu w kamienicy na Starym Mieście · fineline, mikrorealizm, blackwork, irezumi, old school · zapisy przez formularz ↓") +
 copy("Autoodpowiedź formularza", "Dzięki, dostaliśmy Twoją wiadomość. Przejrzymy pomysł, dobierzemy artystę i odpiszemy w ciągu 2 dni roboczych. Jeśli masz więcej inspiracji, odpisz na tego maila i dołącz zdjęcia. NASZA Tattoo Shop") +
 copy("Stopka e-mail", "[Imię] · NASZA Tattoo Shop · Wrocław · tel. 728 359 567 · naszakosmiczna@gmail.com") +
 copy("Opis Google Business", "NASZA Tattoo Shop to studio tatuażu w kamienicy na Starym Mieście we Wrocławiu. Pracują u nas artyści specjalizujący się w fineline, mikrorealizmie, blackworku, dark arcie, dotworku, tatuażu japońskim i old schoolu. Robimy też cover-upy i makijaż permanentny. Przestrzeń jest bezpieczna i przyjazna dla każdego, także dla osób LGBTQ+. Zapisy przez formularz na stronie."),
 None)

# ---------------- ORGANIZACJA ----------------
ch("Wynik i organizacja", "WYNIK / MECHANIZM", "Jak marka zamienia się w zapis",
 "Mechanizm jest krótki: zobaczyć pracę → znaleźć artystę → zaufać miejscu → wysłać zapytanie.",
 table([
 ("Zobaczyć pracę","galeria, filtr stylu","% sesji z kliknięciem w artystę"),
 ("Znaleźć artystę","karty artystów, IG","% przejść z karty do formularza"),
 ("Zaufać miejscu","sekcja Studio, opinie, proces","czas na stronie, przewinięcie do procesu"),
 ("Wysłać zapytanie","formularz","liczba zapytań / tydzień, % z wybranym artystą"),
 ], head=("Etap","Narzędzie","Miara")), None)

ch("Wynik i organizacja", "WYNIK / WARSTWY ODDZIAŁYWANIA", "Co klient widzi, czuje i robi",
 "Trzy warstwy pomagają sprawdzać, czy element strony pracuje na obietnicę.",
 table([
 ("Widzi","prawdziwe prace, kamienicę, zieleń i róż","rozpoznaje NASZA bez logo"),
 ("Czuje","że jest mile widziany i że to dobre ręce","nie boi się napisać"),
 ("Robi","wybiera artystę albo prosi o dobór","wysyła formularz"),
 ], head=("Warstwa","Treść","Test")), None)

ch("Wynik i organizacja", "WYNIK / IMPACT", "Cele na pierwsze pół roku",
 "Cele są hipotezami D do potwierdzenia z właścicielami.",
 table([
 ("Zapytania przez formularz","punkt wyjścia: brak formularza","20+ / miesiąc"),
 ("Kontakt telefoniczny","jedyny publiczny minus w katalogach","mniej telefonów, więcej zapytań pisemnych"),
 ("Opinie Google","4,9 / 164 (TatScout)","utrzymać ≥ 4,9, +40 opinii"),
 ("Wejścia z wyszukiwarki lokalnej","nieznane","pozycja w top 3 „studio tatuażu Wrocław Stare Miasto”"),
 ], head=("Obszar","Stan","Cel")), None)

ch("Wynik i organizacja", "ORGANIZACJA / CIĄGŁOŚĆ", "Kto pilnuje marki",
 "Marka wielu artystów potrzebuje jednej osoby, która pilnuje wspólnego standardu.",
 table([
 ("Opiekun marki (H: właścicielka)","zatwierdza zmiany w brand booku, odpowiada na opinie"),
 ("Recepcja / social","odpowiada na formularz, prowadzi konto studia"),
 ("Artysta","dostarcza 6–12 prac na kwartał w formacie 4:5 i aktualny opis"),
 ("Twórca strony","aktualizuje treści, pilnuje tokenów i dostępności"),
 ], head=("Rola","Odpowiedzialność")), None)

ch("Wynik i organizacja", "WDROŻENIE / QA", "Lista kontrolna przed publikacją",
 "Każdy nowy materiał przechodzi tę listę.",
 """
<ul class="check">
<li>Zdjęcia prac podpisane imieniem artysty i stylem.</li>
<li>Kontrast tekstu ≥ 4,5 : 1 (paleta z rozdziału 12).</li>
<li>Forma „Ty” w całym tekście.</li>
<li>Brak słów zakazanych i wykrzykników w CTA.</li>
<li>Jedno CTA na sekcję.</li>
<li>Strona działa na 375 px i 1440 px; focus widoczny; reduced motion wyłącza animacje.</li>
<li>Dane kontaktowe zgodne z rozdziałem 31 i z Google Business.</li>
<li>Test duszy: bez logo da się poznać NASZA.</li>
</ul>
""", None)

ch("Wynik i organizacja", "ZASOBY / KATALOG", "Gdzie co leży",
 "Wszystkie pliki źródłowe są na Dysku Google w folderze „STRONA NASZA”.",
 table([
 ("Logo","LOGO / Logo różne formaty","SVG, PNG, PNG bez tła, PDF, .af"),
 ("Dane firmy","Dane Firmy / Dane firmy","spółka, NIP, KRS, kontakt"),
 ("FAQ","FAQ / FAQ","13 pytań, gotowe do strony"),
 ("Opisy artystów","Opisy Artystów / opisy.odt; Stali goście / opis michal.odt","9 rezydentów + guest"),
 ("Prace","Nasi Artyści / [artysta]","ok. 250 zdjęć, część HEIC do konwersji"),
 ("Studio","Studio Opis + Zdjęcia","opis, 20 zdjęć, 2 wideo"),
 ("PMU","PMU / KINGA_OJ, MARCHEWA","zdjęcia bez opisów"),
 ("Referencje","Przykłady stron…","lunatykstudio.pl"),
 ], head=("Zasób","Folder","Zawartość")), None)

ch("Wynik i organizacja", "KONTRAKT / HTML × CSS × JS × AXI", "Kontrakt dla strony",
 "Strona czyta tokeny i treści z brandbook.config.json. Nazwy zmiennych CSS są stałe.",
 """
<pre><code>:root{
  --lamperia:#245A28; --slonce:#F1B7C1; --wapno:#F4EFE6;
  --tusz:#16211A; --kurz:#5F5B50; --bialy:#FFFFFF; --noc:#0E1711;
  --line:#DDD5C6; --radius:3px; --ease:cubic-bezier(.2,.7,.2,1);
  --font-display:"Fraunces",Georgia,serif;
  --font-body:"Hanken Grotesk",system-ui,sans-serif;
}</code></pre>
<p><b>Komponenty:</b> SiteNav, HeroVideo, StyleFilter, ArtistCard, ArtistModal, ProcessSteps, StudioSplit, InspireGallery, GuestList, FaqAccordion, InquiryForm, SiteFooter, SunMark (motyw promieni), RevealOnScroll.</p>
<p><b>AXI (dostępność interakcji):</b> każda karta artysty jest linkiem z czytelną nazwą („Cadi, fineline i mikrorealizm, zobacz prace”); filtr to grupa przycisków z aria-pressed; akordeon FAQ na button + aria-expanded; formularz z etykietami i komunikatami błędów przy polach; kursor-kropka ukryty dla czytników i dotyku.</p>
<p><b>Dane kontaktowe:</b> tel. 728 359 567 · naszakosmiczna@gmail.com · spółka: CADI TATTOO sp. z o.o., ul. Tęczowa 3/3, 53-601 Wrocław · NIP 8971950814 · REGON 541168456 · KRS 0001161633 · BDO 000003923. Adres studia: do potwierdzenia (katalogi podają ul. Piotra Skargi 22/3).</p>
""", None)

ch("Wynik i organizacja", "POCHODZENIE / REJESTR ŹRÓDEŁ", "Skąd co wiemy",
 "S: materiały studia · B: źródła o markach · E: dane i obserwacje · D: decyzja projektowa · H: hipoteza do potwierdzenia.",
 table([
 ("S","Drive „STRONA NASZA”: opis studia, opisy artystów, FAQ, dane firmy, logo, zdjęcia, link do lunatykstudio.pl"),
 ("B","TatScout (4,9 / 164 opinie, Stare Miasto, godziny), RankingPRO 2026 (pozycja 5, adres Piotra Skargi 22/3, uwaga o telefonie), inkppl.com i tattoodo.com (dane konkurencji), lunatykstudio.pl"),
 ("E","Kontrasty WCAG policzone wzorem relatywnej luminancji; kolory odczytane z pliku SVG logo"),
 ("D","Hasło, zdanie marki, archetypy, paleta pomocnicza, kroje, system ruchu, mapa strony"),
 ("H","Adres studia, godziny, właścicielka, vouchery, handle IG studia, procedury sterylizacji, cele liczbowe"),
 ], head=("Etykieta","Źródła")) +
 "<p class='muted'>Wersja 1.0 · 30.11.2026 · zmiany wersjonujemy (powód, zakres, czego dotyczą).</p>",
 None)

# ---------------- RENDER ----------------
parts = []
for c in CH:
    if c["part"] not in parts: parts.append(c["part"])
toc = ""
for p in parts:
    toc += f'<li class="tp">{p}</li>'
    for i, c in enumerate(CH, 1):
        if c["part"] == p:
            toc += f'<li><a href="#r{i:02d}"><span>{i:02d}</span>{c["title"]}</a></li>'
secs = ""
for i, c in enumerate(CH, 1):
    t = table(c["rows"], c["head"] or ("Wymaganie", "Konsekwencja wykonawcza")) if c["rows"] else ""
    secs += f'''<section class="chap" id="r{i:02d}"><header><p class="num"><span>{i:02d}</span>{c["kicker"]}</p><h2>{c["title"]}</h2><p class="lead">{c["lead"]}</p></header><div class="body">{c["body"]}{t}</div></section>'''

tpl = (ROOT / "brandbook_template.html").read_text(encoding="utf-8")
out = tpl.replace("{{TOC}}", toc).replace("{{CHAPTERS}}", secs).replace("{{N}}", str(len(CH)))
(ROOT / "index.html").write_text(out, encoding="utf-8")
print("chapters", len(CH))
