---
title: Lånekassen
source_url: https://lanekassen.no/nb-NO/#samtykke-banner
archetype: PUBLIC_INFO
category: KOMMUNE_STAT
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/lanekassen-desktop.png
screenshot_mobile: /screenshots/lanekassen-mobile.png
---

## Flyt
header > mega-nav > hero-split > quick-links > rate-widget > featured-guide > news-grid > footer

## Primitiver
- header layout=list density=logo+lang-switch+2-account-CTAs spacing=tight
- mega-nav layout=list density=30+ links 0 CTA spacing=medium
- hero-split layout=2-col-split density=2 image cards 2 CTA spacing=medium
- quick-links layout=3-col-card-grid density=3 heading+1-line cards 3 CTA spacing=medium
- rate-widget layout=single-col-narrow density=label+4,707%+sublabel 1 CTA spacing=medium
- featured-guide layout=2-col-split density=~45 words 2 CTA spacing=generous
- news-grid — kolonner uavklart. density=3 cards date+excerpt 4 CTA spacing=medium
- footer layout=list density=4 link groups 20+ links 0 CTA spacing=medium

## Anatomi
- header icons=none ctas=2 note=logo+Dine sider/Logg inn+language Bokmal/Nynorsk/English+Search/Menu
- mega-nav icons=none ctas=0 note=Norge/Norden/Utland/Gjeld og betaling grouped links
- hero-split icons=top ctas=2 note=2 image-led cards Stipend og lan / Gjeld og betaling under H1
- quick-links icons=none ctas=3 note=heading+1-sentence link cards Nar far du svar/omgjoring/nedbetalingsplan
- rate-widget icons=none ctas=1 note=Dagens rente er 4,707% Flytende nominell rente+Les mer
- featured-guide icons=none ctas=2 note=Veileder frister/H2 Du kan utsette regningen/H3 36 utsettelser+Pass pa dette bullet+CTA
- news-grid icons=top ctas=4 note=image+date+H2+excerpt x3 + Nyheter link
- footer icons=none ctas=0 note=4 groups Om L.aanekassen/Hjelp/Regler/Folg oss incl Endre samtykke JS link

## Anti-mønstre
- no marketing hero pitch/search before service entry - main opens H1 + 2 service cards
- no news before core service/guide tasks - Nyheter sits after hero/quick-links/rate/guide
- no repeated login/language/search CTAs in body - confined to header in fetched text
- no generic CTA cluster - CTAs are specific task links e.g. Les mer om renter/Sok om betalingsutsettelse

## Mapping
- 2 image-led service entry cards -> hero_service_split / service_grid
- 3 heading+1-line quick link cards -> quick_link_cards / info_card_grid
- interest-rate stat widget -> stat_widget / trust_bar
- featured deferral guide with mid CTA -> featured_guide / spacing_section
- 3 dated news cards with images -> news_grid
- geography-grouped mega-nav Norge/Norden/Utland+Gjeld -> mega_menu_grouped_nav
- footer 4 link groups incl consent-settings link -> footer_columns / link_group_list

## Relasjoner
- Bilde: media øverst på kort (nyheter/historier)
- Bilde: 2-kolonne split tekst/media
- Ikon/illustrasjon over tittel på tjenestekort
- Lenker: ikonkort med tittel + én linje (hele kortet er lenke)
- Lenker: hurtigkort (overskrift + 1 setning)
- Lenker: grupperte kolonner med gruppeoverskrifter
- Liste: punktmarkør per punkt (nummer/bullet)
- CTA: nøyaktig 1 per kort
- CTA: to publikums-CTAer i hero

## Uavklart
- #samtykke-banner consent banner not in fetched processed text; footer only shows JS link Endre samtykke (window.visSamtykkeBanner()) - banner content/JS-rendered part unobserved, not invented
- web_fetch visual layout not rendered: column counts/spacing/icons inferred from text grouping/DOM order in full 10461-char persisted fetch, not measured visually; images lacked alt text

## Komposisjon · 22. desember 2026

**Målgruppevalg → snarveier → ukjent midtparti**

[Bredt opptak](/screenshots/lanekassen-desktop.png) · To brede fotofelt med ulike farger er delvis synlige bak et samtykkevindu. Store tomme flater gjør resten usikkert.

[Mobil](/screenshots/lanekassen-mobile.png) · Dialogen dekker åpningen. Rekkefølge, balanse og rytme kan ikke vurderes sikkert i dette opptaket.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
