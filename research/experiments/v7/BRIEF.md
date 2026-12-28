# Pilot for sammenhengende kundenettsteder

Bruk research-v6 fra GitHub, commit `0764ae8`, som referanse for veiene fra oversikt til detalj og videre til handling. [V6-studien](https://github.com/andreasbalevik/hugo-design-patterns-research/blob/0764ae82591c2219a7c641d2aed45af145d42ad0/content/brukerreiser.md) viser både overganger som bevarer valgt tjeneste og overganger som krever et nytt valg. [Havila](../../content/patterns/havila-voyages.md) gir et lokalt v7-eksempel på samme spørsmål for valgt prismåned. [Identitetsanalysen](../../content/identitet.md) gir grunn til å holde kundens profil og bilder faste mens oppbygningen prøves.

## Jostedal Industrier

Leseren kan komme med et faglig behov, kjenne produktgruppen eller ha et modellnavn fra før. Oppgaven er å finne et operasjonsbord for generell kirurgi, sjekke om en konkret modell passer, og klargjøre en forespørsel om akkurat den modellen. Prøv også en undersøkingsbenk. Bruk begge språk, eksisterende produktfoto, beskrivelser, produktdetaljer og kontaktfakta fra den lokale kildesiden. Modellen JI-5200 er ett konkret testmål. Behold eksisterende detalj-URL-er.

| Sideoppgave | A · Velg produktgruppe først | B · Finn modellen i samlet oversikt |
| --- | --- | --- |
| Forside | Seks produktgrupper med foto og forklaring, direkte lenket til gruppene. Første handlingsknapp går til gruppene på samme side. | Samme åpning, foto og profil, med én tydelig inngang til den samlede produktoversikten. |
| Oversikt og kategori | Kategorisiden gir modeller med foto og sammenlignbare beskrivelser. Hovedmenyen gir også en samlet liste med produktgrupper. | Oversikten har korte ankere til hver produktgruppe og modellrader som lenker rett til detaljene. Kategorisidene er fortsatt direkte tilgjengelige. |
| Detalj | Modell, foto og egenskaper fra kildesiden. Be om tilbud om riktig modell. | Samme modell, fakta og neste handling. |
| Kontakt | Modellnavnet står i kontaktoverskriften og i emnet på det lokale e-postutkastet. Vanlig kontakt er også tilgjengelig. | Samme kontaktmål gjør variantene sammenlignbare. |

Velg A når leseren trenger bilder og bruksbeskrivelse for å skille produktgruppene. Prøv B når fagfolk kjenner betegnelsene eller leter etter en bestemt modell. Sjekk synlighet på mobil og hvor mye innhold leseren må passere før riktig lenke. Bevar de samme fakta i begge utgaver. Pris og leveringstid kommer fra leverandørens svar.

På kontaktsidene ligger e-postutkastet nær kontaktopplysningene. Forhåndsvisningene bruker en lenke til kartet fra det opprinnelige kontaktbildet. Dermed trenger vi ingen tredjepartslasting for å kontrollere layouten mellom kontaktopplysninger og utkast.

## Overføring til Røyrvik Bygg og Betong

Bruk de samme spørsmålene om hva som må være forståelig ved direkte inngang, hva hvert steg tilfører, og hva som må følge fram til kontakt. Kunden har tre fagområder med nok innhold til avsnitt og det samme kontaktpunktet. Gi hvert fag et eget anker på tjenestesiden, en forklaring med kildens faglige innhold og en fagspesifikk kontaktinngang. Prøv betongarbeid og nybygg fra både forside og direkte lenke. Behold kundens foreløpige profil og tekstbaserte komposisjon fra lokalt materiale. Telefon er den bekreftede kontaktveien i utkastet.

## Kontroll

Bygg med samme lokale Balevikit-revisjon i begge Jostedal-varianter, og bruk den også i Røyrvik. Prøv forside, oversikt, detalj og kontakt på 390, 895 og 1440 px, med en ekstra smal visning som kontroll for ombryting. Bruk tastatur i hovedreisene. Tell sidebytter og eventuelle ankersteg separat. Registrer hvilken ny informasjon som vises og om kontakt beholder modellen eller faget. Klargjør e-postutkast med testdata og kontroller emnet i nettleseren. Stopp på ringelenken hos Røyrvik. Pilotene bygger på lokale kopier og er beregnet for forhåndsvisning.
