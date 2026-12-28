---
title: Mattilsynet
source_url: https://www.mattilsynet.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/mattilsynet-desktop.png
screenshot_mobile: /screenshots/mattilsynet-mobile.png
---

## Flyt
header > hero-photo + alert-overlay > service-grid > quick-links > news-grid > footer-about-site > footer-about-authority

## Primitiver
- header layout=list density=9-top-links+language+search ctaspacing=medium
- cta-banner layout=single-col-narrow density=heading+~8-word-subtext+1-cta spacing=medium
- service-grid layout=3-col-card-grid density=6-topic-links-1to2-words-each ctaspacing=medium
- quick-links desktop_columns=4 density=4-links-Nyheter/Skjemaer/Regelverk/Tilbakekallinger spacing=tight
- news-grid layout=list density=Aktuelt-med-to-saker spacing=medium
- footer layout=list density=4-about-site-links+4-about-authority-links spacing=medium

## Anatomi
- header icons=none ctas=9 note=text-labels-Sok/Meny+English-link-in-extraction
- cta-banner icons=none ctas=1 note=Varsle-Mattilsynet-heading+short-subtext-whole-block-link
- service-grid icons=none ctas=6 note=topic-labels-only-Dyr/Mat/Fisk/Planter/Vann/Kosmetikk
- news-grid icons=none ctas=2 note=2-items-title-link+summary-2-items-heading+summary+button-link
- footer icons=none ctas=8 note=Om-nettstedet-4-links+Om-Mattilsynet-4-links+cookie-consent-text

## Anti-mønstre
- no-marketing-hero-copy-H1-is-only-Forside-before-Varsle-banner
- no-task-delay-task-topics-and-quick-links-precede-Aktuelt-news
- no-ecommerce-or-testimonial-or-pricing-sections-in-fetched-homepage
- no-single-cta-repetition-each-section-has-distinct-links

## Mapping
- Varsle-banner -> alert_cta_banner+spacing_section
- Hva-kan-vi-hjelpe-deg-med-6-topics -> service_grid/topic_grid
- Nyheter/Skjemaer/Regelverk/Tilbakekallinger -> utility_link_row/quick_links
- Aktuelt-4-items -> news_grid/current_card_grid
- expanded-topic-submenus -> mega_menu_navigation
- Om-nettstedet+Om-Mattilsynet-link-lists -> footer_link_columns

## Relasjoner
- Lenker: temetiketter uten tekst (1-2 ord)

## Uavklart
- Text extraction via web_fetch (200 OK, 92068 bytes) does not show visual column counts, icon positions, spacing, or full-bleed/image treatment - layout values for grids inferred from list/card structure only, spacing is estimated
- Header mega-menu appears expanded in extraction; collapsed/JS-rendered menu and search interaction state not observed
- Fetched content ended at footer Om Mattilsynet links (Varsle oss); any address, contact, social or legal footer below that was not in processed output

## Visuelt etterprøvd 2026-12-22
- Hero ER fullbredde-foto (sauer) med Varsle-kort som overlegg — ikke tekstbanner
- Emnekort HAR sirkulære ikoner foran etiketten; CTA-er er innrammede knapper

## Komposisjon · 22. desember 2026

**Foto med varsel → emner → snarveier**

[Bredt opptak](/screenshots/mattilsynet-desktop.png) · Et hvitt varselfelt ligger over høyre del av sauebildet. Seks emner står i tre kolonner før fire korte lenker uten kort.

[Mobil](/screenshots/mattilsynet-mobile.png) · Varselet ligger ved nedre bildekant. Emnene blir seks rader med ikon og kort navn. Snarveiene står enkeltvis.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
