---
title: Fra første valg til riktig sted
---

**Sjekk hva som møter leseren etter et klikk.** Fra Mekonomens side om EU-kontroll åpnet «Bestill time» en side som navnga kontrollen. Fra Kinsarvik Camping åpnet den generelle bestillingslenken et utvalg med flere campingplasser. Et tydelig valg på én side kan kreve et nytt valg på neste.

## Hva v6 bygger på

Vi fulgte [30 lenker på 15 nettsteder](../brukerreiser/) og åpnet de 15 sluttmålene direkte på mobilbredde og bred skjerm. Dette er en egen studie. De 23 forsideanalysene og de 32 tidligere undersøkte undersidene har andre måleenheter og inngår i egne tellinger. Ingen av undersøkelsene måler hvor mange kunder som lykkes.

1. [Informasjonsarkitektur](../informasjonsarkitektur/) hjelper deg å velge mellom lenke til et avsnitt, egen side og oversikt.
2. [Sidekomposisjon](../sidekomposisjon/) tar utgangspunkt i leseren som kommer rett fra søk.
3. [Visuell identitet](../visuell-identitet/) viser hvordan navn og kjennetegn kan følge leseren.
4. [Komposisjonsvalg](../komposisjonsvalg/) beskriver hvordan vi kan prøve flere løsninger på samme oppgave.

## Tre selvstendige forsøk med Designsystemet

Tre separate kjøringer med GPT-6 Luna på maksimal resonnering fikk forskjellige oppgaver, tilgang til kildene og samme Hugo-tema. De valgte innhold og struktur innenfor Digdirs designsystem. For bil og camping ble behovet for en selvstendig underside presisert underveis. Eksemplene er veiledere med lenker videre til de faktiske leverandørene.

| Oppgave | Intern vei vi prøvde med tastatur | Første utkast |
| --- | --- | --- |
| Finne EU-kontroll og forstå oppfølging | Forside til etterkontroll | Tekståpning med fristsøk og bestilling |
| Velge overnatting | Forside til hytte og leilighet | Tekståpning med lenker til valg og eksempler |
| Vurdere en leverandør | Forside til Sikt-prosjektet | Tekståpning med lenker til prosjekter og guide |

**Alle tre valgte samme type hero.** Oppgavene ga ulike veier videre, men full frihet i instruksene ga ikke automatisk ulike åpninger. I fagpiloten prøvde vi derfor å vise prosjektene rett under introduksjonen. Vi fjernet også en gjentatt forklaring og erstattet kortene med en liste. Målingen gjelder hele endringen.

| Bredde i CSS-piksler | Første prosjektlenke før | Etter |
| --- | ---: | ---: |
| 390 | 1593 | 740 |
| 895 | 1102 | 561 |
| 1280 | 1210 | 637 |

Tallene er avstanden fra toppen av vinduet til lenkens øvre kant ved innlasting. På 900 pikslers høyde kom lenken innenfor første skjerm ved alle tre bredder. Vi har ikke målt om leserne finner riktig prosjekt raskere.

[Eksemplene og testene](https://github.com/andreasbalevik/balevikit-designsystem/pull/2) dekker 14 sider, tre bredder og tre veier med tastatur. Vi rettet også interne lenker som gikk til eksempeldomenet. Kontrollene gjelder de ferdige pilotene. De er ikke en blindtest mot v5.

## Hva endret vi i åpningene?

I første utkast brukte alle tre tekst med knapper. Også innhold som kunne stått i åpningen, lå lenger ned. Etter gjennomgangen beholdt vi Digdirs designsystem og lot selve valget få plass først.

- **Bil.** Fristsøk står ved siden av lenker til bestilling, forberedelser og oppfølging. Besøkende som har fått merknader kan gå rett til spørsmålet sitt.
- **Camping.** Et illustrasjonsfoto fra temaet rammer inn valget mellom camping, hytte og glamping. På mobil flyttes bildet over lenkene. Det viser ingen bestemt campingplass.
- **Fag.** Den korte innledningen etterfølges av arbeidseksemplene. Det første prosjektet er tilgjengelig uten en egen knapp som flytter leseren til listen.

| Lenke i hovedinnholdet | Før ved 390 px | Etter ved 390 px | Etter ved 895 px | Etter ved 1280 px |
| --- | ---: | ---: | ---: | ---: |
| Etterkontroll | 3088 | 606 | 512 | 349 |
| Hytte og leilighet | 1081 | 552 | 552 | 460 |
| Sikt-prosjektet | 1593 | 740 | 561 | 637 |

Tallene viser vertikal plassering i CSS-piksler. Målet var første lenke til samme adresse i hovedinnholdet, uavhengig av toppmenyen. Lenketekst og innhold rundt valgene ble også endret. For bil og camping brukte vi versjonen rett før oppgavene ble flyttet inn i åpningen. Campingoverskriften var da allerede forkortet. For fag viser vi det første utkastet og den reviderte listen. Vi har ikke prøvd om nye agenter vil gjøre de samme valgene på egen hånd.

Se [mobilbildene og kildekoden i temaets PR](https://github.com/andreasbalevik/balevikit-designsystem/pull/2). Ved neste oppdrag kan den samme åpningen gjerne brukes igjen hvis den løser oppgaven godt.

## Tidligere observasjoner

Disse observasjonene bygger på [tidligere opptak og seksjonsanalyse](/seksjonskomposisjoner/). De viser forskjeller mellom sider på samme nettsted. De dokumenterer ikke faktisk bruk.

| Nettsted | Forside | Underside | Tolkning |
| --- | --- | --- | --- |
| Havforskningsinstituttet | [En stor sak får mest plass før flere saker og arrangementer.](/patterns/hi/) | På [Forskning](/screenshots/hi--hi--forskning-desktop.png) samler hvert bilde en gruppe lenker. [På mobil](/screenshots/hi--hi--forskning-mobile.png) følger gruppen bildet. | Leseren går fra å oppdage aktuelle saker til å velge fagområde. En emneoversikt kan gjøre andre valg synlige enn forsiden. |
| Kantega | [Portretter og gruppefoto introduserer virksomheten før tjenestene.](/patterns/kantega/) | [Det vi gjør](/screenshots/kantega--det-vi-gjor-desktop.png) prioriterer ett arbeid foran flere mindre. | Et eksempel kan gi grunnlag for å vurdere en leverandør før leseren tar kontakt. |

[Montér](/screenshots/monter--byggeprosjekter-desktop.png) viser en annen løsning. Hvert bilde representerer ett prosjekt. Undersøk om leseren velger en gruppe eller ett mål før du velger presentasjon.

