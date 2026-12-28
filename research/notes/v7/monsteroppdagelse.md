# Fra mønstertelling til mønsteroppdagelse

## Hva Havila avdekker i dagens metode

| Del av metoden | Påvist begrensning | Hva vi trenger for å etterprøve et funn |
| --- | --- | --- |
| [Telling av kjente mønstre](../../scripts/recount.rb) | Teksttreff leses fra hele mønsterfilen, også fra undersider, tolkninger og beskrivelser av unngått bruk. Én analysert side kan dessuten si `desktop_columns=3` der [regelen](../../scripts/patterns.yml) krever en bestemt layoutkode. | Tell fra registrerte observasjoner med egen side, seksjon, bredde og kilde. Skill om et trekk er observert, fraværende eller ukjent. Registrer antall elementer og antall kolonner hver for seg. |
| [Analyse av naboer](../../scripts/audit_variation.py) | Skriptet måler om to registrerte layoutkoder er like. Hos Havila har tilbud og anbefalte reiser samme kortgrid, men kortene gjør forskjellige jobber. Tilbudskort forklarer et budskap, mens reisekort lar leseren sammenligne rute, lengde og pris. | Registrer sideoppgave, hva hver seksjon tilfører, hva som gjentas, og hva som skifter. Sammenlign tilfeller med tilsvarende oppgave og innhold før vi vurderer om kombinasjonen er nyttig. |
| [Standardopptak](../../scripts/screenshots/capture.mjs) | De fire automatisk valgte Havila-undersidene er Tilbud, Søk, Kontakt oss og Om Havila. Opptaket dekker flere sidetyper, mens hovedveiene til avgangssøk og reisebestilling må følges særskilt. | Bruk en undersøkt overgang som måleenhet ved siden av nettsted, side og seksjon. Registrer tilstanden på målet og prøv samme adresse som direkte inngang. |
| Overføring til nye nettsteder | Tellingen kan ikke uttrykke at samme kort bør ta med valgt prismåned til detaljen, eller når det er viktig. Terskelen på tre forekomster sier noe om utbredelse. | Send relevante beslutningsnotater til neste generering. Knytt hver anbefaling til behov, vilkår, et nærmeste alternativ, kilder og hvordan valget kan kontrolleres i et komplett nettsted. |

**Kontroll av trekolonnersregelen.** Havila viser tre kort i de to første kortseksjonene. Nettleseren målte fire beregnede kolonner på 316 px ved 1440 px bredde. Ved 390 px var det én beregnet kolonne med tre kort stablet. En generell regel som likestiller tre synlige kort med et grid på tre kolonner ville telt Havila feil. Om andre analyser bruker `desktop_columns` om beregnede eller fylte plasser, må avklares mot kildene deres. [Havila-analysen](../../content/patterns/havila-voyages.md)

## Kandidater fra sammenligningen

**Vis prisens valgte periode igjen ved neste steg.** Når et oversiktskort viser en fra-pris for en bestemt periode, kan lenken åpne detaljen med samme periode satt. Besøkende kan da kjenne igjen forutsetningen før de sammenligner varianter eller tar neste steg. Kandidaten presiserer v6s observasjon om å bevare et valg gjennom en overgang.

| Belegg | Hva det bærer |
| --- | --- |
| [Havila, Våre reiser](https://www.havilavoyages.com/nb/reiser) → [Rundreisen med valgt måned](https://www.havilavoyages.com/nb/reiser/rundreisen?month=2027-01) | Detaljen viste januar 2027 og pris per lugarkategori etter klikk fra listen på begge bredder. Besøk til den generelle detaljadressen viste desember 2026 i samme test. Det er to innganger til én side hos én leverandør. |
| [Mekonomen og Pluscamp fra v6](https://github.com/andreasbalevik/hugo-design-patterns-research/blob/0764ae82591c2219a7c641d2aed45af145d42ad0/content/brukerreiser.md) | Mekonomen navngir valgt tjeneste på målet. Pluscamps generelle bestilling viser flere steder selv etter valg av Kinsarvik. De viser samme type overgang med en annen opplysning å bevare. De teller som sammenligningsgrunnlag for overgang, med forekomst av prisperioder fortsatt ukjent. |
| [Havila, søk etter avgang](../../static/screenshots/havila-voyages--tilstand--avganger-mobile.png) | Havner, datointervall, antall reisende og språk ble overført i adressen. Tilgangssperren gjør det ukjent hva bestillingsbildet viser. Et overført felt og en synlig bekreftelse krever hver sin kontroll. |

**Når det passer.** Bruk kombinasjonen for en konkret pris som avhenger av periode eller annen synlig forutsetning. Vis forutsetningen ved prisen i kortet og ved prisen brukeren møter. For et generelt produktkort kan en detaljside med et tydelig, redigerbart standardvalg være enklere. På et nettsted som mangler sikker pris per periode er en lenke til tilgjengelighet eller forespørsel et mer egnet utgangspunkt.

**Status.** Foreløpig beslutningsgrunnlag. Test på flere uavhengige nettsteder med tidsavhengig pris. Sammenlign presis lenke og generell lenke med samme innhold. Sjekk hvilken pris og periode leseren tror gjelder, hvor mange valg som må gjentas, og hva som skjer når perioden er utløpt eller utsolgt.

**Gi et kort svar der leseren velger på kartet.** Klikk på Bergen i Havilas rutekart ga samme dialog på mobil og bred skjerm. Kartet forklarer plasseringen, dialogen svarer på tid og retning, og en egen havneside gir rom for detaljer. Den separate ruteplanen er et alternativ når oppgaven er å sammenligne flere tider. [Valgt havn](../../static/screenshots/havila-voyages--tilstand--kart-bergen-mobile.png)

**Når det passer.** Prøv kart med et kort oppslag når forholdet mellom steder påvirker valget, og hver markør kan gi et konkret svar. Bruk en søkbar liste eller tabell som hovedinngang når leseren kjenner navnet eller skal sammenligne mange steder på én gang. Ved lange beskrivelser kan markøren i stedet føre direkte til en egen side. Kandidaten er observert hos Havila. Nærmeste sammenligningskilde er [XL-BYGGs varehusfinner](../../content/patterns/xl-bygg.md), der liste og kart vises sammen. Kartinteraksjonen der er uprøvd. Kontroller om oppslaget kan fullføres fra både kart og liste med tastatur og på mobil.

## En gjentakbar arbeidsmåte for v7

1. **Registrer før du teller.** Gjenbruk mønsterfilene og de eksisterende [malene](maler/). Velg et avgrenset utvalg fra dagens korpus. Gi hver side, seksjon og faktisk overgang en kilde og en entydig identitet. Før observerte fakta adskilt fra antatt oppgave, vurdering og forslag.
2. **Regn på relasjoner.** Bruk de kjente reglene som referanse. Se deretter etter forskjeller i oppgave, rekkefølge og hva som bevares mellom sider. Oppgi hvor mange uavhengige nettsteder som støtter en idé, hvor mange overganger som er prøvd og hvor mange som er ukjente. To bredder og gjentatte kort er ulike observasjoner av samme nettsted.
3. **Gi AI en åpen oppgave.** Gi den observasjoner og kilder uten å bruke `patterns.yml` som liste over tillatte funn. Be om en presis påstand, betingelser, mulig alternativ forklaring, moteksempel og et forsøk som kan avkrefte den. Sammenlign så med kjente prinsipper for å se hva som faktisk tilfører et nytt valg. Kontroller forslaget mot originalkildene og et lite utvalg holdt utenfor.
4. **Prøv i en ny generering.** Gi agenten beslutningsnotatet som passer briefen, med kobling til nærmeste komponenter og alternativ. Prøv hele veien fra forside og direkte inngang til oppgavefullføring med samme innhold i begge utgaver. Bruk tekniske kontroller for lenker og tilstander, og oppgaver med lesere for å vurdere effekt. Før pilotresultater tilbake som egne observasjoner med revisjon og testmetode.

Start med eksisterende registreringer og opptak. Suppler kildene når en bestemt kandidat trenger en kontroll, og la kandidater med svak dekning stå foreløpige.
