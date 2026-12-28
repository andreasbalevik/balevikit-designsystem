# Oppdrag for v7 – mønstre som fungerer sammen på hele nettsteder

**Målet er å kunne bygge komplette nettsteder med kombinasjoner av mønstre vi har grunn til å stole på.** Finn ut hva som fungerer mellom naboseksjoner, innenfor en hel side og fra én side til den neste. Vis hvilke behov og hvilket innhold som gjør en kombinasjon egnet, og prøv den mot nærmeste alternativ. To ulike bedrifter kan ha god grunn til å bruke samme mønster. Vurder variasjon ut fra oppgaven, og behold gjenkjennelig navigasjon og lik presentasjon der leseren skal sammenligne.

Les AGENTS.md, RETNING.md, LOOP.md, VARIASJON.md og x-design-patterns-research. Bruk [v6 på GitHub](https://github.com/andreasbalevik/hugo-design-patterns-research/blob/main/content/versjoner/v6/status.json) som referanse for brukerreiser og piloter. Ta med det lokale arbeidet om identitet og de fem nye analysene som grunnlag for v7. Kontroller git status og bevar pågående arbeid.

Første prøve er gjennomført med [to Jostedal-varianter og ett Røyrvik-utkast](experiments/v7/README.md). [Resultatene](content/sideforlop.md) viser hvilke valg som fulgte helt til kontakt. Prøven gir teknisk og visuell dokumentasjon av gjennomførte veier. Lesertest og en uavhengig ny generering gjenstår.

## Dette skal v7 levere

1. **En oppskrift på et helt nettsted.** Gå fra kundens innhold og leserens oppgaver til sidekart, sideoppgaver, seksjonsvalg og lenkemål. For hver viktig side skal det gå fram hva leseren kan forstå eller gjøre der, også ved direkte inngang. Bruk [helhet](content/helhet.md) som utgangspunkt.
2. **Dokumenterte kombinasjoner.** Knytt hvert råd til kilder, fungerende komponenter i Balevikit, et eksempel på en hel side eller reise, og et alternativ med vilkår for når det passer bedre. Gjør det synlig om rådet bygger på observasjoner, en fungerende prototype eller prøving med lesere.
3. **To fungerende nettsteder i lokal forhåndsvisning.** Bruk Jostedal og Røyrvik. Ta med sidene som trengs for oppgavene i briefen, med navigasjon og fungerende veier fra forside, meny og direkte inngang til relevante detaljer og handlinger. Bruk en tredje virksomhet til å prøve om oppskriften gir et komplett nettsted i en ny generering.

## Organiser arbeidet med parallelle agenter

Følg [arbeidsinstruksen for agentene](notes/v7/SWARM.md) før steg 1. Hovedagenten fordeler innsamling, uavhengig kontroll og prototypetesting i en søkerunde og tre arbeidsrunder. Bruk de felles CSV-malene og hold én virksomhet utenfor vurderingen til rådene er formulert.

## 0. Prøv å oppdage sammenhenger i kildene vi allerede har

Bruk [Havila som metodeprøve](notes/v7/monsteroppdagelse.md). Velg et avgrenset utvalg av eksisterende analyser og knytt seksjoner og sideoverganger til originalopptakene. Kjør frekvenstelling som referanse. Undersøk deretter oppgave, kombinasjon og rekkefølge på tvers av sidene, og gjør en åpen gjennomgang uten de kjente reglene som fasit. Registrer forslag, moteksempler og alternative forklaringer. Prøv forslagene mot kilder holdt utenfor. Gå til yrkessøk når en kandidat trenger flere uavhengige eksempler eller et bestemt moteksempel.

## 1. Gjenskap problemet før du leter etter løsninger

Kjør python3 scripts/check.py. Undersøk de to lokale byggene på 1440 og 390 piksler. Ta helsidebilder og utsnitt av første skjerm. Bruk lokale kopier til forsøk. La kundeprosjektene stå urørt og hold dem utenfor forskningstellingene.

| Prosjekt | Følg disse valgene | Kontroll fra HTML og innhold, visuell kontroll gjenstår |
|---|---|---|
| ../../hugo-jostedal-industrier.no | Forside → Produkta våre → Operasjonsbord → én modell → kontakt | Alle seks kategorikort gjentas ordrett etter «Sjå alle produkt». Sjekk også direkteveien fra kategorikortet. |
| ../../hugo-royrvik-bygg-og-betong | Forside → Betongarbeid → kontakt. Sammenlign med Nybygg og «Sjå tenestene våre». | Alle tre kort peker til /tenester/. Forsiden uten fakta har samme seksjonsrekkefølge som tjenestesiden. |

Sammenlign også begge Om oss-sidene med egen forside og med hverandre. Spor felles valg til konkret kilde i innholdsfil, temamal, profil, p-balevikit eller forskningsgrunnlag. Skill pålagte valg fra standardverdier og frie valg. Ikke tilskriv en instruks årsaken uten belegg.

## 2. Bruk yrkessøk der eksisterende kilder gir for lite svar

Bruk [søkerunden](notes/v7/SWARM.md#runde-0--finn-nye-kilder-på-google) for å fylle hull fra metodeprøven. Utvalget under gir mulige kontrollkilder. Prioriter kilder som skiller mellom reelle alternativer, og registrer hvilke funn eller moteksempler de er ment å kontrollere før opptak. Rapporter det nye yrkesutvalget separat slik at det går an å se om konklusjonene endres når utvalget utvides.

### De elleve opprinnelige nettstedene

- Fire lokale byggfirmaer med egne tjenester. Start med [Sogn Snikkarlag](https://sognsnikkarlag.no/) og sammenlign veien fra fagvalg til kontakt med Røyrvik. Finn tre andre byggfirmaer i Sogn og naboregionene. Ta med både små firmaer og totalentreprenører, med ulik tilgang på prosjektfoto. Unngå fire medlemmer med samme kjedemal.
- Fire produktkataloger. Prioriter to leverandører av medisinsk utstyr med modellvalg og tilbudsforespørsel. Bruk [XL-BYGG](https://www.xl-bygg.no/) og enten Maxbo eller Montér som kontroll for forskjellen mellom kjøp og forespørsel. Oppgi eksplisitt hva som kan overføres.
- Tre forsikringsselskaper. Sammenlign [Gjensidige](https://www.gjensidige.no/), [If](https://www.if.no/) og [Fremtind](https://www.fremtind.no/). Følg «Meld skade» fra forsiden til første krav om innlogging eller personopplysninger. Registrer eventuelle overganger til en partner og om valgt skadetype følger med. Sammenlign hvordan samme oppgave får ulik plass og utforming. Avklar kategori før telling, siden forsikring mangler i den låste taksonomien.
- Verifiser kildene og URL-ene før opptak. Klassifiser etter låst taksonomi. Produsenter uten nettbutikk kan falle utenfor. Avklar klassifisering før innlemmelse, og fortsett med øvrige kilder. Ikke klassifiser utstyr som helsetjenester. Dokumenter eventuelle hull i utvalget.
- Følg minst tre nivåer per nettsted der de finnes. Registrer også direkteveier som hopper over oversikten. Søk aktivt etter eksempler der gjentakelse hjelper, og der to ulike oppsett løser samme oppgave.

Følg LOOP.md for sites.yml, opptak, manifest, lesing av bilder, URL-henting og mønsterfiler. Avvis samtykke. Kontroller om automatisk valgte undersider dekker den faktiske reisen. Suppler manglende mål med dokumenterte opptak i begge bredder. Merk blokkeringer og usikkerhet.

## 3. Dokumenter hva som fungerer sammen

Lag `content/sideforlop.md` med kildebelagte sammenligninger. Registrer naboseksjoner, hele sider og overganger mellom sider. For hver lovende kombinasjon beskriver du oppgaven, hvilket innhold som må finnes, hva hver del tilfører, hva som går igjen, og hvor sammenhengen kan bryte. Lenke til opptak og registrer nærmeste alternativ og konkrete moteksempler.

1. **Hva fungerer sammen på én side?** Registrer første synlige oppgave, åpning, bredde, typografi, bildets rolle, tetthet, kolonner, rekkefølge, plassering av bevis og kontakt. Les hver viktig seksjon sammen med naboene. Sjekk om seksjonene utfyller hverandre, konkurrerer om oppmerksomheten eller hjelper leseren å sammenligne. Se hva som fortsatt skiller kundene når logo og profilfarger skjules i lokale forsøk.
2. **Hva endres etter et klikk?** Registrer fra-URL, lenketekst, mål-URL med eventuelt anker, gjentatte valg, ny informasjon, neste mulige handling og om det opprinnelige valget er bevart. Skill nyttige gjentakelser fra omveier. Vurder om en direkte lenke ville løst oppgaven bedre.
3. **Hva gir nettstedet sammenheng?** Undersøk om navn, navigasjon, produktdata og kontaktvei er gjenkjennelige på tvers av sidetyper. Sjekk om hver side gir nok kontekst til en besøkende som kommer fra søk, og om veien videre gir mening derfra. Registrer hva som kan variere med sidens oppgave.

Tell per nettsted for mønsterregler. Oppgi egen nevner for undersøkte overganger. Hold observasjon, tolkning og forslag adskilt. To kundebygg dokumenterer et problem som skal undersøkes, ikke hvor ofte det skjer.

## 4. Bygg hele nettstedet og prøv to alternativer for hovedreisen

Bruk dagens bygg som referanse. Lag et sidekart der hver side har en oppgave og tydelige veier inn og videre. Bygg de relevante sidene med samme navigasjon i en lokal forhåndsvisning. Test de to alternativene nedenfor innenfor hvert nettsted med samme innhold, bilder og profil. Bruk [mønsterregisteret](scripts/patterns.yml) som forskningsgrunnlag og koble hvert valg til faktiske komponenter i Balevikit. Dokumenter hva som krever ny funksjonalitet.

| Oppgave | Alternativ A | Alternativ B |
|---|---|---|
| Finn et operasjonsbord og be om tilbud | Direkte kategorivalg på forsiden, modelloversikt i kategorien | Kompakt inngang på forsiden, samlet produktoversikt med modellnavn og direkte modellvalg |
| Finn betongarbeid og be om pris | Korte faglenker til riktig del av én detaljert tjenesteside | Egen inngang per fag med relevant arbeidsbeskrivelse og kontakt. Vurder om innholdet forsvarer egen side. |

Prøv hele reisen og start også direkte på kategori-, tjeneste- eller detaljsiden. Følg minst én annen oppgave fra briefen gjennom nettstedet, slik at piloten også prøver navigasjonen utenfor hovedreisen. Kontroller at valgte produkter og tjenester kan gjenkjennes helt fram til henvendelsen. Bytt deretter kun bilde eller profil for å isolere effekten. Bruk dokumenterte prosjekter, produktdata og kundeuttalelser. Test også uten foto. Kontroller mobil, bred skjerm, tastatur, kontrast og 200 % zoom.

La lesere prøve de samme oppgavene uten veiledning. Registrer fullføring, første feilvalg, gjentatte valg og hvor de må lete. Avtal vurderingskriteriene på forhånd. Rapporter teknisk kontroll og oppgaveløsing med lesere hver for seg. Merk uprøvde råd som foreløpige.

## 5. Overfør funnene og kontroller resultatet

- Velg én løsning per kunde og forklar når nærmeste alternativ passer bedre. Lever sidekart, fungerende forhåndsvisninger og sammenlignbare før- og etterbilder. Dokumenter hvilke kombinasjoner neste generering kan gjenbruke, med vilkår og begrensninger.
- Bruk kontrollen i p-balevikit med en ny generering for en virksomhet som ble holdt utenfor da rådene ble formulert. Gi agenten briefen, prinsippene og tilgang til temaets komponentkatalog. Bruk helhetspilotene som sammenligningsgrunnlag i researchen. Vurder sidekart, rekkefølge og oppgaveløsing på alle relevante sider etter [prøven for P5 og P8](content/sideforlop.md#prøven-som-gjenstår).
- Oppdater relevante levende forskningsdokumenter. Sørg for at sideforlop.md blir med i neste versjon og er tilgjengelig for den som genererer. Kjør ruby scripts/recount.rb --write og ruby scripts/recount.rb. Følg tersklene i AGENTS.md og release-løpet i LOOP.md. Bevar publiserte versjoner. Fyll status.json og dokumenter motstridende funn.
- Verifiser researchversjonen med make check. Oppsummer funn og spør om de skal overføres til Balevikit, som beskrevet i LOOP.md steg 6. Ved godkjenning, følg steg 7 og rapporter hvilke endringer som er tilgjengelige for neste generering.

**Ferdig når** de to pilotnettstedene viser hvordan mønstrene virker sammen fra seksjon til seksjon og fra side til side, anbefalingene kan etterprøves mot kilder og oppgaver, og en ny generering kan bruke dem til å bygge et komplett nettsted for den tredje virksomheten. Særpreg vurderes sammen med hvor godt nettstedet hjelper leseren fra inngang til mål.
