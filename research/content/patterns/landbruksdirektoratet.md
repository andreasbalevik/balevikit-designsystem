---
title: Landbruksdirektoratet
source_url: https://www.landbruksdirektoratet.no/nb/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/landbruksdirektoratet-desktop.png
screenshot_mobile: /screenshots/landbruksdirektoratet-mobile.png
---

## Flyt
header > sector-grid > featured-cards > quick-links > deadlines > aktuelt > statistics-facts > about-jobs > footer

## Primitiver
- header layout=list density=logo+2 tabs+Språk/Søk/Meny spacing=medium
- sector-grid desktop_columns=4 density=8 icon tiles x1-2w spacing=medium
- featured-cards desktop_columns=4 density=8 cards x~15w headline+dek spacing=medium
- quick-links layout=list density=8 links+Alle ordninger spacing=tight
- deadlines layout=list density=3 date+label+title spacing=medium
- aktuelt layout=2-col-split density=foto+lenker spacing=medium
- statistics-facts layout=list density=6 fact bullets+1 CTA spacing=tight
- about-jobs layout=2-col-split density=2 blocks x~30w+Les mer spacing=medium
- footer layout=list density=3 link cols 5+6+2 spacing=medium

## Anatomi
- header icons=none ctas=2 note=audience tabs Landbruket/Forvaltningen + language/search/menu
- sector_grid icons=above ctas=8 note=icon+label Jordbruk Skogbruk Reindrift Industri Miljø Eiendom Prosjektmidler Jakt
- featured_cards icons=none ctas=8 note=headline+short dek conference/survey/news/hearing cards
- quick_links icons=none ctas=9 note=Ofte besøkte ordninger text-link list
- deadlines icons=none ctas=4 note=Kommende frister date+frist-type+title x3
- aktuelt icons=none ctas=3 note=Nyheter/Kunngjøringer/Rapporter columns x3 headlines each
- statistics_facts icons=none ctas=1 note=Visste du at? numbered facts list
- about_jobs icons=none ctas=2 note=Vårt samfunnsoppdrag + Jobbe hos oss short text + Les mer
- footer icons=none ctas=13 note=Direktoratet/Snarveier/Nyttige lenker + copyright

## Anti-mønstre
- Vinterfoto før sektorvalgene på bred skjerm. Søk i toppfeltet.
- no single dominant marketing CTA; equal-weight link lists and deadline blocks instead
- no prose intro; facts as stat list and about as short paragraph + Les mer
- deadlines not buried in footer; placed mid-page before Aktuelt

## Mapping
- sector icon tiles -> sector_grid / icon_card_grid tokens spacing_section
- audience tabs Landbruket/Forvaltningen -> audience_tabs + header_search_panel
- featured headline+dek cards -> featured_card / news_grid
- Ofte besøkte ordninger list -> quick_links_list / link_list
- Kommende frister date blocks -> deadline_list / date_badge
- Aktuelt Nyheter/Kunngjøringer/Rapporter -> three_col_link_columns
- Visste du at? facts -> fact_list / stat_list
- samfunnsoppdrag+Jobbe hos oss -> two_col_split_text_cta
- footer 3 link columns -> footer_link_columns

## Relasjoner
- Bilde: 2-kolonne split tekst/media
- Ikon/illustrasjon over tittel på tjenestekort
- Lenker: temetiketter uten tekst (1-2 ord)
- Lenker: grupperte kolonner med gruppeoverskrifter
- Datoelementer: datoblokk + tittel + meta som listerader
- Liste: punktmarkør per punkt (nummer/bullet)
- CTA: nøyaktig 1 per kort

## Uavklart
- Text-only web_fetch (200 OK, 10486 chars processed): visual CSS, exact grid column counts, and spacing values inferred from DOM order/content density, not screenshot-verified
- JS-rendered/interactive parts not visually confirmed: mega-menu, search panel, language panel, featured-card carousel behaviour, KI/AI-search widget after footer
- Sector tiles appear twice in fetched DOM (likely responsive variants); counted as 8 unique sectors once

## Komposisjon · 22. desember 2026

**Sektorvalg → framhevede tekster → ofte brukte lenker og frister**

[Bredt opptak](/screenshots/landbruksdirektoratet-desktop.png) · Fire ikonkolonner over en grønn tekstgruppe går over i to ulikt brede lister. Frister og ofte brukte lenker står ved siden av hverandre.

[Mobil](/screenshots/landbruksdirektoratet-mobile.png) · Ikonene står ved siden av etikettene. De to listene følger etter hverandre. Snømotivet fra bred åpning er ikke synlig øverst.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
