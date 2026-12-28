---
title: Havila Voyages
source_url: https://www.havilavoyages.com/nb
screenshot_desktop: /screenshots/havila-voyages-desktop.png
screenshot_mobile: /screenshots/havila-voyages-mobile.png
archetype: ECOMMERCE
category: HANDEL_RETAIL
analysed_at: 2026-12-27
confidence: medium
---

Havila selger egne billetter og ferdige kystreiser med rutevalg, priser og inngang til bestilling. Fra forsiden kan leseren finne en bestemt avgang, sammenligne ferdige reiser eller hente inspirasjon til en tur.

## Flyt
header > hero > port-search > intro-benefits > current-offers > recommended-trips > onboard-guides > inspiration > christmas-dinner > newsletter > footer

## Primitiver
- header — logo, fem hovedvalg og søk/språk på bred skjerm. Logo, søk og menyknapp ved 390 px.
- hero layout=full-bleed — mørkt stemningsmotiv, overskrift, én kort setning og én lenke til nordlysartikkel. Stor første flate.
- port-search layout=form — Fra, Til, avreise og reisende. Søkeknapp og lenke til reiseoversikten. Havnefeltene side om side i begge bredder. Avreise under havnene på mobil.
- intro-benefits layout=4-col-icon-list — kort forklaring av forskjellen mellom strekning og rundreise. Fire fordeler med ikon og tekst. To kolonner på mobil.
- current-offers layout=4-col-card-grid visible_cards=3 — tre bildekort på fire beregnede kolonner ved 1440 px. Én kolonne på mobil. Tittel, kort utdrag og én lenke per kort.
- recommended-trips layout=4-col-card-grid visible_cards=3 — tre sammenlignbare reisekort på fire beregnede kolonner ved 1440 px. Én kolonne på mobil. Rute, lengde, havner, full pensjon, fra-pris og bestillingslenke. Egen lenke til oversikten.
- onboard-guides layout=4-col-card-grid — fire bildekort om selskapet og livet om bord. Én lenke per kort.
- inspiration layout=4-col-card-grid — fire bildekort om årstider, tilvalg, nordlys og midnattssol. Én lenke per kort.
- christmas-dinner layout=2-col-split — skipsfoto ved siden av to korte avsnitt på bred skjerm. Én handling for mer informasjon og bestilling.
- newsletter layout=2-col-split — kort tekst og samtykkenotat ved siden av foto på bred skjerm. Felt for e-post kom ikke med i opptaket.
- footer layout=4-col-links — kontakt, Om, Support og Følg oss. Én kolonne på mobil.

## Anatomi
- hero icons=none ctas=1 note=bakgrunnsmotiv+overskrift+ingress+lenke
- port-search — fire valg, bytteknapp mellom havnene og egne handlinger for å søke avganger eller se alle reiser. Reisende kan utvides.
- trip-card — foto, eventuelt merke, navn, rute, reiselengde, havner, pensjon, fra-pris med måned og prislenke. Samme nøkkeldata på forsiden og i oversikten.
- inspiration-card — foto med tittel og utdrag. Synlig «Les mer» med emnespesifikk lenketekst i HTML.

## Anti-mønstre og svakheter
- De tre tilbudskortene kommer før første anbefalte reise. Den øvre kanten av avgangsknappen lå ved y=1050 på 1440 × 900 og y=1008 på 390 × 844. Havnefeltene begynner rundt skjermkanten. Brukeren må rulle for å søke i begge størrelser. Toppen av siden prioriterer nordlysartikkelen. [Forside, mobil](/screenshots/havila-voyages-mobile.png)
- «Finn din nordlysreise» åpner en inspirasjonsartikkel. Artikkelen har en snarvei til reisevalgene, men første prislenke lå ved y=3365 på mobil uten bruk av snarveien. Lenketeksten gir grunn til å forvente å komme tettere på et reisevalg. [Nordlysartikkelen](https://www.havilavoyages.com/nb/inspirasjon/det-magiske-nordlyset)
- «Våre reiser» starter med de samme tre anbefalingene som forsiden. Gruppen har nyttig verdi for direkte besøkende. Fra «Se alle reiser» må besøkende forbi den samme gruppen eller bruke ankerlenkene for å komme til det utvidede utvalget. [Reiseoversikt, mobil](/screenshots/havila-voyages--reise--reiser-mobile.png)
- Ruteplanens anker for «Sørover» går til riktig overskrift og en tabell som starter i Kirkenes. Begge tabellene har likevel HTML-caption «Nordgående». Ved 390 px er sørgående tabell omtrent 395 px bred inne i en 350 px beholder. Deler av kolonnen «Opphold» er avskåret i mobilvisningen før horisontal rulling. [Sørover, mobil](/screenshots/havila-voyages--tilstand--ruteplan-sorover-mobile.png)
- Kontaktsiden viser en stor billedåpning og fire hjelpekort før kontaktinformasjonen, med ankerlenker for den som vil gå rett dit. Kontaktinformasjonen begynte ved y=1536 på bred skjerm og y=2638 på mobil. Etter avvist samtykke viste begge økter overskrift og reCAPTCHA-tekst ved kontaktskjemaet. Vi fant ingen synlige skjemafelt. Årsaken er ukjent. [Kontaktsiden, mobil](/screenshots/havila-voyages--nb--kontakt-oss-mobile.png)

## Undersider (fra manifest)
- [Tilbud](https://www.havilavoyages.com/nb/tilbud) — stor bildeåpning, deretter samme tre aktuelle kort som på forsiden, med datointervall på garantikortet. Avslutter med veier videre til temareiser og reiseoversikt.
- [Søk](https://www.havilavoyages.com/nb/sok) — overskrift og fokusert søkefelt uten bildeåpning. Samme header og footer. Opptaket viser tomt søk.
- [Kontakt oss](https://www.havilavoyages.com/nb/kontakt-oss) — bildeåpning, ankerlenker, hjelpekort, telefon og åpningstider, deretter skjemaområdet.
- [Om Havila](https://www.havilavoyages.com/nb/om-havila) — bildeåpning og ankere, fordeler, historiefortelling og lenker videre. Bildesplitter gir annen rytme enn reiseoversiktens kort.

## Brukerreiser

| Inngang og neste steg | Hva som følger med og hva leseren får |
|---|---|
| Forside → Bergen til Ålesund → Søk avganger | Begge havner, språk, antall reisende og datointervall ble sendt til bestillingsdomenet. En tilgangssperre kom opp ved begge bredder. Visning av resultater og videre valg er ukjent. [Mobilopptak](/screenshots/havila-voyages--tilstand--avganger-mobile.png) |
| Våre reiser → Rundreisen → Priser og booking | Lenken går til reisedetaljen med `month=2027-01`. På målet vises samme rute, reiselengde og pensjon, januar er valgt, og prisene deles på lugarkategori før bestillingsknappen. Direkte åpning uten månedsvalg viste desember 2026. [Detalj med valgt måned, mobil](/screenshots/havila-voyages--tilstand--rundreisen-pris-mobile.png) |
| Direkte til Havn-til-havn → Bestilling eller Ruteplan | Siden forklarer hva billetten dekker, tilvalg og frister. «Bestilling» peker til søket på samme side. Ruteplan er en egen side med retningsdelte tabeller. Den lar leseren slå opp tider uten først å velge reisedato. [Havn-til-havn, mobil](/screenshots/havila-voyages--reise--havn-til-havn-mobile.png) |
| Havn-til-havn → Rutekart → Bergen | Valget åpner en dialog med Bergen som overskrift, rutetider i begge retninger, neste havn og separate lenker til havnesiden og ruteplanen. Leseren får svaret på et oppslag uten å forlate kartet. [Valgt havn, mobil](/screenshots/havila-voyages--tilstand--kart-bergen-mobile.png) |
| Forsidens nordlyslenke → Nordlysartikkel → Nordlysreiser | Artikkelen beholder temaet. Den tilbyr nord- og sørgående reise med samme reisekort som oversikten, og tilfører råd om sesong og garanti. Nordlyslenken går til toppen av artikkelen. Ankeret går videre til kortene. [Nordlysartikkelen](https://www.havilavoyages.com/nb/inspirasjon/det-magiske-nordlyset) |

## Relasjoner
- Ett stort motiv setter tema for åpningen. Kortene har hvert sitt bilde, mens rute, lengde og pris gjør reisekortene sammenlignbare uten å tolke motivene.
- Like reisekort peker til ulike detaljer og kan bære en måned utover produktvalget. Ankerlenker på lange sider gir direkte inngang til et bestemt avsnitt. Seksjonslenken til «Våre reiser» gir en oversikt uten et forhåndsvalgt produkt.
- Formknappen ber om avganger for valgte havner. Den generelle oversikten lar brukeren se flere reiseformer. På reisedetaljen ligger prisvalg og videre bestilling sammen i åpningen.
- Havn-til-havn-skjemaet kan ligge først når havnene allerede er kjent. En reiseoversikt gir mer grunnlag når den reisende fortsatt skal velge strekning. Hvis leseren først trenger å forstå hva billetten omfatter, gir vilkårene på undersiden en egen begrunnelse for å komme før skjemaet.

## Komposisjon

Åpningen, bestillingsfeltet og de fire fordelene skifter fra stemning til handling og så til praktisk forklaring. Søk og fordeler ligger på samme lyseblå flate på begge bredder. Den delte flaten samler temaet, mens avstanden mellom søkeknapp og forklaring demper forbindelsen. Lenger ned kommer fire kortbaserte seksjoner etter hverandre. På bred skjerm markerer skiftende bakgrunn og tre eller fire fylte plasser skillet. På mobil beholder kortene rekkefølgen i én kolonne. Prøv en kort lenkerad for orientering tidlig og behold de fulle kortene der forskjellene mellom reisene trengs.

## Uavklart
- Opptakene er gjort i Chrome ved 1440 × 900 og 390 × 844 etter avvisning av samtykke. Flere bilder under første skjerm var i forhåndsvisningskvalitet i helsideopptakene. Det dokumenterer opptakstilstanden.
- Bestillingsdomenet viste en tilgangssperre i den automatiserte testen. Vi kan kontrollere parametrene som ble sendt, mens bekreftelse av valgt rute, endelig pris og bestilling gjenstår.
- Vi har ikke prøvd reise og kontakt med deltakere, sendt skjema eller testet skjermleser. Kartet er kontrollert med Bergen valgt. Tastaturnavigasjon, retur til kartet og resterende havner er uprøvd.
