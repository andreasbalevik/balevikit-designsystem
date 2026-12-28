---
title: Havforskningsinstituttet
source_url: https://www.hi.no/hi
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/hi-desktop.png
screenshot_mobile: /screenshots/hi-mobile.png
---

## Flyt
header > featured-articles > featured-articles-2 > events-list > latest-by-category > reports-list > service-links > about-institute > newsletter-subscribe > footer

## Primitiver
- header layout=list density=~7-top-nav-parents+search+English ctas=8 spacing=tight
- featured-articles layout=2-col-split density=3-cards-excerpt~20w-each ctas=3 spacing=medium
- featured-articles-2 layout=3-col-card-grid density=3-cards-kicker+title+date+excerpt~10w ctas=3 spacing=medium
- events-list layout=list density=2-items-date-time-place ctas=1-go-to-events spacing=tight
- latest-by-category layout=list density=3-groups-x6-items-title+date ctas=3-show-more+archive-link spacing=tight
- reports-list layout=list density=3-items-label+date+long-title ctas=1-go-to-reports spacing=tight
- service-links layout=2-col-split density=2-image-links-no-excerpt ctas=2 spacing=medium
- about-institute layout=single-col-narrow density=~40w-2-paragraphs ctas=1-heading-link spacing=generous
- newsletter-subscribe layout=single-col-narrow density=~12w-intro+email-field ctas=1-subscribe+4-social spacing=medium
- footer layout=list density=multi-column-nav+contact-block+legal-links ctas=many spacing=tight

## Anatomi
- header icons=pos ctas=8 note=logo-left hamburger+search-icon English-link skip-to-content-link
- article-featured-card icons=none ctas=1 note=image-top category|date excerpt title-as-link
- article-secondary-card icons=none ctas=1 note=image-top kicker-label title category|date short-excerpt
- event-item icons=none ctas=1 note=date-block day-month time place title-link
- latest-article-item icons=none ctas=1 note=optional-thumb title category|date no-excerpt-most
- report-item icons=none ctas=1 note=rapport-label date title-as-link
- service-link-card icons=none ctas=1 note=image+bold-label-only no-excerpt
- newsletter-form icons=none ctas=1 note=email-input subscribe social-icon-links x4
- footer icons=none ctas=many note=white-logo columns-mirror-top-nav contact+org-nr+legal

## Anti-mønstre
- no-marketing-hero before-content page goes header straight to featured articles
- no-single-primary-cta many equal-weight article/report links distributed by category
- no-pricing-or-product-card-grid services appear as nav text + 2 bottom image links
- no-trust-logo-strip-or-stat-counters credibility via dated news reports categories

## Mapping
- featured-articles -> news_grid article_card_grid spacing_section
- events-list -> event_list date_block
- latest-by-category -> categorized_article_list show_more_toggle archive_link
- reports-list -> report_list
- service-links -> service_grid_2col image_link_card
- about-institute -> about_section single_col_narrow
- newsletter-subscribe -> newsletter_cta subscribe_form social_icon_list
- footer-mega-nav -> footer_nav footer_grid contact_block

## Relasjoner
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- Bilde: kun bildelenke med fet lbl, ingen tekst
- Lenker: tekstliste med dato/meta (ingen bilde)
- Lenker: seksjonen lukkes med «se alle / vis flere»
- Lenker: grupperte kolonner med gruppeoverskrifter
- Datoelementer: datoblokk + tittel + meta som listerader
- CTA: nøyaktig 1 per kort

## Uavklart
- Fetch succeeded (200 OK, text extraction) but visual columns/spacing/full-bleed inferred from document order/grouping only - no rendered screenshot or CSS inspected, so layout/spacing values are medium confidence
- JS/interactive states not observed: main-nav dropdowns (javascript:void), search toggle, Vis flere/Vis færre expanders - content present statically, behaviour unverified
- Duplicate 'Abonner pa nyheter' heading in extracted text, likely responsive duplicate - unresolved whether one or two rendered blocks
- EDITORIAL is a secondary reading (homepage is news-heavy) but taxonomy locks categories only under PUBLIC_INFO/LOCAL_SERVICE/SAAS/ECOMMERCE; KOMMUNE_STAT chosen as institute/etat with org-nr, accessibility statement, skip-link, English version

## Komposisjon · 22. desember 2026

**Hovedsak → mindre saker → arrangementer**

[Bredt opptak](/screenshots/hi-desktop.png) · Ett stort kystmotiv og to mindre saker på høyre side etablerer prioritet. Under står tre mer likeverdige saker før datolisten.

[Mobil](/screenshots/hi-mobile.png) · Hovedmotivet ligger først. Sakene følger vertikalt før den mørke datolinjen.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
