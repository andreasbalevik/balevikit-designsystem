---
title: Fra produktvalg til riktig kontakt
---

**La detaljen forklare det valget leseren allerede har tatt. Gi kontakt den samme konteksten.** Vi bygger videre på [v6s studie av lenkeveier](https://github.com/andreasbalevik/hugo-design-patterns-research/blob/0764ae82591c2219a7c641d2aed45af145d42ad0/content/brukerreiser.md) og bruker de lokale kundebyggene til å prøve kombinasjoner på hele nettsteder. Pilotene inngår i v7-arbeidet som en egen prøve. Kilderegisteret teller fortsatt eksterne nettsteder.

## Jostedal Industrier

Oppgaven var å finne JI-5200 for generell kirurgi, sjekke det tekniske innholdet og klargjøre en førespurnad som navngir modellen. Dagens lokale bygg har en direkte vei fra kategorikortet på forsiden. Når besøkende følger hovedknappen i åpningen, kommer de først til en oversikt med de samme seks kategoriene. Begge veier ender på den generelle kontaktsiden.

| Utgave | Vei fra åpningen | Sidebytter | Ankersteg | Hva målet viser |
| --- | --- | ---: | ---: | --- |
| Eksisterende | Produktoversikt → Operasjonsbord → JI-5200 → Kontakt oss | 4 | 0 | Generell kontakt uten valgt modell |
| A | Produktgrupper på forsiden → Operasjonsbord → JI-5200 → Kontakt om JI-5200 | 3 | 1 | Modellnavn og lokal e-post med modellen i emnet |
| B | Samlet produktoversikt → JI-5200 → Kontakt om JI-5200 | 3 | 0 | Modellnavn og lokal e-post med modellen i emnet |

**Prøv B først for en teknisk katalog der leseren kjenner modellnavnet eller fagområdet.** På forsiden setter det samme produktbildet og den samme teksten virksomheten i kontekst. Katalogen grupperer modeller med korte forklaringer og ankerlenker. Detaljen beholder produktfoto, tekniske fakta og en direkte vei til tilbud. A gir en god inngang når leseren vil orientere seg visuelt før valg av kategori. Da gir bilde og beskrivelse en begrunnelse for å bruke kategorien som eget steg. [A, forside på mobil](/screenshots/v7-pilot/jostedal-a-heim-390.jpg) · [A, modellvalg](/screenshots/v7-pilot/jostedal-a-val-1440.jpg) · [B, samlet oversikt](/screenshots/v7-pilot/jostedal-b-val-1440.jpg)

Begge forsøk beholdt nettstedets nynorske og engelske innhold, produktadresser, detaljbilder og fargeprofil. B viser modellnavn og forklaringer i tekstlige rader. De seks kategorifotoene ligger i det lokale bildebiblioteket. Kontaktruten for JI-5200 viser modell-ID i overskriften, hele modellnavnet i introduksjonen og i e-postemnet. Samme kontaktadresse kan åpnes direkte. Vi prøvde også JI-135 i en annen kategori og den engelske JI-5200-reisen. [Detaljside på mobil](/screenshots/v7-pilot/jostedal-b-modell-390.jpg) · [Kontakt for JI-5200 på mobil](/screenshots/v7-pilot/jostedal-b-kontakt-390.jpg)

## Røyrvik Bygg og Betong

Overføringsoppgaven var å finne informasjon om betongarbeid i Sogn og riktig kontakt. I den lokale referansen peker Nybygg, Tilbygg og rehabilitering og Betongarbeid til den samme generelle tjenesteadressen. Utkastets faglenker peker til hvert sitt avsnitt. Betongavsnittet forklarer hva bedriften utfører, og har en navngitt kontaktinngang. Den viser hvilket fag henvendelsen gjelder og bedriftens telefonnummer. Vi prøvde også Nybygg og direkte inngang til både fag og kontakt. [Forside](/screenshots/v7-pilot/royrvik-heim-390.jpg) · [Tjenester](/screenshots/v7-pilot/royrvik-tenester-390.jpg) · [Kontakt om betongarbeid](/screenshots/v7-pilot/royrvik-kontakt-390.jpg)

**Velg et anker når hvert fag kan forklares kort og deler arbeidsmåte og kontakt.** En egen tjenesteside blir mer egnet når leseren trenger egne prosjekteksempler, krav, avgrensninger eller svar som hører til nettopp den tjenesten. Bruk samme kontaktkanal for flere fag når den faktisk er felles. La fagvalget være synlig på målet. Røyrvik-utkastet beholder telefon som kontaktåpning. Prøven stopper ved ringelenken.

## Beslutninger neste generering kan bruke

| Når oppgaven er å … | Bruk | Kontroller i bygget |
| --- | --- | --- |
| sammenligne utstyr med kjente navn og egenskaper | Grupperte rader (`lenkenett` og `oppgaver` med `rows`) til entydige detaljsider. Prøv bildekort (`valg`) hvis motivet hjelper med å skille alternativene. | Et kjent modellnavn kan åpnes fra oversikten. Detaljen tar med foto, egenskaper og en relevant vei videre også ved direkte inngang. |
| orientere seg blant noen få lokale tjenester | Åpne oppgaver eller korte rader fra forsiden, anker til hvert fag på tjenestesiden og en handling som navngir faget. | To forskjellige fag lander på forskjellige avsnitt. Hvert avsnitt tilfører arbeidsbeskrivelse og videre kontakt. |
| ta kontakt om et bestemt produkt eller fag | Navngitt handling ved beslutningen og et kontaktmål som kan åpnes direkte. Bruk samme navn i overskrift og eventuelt emne. | Følg lenken og åpne den direkte i ny økt. Modell eller fag er fortsatt synlig, og kontaktkanalen virker i forhåndsvisningen. |

Havila gir et sammenlignbart tilfelle for å bevare valgt måned mellom reisekort og detalj. Røyrvik viser samme forhold med et fag som skal følge lenken. De lokale [identitetsfunnene](/identitet/) og [observasjonene om sidetyper](/sidevariasjon/) hjelper med å holde profil og sidens egen oppgave fra hverandre i forsøket. [Havila-analysen](/patterns/havila-voyages/)

## Hva beviset dekker

Vi sammenlignet de lokale utkastene med eksisterende kundebygg, med Balevikit `77b7195` i pilotene. Alle 88 HTML-sider i hver Jostedal-variant og ni sider i Røyrvik passerte kontroll av overskrifter, ID-er og lokale lenker. Vi fulgte hovedveiene på 390, 895 og 1440 px, med tastatur ved 895 px. Utkastene ble også prøvd ved 320 px. Det primære kontaktmålet kom fram i alle tre utkast. Jostedal viste emnet i et lokalt e-postutkast. Røyrvik viste den bekreftede ringelenken.

De valgte katalog- og faggruppene beholder samme flate fordi de besvarer parallelle valg. Skille kommer fra overskrift, innhold og avstand. I B peker både toppmenyens produktknapp og åpningen til katalogen, slik de også gjør i den eksisterende utgaven. Målingen teller navigasjonssteg langs de valgte veiene. En sammenligning med deltakere og en uavhengig generering gjenstår før vi kan si noe om oppgavesuksess eller om oppskriften overføres på egen hånd.

## Prøven som gjenstår

- **Bevart valg.** Bruk Jostedal-pilotene til å kontrollere at JI-5200 kan kjennes igjen på detaljen og i e-postutkastet, fra begge innganger. Hold kundenes innhold og profil fast. Prøv også generell kontakt fra menyen. Den skal fungere for en besøkende som ikke har valgt modell. Dette er en funksjonell kontroll av P8.
- **Synlig oppgaveskifte.** Velg én overgang fra sammenligning til neste handling. Lag to utgaver av den samme hele siden med identiske fakta, motiv og lenkemål. Endre bare én avstand, gruppering eller fargebruk. Be lesere finne neste steg uten hjelp, ved ankomst både fra forsiden og direkte. Registrer neste valg, feilvalg og hva de trodde skulle skje. Avtal på forhånd hva som teller som en forbedring, og kontroller at det fortsatt er lett å sammenligne alternativene. Dette prøver effekten av P5.
- **Overføring.** Gi prinsippet og kontrollspørsmålene til en ny generering for en virksomhet som ikke ble brukt til å formulere dem. Gi agenten kundens faktagrunnlag og temaets komponentkatalog. Vurder hele nettstedet mot oppgaven, med den samme kontrollen av inngang, oppgaveskifte og mål. Bruk pilotene som dokumentasjon i research, slik at agenten kan utlede komposisjonen fra den nye briefen.
