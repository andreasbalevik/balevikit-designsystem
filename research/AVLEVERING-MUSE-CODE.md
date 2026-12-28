# Til Muse Code – fra v6 til v7

Historisk avlevering fra 23. desember 2026. Lokalt utkast på dette tidspunktet. Gjeldende plan ligger i [PLAN-V7.md](PLAN-V7.md).

**Oppdraget er å vise hva brukeren får igjen for neste klikk.** Bruk Jostedal Industrier og Røyrvik Bygg og Betong til å prøve om samme designsystem kan gi to ulike og godt begrunnede sideforløp. Før du bruker mønstertallene til å velge utforming, må du avklare et avvik i hvordan kort registreres.

Les [prosjektreglene](AGENTS.md), [v7-planen](PLAN-V7.md) og [arbeidsfordelingen](research/v7/SWARM.md) før oppstart. Planen beskriver hele oppdraget. Denne avleveringen peker ut hva som allerede finnes, og hva som må avklares. Sjekk `git status --short` og bevar pågående arbeid, inkludert usporede filer og den fryste v6-mappen.

## Hva har blitt bedre?

Det lokale identitetsutkastet hadde ni prinsipper og samme 23 nettsteder som v5. Den senere publiserte [v6-utgaven](content/versjoner/v6/status.json) dokumenterte brukerreiser og beholdt åtte prinsipper. Det nye prinsippet P9 viser hvordan et visuelt kjennetegn kan følge leseren gjennom flere seksjoner. [Identitetsanalysen](content/identitet.md) viser hvordan Kantega, Digdir og Maxbo bruker farger i ulike roller på mobil og bred skjerm. Dette gir et bedre grunnlag for profilvalg. Brukereffekten er fortsatt ukjent.

[Arbeidsgrunnlaget](content/recipe.md) har nå 28 analyserte nettsteder. Sogn Snikkarlag, XL-BYGG, Gjensidige, If og Fremtind er allerede registrert. Gjenbruk opptakene der de dekker oppgaven, og sjekk hvilke klikk som mangler. De fem nettstedene inngår også i v7-planen og skal bare telles én gang hver.

[Sidevariasjon](content/sidevariasjon.md) gir et nyttig skille. XL-BYGG beholder varekortene og legger til filtrering. Fremtind går fra redaksjonelle flater til enkle skjemalenker. Spør derfor hva leseren trenger på målsiden før du velger om en seksjon skal gjentas.

Utvalget har fortsatt bare én lokal håndverker. Offentlige nettsteder og nettbutikker utgjør 21 av 28. Kontroller foreløpige kategorier for forsikring og reiseliv mot låst taksonomi før du utleder bransjeregler.

## Avklar tellingen før du tolker endringen

| Registrert mønster | [V6](content/versjoner/v6/recipe.md) | Arbeidsgrunnlag ved overlevering |
|---|---:|---:|
| Todelt layout | 18/23 | 23/28 |
| Kort i tre kolonner | 14/23 | 14/28 |

[Telleregelen](scripts/patterns.yml) for `pat_three_col_card_grid` ser etter `layout=3-col-card-grid`. Flere nye filer bruker `desktop_columns=3`. [Telleskriptet](scripts/recount.rb) kan derfor gjenskape tabellen selv om registreringen er ufullstendig.

1. Sjekk `tjeneste_grid` hos [Sogn Snikkarlag](content/patterns/sognsnikkarlag.md), `perks_3col` hos [Gjensidige](content/patterns/gjensidige.md) og `service_cards` hos [XL-BYGG](content/patterns/xl-bygg.md) mot opptakene og tidligere eksempler.
2. Bruk `shortcut_row` hos [If](content/patterns/if.md) som kontroll. Tre lenker på rad er ikke alene belegg for et kortgrid. Unngå en regel som godtar alt med tre kolonner.
3. Registrer bekreftede treff konsekvent. Kontroller også at treff fra undersider ikke havner i en telling som beskrives som forsider. Skriptet søker i hele mønsterfilen for teksttreff.
4. Kjør `ruby scripts/recount.rb --write` og deretter `ruby scripts/recount.rb`. Dokumenter hvilke nettsteder som endret tellingen og hvorfor. Hold rettelser adskilt fra effekten av nye kilder. La v6 stå urørt.

## Hva skal prototypene bevise?

Utgangspunktet under kommer fra HTML og innhold i [planen](PLAN-V7.md). Bekreft det visuelt på 390 og 1440 piksler i lokale kopier før du gjør endringer.

| Reise | Sammenlign | Registrer |
|---|---|---|
| Jostedal – finn operasjonsbord og be om tilbud | Direkte kategorivalg mot samlet oversikt med modellvalg | Om de seks kategoriene må leses på nytt, hvor modellene vises og om valgt modell følger med til kontakt |
| Røyrvik – finn betongarbeid og be om pris | Anker til riktig fag på felles tjenesteside mot egen fagside | Hvor brukeren lander, hva som er nytt om betongarbeid og om henvendelsen beholder fagvalget |

Hold innhold, bilder og profil fast i første sammenligning. Vis start og mål før og etter. Tell klikk og gjentatte valg, og forklar hva hvert steg tilfører. Skill nyttig gjenkjenning fra omveier. Prøv rådene på en tredje virksomhet som ble holdt utenfor da rådene ble formulert.

## Før v7 kan leveres

- Dokumenter kilder, moteksempler og anbefalinger i `content/sideforlop.md`. Oppgi antall nettsteder og antall undersøkte overganger hver for seg. Følg [RETNING.md](RETNING.md) og [VARIASJON.md](VARIASJON.md).
- Bruk [scripts/patterns.yml](scripts/patterns.yml) som mønsterkilde. Henvisningen til `data/patterns.yaml` i planen peker på en fil som mangler.
- Legg `sideforlop.md` til i [versjonsskriptet](scripts/release.py) før utgivelse. Vurder også `sidevariasjon.md` og `helhet.md`. Ingen av de tre er med i kopieringslisten ved overlevering.
- Følg [LOOP.md](LOOP.md) for utgivelse, statusfil og kontroll av designsystemet. Kjør `make check` og `python3 scripts/check_designsystem.py`. Vis hvilke råd neste generering faktisk får, og hvilke som fortsatt er forslag.

Ved overlevering passerte `python3 scripts/check.py`, `ruby scripts/recount.rb` og `python3 scripts/check_designsystem.py`. Første kontroll meldte 28 ferske analyser og ingen ventende, utdaterte eller manglende opptak blant aktive nettsteder. Kontrollene bekrefter ikke at hele brukerreisen er fanget. V7 er fortsatt under arbeid.
