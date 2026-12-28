---
title: Enova
source_url: https://enova.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/enova-desktop.png
screenshot_mobile: /screenshots/enova-mobile.png
---

## Flyt
header > hero > popular-measures > advice-split > stats-bar > knowledge-links > stories-grid > footer

## Primitiver
- header layout=list density=~10w/5cta spacing=tight
- hero layout=full-bleed density=~12w/2cta spacing=generous
- popular-measures layout=3-col-card-grid density=~12w/1cta-per-card spacing=medium
- advice-split layout=2-col-split density=~25w/1cta spacing=medium
- stats-bar layout=list density=~8w/0cta spacing=medium
- knowledge-links layout=list density=~15w/5cta spacing=medium
- stories-grid layout=3-col-card-grid density=~30w/1cta-per-card spacing=medium
- footer layout=list density=~30w/6cta spacing=tight

## Anatomi
- header icons=none ctas=5 note=text-nav Forbruker Bedrift Kunnskap Om-Enova Logg-inn
- hero icons=none ctas=2 note=H1 subhead image Powerhouse dual audience CTAs
- measure_card icons=none ctas=1 note=title-link short-desc price-line Opptil-X
- advice_banner icons=none ctas=1 note=image plus heading desc Se-radene
- stats icons=none ctas=0 note=4 number-label-unit blocks no prose CTA
- knowledge_links icons=none ctas=5 note=heading desc CTA plus 4 report/tool links
- story_card icons=none ctas=1 note=image eyebrow title excerpt link
- footer icons=pos ctas=6 note=address Snarveier-list social-icons-before-label

## Anti-mønstre
- only-one-dual-CTA-hero-not-repeated-down-page
- never-mixed-audience-cards-without-Forbruker-Bedrift-toggle
- never-prose-paragraph-stats-numbers-only
- never-service-cards-without-uniform-price-line

## Mapping
- dual-audience-hero -> hero_split_audience
- popular-measures-6-cards -> service_grid
- advice-image-text -> split_promo spacing_section
- 4-stat-row -> stats_bar trust_bar
- knowledge-report-links -> quick_links link_list
- 3-story-cards -> story_grid news_grid
- footer-shortcuts-social -> footer_links icon_list

## Relasjoner
- Bilde: fullbredde (hero/promo-banner)
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- CTA: nøyaktig 1 per kort
- CTA: to publikums-CTAer i hero

## Uavklart
- Visual spacing, exact column counts, and hero image position inferred from text/DOM grouping in fetch, not rendered screenshot
- Bedrift tab content under Forbruker/Bedrift toggle not fetched, only Forbruker cards observed
- Card icons, responsive breakpoints, and JS-rendered/interactive states not visible in web_fetch text extraction
- Extractor placed footer content before hero; footer-last flow inferred from conventional section content, treat final order as medium confidence
- Fetch processed output ends at third story card; any sections after stories-grid beyond footer not observed

## Komposisjon · 22. desember 2026

**Introduksjon → støttetiltak → råd**

[Bredt opptak](/screenshots/enova-desktop.png) · Et stort foto til høyre går over i to rader med lette tekstvalg. Et nytt foto til høyre gjenopptar aksen ved neste tema.

[Mobil](/screenshots/enova-mobile.png) · Tekst står over hovedmotivet. Tiltak står under hverandre. Enkelte senere bilder er uskarpe og en stor flate er tom.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
