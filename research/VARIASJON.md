# Hva bør være fast, og hva bør variere?

Vurdering av v2-grunnlaget, 22. desember 2026. Historisk kontroll før de seks nye analysene. Se [v3](content/recipe.md) for gjeldende grunnlag.

**La brukerens neste beslutning styre rekkefølgen. Behold formen mens leseren sammenligner. Marker skiftet når leseren skal gjøre noe annet.** Et skifte kan være så lite som å bytte pris med dato eller ikon med foto.

## Hva måler vi?

Kjør `python3 scripts/audit_variation.py` fra prosjektroten. Skriptet viser hvilke seksjoner som ligger inntil hverandre, og hvilke hero-treff som gjelder enkeltkort.

| Påstand i oppskriften | Kontroll i 17 analyser | Konsekvens |
|---|---|---|
| P5 krever veksling | 13 sider bruker todeling og 12 bruker trekolonner. Matcher i [patterns.yml](scripts/patterns.yml) måler forekomst. | Bruk begge som tilgjengelige former. Ingen av tallene avgjør plassering. |
| Like naboer skal avvises | 25 av 78 målbare nabopar har samme layout. 12 av 15 målbare sider har minst ett slikt par. | Fjern automatisk avvisning ved lik form. Visuell vekt er ikke kodet. |
| P3 har 11 treff for maks to handlinger | To treff gjelder kort. [Maxbo](content/patterns/maxbo.md) har én handling per kort og fire i åpningsraden. [Tolletaten](content/patterns/toll.md) har to verktøykort. | Skill mellom én fremhevet handling med eventuelt alternativ og flere likeverdige innganger. Tell per seksjon og per kort separat. |

Vi kobler hvert nabopar i Flyt til eksakte navn i Primitiver. Header, mega-nav og footer utgår. Manglende koblinger bryter rekken. De to reiselivssidene mangler sammenlignbare layoutkoder. Tallene beskriver registrert form, med eventuelle forenklinger i analysene.

På de ti sidene med full dekning finnes 20 like par blant 57 overganger. Ved tilfeldig omstokking av de samme seksjonene innen hver side forventer vi til sammen 15,38 like par. For en form med k forekomster blant n seksjoner er bidraget k(k−1)/n. Dette er en enkel referanse for hvor mye gjentakelse utvalget av former gir i seg selv. Den tar ikke hensyn til hva som må komme først, og sier ingenting om kvalitet.

## Slik lager vi forskjellige sider med de samme komponentene

1. Skriv ned hva den besøkende først må finne, forstå eller velge. Velg inngangen som gjør akkurat dette mulig. Dropp en egen hero hvis den bare gjentar neste overskrift.
2. Skriv ett spørsmål per seksjon. Slå sammen to seksjoner hvis de gir samme svar til samme publikum. Behold like valg i samme form og rekkefølge.
3. Velg det som hjelper leseren å skille alternativene. Bruk etikett for kjente emner, dato for arrangementer, pris for varer og et bilde når motivet avgjør valget. Bruk P4 og P7 med `components/card.html` og `components/icon.html` der innholdet passer.
4. Les to naboseksjoner om gangen. Hvis oppgaven skifter, prøv først overskrift, metadata eller medietype. Bruk P5 med `grid-12` eller `section-space` hvis skillet fortsatt er uklart. Ingen ekstra kampanje bare for å bryte rekken.
5. Avslutt når oppgaven er løst. Legg til kontakt eller annen handling bare hvis leseren har et konkret neste steg.

| Første spørsmål | Observert forløp | Det som skaper variasjon |
|---|---|---|
| Hva finnes her? | [FINN](content/patterns/finn.md) går fra søk til markeder og annonser. | Samme rutenett skifter fra ikoner til bilder, pris og sted. |
| Hva skjer, og når? | [Arbeidstilsynet](content/patterns/arbeidstilsynet.md) viser arrangementer før nyheter. | Dato, tid og sted erstattes av foto og ingress innen samme form. |
| Hvorfor velge disse folkene? | [Kantega](content/patterns/kantega.md) går fra introduksjon via tjenester til prosjekter og sitat. | En kortliste blir til konkrete eksempler og en personlig stemme. |

## Hva vil avgjøre om regelen gir bedre sider?

11 av 17 er offentlige nettsteder. Seks nettbutikker venter på analyse. Bruk de seks som en separat kontroll av hvor ofte form gjentas, før de inngår i nye tellinger. Kontroller også om mobilvisningen beholder forskjellen mellom seksjoner.

Test deretter to utgaver med identisk innhold og merkevare. La én følge tvungen veksling og én følge beslutningsregelen. Fordel brukere tilfeldig mellom utgavene og gi dem samme oppgave, for eksempel å finne neste relevante kurs og åpne påmeldingen. Registrer fullføring uten hjelp først, deretter første feilklikk og tid. Test opplevd variasjon separat ved å vise flere sider uten logo og spørre hva som skiller dem. Behold endringen hvis brukerne skiller sidene lettere uten at oppgaveløsningen svekkes. Avtal toleranse og utvalgsstørrelse før testen.
