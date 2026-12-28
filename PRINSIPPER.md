<!-- Generated from research/content/prinsipper.md. Run make principles-sync at the repository root. -->

# Ni prinsipper for Balevikit

Dette er en kopi av [de løpende forskningsprinsippene](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/prinsipper.md). Merkingen V7 viser hvilket arbeid rådene kommer fra. Status og begrensninger står ved hvert råd. Kildelenkene går til researchmappen i Balevikit. Lokalt arbeid blir tilgjengelig der når det publiseres.

Revidert 26. desember 2026 med [23 forsider](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/recipe.md) og en egen [studie av 15 lenkeveier](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/brukerreiser.md). Prinsippene beskriver hva leseren skal kunne gjøre. [Oppskriften](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/oppskrift.md) viser hvordan ulike strukturer kan løse samme oppgave.

## P1 — Gjør navigasjonen gjenkjennelig

Behold logo, meny og nyttige kontaktveier på samme sted gjennom nettstedet. Velg søk, språk og innlogging etter behov. Søk i toppfeltet er registrert på 7 av 11 offentlige sider.

Balevikit bruker `layout/header.html` og `layout/footer.html`.

## P2 — Prioriter grunnen til besøket

9 av 11 offentlige forsider har en registrert oppgaveinngang eller snarvei før nyheter. På Kystverket kommer nyhetene før tjenestekortene, men etter søk. Bruk rekkefølgen som en redaksjonell beslutning.

Balevikit bruker rekkefølgen i landingssidens innhold.

## P3 — Vis hva siden tilbyr

Velg mellom tekst, todeling, eget tekstpanel og foto med tekst over. Bruk inntil to handlinger i et samlet budskap. Flere likeverdige innganger kan få en egen gruppe. 12 av 23 filer registrerer 0–2 handlinger på selve åpningen. Enkeltkort i Maxbo og Tolletaten er utelatt fra denne tellingen.

Balevikit bruker `components/hero.html` og `components/hero/intro.html`.

## P4 — Gjør like valg sammenlignbare

Vis de samme egenskapene i samme rekkefølge. En lenket flate skal ha ett mål. Behold dato for kurs, pris for varer og sted for annonser når dette skiller valgene. FINN viser hvorfor vurderingsstjerner ikke er et generelt krav.

Balevikit bruker `components/card.html`, `components/card-section.html` og `components/facts.html`.

## P5 — La motiv og struktur bidra hver for seg

Behold en nyttig struktur når motivet gir seksjonen særpreg. Bytt struktur når det gjør neste oppgave lettere å forstå. 18 av 23 har todeling. 17 av 75 sammenlignbare nabopar har lik layoutkode. Boots bruker portrett og konsultasjonsfoto i samme todeling. Se [bildevalgene](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/relations.md).

V4 · Les tre seksjoner sammen. Behold et synlig holdepunkt, som felles kant, og marker skiftet i oppgave med motiv, avstand eller gruppering. I sju utvalgte opptak fra fire nettsteder er pausen etter gruppen større enn mellom radene. Test forholdet på nytt ved stabling. [Målinger, unntak og testopplegg](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/komposisjon.md).

V7 · Behold formen når leseren sammenligner likeverdige valg. Når oppgaven skifter, prøv å endre det som faktisk kan gjøre skiftet lettere å se, som overskrift, motiv, avstand eller farge. Kontroller tre naboseksjoner på mobil og bred skjerm. Sjekk om én del først gir mening i lys av den forrige. Bruk funnet som vurderingsregel. Virkningen på lesernes oppgaveløsing gjenstår å teste. [Kontroll i et helt nettsted](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/sideforlop.md).

Balevikit bruker `components/text-image.html`, `components/images/image.html` og `layout/section-attrs.html`.

## P6 — Grupper etter hva som skal leses sammen

Velg rader når datoen styrer valget, kort når flere egenskaper må sammenlignes og steg når rekkefølgen er avgjørende. Arbeidstilsynet bruker også kort til arrangementer.

V5 · Velg hva som hører sammen før du velger antall kolonner. En hovedsak kan samle mindre saker, ett bilde kan samle flere lenker og en dato kan samle tittel og sted. [Sammenlign de fire seksjonskomposisjonene](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/seksjonskomposisjoner.md).

Balevikit bruker `components/editorial-section.html`, `components/editorial-rows.html`, `components/content-list.html`, `components/card-section.html` og `components/steps.html`.

## P7 — Gi hver inngang nok forklaring

Korte, kjente navn kan stå i en lenkeliste. Når leseren må kjenne igjen en situasjon, behold tittel, forklaring og mål sammen i kort, åpne grupper eller rader. Radvarianten er et designvalg til utprøving. Vi har ikke målt hvilken variant som fungerer best.

Balevikit bruker `components/link-list.html` og `components/task-links.html`.

## P8 — Legg handlingen ved beslutningen

La et selvstendig valg ha sin egen lenke. Samle neste steg når flere avsnitt leder til samme handling. Navngitt kontakt hos Kantega og direkte avslutning i footer hos Maxbo er to muligheter.

V7 · Når en lenke bygger på et konkret valg, skal målet gjøre det mulig å kjenne igjen det som fortsatt gjelder. Det kan være en modell, tjeneste, havn eller prisperiode. Følg lenken og åpne samme mål direkte. Kontroller hva leseren ser og hva som blir med til neste handling. Hvis neste system krever et nytt valg, prøv en presis inngang eller forklar hva som må velges på nytt. Når ingen bestemt variant er valgt, kan en generell oversikt være riktig mål. [Observerte overganger og pilotkontroll](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/sideforlop.md). Se også [Mekonomen og Pluscamp i v6](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/brukerreiser.md).

Balevikit bruker `components/cta.html`, `components/action-link.html` og `layout/footer.html`.

## P9 — La kjennetegn følge leseren mellom seksjonene

V6 · Hos Kantega, Digdir og Maxbo går en farge igjen i flere roller på begge skjermbredder. Velg et gjenkjennelig trekk fra kundens materiale og prøv det i både åpning og innhold. Undersøk hvilken funksjon fargen har før du velger primærfarge. [Se kildegrunnlag og begrensninger](https://github.com/andreasbalevik/balevikit-designsystem/blob/main/research/content/identitet.md).

Balevikit bruker profilens primary, neutral og support med `layout/section-attrs.html` og `components/action-link.html`.
