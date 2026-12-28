---
title: Fremtind
source_url: https://www.fremtind.no/
screenshot_desktop: /screenshots/fremtind-desktop.png
screenshot_mobile: /screenshots/fremtind-mobile.png
archetype: PUBLIC_INFO
category: FORSIKRING (provisional)
analysed_at: 2026-12-22
confidence: medium
---

## Flyt
header > meny_split > editorial_split > jobb_split+karusell > baerekraft_split > cta_split > aktuelt_cards > feedback > footer

## Primitiver
- header layout=list density=logo+Søk+Meny spacing=tight
- meny_split layout=2-col-split density=4drawer-links+hero-image spacing=medium (inferred: modal dekker deler)
- editorial_split layout=2-col-split density=heading+paragraph+1-link spacing=generous
- jobb_karusell layout=2-col-split density=text+image-pair+1/2-pager spacing=medium
- cta_split layout=2-col-split density=black-card+heading+1-cta+family-photo spacing=generous
- aktuelt_cards desktop_columns=2 density=2cards/image+title+excerpt spacing=medium
- feedback layout=list density=Ja/Nei+250-tegn+Send spacing=tight
- footer layout=list density=address+6links+LinkedIn/Instagram spacing=tight

## Anatomi
- header icons=search+menu ctas=0 note=Søk og Meny som drawer-triggere, ingen synlig Logg-inn
- drawer-link icons=none ctas=0 note=Forsikringene-dine+Meld-skade+Skadesakene-dine+Skjemaoppgaver hele raden er lenke (inferred)
- editorial-link icons=arrow ctas=1 note=Mer-om-oss / Se-hva-vi-tilbyr / Bærekraft-i-Fremtind pil-lenke under brødtekst
- cta-card icons=none ctas=1 note=svart kort Kjøp-forsikring peker ut til bank/forbund, ikke egen kasse
- aktuelt-card icons=none ctas=1 note=bilde+tittel+utdrag+Les-mer per kort
- feedback icons=radio ctas=1 note=Fant-du-det-du-lette-etter Ja/Nei + fritekst, besvares ikke
- footer icons=social ctas=0 note=eierlinje SpareBank-1/DNB/Eika + adresse/orgnr, ingen CTA-banne

## Anti-mønstre
- never produktkjøp på eget domene; salg peker alltid til bank/forbund
- never pris- eller produktgrid; ingen priser eller sammenligningstabell på front
- never ikonfliser for kategorier; forsikringstyper vises ikke som tiles på front
- never dominant hero-CTA; fronten har kun én kjøps-CTA (cta_split-kortet)
- never datoliste for aktuelt; to bildekort uten dato, ikke nyhetsliste

## Undersider (fra manifest)
- https://www.fremtind.no/forsikringene-dine — Forsikringene dine: heading + privat/bedrift lenkelister (bankrad med pil, SpareBank-1/DNB/Eika/LOfavør) + samme cta_split-kort; bryter frontens editorial-rytme med rene lenkelister
- https://www.fremtind.no/skjemaoppgaver — Skjemaoppgaver: heading + ingress + sidenavigasjon som lenkeliste (egenerklæring/helseerklæring/BankID-skjemaer); samme feedback+footer, ingen kort eller bilder i kropp

## Relasjoner
- Bilde: foto høyre/tekst venstre gjennomgående (hero, jobb, cta_split); aktuelt-kort har bilde øverst
- Bilde: svart CTA-kort + familiefoto som fast konverteringsmodul, gjenbrukt på underside
- Lenker: redaksjonelle pil-lenker under brødtekst; listelenker med pil høyre på undersider
- Lenker: footer er adresse+eier+seksjelinker+to sosiale ikoner, ingen CTA-klynge
- CTA: nøyaktig 1 kjøps-CTA på front (Kjøp forsikring); resten er les-mer/om-oss-piler
- CTA: tilbakemelding (Ja/Nei+Send) skiller innhold og footer på alle sider

## Uavklart
- Samtykke-modal avvist via «Nei takk»; hero-heading bak modal/meny ikke observert
- Karusell (1/2, Forrige/Neste bilde) synlig men ikke klikkverifisert
- Meld-skade- og skadesak-flyt ikke hentet, kun sett som menylenker
- Kategori: ingen låst verdi dekker forsikring; FORSIKRING foreslås som provisional etter REISELIV-presedens — lik gjensidige/if-forventning (bankdistribuert salg, skadeflyt, redaksjonell front), ulik HANDEL_RETAIL (ingen priser/kurv) og KOMMUNE_STAT (kommersiell avsender, eierlinje i footer)
- Archetype: PUBLIC_INFO — fronten er redaksjonell uten eget kjøp (salg peker til bank/forbund); ulik if/gjensidige som har egen Sjekk-pris/handlekurv-flyt (ECOMMERCE)
