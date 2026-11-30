# NASZA Tattoo Shop · design.md (handoff dla strony)

Źródło prawdy: brandbook.config.json + NASZA_Brand_Book_v1. Ten plik streszcza reguły dla osoby, która buduje stronę.

## Kierunek
Spokojna galeria w kamienicy. Jasne sekcje na papierze (Wapno), zielony pas lamperii na dole sekcji, ciemna galeria prac (Noc). Dekoracje tylko z promieni i kropek słońca z logo.

## Tokeny
`--lamperia #245A28` akcent · `--slonce #F1B7C1` akcent 2 · `--wapno #F4EFE6` tło · `--tusz #16211A` tekst · `--kurz #5F5B50` tekst pomocniczy · `--bialy #FFFFFF` karty · `--noc #0E1711` galeria · `--line #DDD5C6`.
Proporcje: Wapno 60, Tusz 15, Lamperia 15, Noc 5, Słońce ≤ 5. Róż nigdy jako tekst na Wapnie (1,5 : 1).

## Typografia
Fraunces (SOFT 100, WONK 1) na nagłówki i podpisy prac italic. Hanken Grotesk na tekst i UI. Etykiety uppercase 12 px, tracking .14em, 700. Oba kroje SIL OFL 1.1, podzbiory latin + latin-ext.

## Kontrasty (WCAG)
Tusz/Wapno 14,48 · Lamperia/Wapno 7,14 · Kurz/Wapno 5,92 · Słońce/Lamperia 4,78 · Wapno/Noc 15,95 · Biel/Lamperia 8,18.

## Sekcje (kolejność)
1. Nav: logo + „nasza”, Artyści, Studio, Jak to działa, Inspiracje, FAQ, CTA „Opisz swój pomysł”.
2. Hero: pętla wideo z kamienicy (plakat jako LCP), H1 „Twój wzór. Nasze miejsce.”, sub, CTA + link „Zobacz artystów”.
3. Artyści: filtr stylu (pigułki, aria-pressed), siatka ArtistCard 4:5.
4. Studio: split 7/5, zdjęcia wnętrza, zasada bezpiecznej przestrzeni.
5. Jak to działa: 6 kroków.
6. Inspiracje: galeria po stylu i miejscu na ciele.
7. Goście i PMU.
8. Opinie: 4,9 / 160+ (z datą, do weryfikacji).
9. FAQ: akordeon (13 pytań z Drive).
10. Formularz: pomysł, miejsce na ciele, rozmiar, inspiracje (upload), artysta / „Dobierzcie mi”, imię, e-mail, telefon (opcjonalnie), wiek (18+ / z opiekunem), zgoda RODO.
11. Stopka na Lamperii: adres studia, godziny, IG, dane spółki.

## Ruch
Zob. `motion` w config.json. Zasady: tylko transform/opacity, ease `cubic-bezier(.2,.7,.2,1)`, 180/320/600 ms, bez parallaxy tła i scroll-jackingu, `prefers-reduced-motion` = sama opacity. Kursor-kropka tylko przy `pointer:fine`.

## Dostępność
WCAG 2.2 AA, focus 2 px Lamperia/Słońce, alt dla każdej pracy („[styl], [miejsce na ciele], praca: [artysta]”), formularz z etykietami i błędami przy polach, akordeon na button + aria-expanded, cel dotyku ≥ 44 px.

## Język
Forma Ty. Reguła: pytanie → odpowiedź → co dalej. Zakazane: profesjonalizm bez dowodu, pasja, najwyższa jakość, unikatowy, salon, emoji w nagłówkach, wykrzykniki w CTA.

## Do potwierdzenia przed publikacją
Adres studia, godziny, opisy Marchewy i Kingi OJ, prace USMY, IG studia, vouchery, zasady zadatku, zgody na zdjęcia, aktualna liczba opinii Google.
