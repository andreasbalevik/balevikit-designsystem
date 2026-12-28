---
title: Kartverket
source_url: https://www.kartverket.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/kartverket-desktop.png
screenshot_mobile: /screenshots/kartverket-mobile.png
---

## Flyt
header(+search over hero) > hero-image + 3 service-cards overlapping > notice-banner > featured-split > featured-news > events-list > news-list > newsletter-cta > footer

## Primitiver
- header layout=list density=2-utility-links+2-languages spacing=medium
- hero-image layout=full-bleed density=0-words/0-cta spacing=medium
- service-nav layout=list density=3-groups-x5-links+3-links spacing=medium
- notice-banner layout=single-col-narrow density=12-words/1-cta spacing=tight
- featured-news layout=2-col-split density=1-featured+3-teasers/4-cta spacing=medium
- events-list layout=list density=4-events/5-cta spacing=medium
- news-list layout=list density=3-news/4-cta spacing=medium
- newsletter-cta layout=single-col-narrow density=9-words/1-cta spacing=medium
- footer layout=list density=4-groups/17-links spacing=medium

## Anatomi
- header icons=none ctas=2 note=logo search contact language selector
- hero-image icons=none ctas=0 note=image-only desktop/mobile variants no headline extracted
- service-nav icons=none ctas=18 note=Eiendom Til lands Til sjøs groups plus Geodataarbeid API og data Om Kartverket
- notice-banner icons=none ctas=1 note=single property-update sentence link
- featured-news icons=none ctas=4 note=large image card plus 3 smaller image teasers
- events-list icons=none ctas=5 note=date tags title summary per row plus view-all
- news-list icons=none ctas=4 note=text headline+summary rows plus view-all
- newsletter-cta icons=none ctas=1 note=short prompt plus Meld meg på
- footer icons=none ctas=17 note=contact help current social legal link groups

## Anti-mønstre
- no hero search form or headline over hero image in fetched content
- no commerce pricing or product cards despite external service links
- only one notice-banner and one newsletter-cta in body flow
- news split featured teasers then events then news list not one uninterrupted news wall
- no duplicate full-bleed banner hero image appears once with desktop/mobile variants

## Mapping
- full-bleed image-only hero -> hero_image + spacing_section
- header Sok link -> header_search_link
- 3-group service mega-nav -> mega_menu + service_grid
- single-sentence notice -> alert_banner
- featured news plus 3 teasers -> featured_news_grid + news_grid
- dated tagged event rows -> event_list
- text news rows plus view-all -> news_list + link_list
- newsletter prompt -> newsletter_cta
- grouped footer links -> footer_columns + link_list

## Relasjoner
- Bilde: fullbredde (hero/promo-banner)
- Bilde: 2-kolonne split tekst/media
- Bilde: featured først (1 stor + små)
- Lenker: tekstliste med dato/meta (ingen bilde)
- Lenker: seksjonen lukkes med «se alle / vis flere»
- Lenker: grupperte kolonner med gruppeoverskrifter
- Datoelementer: datoblokk + tittel + meta som listerader
- CTA: nøyaktig 1 per kort

## Uavklart
- Menu requires JavaScript (observed text 'Meny trenger javascript') so collapsed/expanded mega-menu visual grouping and hero/nav overlap not observed in fetched markdown
- Visual spacing, exact column widths, and icon placement not in fetched markdown; icons=none means no icons in extracted text, not proof of none visually; layout assignments for featured-news/footer inferred from grouping and image sizes
- Hero headline is an empty h1 in extraction; search overlay at /sok not fetched as task scoped to homepage URL
- External linked services (Eiendomsregisteret, Norgeskart.no, mineiendom etc.) not fetched

## Visuelt etterprøvd 2026-12-22
- 3 tjenestekort ligger OPPÅ hero-bildet, ikke i egen seksjon etter
- Datoblokker er solide oransje fargeblokker; kortene har beigeflate som gruppering
- Header-søk ligger over heroen

## Komposisjon · 22. desember 2026

**Vinterfoto med tjenestevalg → meldinger → hovedsak**

[Bredt opptak](/screenshots/kartverket-desktop.png) · Tre lyse tjenestefelt dekker nedre del av vinterbildet. Grønn merking går igjen i meldingene. Hovedsaken har tekstflate delvis over fotoet.

[Mobil](/screenshots/kartverket-mobile.png) · Valgene samles i kompakte rader. Teksten til hovedsaken følger under bildet. Et overlegg dekker deler av opptaket.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
