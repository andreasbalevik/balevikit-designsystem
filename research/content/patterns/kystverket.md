---
title: Kystverket
source_url: https://www.kystverket.no/
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/kystverket-desktop.png
screenshot_mobile: /screenshots/kystverket-mobile.png
---

## Flyt
header > hero-search > news-grid > service-tabs > service-grid > cta-banner > status-grid > newsletter > featured-link > expansion-grid > alert-list > culture-grid > footer

## Primitiver
- header layout=list density=8-alert-links+2cta+11-nav spacing=medium
- hero-search layout=single-col-narrow density=~30w+1search spacing=generous
- news-grid — kolonner uavklart. density=7cards~45w-each spacing=medium
- service-grid layout=3-col-card-grid density=8cards-per-tab~10w-each+1cta spacing=medium
- cta-banner layout=2-col-split density=~10w+4links spacing=generous
- status-grid — kolonner uavklart. density=10cards~35w-each spacing=medium
- newsletter layout=single-col-narrow density=5w+1cta spacing=tight
- expansion-grid — kolonner uavklart. density=5cards~40w-each spacing=medium
- alert-list layout=list density=7links spacing=medium
- culture-grid — kolonner uavklart. density=5cards~30w-each spacing=medium
- footer layout=2-col-split density=contact+~15links spacing=generous

## Anatomi
- header-alert-menu icons=none ctas=8 note=Varsle dropdown repeated desktop/mobile
- hero-search icons=none ctas=1 note=welcome heading plus search plus KI-helper text
- news-card icons=top ctas=1 note=image-1600-featured-or-400-thumb title excerpt
- service-card icons=top ctas=1 note=svg-icon title linked 1-line description
- service-tabs icons=none ctas=5 note=5 categories Populaere-tjenester farer nav sjotransport fritidsbat
- kystdatahuset-promo icons=none ctas=4 note=video-block heading 4 outbound links
- newsletter-block icons=left ctas=1 note=newsletter icon heading form-not-captured
- footer-contact icons=none ctas=5 note=vertical-logo address phone orgnr socials-5

## Anti-mønstre
- never-alert-links-only-in-footer-repeated-in-header-and-midpage
- never-services-before-hero-search-and-news-on-hompage
- never-service-card-without-icon-title-and-short-description
- never-grid-card-without-image-title-excerpt-pattern
- never-two-full-bleed-banners-in-a-row-news-and-services-separate-promokit
- never-marketing-pricing-or-product-conversion-blocks-observed

## Mapping
- hero-search -> hero_search + search_input + helper_text
- tabbed-service-cards -> service_tabs + service_grid + service_card_icon_top
- featured-plus-thumb-news -> news_grid_featured_first + card_image_title_excerpt
- alert-link-list -> alert_menu + icon_list + link_list
- kystdatahuset-video-promo -> promo_split_video + cta_link_list
- newsletter-single-line -> newsletter_block + spacing_section
- footer-contact-social -> footer_columns + contact_block + social_list

## Relasjoner
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- Bilde: featured først (1 stor + små)
- Ikon/illustrasjon over tittel på tjenestekort
- Lenker: ikonkort med tittel + én linje (hele kortet er lenke)
- Lenker: faneinndelt tjenestegrid
- Lenker: grupperte kolonner med gruppeoverskrifter
- CTA: nøyaktig 1 per kort
- CTA: hjelpeknapp rett under H1 (chatbot/KI)

## Uavklart
- web_fetch returned processed Markdown, not CSS/rendered layout: exact column counts, pixel spacing, alignment and icon positions inferred from grouping/image sizes (1600x900 featured vs 400x275 thumbs), not visually verified
- JS-rendered parts not captured: search behaviour, service tab active panel (Markdown repeats all tab panels twice), newsletter form input/button, video playback (only fallback text 'Nettleseren din stotter ikke videoavspilling')
- Header alert menu and Selvbetjening/Siste Nytt duplicated in fetched text, presumably desktop/mobile variants; visible single instance counts uncertain

## Komposisjon · 22. desember 2026

**Søk → nyheter → tjenester**

[Bredt opptak](/screenshots/kystverket-desktop.png) · Ett stort bilde står ved siden av flere små tekstfelt. Tjenestegruppen under bruker ikon og tekst uten store bilder. Lyse flater går igjen lenger ned.

[Mobil](/screenshots/kystverket-mobile.png) · Hovedbildet ligger over de mindre sakene. Flere av tekstfeltene blir stående i en lang serie.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
