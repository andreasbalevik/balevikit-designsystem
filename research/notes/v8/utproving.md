# V8 · Fra registrerte valg til et forsøk i Balevikit

## Hvilke sider kan vi sammenligne?

Kjør `python3 -B scripts/compare_choices.py` fra researchmappen. I arbeidskopien 28. desember hadde 15 av 30 mønsterfiler en eksplisitt registrering av kort i kolonner, 15 hadde liste og 11 hadde begge. Dermed hadde 11 filer ingen treff på disse to kodene. Skriptet viser seksjonsnavn og linjenummer for hvert par.

Vi leser bare punkt med `layout=list` eller `layout=N-col-card-grid` rett etter seksjonsnavnet i «Primitiver». Vi utelater header og footer. Ulik registreringspraksis gjør at manglende treff er usikre. Hos Lånekassen treffer listen på navigasjonen. Hos Enova er et av treffene en tallrekke. Sjekk derfor om seksjonene faktisk inneholder valg før de brukes som belegg.

Neste par å undersøke er HI og Digdir. Begge har artikler i kort og arrangementer i liste. Se også Arbeidstilsynet i [den manuelle gjennomgangen](valgstrukturer.md). Der endrer samme gruppe presentasjon når bredden endres. Skill denne observasjonen fra at to forskjellige oppgaver på samme side har ulik form.

## Hva gjorde vi i temaet?

I eksemplet på sykkelservice kan leseren velge ettersyn, reparasjon eller elsykkel. Vi holdt ikon, tekst, rekkefølge og mål fast. Tabellen viser høyden av selve listen i mønsterkatalogen i CSS-piksler med standardprofilen i lokal Chrome. Overskrift og ytre marger er utelatt.

| Vindusbredde | Åpne grupper | Rader | Responsiv |
| ---: | ---: | ---: | ---: |
| 320 | 536 | 506 | 482 |
| 390 | 418 | 388 | 364 |
| 640 og 767 | 332 | 302 | 278 |
| 768 | 158 | 192 | 158 |
| 1024 og 1440 | 129 | 192 | 129 |

Den responsive listen sparer 54 piksler mot åpne grupper ved 390 px. På bred skjerm har de samme høyde. Vi beholdt radskillene frem til kolonnene faktisk kommer på plass. På hele landingssiden fulgte vi valget Elsykkel med tastatur til fagavsnittet. I dette eksemplet skriver besøkende selv hva saken gjelder i det generelle e-postutkastet.

Gjenta med `tests/journey.cjs` fra temaets exampleSite slik README beskriver. Resultatet gjelder layout og funksjon. For å undersøke nytte kan to grupper få samme oppgave om en sykkel som trenger ettersyn etter vinteren. Vis én variant til hver deltaker, fordel variantene tilfeldig og registrer første valg, feilvalg og tiden frem til riktig avsnitt. Registrer om forklaringen var synlig og hva deltakeren brukte som holdepunkt. Forkast en plassbesparelse hvis den gjør at flere velger feil.
