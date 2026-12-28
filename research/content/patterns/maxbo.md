---
title: Maxbo
source_url: https://www.maxbo.no/
screenshot_desktop: /screenshots/maxbo-desktop.png
screenshot_mobile: /screenshots/maxbo-mobile.png
archetype: ECOMMERCE
category: HANDEL_RETAIL
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero > category_icons > season_split > product_grid > guide_grid > news > inspire_grid > footer

## Primitiver
- header layout=list density=logo+butikkvelger+søk-18000+Min-side/Kurv+kategorinav spacing=tight
- hero desktop_columns=4 density=4campaign-cards spacing=medium
- category_icons layout=list density=icon-tiles+labels spacing=medium
- season_split layout=2-col-split density=image+heading+1-cta spacing=generous
- product_grid desktop_columns=5 density=5cards/prices+rating spacing=medium
- guide_grid layout=3-col-card-grid density=3cards/1section-cta spacing=medium
- news desktop_columns=4 density=4cards spacing=medium
- inspire_grid desktop_columns=4 density=4cards spacing=medium
- footer layout=list density=grouped-link-cols spacing=tight

## Anatomi
- header icons=none ctas=2 note=search+Min-side+Kurv category nav with Kampanje/MaxBonus/Prismatch
- hero-card icons=none ctas=1 note=campaign image+heading+single CTA per card
- category-tile icons=above ctas=1 note=icon tiles+short label whole tile is link
- product-card icons=none ctas=1 note=image+name+price+rating card links to product
- guide-card icons=none ctas=1 note=image+title+excerpt+Les-mer
- news-card icons=none ctas=1 note=image+title+excerpt single CTA
- season-split icons=none ctas=1 note=seasonal image+heading+single product CTA
- footer icons=none ctas=0 note=grouped link columns no CTA cluster

## Anti-mønstre
- never single pitch hero; hero is a row of campaign cards with distinct-links
- never price hidden; every product card carries price+rating openly
- never guides mixed into product grid; project guides are their own homogeneous grid
- never two full-bleed banners; seasonal split appears once (never-two on this page)
- never generic unnamed close; footer is grouped links, no CTA banner

## Undersider (fra manifest)
- https://www.maxbo.no/kampanjer/ — Kampanje: campaign-card grid repeats front hero pattern
- https://www.maxbo.no/maxbonus/ — MaxBonus: loyalty explainer split + signup CTA, same split anatomy
- https://www.maxbo.no/alltid-lavpris/ — Alltid Lavpris: price-promise split + product grid
- https://www.maxbo.no/prismatch/ — Prismatch: guarantee explainer, single CTA, no new primitives

## Relasjoner
- Bilde: media øverst på kort (kampanje, produkt, guide, aktuelt) — samme retning per rad
- Bilde: 2-kolonne split tekst/media for sesong (snørydding) som rytmebryter mellom grids
- Bilde: ingen fullbredde-banner på forsiden; kampanjer er kort, ikke bannere
- Lenker: ikon-fliser for kategorier (Peisovn, Varmepumpe), bilde+pris for varer, bilde+tittel+utdrag for guider
- Lenker: guider gruppert som prosjekter (jul, kjøkken), ikke som datoliste
- CTA: nøyaktig 1 per kort; hero-raden har 4 sidestilte CTA-er med distinct-links, ingen dominant
- CTA: sesong-split har én produkt-CTA; ingen gjentatt hero-CTA nedover

## Uavklart
- Samtykke avvist via «Kun nødvendige» + «Oppdater samtykke»; ingen Godta-klikk
- Butikkvelger-innhold og Min-side/kasseflyt ikke analysert
- Karusell-/favoritt-JS synlig men ikke klikkverifisert

## Komposisjon · 22. desember 2026

**Kampanjefelt → kategoriikoner → sesongfelt**

[Bredt opptak](/screenshots/maxbo-desktop.png) · Bildekort i bredden følges av en grunn ikonrad og deretter én stor arbeidssituasjon med tekst ved siden av.

[Mobil](/screenshots/maxbo-mobile.png) · Sesongmotivet står over handlingen. Flere av de senere rutene mangler bilder.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
