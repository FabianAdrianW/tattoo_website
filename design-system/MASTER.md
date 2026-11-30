# NASZA Tattoo Shop · MASTER (system designu strony)

Źródło: brand book v1 (decyzje marki wygrywają z rekomendacją ui-ux-pro-max: czerń/biel + Archivo zostały odrzucone na rzecz palety z logo i Fraunces).
Wzorzec z ui-ux-pro-max przyjęty: „Motion-Driven” + „Scroll-Triggered Storytelling” z wyłączeniem paralaksy całego tła i scroll-jackingu.

## Inspiracje z lunatykstudio.pl (przeniesione jako funkcje)
| Lunatyk | NASZA |
|---|---|
| minimalny header: MENU po lewej, logo na środku | to samo + CTA „Opisz pomysł” po prawej, tło i zmniejszenie po przewinięciu, chowanie przy przewijaniu w dół |
| menu jako pełny ekran z dużymi linkami | panel Lamperii otwierany kołem, linki Fraunces, zdjęcie zmienia się przy najechaniu |
| hero na cały ekran z wideo | pokaz zdjęć z kamienicy (crossfade + powolny zoom), gotowe miejsce na wideo |
| lista artystów jako typograficzny indeks, hover zmienia zdjęcie obok | indeks z numerami, przyklejony podgląd odsłaniany kołem, filtr stylu |
| ogromny nagłówek „ARTYŚCI” | „Artyści” Fraunces 13rem |
| strona artysty: blok koloru, wielka nazwa, bio, „Zapytaj o wolne terminy”, galeria | to samo w Lamperii + lightbox + „Następny artysta” z podglądem |
| „Zainspiruj się” po stylu i miejscu na ciele | dwa filtry na jednej galerii |

## Tokeny
Kolory: Lamperia #245A28, Słońce #F1B7C1, Wapno #F4EFE6, Tusz #16211A, Kurz #5F5B50, Noc #0E1711, linia #DDD5C6. Tryb ciemny: tło #121A14, tekst Wapno, akcent Słońce.
Typografia: Fraunces (SOFT 100, WONK 1) nagłówki, Hanken Grotesk tekst. Etykiety 13px uppercase .14em.
Skala 80%: `html{font-size:calc(16px*var(--z))}`, `--z:.8`, na telefonie (≤600px) `--z:1`. Wszystkie wymiary w rem.
Progi: 615 / 820 / 1024 / 1152 px.
Ruch: ease `cubic-bezier(.2,.7,.2,1)`, 180 / 320 / 600 ms, tylko transform, opacity, clip-path, filter.

## Wyniki QA (lokalnie, wrangler dev)
Lighthouse mobile strona główna: Performance 93, Accessibility 100, Best Practices 100, SEO 100. Brak poziomego przewijania przy 320, 375, 768, 1024, 1440, 1920, 2560 px. Formularz przetestowany end-to-end (mail z polskimi znakami i 2 załącznikami).
