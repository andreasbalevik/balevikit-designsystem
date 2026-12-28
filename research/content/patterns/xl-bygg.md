---
title: XL-BYGG
source_url: https://www.xl-bygg.no/
screenshot_desktop: /screenshots/xl-bygg-desktop.png
screenshot_mobile: /screenshots/xl-bygg-mobile.png
archetype: ECOMMERCE
category: HANDEL_RETAIL
analysed_at: 2026-12-22
confidence: medium
---

## Flyt
header > warehouse_strip > hero > category_icons > product_row > project_grid > service_cards > editorial_splits > brand_banner > service_banner > article_cards > service_banner > footer

## Primitiver
- header layout=list density=logo+søk+Velg-varehus+kurv/konto+kategorinav-9+Proff spacing=tight
- warehouse_strip layout=1-col-bar density=rød-info+postnr-søk spacing=tight
- hero layout=1+2-asymmetrisk density=stor-julegave+2-småkort spacing=medium
- category_icons desktop_columns=8 density=ikon-fliser+labels+Se-alle-lenke spacing=medium
- product_row desktop_columns=4 density=4kort/merke+pris-per-enhet+Legg-i-handlevogn spacing=medium
- project_grid layout=bento density=stor-Gulv+Vitrom+Maling-mørk spacing=medium
- service_cards desktop_columns=3 density=3beige-kort/pil-knapp spacing=medium
- editorial_split layout=2-col-split density=tekst+pil-knapp+foto spacing=generous
- brand_banner layout=1-col-bar density=beige-merketekst+Les-mer spacing=medium
- service_banner layout=1-col-bar density=beige-tittel+tekst+1-cta spacing=medium
- article_cards desktop_columns=3 density=3kort/pil-knapp spacing=medium
- footer layout=list density=logo+om-tekst+lenkekolonner+gull-linjal spacing=tight

## Anatomi
- header icons=none ctas=0 note=søkefelt+varehusvelger+kurv/konto, kategorinav med Kampanje/Gulv/Kjøkken/Råd-og-inspirasjon
- hero-main icons=none ctas=1 note=stort julebilde+hvit tittelplate+Les-mer, motiv inferred (gavebord+drill)
- hero-side icons=none ctas=1 note=bilde-øverst+tekst+pil-lenke per kort (julebelysning, vinterklargjøring)
- category-tile icons=above ctas=0 note=ikon-flis+kort etikett, Se-alle-produkter som tekstlenke
- product-card icons=none ctas=1 note=bilde+merke+navn+pris-per-enhet+svart-Legg-i-handlevogn+på-lager-i-N-varehus
- project-card icons=none ctas=1 note=foto med overlagt tekstblokk, Maling-kort er mørk uten foto
- service-card icons=none ctas=1 note=beige flate+tittel+tekst+sirkel-pil, ingen foto
- editorial-split icons=none ctas=1 note=vekslende tekst/foto-sider, sirkel-pil som eneste CTA
- banner icons=none ctas=1 note=beige fullbredde, én CTA (Les-mer/Bestill-her)
- footer icons=none ctas=0 note=svarte grupperte lenker (byggtjenester, Om-XL-BYGG), gull linjal-bunnlinje

## Anti-mønstre
- never kampanjerekke som Maxbo; hero er én stor sak + to små, ikke 4 like kort
- never pris skjult; hvert varekort viser pris per enhet + lagerstatus per varehus åpent
- never guider i produktgrid; artikler (kjøkken, folkehelse, Bygg-og-Bevar) er egen homogen rad
- never rød fullbleed-kampanje som Byggmakker/Monter; rødt er kun tynn varehus-stripe
- never hvit footer; svart chrome (header/footer) rammer inn siden

## Undersider (fra manifest)
- https://www.xl-bygg.no/cart — Handlekurv: tom-tilstand med handlevogn-ikon + veiledningstekst, ingen kryssalg
- https://www.xl-bygg.no/butikker — Finn varehus: søk+posisjon, butikkliste med åpningstid og Mer-info, kart med XL-markører til høyre
- https://www.xl-bygg.no/kampanje — Kampanje: tittel+tilpasset-lokalt-varehus, filter-sidefelt (Kategori/Merke), 3-kol produktgrid, Vis-flere+Til-toppen
- https://www.xl-bygg.no/category/gulv — Gulv: kategoritopp med beskrivelse+foto, samme filter+grid (5203 produkter), beige FAQ/SEO-panel + guidekort nederst

## Relasjoner
- Bilde: stort redaksjonelt motiv kun i hero og prosjekt-bento; servicekort og bannere er flate beige felt uten foto
- Bilde: mørkt Maling-kort som kontrast i bento-en, samme mørke ramme som header/footer
- Bilde: butikk/kampanje/gulv gjenbruker forsidenes produktkort-anatomi 1:1
- Lenker: kategorier som ikon-fliser, varer som bilde+pris-kort, artikler som bilde+tittel+pil — aldri datoliste
- Lenker: butikklisten skilles med navn+åpningstid+rød prikk, Mer-info som tekstlenke per rad
- CTA: nøyaktig 1 per kort/banner (svart knapp i varekor t, sirkel-pil i redaksjonelle kort, tekstknapp i bannere)
- CTA: beige service-bannere gjentas 3–4 ganger nedover (Klikk-&-Hent, Klappet-&-Klart, Bosch) — hyppigere enn Maxbos ene sesong-split
- Sammenligning: varehus-stripe + på-lager-i-N-varehus er XL-unikt mot maxbo/monter/byggmakker; ellers samme HANDEL_RETAIL-skjelett (ikonrad → prisåpent varegrid → egne guidekort)

## Uavklart
- Tekstuthenting blokkert (Vercel Security Checkpoint + 429 på front og kampanje); all struktur er fra opptak, fin tekst er inferred
- Samtykke/valgt varehus ikke observert; postnr-søk ikke betjent
- Legg-i-handlevogn, filter, Vis-flere og kart er synlige men ikke klikkverifisert
- Produktnavn/priser i små kort er uleselige på opptaket og ikke transkribert

## Komposisjon · 22. desember 2026

**Varehus-stripe → julehero → ikonrad → varer → bento → beige tjenestebånd**

[Bredt opptak](/screenshots/xl-bygg-desktop.png) · Svart topp og bunn rammer inn siden; rødt finnes kun som tynn stripe. Stor julegaveflate med to sidestilte småkort avløses av ikonrad, prisåpne varekort og et bento-felt før beige tjenestekort og bannere tar over rytmen.

[Mobil](/screenshots/xl-bygg-mobile.png) · Samme rekkefølge stablet i én kolonne; produktkortene går 2 i bredden, bento og splitter legger foto over tekst.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
