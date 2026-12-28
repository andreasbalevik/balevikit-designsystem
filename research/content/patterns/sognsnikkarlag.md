---
title: Sogn Snikkarlag
source_url: https://sognsnikkarlag.no/
screenshot_desktop: /screenshots/sognsnikkarlag-desktop.png
screenshot_mobile: /screenshots/sognsnikkarlag-mobile.png
archetype: LOCAL_SERVICE
category: BYGG_HANDVERK
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero > intro_split+tilbudsskjema > usp_grid > prosjekt_split > tjeneste_grid > footer

## Primitiver
- header layout=list density=logo+6nav+1cta-knapp spacing=tight
- hero layout=fullbleed-foto density=headline+ingress+1-cta spacing=generous
- intro_split layout=2-col-split density=tekst+3kontaktkort+tilbudsskjema(5felt+samtykke+send) spacing=generous
- usp_grid desktop_columns=3 density=6kort/ikon+tittel+1-linje spacing=medium
- prosjekt_split layout=2-col-split density=bilde+eyebrow+tittel+avsnitt+1-cta spacing=medium
- tjeneste_grid desktop_columns=3 density=6kort/bilde+tittel+avsnitt spacing=medium
- footer layout=list density=logo+tagline+kontaktinfo+meny+sosiale spacing=tight

## Anatomi
- header icons=none ctas=1 note=fast nav + «Få eit uforpliktande tilbud»-knapp alltid synleg
- hero icons=none ctas=1 note=foto av takarbeid + «VELG KVALITET, VELG EIN MEISTER» + Kontakt-oss
- kontaktkort icons=phone ctas=0 note=Leikanger/Anders + Sogndal/Håvar + epost, namn+nummer som rein tekst
- tilbudsskjema icons=none ctas=1 note=Navn/Adresse/Telefon/Epost/Melding + samtykkekryss + Send, ligg i høgre kolonne på front
- usp-kort icons=above ctas=0 note=blått ikon + tittel + éi linje, ingen lenker (Bredt tjenestespekter, Sertifiserte ansatte, Lokalkunnskap, Fleksible tjenestar, Konkurransedyktige prisar, Kundeorientert tilnærming)
- prosjekt-split icons=none ctas=1 note=bilde venstre + «TIDLIGARE PROSJEKT» + TIDLEGARE-PROSJEKT-knapp
- tjenestekort icons=none ctas=0 note=bilde+tittel+avsnitt utan lenke på front (Snikkartjenestar, Nybygg og Tilbygg, Restaurering, Baderom, Betongarbeid, Taktekking)
- footer icons=social ctas=0 note=logo+tagline, kontaktinfo med begge telefonnummer, meny-kolonne

## Anti-mønstre
- never skjema gøymt på kontaktside; tilbudsskjema står innebygd i blått felt på forsida
- never anonyme kontaktpunkt; kvart kontor har namngjeven person + direkte mobilnummer
- never usp som reine påstandar utan handling; kvart område peikar mot tilbudsskjema like ved
- never prosjekt utan neste steg; prosjekt-split har alltid TIDLEGARE-PROSJEKT-knapp
- never generisk hero; hero sel meister-tittelen («Velg ein meister»), ikkje firmaet

## Undersider (fra manifest)
- https://sognsnikkarlag.no/tjenestar/ — Tjenestar: 6 tenester som 3-kolonne bildekort + «Er det nokon tjenestar du savnar?» + 4-stegs prosess (Kontakt Oss/Gratis Befaring/Tilbud & Avtale/Gjennomfaring) + KLAR-FERDIG-GÅ-split med skjema
- https://sognsnikkarlag.no/prosjekt/ — Prosjekt: prosjektliste med «Nylig!»-merke + stad (Sogndal/Leikanger) + punktliste per prosjekt, ingen nye primitiver
- https://sognsnikkarlag.no/galleri/ — Galleri: (tekst ikkje henta) bildegalleri som bevisbank
- https://sognsnikkarlag.no/om-oss/ — Om oss: tilsette-liste (2 byggmeistrar + 2 tømrarar + lærling) + filosofi + same usp-grid + Kontakt/Ring-CTA-par

## Relasjoner
- Bilde: fullbleed arbeidssituasjon i hero, deretter arbeidsfoto øvst på kvart teneste-/prosjektkort
- Bilde: split (intro, prosjekt, KLAR-FERDIG-GÅ) som rytmebrytar mellom kortgrids
- Lenker: nav er reine tekstlenker, kort på front er utan lenker — all konvertering går via skjema/telefon
- Lenker: kontaktkort viser nummer som rein tekst med namn, ikkje generisk sentralbord
- CTA: «Få eit uforpliktande tilbud» i header + skjema i blått felt + KLAR-FERDIG-GÅ — same tilbud tre gonger
- CTA: nøyaktig 1 per split (Kontakt oss / TIDLEGARE PROSJEKT); usp- og tjenestekort har null

## Uavklart
- Mobil rekkjefølgje: nedskalert opptak for grovt til å lese, stabling til éin kolonne er inferred
- Tenestebilde på front manglar (blanke ruter i desktop-opptak, truleg lazy-load) — lasta normalt på /tjenestar/
- Skjemavalidering og Send-flyten ikkje klikkverifisert; samtykkeavkryssing lest som tekst
- Galleri-sideinnhald ikkje henta som tekst
- Archetype: LOCAL_SERVICE — front sel tilbud/befaring med lokale kontaktpunkt (Leikanger/Sogndal, direkte mobil), ikkje generell publikumsinfo; PUBLIC_INFO avvist
