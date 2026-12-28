# V8-notat: velg rader, grupper eller bildekort etter oppgaven

## Kort funn

I de lokale opptakene skifter form når innholdet skifter rolle, og mobil kan forenkle formen uten å endre hva hvert valg peker til. Det gir en brukbar beslutningsregel: bruk rader for kjente mål og kompakt oppslag, grupper når kategorier hjelper folk å finne riktig sett, og bildekort når motivet gir reell kontekst. Når kortene også skal sammenlignes, legg sammenligningsdata tydelig i hvert kort.

Dette er mønstre i fire utvalgte nettsteder, ikke målte effekter eller en prevalensmåling. Kjør `python3 scripts/analyze_choice_layouts.py` fra `research/` for å hente de relevante observasjonslinjene med filnummer og kontrollere de åtte desktop-/mobilopptakene.

## Belegg fra lokale kilder

| Hva innholdet ber leseren gjøre | Eksempel fra opptakene | Hva som skifter med bredde |
| --- | --- | --- |
| Finne et kjent tema raskt | Arbeidstilsynet har åtte «Mest besøkt»-valg. Ved 1440 px står de som illustrerte fliser i fire kolonner; ved 390 px er hvert valg en kompakt vannrett rad med liten illustrasjon, tittel og pil. Innholdet og rekkefølgen består. Se [bredt opptak](../../static/screenshots/arbeidstilsynet-desktop.png), [mobilopptak](../../static/screenshots/arbeidstilsynet-mobile.png) og [analyse, Komposisjon](../../content/patterns/arbeidstilsynet.md#komposisjon--22-desember-2026). | Kortpresentasjonen presses ikke bare sammen: bildene blir mindre, mens tekst og pil får en felles rad. Det er et konkret eksempel på en kompakt rad som mobilpresentasjon av samme valggruppe. |
| Finne et valg innen en meningsfull mottakergruppe | Fremtinds «Forsikringene dine» deler leverandørlenker under «privat- eller ansattkunde» og «bedriftskunde»; hvert alternativ er en pilrad. Se [bredt opptak](../../static/screenshots/fremtind--forsikringene-dine-desktop.png), [mobilopptak](../../static/screenshots/fremtind--forsikringene-dine-mobile.png) og [undersideobservasjonen](../../content/patterns/fremtind.md#undersider-fra-manifest). | Overskriften bevarer gruppering; rader bevarer navn og pil. Samtykkedialogen dekker deler av begge opptakene, så toppdelen er ikke fullt synlig i disse bildene. |
| Velge mellom redaksjonelle saker eller finne riktig dato | Digdir bruker bildekort med tittel, dato og utdrag for Nyheter, mens Arrangementer er brede rader med datoblokk og metadata. Se [bredt opptak](../../static/screenshots/digdir-desktop.png), [mobilopptak](../../static/screenshots/digdir-mobile.png) og [analyse](../../content/patterns/digdir.md#komposisjon--22-desember-2026). | På mobil stables nyhetskortene med foto fortsatt over teksten. Arrangementets datofelt blir et bånd over tittelen. Formen følger fortsatt den viktige forskjellen: redaksjonell sak versus tidfestet oppslag. |
| Sammenligne reiser med bilde som kontekst | Havilas «Anbefalte reiser» har foto, rute, varighet, havner, pensjon, fra-pris med måned og bestillingslenke. Forsiden viser tre kort av fire beregnede plasser ved 1440 px; de blir én kolonne ved 390 px. Se [bredt opptak](../../static/screenshots/havila-voyages-desktop.png), [mobilopptak](../../static/screenshots/havila-voyages-mobile.png) og [reiseobservasjonen](../../content/patterns/havila-voyages.md#primitiver). | Stabling øker rullelengden. Opplysningene som skiller rutene ligger fortsatt i teksten og prisen; motivet alene ville ikke båret sammenligningen. |

## Arbeidshypotese

1. **Rader:** velg dem når leseren kjenner typen mål eller skal slå opp mange alternativer med korte, presise navn. Legg dato, status eller neste handling tett på riktig tittel. Bruk et tydelig klikkmål og la lange titler bryte uten at pil eller metadata ser ut til å høre til neste rad.
2. **Grupper:** legg kategorier over rader når kategoriene beskriver reelle mottakere, oppgaver eller fagområder og hjelper med å avgrense søket. Behold gruppetitlene på smal skjerm, og la radanatomien være den samme. Ikke lag grupper kun for å fylle kolonner.
3. **Bildekort:** bruk dem når et bilde hjelper leseren å kjenne igjen en sak, et sted eller en opplevelse, og tittel/utdrag gir nødvendig sammenheng. Når leseren må velge mellom produkter eller reiser, vis relevante tall og egenskaper konsekvent i kortene. Et bilde er støtte for valget, ikke erstatning for navn, dato, pris eller andre avgjørende fakta.

## Begrensninger

Utvalget består av fire nettsteder med åtte lokale helsideopptak ved 1440 × 900 og 390 × 844. Det ble valgt fordi de viser konkrete kontraster mellom rad, gruppeliste og kort. Det representerer ikke nettsteder eller oppgaver generelt. Det tester ikke oppgaveløsing, skannbarhet, preferanse, tastatur, skjermleser eller zoom. Et bildeopptak viser presentasjon, ikke nødvendigvis lenkestruktur eller alle interaktive tilstander. Fremtinds samtykkeoverlegg skjuler deler av begge sideopptak; noen analysefelt i korpuset er også merket «inferred». Havila-bilder i helsideopptakene har begrenset forhåndsvisningskvalitet. Scriptet samler annoterte tekstbelegg og bekrefter filer/dimensjoner; det tolker ikke piksler eller tildeler automatiske kategorier.

## Neste test som kan avkrefte rådet

Lag tre utgaver av samme valginnhold og merkevare: flate rader, overskriftsdelte rader og bildekort. Bruk én oppgave der navnet er kjent, én der mottaker/fagområde skiller valgene, og én der bilde eller sted kan påvirke valget. Randomiser rekkefølgen og vis ved 390 og 1440 px. Registrer riktig valg, feilklikk, tid til valg og hvilken opplysning deltakeren brukte. Gjenta med lange titler, uten bilder og med alle grupper åpne ved 200 % zoom. Rådet bør justeres hvis grupper ikke hjelper på gruppert søk, eller hvis bildekort gir like raskt og sikkert oppslag som rader uten relevant bildeforskjell. Tastatur og skjermleser må vurderes separat før anbefalingen blir en implementeringsregel.
