# NASZA Tattoo Shop: strona (static HTML/CSS/JS + Cloudflare Worker)

## Struktura
```
build.py            generator: czyta content/, obrabia zdjęcia, szablony stron -> dist/
content/            treści edytowane w panelu (JSON) + media/ ze zdjęciami
.pages.yml          konfiguracja panelu Pages CMS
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
/                  strona główna (hero, studio + pas zdjęć, karuzela artystów, fragment galerii, voucher, goście/PMU, formularz)
/artysci/          wszyscy artyści, każdy w osobnym rozdziale z kolażem prac
/artysci/<slug>/   profil artysty
/galeria/          wszystkie prace, mozaika pełnej szerokości, filtry styl / miejsce / artysta
/goscie/           guest spoty (Episode_47); stary /goscie-i-pmu/ przekierowuje tu (src/static/_redirects)
/pmu/              makijaż permanentny (Kinga OJ)
/vouchery/         zamówienie vouchera z podglądem karty (POST /api/voucher)
/faq/              pytania w kategoriach, wyszukiwarka, dane FAQPage (JSON-LD)
```

## Budowanie
```
python3 build.py            # -> dist/
python3 build.py --preview  # dodatkowo dist-preview/ ze ścieżkami względnymi (podgląd bez serwera)
```
Wymaga Pythona 3 z Pillow (`pip install -r requirements.txt`).

Treści są w `content/*.json`, zdjęcia w `content/media/` (`prace/`, `studio/`). `build.py` sam robi z nowych zdjęć wersje 640/1200 (WebP + JPG) i 1920 dla zdjęć studia, obraca je według EXIF i zapisuje w `.cache/img/`. Zdjęcia przeniesione ze starej wersji korzystają z gotowych plików w `src/img/`. Brakujące zdjęcie albo praca bez stylu nie psują buildu, tylko są pomijane z komunikatem `UWAGA:`.

## Panel treści (Pages CMS)

Konfiguracja: `.pages.yml`. Panel edytuje tylko `content/`; wygląd, układ, menu i teksty sekcji zostają w kodzie.

| Zakładka | Plik | Co zmienia |
|---|---|---|
| Artyści | `content/artysci.json` | kolejność, opisy, style, Instagram, prace (zdjęcie, wyróżniona, styl, miejsce, opis), ukrywanie |
| Goście | `content/goscie.json` | guest spoty z terminem; pusta lista ukrywa sekcję na stronie głównej |
| PMU | `content/pmu.json` | opis, zdjęcia przed/po |
| Strona główna | `content/strona-glowna.json` | pokaz zdjęć na górze, pas zdjęć studia, wybór prac do galerii |
| FAQ | `content/faq.json` | pytania w 4 kategoriach |
| Opinie | `content/opinie.json` | ocena, podpis z liczbą opinii, link do Google, cytaty (autor, język) |
| Dane studia | `content/studio.json` | godziny, telefon, e-mail, adres, dane firmy |

Prace z zaznaczonym „Wyróżniona” (do 8, muszą mieć styl i miejsce) są na górze profilu, w galerii i na stronie głównej. Wszystkie prace artysty są na profilu pod przyciskiem „Wszystkie prace”. W podglądzie zdjęcia działa przybliżanie (klik, kółko, dwa palce) i przycisk „Chcę coś w tym stylu”, który otwiera formularz z wybranym artystą i linkiem do pracy (`?artysta=…&wzor=…`).

Adres profilu artysty powstaje z pseudonimu (`Si_dyk` → `/artysci/si-dyk/`), więc zmiana pseudonimu zmienia adres.

### Uruchomienie (raz)
1. https://app.pagescms.org → zaloguj przez GitHub (konto FabianAdrianW) → zainstaluj aplikację Pages CMS na repo `tattoo_website`.
2. W panelu repo otwórz **Collaborators** i zaproś managerkę mailem. Loguje się linkiem z maila, konto GitHub nie jest jej potrzebne.
3. Auto-wdrażanie (niżej).

### Auto-wdrażanie (Cloudflare Workers Builds)
Workers & Pages → `nasza-tattoo-shop` → Settings → Build → **Connect** → GitHub, repo `tattoo_website`, gałąź `main`.
- Build command: `python3 -m pip install -r requirements.txt && python3 build.py`
- Deploy command: `npx wrangler deploy`
- Root directory: puste

Każdy zapis w panelu to commit na `main`, Cloudflare buduje i wdraża w 1–2 min. Logi: zakładka Deployments Workera (komunikaty `UWAGA:` są w logu buildu). `dist/` nie jest już w repo.

## Analityka (Umami Cloud)

Konto Umami Cloud (plan Hobby, darmowy: 100k zdarzeń/mies., 1 strona, 6 mies. historii) jest założone na mail studia. ID strony: `UMAMI_ID` w `build.py`. Skrypt liczy każdy adres, pod którym działa strona (filtr `data-domains` wyłączony do czasu podpięcia domeny; potem warto dodać). CSP w `src/static/_headers` dopuszcza `cloud.umami.is` (skrypt) oraz `gateway.umami.is` i `api-gateway.umami.dev` (wysyłka danych).

Zdarzenia (`track()` w `src/js/main.js`):

| Zdarzenie | Kiedy | Dane |
|---|---|---|
| `zapytanie-wyslane` | formularz wysłany (odpowiedź OK z `/api/zapytanie`) | `artysta`, `z_galerii` |
| `voucher-zamowiony` | voucher zamówiony (OK z `/api/voucher`) | `forma` |
| `chce-ten-styl` | klik „Chcę coś w tym stylu” w podglądzie pracy | `artysta` |
| `klik-telefon` / `klik-email` | klik w link `tel:` / `mailto:` | `strona` |
| `klik-instagram` | klik w link do Instagrama | `strona`, `profil` |
| `filtr-galerii` | filtr w /galeria/ | styl / miejsce / artysta |
| `filtr-artystow` | filtr stylu w /artysci/ | `styl` |

Podgląd dla managerki: Umami → Settings → Websites → strona → **Share URL** (włącz i wyślij link).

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

## Do uzupełnienia przed publikacją
- [ ] Vouchery: czy telefon i e-mail w formularzu to dane kupującego (tak założono), minimalna kwota, ważność, koszt wysyłki papierowego
- [ ] Domena: potwierdzić `naszatattooshop.pl` (stała `SITE` w build.py, `MAIL_FROM` w wrangler.toml)
- [x] Godziny otwarcia: pon.–pt. 10:00–17:00 (z Google; panel → Dane studia)
- [x] Marchewa: opis, Instagram (z Dysku, PMU/„Opisy PMU”)
- [x] Kinga OJ: opis, Instagram (z Dysku, PMU/„Opisy PMU”)
- [ ] Episode_47: daty guest spotu (panel → Goście → Termin)
- [ ] Zgody artystów na publikację prac i zgody klientów widocznych na zdjęciach
- [ ] Polityka prywatności (treść od prawnika, szkielet jest w /polityka-prywatnosci/)
- [ ] Wideo do hero: plik „NASZA TATTOO SHOP COLOR.MP4” (29 MB) przekracza limit pobierania z Dysku przez to połączenie. Po skróceniu do ok. 8–10 s i kompresji (720p, ~2–3 MB) można podmienić pokaz zdjęć na wideo.
- [x] Opinie: 6 polskich fragmentów z Google (panel → Opinie). Liczbę opinii aktualizować co kilka miesięcy; dobrze mieć zgodę autorów
