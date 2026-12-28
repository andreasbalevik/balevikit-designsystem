---
title: Arbeidstilsynet
source_url: https://www.arbeidstilsynet.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/arbeidstilsynet-desktop.png
screenshot_mobile: /screenshots/arbeidstilsynet-mobile.png
---

## Flyt
header > hero-title > most-visited-grid > contact-actions > events-grid > news-grid > reports-stats-split > campaign-split > footer

## Primitiver
- header layout=full-bleed density=logo+search+menu+language CTA=2 spacing=tight
- hero-title layout=single-col-narrow density=H1+chatbot-CTA ~5w spacing=generous
- most-visited-grid desktop_columns=4 density=8-cards ~8w+1CTA/card spacing=medium
- contact-actions layout=3-col-card-grid density=3-text-cards ~15w+1CTA/card spacing=medium
- events-grid layout=3-col-card-grid density=3-cards date/time/place+1-see-all-CTA spacing=medium
- news-grid layout=3-col-card-grid density=3-cards photo+title+~25w+date spacing=medium
- reports-stats-split layout=2-col-split density=2-panels ~15w+1CTA/panel spacing=generous
- campaign-split layout=2-col-split density=2-cards image+~25w+1CTA/card spacing=generous
- footer layout=list density=4-link-columns text-only spacing=medium

## Anatomi
- header_search icons=none ctas=1 note=search-and-menu-in-header-not-hero
- mega_menu icons=pos ctas=8 note=8-category-groups-with-4-5-links-each-closed-by-default
- chatbot_cta icons=none ctas=1 note=start-chat-button-directly-under-H1
- most_visited_card icons=pos ctas=1 note=illustration-above-title+one-line-description-whole-card-link
- event_card icons=none ctas=1 note=title+format+date/time/place-as-text-block
- news_card icons=pos ctas=1 note=photo-above-title+intro+date-below
- reports_panel icons=none ctas=1 note=heading+description+single-text-link
- campaign_card icons=pos ctas=1 note=image-illustration+heading+paragraph+button-link
- footer_link_col icons=pos ctas=4 note=social-icons-only-in-follow-us-column

## Anti-mønstre
- no-full-bleed-photo-hero-before-service-links title-and-chatbot-only
- service-grid-before-news utility-content-precedes-editorial-Aktuelt
- no-single-hero-CTA most-visited-grid-carries-navigation-instead
- no-marketing-banner-stack sections-alternate-grid-and-split-layouts

## Mapping
- most-visited-illustrated-cards -> service_grid spacing_section icon_card
- title-plus-chatbot-hero -> hero_search chatbot_cta
- events-date-time-cards -> event_grid list_item_meta
- news-photo-cards -> news_grid card_media_top
- reports-statistics-two-panel -> split_panels 2-col-split
- campaign-product-cards-with-button -> promo_split cta_button
- four-column-footer-link-lists -> footer_nav link_list spacing_section

## Relasjoner
- Bilde: fullbredde (hero/promo-banner)
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- Ikon/illustrasjon over tittel på tjenestekort
- Lenker: ikonkort med tittel + én linje (hele kortet er lenke)
- Lenker: hele kortet er klikkbart
- Lenker: seksjonen lukkes med «se alle / vis flere»
- Lenker: grupperte kolonner med gruppeoverskrifter
- CTA: nøyaktig 1 per kort
- CTA: hjelpeknapp rett under H1 (chatbot/KI)

## Uavklart
- Visual layout, colours, exact spacing, responsive breakpoints and column counts inferred from processed text order only; no screenshot inspected
- JS-rendered/interactive parts not verified in fetch: chatbot widget behaviour, search overlay, mega-menu expand/collapse, menu illustration
- Duplicate image/title links in extraction suggest whole-card links but visual affordance unconfirmed
- Exact density word counts approximate from extracted text

## Komposisjon · 22. desember 2026

**Mest besøkt → kontakt → arrangementer**

[Bredt opptak](/screenshots/arbeidstilsynet-desktop.png) · Åtte illustrerte valg i fire kolonner går over i tre blå kontaktfelt og tre hvite arrangementskort på gul flate. Kontakt, arrangementer og nyheter følger samme spalter med ulikt innhold.

[Mobil](/screenshots/arbeidstilsynet-mobile.png) · Temaene blir korte rader med pil. Kontaktfeltene ligger under hverandre og får tydelig mer plass før gruppen begynner.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
