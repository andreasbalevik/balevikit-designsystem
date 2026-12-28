# Arbeidsinstruks for agentene i v7

Hovedagenten skal starte underagenter og lede arbeidet i [PLAN-V7.md](../../PLAN-V7.md). Bruk inntil tre samtidige underagenter med fire tilgjengelige plasser. Ved lavere kapasitet gjennomføres de samme oppdragene i puljer. Hovedagenten følger opp mangler og tar endelige beslutninger.

## Før oppstart

1. Les prosjektreglene og planen. Opprett en arbeidsliste i notes/v7/dekning.csv med én rad per nettsted, oppgave og skjermbredde. Bruk feltene slug, gruppe, oppgave, bredde, ansvarlig, status, kildefil, mangel og neste steg. Skill mellom planlagt, observert, delvis, blokkert og ikke relevant.
2. Velg på forhånd ett av de tre ekstra byggfirmaene som kontroll for steg 5. Samle data også der. La innsamleren legge kontrollmaterialet i egen mappe og bare melde dekningsstatus. Bruk en annen agent til å utforme rådene uten tilgang til kontrollmaterialet. Vis resultatene for de ti opprinnelige, yrkesutvalget og kontrollen hver for seg før samlet rapport.
3. Prøvekjør én overgang på Sogn Snikkarlag med to uavhengige lesninger. Avklar hva som teller som et valg, ny informasjon og synlig handling. Dokumenter uenighet før dere samordner registreringen.
4. Bare hovedagenten endrer felles filer, sites.yml, tellinger, versjoner og tema. Tildel hver kilde én eier for opptak og mønsterfil. Sørg for at kilden er registrert før opptak. Bevar tidligere opptak som brukes som belegg. Ved tvil om taksonomi følges prosjektreglene. Fortsett med de andre kildene.

## Runde 0 – finn nye kilder på Google

Hovedagenten reserverer først de elleve opprinnelige nettstedene og fordeler disse åtte søkene. Bruk samme søkeområde for alle, med Bergen som foreslått startsted. Velg sted før søkene starter. De konkrete yrkene er et første utvalg som kan utvides med samme metode.

| Agent | Google-søk, ett om gangen | Oppgave på nettstedet |
|---|---|---|
| Bygg | rørlegger Bergen, elektriker Bergen, maler Bergen | Finn en konkret tjeneste og hvordan man ber om pris. |
| Helse | tannlege Bergen, fysioterapeut Bergen, kiropraktor Bergen | Finn behandling, pris og inngang til timebestilling. Stopp før registrering. |
| Rådgivning | regnskapsfører Bergen, advokat Bergen | Finn relevant fagområde og kontaktperson eller kontaktvei. |

1. Bruk ordinært, utlogget Google-søk på norsk med samme enhetstype. Logg dato, ordrett søk, søke-URL, språk og vist søkested når tilgjengelig. Ved blokkering markerer du søket som uavklart. Ikke erstatt Google-rangering med en annen søkemotor.
2. Velg øverste relevante organiske treff fra en virksomhet som selv tilbyr tjenesten. Se bort fra annonser, kartpakken, KI-sammendrag, kataloger, formidlere, stillingsannonser og sosiale medier. Tell posisjon blant organiske nettreff. Lagre belegg for rekkefølgen og logg hvert vurderte treff til og med valgt side i [søkeloggen](maler/sok.csv). Rangering er et utvalgskriterium og sier ingenting sikkert om designkvalitet.
3. Hvis toppvalget allerede finnes i sites.yml, er reservert eller går igjen for flere yrker, registrer det som toppvalg og ta også neste kvalifiserte, unike domene til ny analyse. Hovedagenten løser kollisjoner i tabellrekkefølge. Behold landingssiden fra Google og virksomhetens forside som to mulige innganger.
4. Hovedagenten verifiserer URL og virksomhet, sjekker låst taksonomi og legger hver ny kilde inn én gang i sites.yml med unik slug, navn, URL, gyldig category_hint og enabled: true. Koble slug til søkeloggen. Kjør python3 scripts/check.py og kontroller PENDING før opptak. Følg prosjektreglene ved usikker klassifisering.
5. Fordel de nye kildene på ledige agenter i runde 1. Følg oppgaven fra forsiden og fra Google-landingssiden. Hvis de er samme side, prøv en annen synlig inngang til samme mål. Rapporter manglende alternativ. Ta med alle nye kilder i dekningslisten, mønsteranalysen, kontrollen og tellingen etter LOOP.md.

## Runde 1 – samle sammenlignbare reiser

| Agent | Hovedoppgave | Ekstra vei å undersøke |
|---|---|---|
| Bygg | Fire firmaer. Finn en konkret tjeneste og gå til kontakt. | Start fra et prosjekt eller en referanse. Kan leseren finne ansvarlig fag og kontakt derfra? |
| Produkt | Fire kataloger. Gå fra kategori til modell og neste handling. | Prøv modellnavn i søk eller en direkte produktlenke. Sammenlign spesifikasjoner, dokumentasjon og veien til tilbud eller kjøp. |
| Forsikring | Tre selskaper. Følg samme skadetype så langt det er offentlig mulig. | Start fra en produktside. Finn skadehjelp og noter hvem som overtar ved et domenebytte. |
| Hovedagent | Begge lokale prosjekter. Gjenskap kontrollene i planen og spor felles valg til konkrete filer. | Sammenlign direkte inngang med oversikt og deretter detaljside. |

Undersøk hovedvei og alternativ vei på 1440 × 900 og 390 × 844. Det gir 44 planlagte gjennomganger i det opprinnelige utvalget og opptil 32 ekstra fra Google, totalt 76 ved 19 nettsteder. Prioriter først hovedveien i begge bredder overalt. Manglende snarvei er også et funn når søkeområdet er dokumentert. Gjenbruk samme opptak ved identisk sidetilstand. Registrer åpne menyer, trekkspill og andre tilstander når de endrer veien.

Følg LOOP.md. Les opptakene før du tolker HTML. Sjekk faktisk lenkemål og landingspunkt. Avvis samtykke, aldri godta. Stopp før innlogging, personopplysninger, innsending, kjøp eller kontakt med virksomheten. Utelat øktdata og personlige parametere fra URL-er.

## Runde 2 – les på tvers av bransjene

Gi hver rolle alle tilgjengelige kilder unntatt kontrollen. Bruk nye agenter eller roter ansvaret. Agenten som så kontrollmaterialet skal ikke vurdere rådene før de er skrevet. Gi dem rådata og opptak før de får se de andre agentenes konklusjoner.

| Rolle | Spørsmål | Leveranse |
|---|---|---|
| Visuell komposisjon | Hvilke forskjeller står igjen når vi ser bort fra merke og farge? Hvordan endres de tre første seksjonene på mobil? | Sammenlign to nettsteder i samme bransje og to på tvers. Vis også et tilfelle der lik struktur fungerer godt. |
| Navigasjon og innhold | Hva tilfører hvert klikk? Når er gjentakelse nyttig? Hvor mister vi det valgte faget, produktet eller skadetypen? | Kart over veier, lenker med samme mål, omveier og nyttige gjentakelser. Vis både start og mål. |
| Kritisk kontroll | Kan likheten skyldes delt kjedemal, bildegrunnlag, ulikt formål, skjev kildeutvelgelse eller et misvisende opptak? | Etterprøv minst én overgang per gruppe i begge bredder direkte mot kilden. Oppgi avvik og hvilke påstander som må svekkes eller forkastes. |

Hovedagenten sammenligner med alternativene som faktisk finnes i temaet. For hvert gjentatt valg, vis hvilken fil som bestemmer valget, hvilket alternativ som finnes og hva som eventuelt mangler. Marker ukjent årsak ved manglende spor.

## Felles oppdragsmelding til hver agent

> Utfør rollen [rolle] for [kilder] i [runde]. Les PLAN-V7.md, notes/v7/SWARM.md og prosjektreglene. Skriv i notes/v7/[runde]/[rolle]/. Bruk CSV-malene i notes/v7/maler/. Endre bare filer du eier. Lever kildehenvisninger, konkrete observasjoner, moteksempler, usikkerhet og prioriterte hull. Meld blokkeringer til hovedagenten og fortsett med uavhengig arbeid. Avslutt med filstier, dekningsgrad og det sterkeste funnet som utfordrer utgangspunktet.

### Registrering

- Kopier CSV-overskriftene uendret. Bruk UTF-8 og korrekt CSV-sitering. Lag unike ID-er med rolle, slug, bredde og løpenummer. Bruk loddrett strek mellom flere kilde-ID-er. Skill ukjent, ikke relevant og målt null. La ukjente tallfelt stå tomme med grunn i usikkerhet.
- [Sider](maler/sider.csv) har én rad per URL, skjermbredde og observert tilstand. Oppgi filsti og hvor på bildet belegget finnes. Mål i CSS-piksler når mulig. Merk visuelle anslag. Registrer både antall kort i første valggruppe og synlige kolonner. Beskriv hvilken oppgave som er synlig før rulling.
- [Overganger](maler/overganger.csv) har én rad per handling. Koble fra_id og til_id til sider. Behold anker og skill lenkemål fra faktisk mål. Ved stopp uten observert mål lar du til_id stå tom og oppgir stoppgrunn. Registrer hva som konkret ble med videre.
- [Funn](maler/funn.csv) kobler vurderinger til radene over. Hold observasjon, tolkning og anbefaling atskilt. Oppgi hvor du lette hvis du ikke fant moteksempler. Lever også korte fritekstnotater om uventede forhold som feltene ikke fanger.

## Runde 3 – test, utfordre og samle

Fordel prototypene i steg 4 på to agenter i separate mapper, én per lokal kunde. La en tredje kontrollere dem med samme oppgaver og tilfeldig rekkefølge uten å få vite hvilken variant som foretrekkes. Bruk samme målestokk for dagens løsning og begge alternativer. Skill ekspertgjennomgang fra testing med faktiske brukere.

Hovedagenten skal før release:

1. Validere overskrifter, unike ID-er, kildekoblinger, bildefiler og manglende bredder. Send konkrete hull tilbake til eier. Oppdater dekning også når en kilde er blokkert.
2. Samle funn per spørsmål i content/sideforlop.md. Vis teller, relevant nevner, kilder, moteksempel, alternative forklaringer og praktisk konsekvens. Unngå dobbelttelling av samme nettsted, handling eller delt mal. Flere agenters enighet gir ingen ekstra observasjoner.
3. Loggføre uenighet med kilde-ID og avgjørelse. La uavklarte motsetninger stå. Frys forslagene i et datert arbeidsnotat før kontrollvirksomheten åpnes. Registrer hva kontrollen endret.
4. Rapportere undersøkte nettsteder, unike sider, tilstander, overganger og fullførte reiser per bredde. Oppgi hvilke funn som tåler overføring, hva som krever ny undersøkelse og hvilke data som mangler. Følg deretter steg 5 i planen.
