---
title: Digdir
source_url: https://digdir.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/digdir-desktop.png
screenshot_mobile: /screenshots/digdir-mobile.png
---

## Flyt
header > hero-split > featured-promo > task-grid > news-grid > events-list > blog-grid > reports-list > footer

## Primitiver
- header layout=list density=8-topic-groups/2-controls spacing=medium
- hero-split layout=2-col-split density=H1+mission+intro/0-CTA spacing=generous
- featured-promo layout=2-col-split density=image+title+excerpt/1-CTA spacing=medium
- task-grid layout=3-col-card-grid density=6-cards/6-links spacing=medium
- news-grid layout=3-col-card-grid density=3-cards/2-section-CTAs spacing=medium
- events-list layout=list density=3-items/2-section-CTAs spacing=tight
- blog-grid layout=3-col-card-grid density=3-cards/1-section-CTA spacing=medium
- reports-list layout=list density=3-items/1-section-CTA spacing=medium
- footer layout=list density=3-groups/14-links spacing=medium

## Anatomi
- header icons=none ctas=2 note=logo-link+Search+Menu-controls
- hero icons=none ctas=0 note=H1-mission+H2-intro+header-illustration
- task-card icons=pos ctas=1 note=icon-above-title+1-sentence-description
- news-card icons=none ctas=1 note=16-9-image+date+title-link+excerpt
- event-item icons=none ctas=1 note=date-title-link+time/place/topic-meta
- blog-card icons=none ctas=1 note=image+date+comment-count+excerpt
- report-item icons=none ctas=1 note=text-only-title-link+excerpt-no-image-in-extraction
- footer icons=none ctas=14 note=3-grouped-link-lists+orgnr+social-text-links

## Anti-mønstre
- no-hero-search-observed search-is-header-control-only-not-hero-field
- no-mixed-feed-observed news/events/blog/reports-each-own-homogeneous-section
- no-second-hero-banner-observed single-featured-promo-between-hero-and-task-grid
- no-text-only-tasks-observed all-6-tasks-have-icon+title+description
- no-single-row-footer-observed footer-grouped-Direktoratet/Kontakt/Om-nettstedet

## Mapping
- hero-text+illustration -> hero_split + spacing_section
- 8-group Temaoversikt nav -> mega_menu/nav_topic_overview
- 6 icon task cards -> service_grid/task_grid/icon_list
- 3 news cards -> news_grid
- 3 dated events -> event_list
- 3 blog cards with comments -> blog_grid/editorial_grid
- 3 text reports -> report_list
- 3-group footer -> footer_columns

## Relasjoner
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- Ikon/illustrasjon over tittel på tjenestekort
- Lenker: ikonkort med tittel + én linje (hele kortet er lenke)
- Lenker: tekstliste med dato/meta (ingen bilde)
- Lenker: grupperte kolonner med gruppeoverskrifter
- CTA: nøyaktig 1 per kort
- CTA: på seksjonsnivå («se alle») i tillegg til kort

## Uavklart
- Initial https://digdir.no/ fetch redirected to https://www.digdir.no/; followed redirect, original URL itself returned no content.
- web_fetch strips CSS/visuals: column counts, spacing tiers, full-bleed/contained and icon position inferred from DOM order/grouping/counts, not pixel-observed.
- Header Sok/Meny and expanded Temaoversikt mega-menu appear in extracted DOM; collapsed/JS-rendered interactive states not observed.
- Cookie-consent banner appears first in extraction; visual overlay placement not observed and excluded from main FLOW.
- Footer social icons render as text links in extraction; icon treatment not verified.

## Komposisjon · 22. desember 2026

**Oppgaver → nyheter → arrangementer**

[Bredt opptak](/screenshots/digdir-desktop.png) · Tre gule oppgavekort og tre nyhetskort med foto deler spaltekanter. Datoene samles deretter i venstre kant av brede rader.

[Mobil](/screenshots/digdir-mobile.png) · Kortene blir én kolonne. Gult felt, foto og datoblokk skiller gruppene også når spaltene forsvinner.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
