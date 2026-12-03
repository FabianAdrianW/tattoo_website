# NASZA Tattoo Shop: strona (static HTML/CSS/JS + Cloudflare Worker)

## Struktura
```
build.py            generator: dane artystów, prac, FAQ i szablony stron -> dist/
src/css/style.css   cały wygląd (tokeny z brand booka)
src/js/main.js      interakcje (menu, hero, filtry, lightbox, formularz, kursor, przejścia)
src/img/            zdjęcia w WebP (640/1200/1920) + JPG fallback, logo, og.jpg
src/fonts/          Fraunces + Hanken Grotesk (SIL OFL 1.1), podzbiory latin i latin-ext
src/static/         favicony, manifest, _headers (nagłówki bezpieczeństwa i cache)
worker/index.js     Cloudflare Worker: serwuje dist/, obsługuje POST /api/zapytanie i /api/voucher
wrangler.toml       konfiguracja Workera, bindingi ASSETS i SEND_EMAIL
design-system/      MASTER.md: system designu dla strony
brandbook/          Brand Book 1.0 (HTML + PDF), moodboard 2×A4, strategia, research, brandbook.config.json
```

## Podstrony

```
/                  strona główna (hero, studio, pasek artystów, jak to działa, fragment galerii, goście/PMU, FAQ, formularz)
/artysci/          wszyscy artyści, każdy w osobnym rozdziale z kolażem prac
/artysci/<slug>/   profil artysty
/galeria/          wszystkie prace, mozaika pełnej szerokości, filtry styl / miejsce / artysta
/goscie-i-pmu/     guest spot (Episode_47) i makijaż permanentny (Kinga OJ)
/faq/              pytania w kategoriach, wyszukiwarka, dane FAQPage (JSON-LD)
```

## Budowanie
```
python3 build.py            # -> dist/
python3 build.py --preview  # dodatkowo dist-preview/ ze ścieżkami względnymi (podgląd bez serwera)
```
Wymaga Pythona 3 z Pillow (`pip install pillow`).

Edycja treści: artyści (`ARTISTS`, `GUEST`/`GUESTS`, `PMU`), prace (`WORKS`: id zdjęcia, artysta, styl, miejsce na ciele, opis), FAQ, kroki procesu i dane studia (`STUDIO`) są na górze `build.py`. Nowe zdjęcie: wrzuć `src/img/<artysta>-<n>-640.webp`, `-1200.webp`, `-1200.jpg` i dopisz wiersz w `WORKS`.

## Lokalnie
```
npm i -D wrangler
npx wrangler dev          # http://127.0.0.1:8787, maile z formularza zapisują się jako .eml w .wrangler/tmp/email/
```

## Wdrożenie na Cloudflare
1. Domena (np. naszatattooshop.pl) dodana do Cloudflare.
2. **Email Routing**: w panelu domeny włącz Email Routing i dodaj adres docelowy `naszakosmiczna@gmail.com`. Cloudflare wyśle maila weryfikacyjnego, trzeba kliknąć link.
3. W `wrangler.toml` ustaw `MAIL_FROM` na adres w tej domenie (np. `formularz@naszatattooshop.pl`).
4. `python3 build.py && npx wrangler deploy`
5. W ustawieniach Workera dodaj własną domenę (Custom Domain) `naszatattooshop.pl` i `www`.
6. Po wdrożeniu: Google Search Console (sitemap: `/sitemap.xml`), uzupełnij profil Google Business o link do strony.

Formularz: honeypot + minimalny czas wypełnienia (3 s), walidacja w przeglądarce i w Workerze, do 3 zdjęć (zmniejszane w przeglądarce do 1600 px), odpowiedź „Reply-To” ustawiona na adres klienta, więc w Gmailu wystarczy kliknąć „Odpowiedz”.

## Podstrony
`/`, `/artysci/`, `/galeria/`, `/goscie/` (guest spoty), `/pmu/` (makijaż permanentny), `/vouchery/` (zamówienie vouchera: osoba obdarowana, kwota, telefon, e-mail, forma elektroniczna/papierowa + adres), `/faq/`. Stary adres `/goscie-i-pmu/` przekierowuje na `/goscie/` (`src/static/_redirects`).

## Do uzupełnienia przed publikacją
- [ ] Vouchery: czy telefon i e-mail w formularzu to dane kupującego (tak założono), minimalna kwota, ważność, koszt wysyłki papierowego
- [ ] Domena: potwierdzić `naszatattooshop.pl` (stała `SITE` w build.py, `MAIL_FROM` w wrangler.toml)
- [ ] Godziny otwarcia (`STUDIO["hours"]`)
- [ ] Profil Instagram studia (`STUDIO["instagram"]`)
- [ ] Marchewa: opis (60–80 słów), style, Instagram
- [ ] Kinga OJ: opis i zakres usług PMU, Instagram
- [ ] USMY: zdjęcia prac (folder na Dysku jest pusty)
- [ ] Episode_47: daty guest spotu
- [ ] Zgody artystów na publikację prac i zgody klientów widocznych na zdjęciach
- [ ] Polityka prywatności (treść od prawnika, szkielet jest w /polityka-prywatnosci/)
- [ ] Wideo do hero: plik „NASZA TATTOO SHOP COLOR.MP4” (29 MB) przekracza limit pobierania z Dysku przez to połączenie. Po skróceniu do ok. 8–10 s i kompresji (720p, ~2–3 MB) można podmienić pokaz zdjęć na wideo.
- [ ] 3–5 cytatów z opinii Google (za zgodą autorów), jeśli ma powstać sekcja opinii
