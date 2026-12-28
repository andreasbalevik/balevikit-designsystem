---
title: Gjensidige
source_url: https://www.gjensidige.no/
screenshot_desktop: /screenshots/gjensidige-desktop.png
screenshot_mobile: /screenshots/gjensidige-mobile.png
archetype: ECOMMERCE
category: FORSIKRING (provisional)
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero_split > price_buy > perks_3col > trust_split > selfservice_list > product_teaser > pill_banner > advice_2col > footer

## Primitiver
- header layout=list density=segmentvelger+5nav+Søk/Handlekurv/Meld-skade/Logg-inn spacing=tight
- hero_split layout=2-col-split density=bilde+mørkeblå-tekst+julehilsen+0-cta spacing=medium
- price_buy layout=2-col density=heading+7produktpiller+samlet-tilbud+alle-link spacing=medium
- perks_3col desktop_columns=3 density=3kort/ikon+tittel+2-3-linjer spacing=medium
- trust_split layout=2-col-split density=bilde+heading+kundetest-tekst spacing=generous
- selfservice_list layout=2-col density=heading+5pil-rader spacing=medium
- product_teaser layout=2-col density=heading+3-linjer spacing=medium (inferred bildeplassering)
- pill_banner layout=pille density=illustrasjon+heading+3-linjer+pil spacing=generous
- advice_2col desktop_columns=2 density=2teasere/heading+3-linjer spacing=medium
- footer layout=list density=4link-kolonner+kontakt/sosiale+legal-rad spacing=tight

## Anatomi
- header icons=search/cart/lock ctas=2 note=Privat/Bedrift/Landbruk-segment + Meld-skade/Logg-inn alltid synlig
- hero-split icons=none ctas=0 note=menneskebilde + mørkeblå sesongtekst, ingen CTA — kjøp skjer under
- pill-group icons=none ctas=8 note=produktpiller (Bil/MC/Person/Hus/Innbo/Hund/Reise) + samlet-tilbud, hele kjøpsinngangen
- perk-card icons=above ctas=0 note=ikon+tittel+korttekst (Kundeutbytte/18%-rabatt/skadeoppgjør), ingen lenke
- trust-split icons=none ctas=0 note=portrett + «Fornøyde kunder år etter år» + testvinner-tekst
- selfservice-row icons=none ctas=5 note=«Kunde hos oss?» som pil-rader, hver rad én lenke
- pill-banner icons=none ctas=1 note=limegrønn pille, kalkulator-illustrasjon + Pensjonskalkulator + pil
- footer icons=phone/social ctas=0 note=Hva-trenger-du/Om-oss/Populære + tlf/sosiale, legal-rad nederst

## Anti-mønstre
- never pris på forsiden; alle priser ligger bak «Sjekk pris»-kalkulator, aldri åpen prisliste
- never hero-CTA; heroen er stemningssplit uten knapp, kjøp samles i pillegruppen under
- never produktkort-grid; immaterielle produkter velges via piller, ikke bilde+pris-kort
- never kampanjebanner-stabel; kun én mørk sesongsplit øverst (never-two på denne siden)
- never CTA i fordelsbokser; perk-kortene er rene tillitssignaler uten lenker

## Undersider (fra manifest)
- https://www.gjensidige.no/forsikring/bilforsikring — Bilforsikring: hero får lilla «Sjekk pris»-CTA (bryter frontens CTA-løse hero) + USP-bar + dekningstabell Pluss/Kasko/Delkasko/Ansvar + FAQ-akkordeon + mørk pille-CTA nederst
- https://www.gjensidige.no/forsikring/kjoretoy — Alle kjøretøy: ikke visuelt lest, forventet produktoversikt over bil-sidenes mønster
- https://www.gjensidige.no/forsikring/personforsikring — Personforsikring: ikke visuelt lest, forventet samme produktside-skjelett
- https://www.gjensidige.no/forsikring/reiseforsikring — Reiseforsikring: samme skjelett som bil (USP-bar + 2-kolonne dekningstabell Reise-Pluss/Reise + FAQ + pille-CTA), men legger til kryssalg-piller (Hus/Bolig/Innbo…) + artikkel-teasere nederst

## Relasjoner
- Bilde: mennesker i hero og tillitssplit (julepike, smilende kunde, fjellvandrer) — produktet er immaterielt, så ingen produktbilder
- Bilde: kun én illustrasjon på forsiden (pensjonskalkulator-pillen); resten er foto eller rent tekst/ikon
- Bilde: undersider bruker produktkontekst-foto i hero (bil, fjell) + lite produktfoto ellers
- Lenker: produktvalg som pille-knapper på front, dekningstabell-checkmarks på undersider, pil-rader for selvbetjening
- Lenker: footer grupperer etter behov (Hva trenger du / Om oss / Populære), ikke etter org-kart
- CTA: lilla «Sjekk pris»-CTA per underside-hero, gjentatt som mørk pille nederst; fronten har ingen hero-CTA
- CTA: nøyaktig 1 primær-CTA per underside-seksjon (tabell, pille-banner); FAQ og vilkår har ingen

## Uavklart
- Pris-kalkulator og kjøpsflyt bak «Sjekk pris» ikke klikkverifisert (tekstuthenting er ikke screenshot)
- Handlekurv/Min-side-innhold ikke analysert
- Samtykke-dialog ikke observert i opptakene
- kjoretoy- og personforsikring-sider kun i manifest, ikke visuelt lest
- Smart-forsikring-seksjonens eventuelle bildeplassering er inferred fra opptaket
- Kategori: FORSIKRING (provisional) — ingen låst verdi dekker forsikring: HANDEL_RETAIL selger fysiske varer med åpne priser, KOMMUNE_STAT er offentlig info/tjeneste, KONSULENT_B2B er B2B-rådgivning, REISELIV er destinasjon/opplevelse. Forsikring selger immateriell risiko med kalkulator-prising, dekningstabeller og vilkår — eget mønster, REISELIV-presedens for provisional
- Archetype: ECOMMERCE — nærmeste låste verdi fordi sidens kjerneflyt er transaksjonell (produkt → sjekk pris → kjøp-CTA per produkt, handlekurv i header); PUBLIC_INFO dekker kun guide/FAQ-delen
