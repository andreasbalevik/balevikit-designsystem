---
title: Lillestrøm kommune
source_url: https://www.lillestrom.kommune.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/lillestrom-desktop.png
screenshot_mobile: /screenshots/lillestrom-mobile.png
---

## Flyt
header > hero-search > service-grid > promo-banner > news-grid > announcements > jobs-split > contact > footer

## Primitiver
- header layout=list density=~5w/2CTA spacing=tight
- hero-search layout=single-col-narrow density=~10w/1CTA spacing=generous
- service-grid layout=3-col-card-grid density=6-grupper-på-desktop spacing=medium
- promo-banner layout=full-bleed density=~20w/1CTA spacing=gloomy-generous
- news-grid desktop_columns=2 density=6cards/~25w-per-card/7CTA spacing=medium
- announcements layout=list density=2cards+1CTA-cell/3CTA spacing=medium
- jobs-split layout=2-col-split density=promo~15w+6vacancy-links/7CTA spacing=medium
- contact — kolonner uavklart. density=3blocks/~30w/2CTA spacing=medium
- footer layout=list density=10links+3social/13CTA spacing=tight

## Anatomi
- header icons=none ctas=2 note=logo + Min side + Meny
- hero_search icons=none ctas=1 note=question heading only no body copy captured
- service_grid icons=top ctas=15 note=color-icon above title and short description whole-card link
- promo_banner icons=none ctas=1 note=seasonal image above heading text and single link
- news_grid icons=none ctas=7 note=image+title+summary cards plus les-flere link
- announcements icons=none ctas=3 note=2 consultation cards plus se-flere text cell
- vacancy_list icons=none ctas=7 note=deadline+title rows plus se-flere link
- contact_block icons=none ctas=2 note=phone visit-address email sub-blocks
- footer icons=top ctas=13 note=snarveier list ansatte list social icons

## Anti-mønstre
- never marketing-hero copy before search prompt hero is a question heading first
- never two full-bleed promo banners in a row only one seasonal banner between service-grid and news-grid
- never text-only service navigation in main content services always icon+title+description cards
- never mixes news announcements and vacancies into one feed each has its own headed section
- never buries emergency help 24h-guard-services is first service card and contact repeats in footer area

## Mapping
- hero-search prompt -> hero_search + spacing_section
- icon service cards emergency-first -> service_grid + icon_list
- seasonal image banner single CTA -> promo_banner + spacing_section
- aktuelt image cards -> news_grid + card_grid
- kunngjoringer cards plus text CTA cell -> announcement_grid + cta_cell
- recruitment promo beside vacancy list -> jobs_split + link_list
- phone/visit/write triple -> contact_triple + spacing_section
- shortcuts plus staff links plus social row -> footer_links + icon_list

## Relasjoner
- Bilde: fullbredde (hero/promo-banner)
- Bilde: 2-kolonne split tekst/media
- Ikon/illustrasjon over tittel på tjenestekort
- Bilde: bannerbilde over overskrift i promo
- Lenker: ikonkort med tittel + én linje (hele kortet er lenke)
- Lenker: hele kortet er klikkbart
- Lenker: seksjonen lukkes med «se alle / vis flere»
- Datoelementer: datoblokk + tittel + meta som listerader
- CTA: nøyaktig 1 per kort

## Uavklart
- Search input rendered blank in text extraction (likely JS) - hero-search CTA count inferred from heading only
- Meny overlay content (15 services + planer + organisasjon lists) appears in DOM text before hero; visual collapsed/expanded state not observed via fetch
- Service list duplicated in DOM (likely responsive variants) counted once in flow
- No CSS or screenshot inspected via web_fetch: 3-col/2-col layouts and spacing values inferred from heading/card grouping and DOM order not measured pixels
- Outdated-browser notice at very top treated as non-content banner and excluded from flow

## Komposisjon · 22. desember 2026

**Søk → tjenester → sesonginnhold**

[Bredt opptak](/screenshots/lillestrom-desktop.png) · Søk står alene i et mørkt felt. Tre spalter med ikoner og tekst på hvitt etterfølges av et foto og en tekst på lys bakgrunn.

[Mobil](/screenshots/lillestrom-mobile.png) · Fire tjenester vises før en knapp for alle. Ikon, tittel og forklaring følger hverandre. Sesongfotoet står over teksten.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
