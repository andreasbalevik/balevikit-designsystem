---
title: Apotek 1
source_url: https://www.apotek1.no/
screenshot_desktop: /screenshots/apotek1-desktop.png
screenshot_mobile: /screenshots/apotek1-mobile.png
archetype: ECOMMERCE
category: HANDEL_RETAIL
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero > offer_carousel > category_icons > favorites_carousel > news > member_split > app_split > season_info > guide_grid > promo_split > footer

## Primitiver
- header layout=list density=logo+søk+Resept/Chat/Profil/Kurv+kategorinav spacing=tight
- hero layout=full-bleed density=campaign-image+heading+1-cta spacing=generous
- offer_carousel desktop_columns=5 density=5cards/prices spacing=medium
- category_icons layout=list density=icon-tiles+labels spacing=medium
- favorites_carousel desktop_columns=5 density=5cards/prices+rating spacing=medium
- news layout=3-col-card-grid density=3cards/1section-cta spacing=medium
- member_split layout=2-col-split density=image+heading+1-cta spacing=generous
- app_split layout=2-col-split density=image+heading+1-cta spacing=generous
- guide_grid layout=3-col-card-grid density=3cards/1section-cta spacing=medium
- promo_split layout=2-col-split density=product-image+heading+1-cta spacing=generous
- footer layout=list density=grouped-link-cols+payment-icons spacing=tight

## Anatomi
- header icons=none ctas=4 note=search+Resept+Chat+Profil+Kurv category nav below
- hero icons=none ctas=1 note=campaign image+heading+single CTA
- product-card icons=none ctas=1 note=image+name+price+rating card links to product
- category-tile icons=above ctas=1 note=icon tiles+short label whole tile is link
- news-card icons=none ctas=1 note=image+title+excerpt+Les-mer
- member-split icons=none ctas=1 note=image+heading+single CTA
- promo-split icons=none ctas=1 note=product image+heading+single CTA
- footer icons=none ctas=0 note=grouped link columns+payment icons no CTA cluster

## Anti-mønstre
- never price hidden; every product card carries price+rating openly
- never CTA cluster in hero; single campaign CTA only
- never mixed inspiration and product cards in same grid; guides and products stay separate
- never two full-bleed banners; campaign hero appears once, promos are 2-col splits
- never editorial before offers; offer carousel precedes advice content

## Undersider (fra manifest)
- https://www.apotek1.no/tilbud — Se alle tilbud: same product-card grid repeats, no new primitives
- https://www.apotek1.no/produktkategorier/munnhelse — category page: filter + product grid, advice cards absent
- https://www.apotek1.no/varemerker/eucerin-175004--101 — brand page: brand hero + product grid, same card anatomy
- https://www.apotek1.no/varemerker/metode — brand page: same pattern as Eucerin, campaign badge varies

## Relasjoner
- Bilde: media øverst på kort (produkt, råd, guide) — samme retning/beskjæring per rad
- Bilde: fullbredde kun i hero/promo; maks ett per side
- Bilde: 2-kolonne split tekst/media som rytmebryter mellom grids (medlem, app, promo)
- Lenker: ikon-fliser der etiketten er selvforklarende (kategorier), bilde+tittel+pris der varen skal selges
- Lenker: én «se alle»-lenke per seksjon i tillegg til kortlenker
- CTA: nøyaktig 1 per kort; kortets tittel/bilde er lenken
- CTA: hero har maks 1 CTA; ingen gjentatt hero-CTA nedover siden

## Uavklart
- Pris-/tilbudstekster lest fra skjermbilde; eksakte ordtellinger per kort er anslag
- Søk- og kasseflyt (Resept, Kurv, checkout) ikke analysert — kun forside + 4 undersider observert
- JS-tilstander (karusellpiler, favoritt-hjerter) synlige men ikke klikkverifisert

## Komposisjon · 22. desember 2026

**Kampanje → tilbud → kategorier**

[Bredt opptak](/screenshots/apotek1-desktop.png) · En bred sesongflate leder til mindre varebilder og deretter runde kategoriikoner. Feltene beholder felles ytterkanter.

[Mobil](/screenshots/apotek1-mobile.png) · Smalere utsnitt viser færre valg samtidig. Flere produktbilder lenger ned mangler.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
