---
title: FINN.no
source_url: https://www.finn.no/
screenshot_desktop: /screenshots/finn-desktop.png
screenshot_mobile: /screenshots/finn-mobile.png
archetype: ECOMMERCE
category: HANDEL_RETAIL
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero-search > market_grid > ads_grid > footer

## Primitiver
- header layout=list density=logo+For-bedrifter+varsler+Ny-annonse+Meldinger+Logg-inn spacing=tight
- hero-search layout=single-col-narrow density=search-field+Kart-link/0cta spacing=generous
- market_grid desktop_columns=7 density=14icon-tiles spacing=medium
- ads_grid desktop_columns=4 density=annonser-med-metadata spacing=medium
- footer layout=list density=grouped-link-cols+sosiale spacing=tight

## Anatomi
- header icons=none ctas=2 note=Ny-annonse+Logg-inn utility actions no search in header
- hero icons=none ctas=0 note=single search field+Kart link search IS the task entry
- market-tile icons=above ctas=1 note=icon tiles+market label whole tile is link
- ads-card icons=none ctas=1 note=image+title+price+place+favoritt card links to ad
- footer icons=none ctas=0 note=grouped link columns Vilkår/Om-FINN/Næring/Få-hjelp no CTA cluster

## Anti-mønstre
- never header search; the page IS search so hero-search replaces header search
- never pitch hero; hero is a question-less search field with 0 CTA
- never mixed ad types in one card; each ads-card carries one market with price+place
- never full-bleed banner at all (never-two on this page); rhythm comes from icon-grid vs ads-grid alternation
- never editorial section; Populære annonser fills the discovery job with no news grid

## Undersider (fra manifest)
- https://www.finn.no/bap/browse.html — Torget: filter + ads_grid repeats front card anatomy
- https://www.finn.no/job/browse.html — Jobb: same grid with position/company/place meta instead of price
- https://www.finn.no/reise/ — Reise: travel listings same card anatomy
- https://www.finn.no/realestate/browse.html — Eiendom: same grid with area/price meta

## Relasjoner
- Bilde: media øverst på kort (annonser) — bildet bærer gjenkjennelsen, pris+sted under
- Bilde: ingen fullbredde eller split på forsiden; tettheten kommer fra to grids på rad med ulik korttype
- Lenker: ikon-fliser der markedet er selvforklarende (Torget, Bil, Jobb, Eiendom), ingen beskrivelser
- Lenker: annonsekort med tittel+pris+sted; favoritt-hjerte er sekundærhandling, ikke egen CTA
- CTA: nøyaktig 1 per kort; hero har 0 CTA-er — søkefeltet er inngangen
- CTA: Ny annonse bor i header som verktøyhandling, ikke som hero-CTA

## Uavklart
- Samtykke avvist via «Tilpass eller avvis» + «Avvis alle» i CMP-iframe; ingen Godta-klikk (dialog er intermittent)
- Kart-visning og annonse-detalsider ikke analysert
- Varsler/Meldinger krever innlogging; innlogget tilstand ikke observert

## Komposisjon · 22. desember 2026

**Søk → markeder → annonser**

[Bredt opptak](/screenshots/finn-desktop.png) · Sju ikonvalg i bredden over fire annonsekolonner. Søkefelt og annonseoverskrift starter langs samme venstre kant. Pris eller stillingsinformasjon følger motivet.

[Mobil](/screenshots/finn-mobile.png) · To annonsekolonner under et bredere ikonfelt som fortsetter utenfor kanten. Et ekstra rødt felt ligger over søket.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
