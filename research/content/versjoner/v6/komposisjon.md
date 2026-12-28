---
title: Hva holder tre seksjoner sammen?
---

**Gi leseren noe å kjenne igjen og et tydelig tegn på hva som endrer seg.** Det kan være så enkelt som å beholde venstrekanten og la foto overta for ikoner når leseren går fra å velge kategori til å vurdere konkrete tilbud.

Dette er vår tolkning av opptakene. Alle 23 [sideanalyser](/patterns/) har fått en komposisjonsvurdering eller en begrunnelse for manglende observasjon. 20 har bilder fra begge bredder. Hos Lånekassen skjuler en dialog og tomme flater mye av siden. For NetOnNet og de to reiselivssidene mangler visuelt grunnlag. Enkelte andre opptak mangler bilder lenger ned.

## Tre overganger å lære av

### Samme kant, nytt innhold

[Digdir](/patterns/digdir/) går fra oppgaver til nyheter til arrangementer. På bred skjerm starter de tre gule oppgavekortene ved x = 74, 515 og 957. Nyhetskortene begynner ved 73, 514 og 956. Bildene forteller at innholdet har skiftet. Arrangementene får hele rader, med datoen samlet til venstre. På mobil starter oppgaver og nyheter ved henholdsvis 16 og 15.

**Prøv i Balevikit** å legge `oppgaver` og `utvalg` i samme innholdsramme. La neste gruppe bruke `aktuelt` når dato avgjør valget. Sjekk om en ekstra bakgrunnsfarge faktisk trengs.

### Samme spørsmål, annen plass til svaret

[FINN](/patterns/finn/) går fra søk via sju kategorier i bredden til fire annonser i bredden. På mobil har annonsene to kolonner. Et marked kan gjenkjennes med et ikon og et navn. En konkret vare må også vise motiv og egenskaper. Mer informasjon per valg får mer bredde. Den tidligere felles koden for tre kolonner skjulte forskjellen.

**Prøv i Balevikit** å sette den lengste etiketten og den mest krevende prisen inn først. Velg lenkeliste, åpne oppgaver eller kort etter informasjonen som trengs for å velge. Ikke press valg med ulikt informasjonsbehov inn i samme bredde.

### Samme form, nytt motiv

[Boots](/patterns/boots/) bruker portrett, konsultasjon og et par i beslektede todelinger. [Enova](/patterns/enova/) lar bildet til høyre komme tilbake etter en tett gruppe tekstvalg. [Tolletaten](/patterns/toll/) viser to brede bildefelt på rad. Disse er moteksempler til en universell regel om formveksling.

**Prøv i Balevikit** å beholde `bilde` og bytte mellom person, arbeidssituasjon og resultat. Dersom fotografiene kunne byttet plass uten at teksten mistet mening, undersøk om motivene tilfører nok. På mobil må det være tydelig hvilken tekst og handling hvert bilde tilhører.

## Hvor stor er pausen?

Her sammenligner vi luft mellom to rader i en gruppe med luft fra gruppens slutt til neste synlige innhold. Målet er sammenhengende, ensfargede pikselrader over hele skjermbredden. En bakgrunnsfarge kan skifte mellom radene. Tallene er fra PNG-opptak, og inkluderer blant annet luft rundt bokstaver. De kan ikke leses som CSS-verdier.

| Overgang | Bredde | Inne i gruppen | Etter gruppen |
|---|---:|---:|---:|
| [Digdir](/patterns/digdir/) · oppgaver til nyheter | 1440 | 32 | 73 |
| Samme | 390 | 32 | 57 |
| [Mattilsynet](/patterns/mattilsynet/) · emner til snarveier | 1440 | 27 | 73 |
| Samme | 390 | 24 | 63 |
| [Arbeidstilsynet](/patterns/arbeidstilsynet/) · temaer til kontakt | 1440 | 16 | 20 |
| Samme | 390 | 17 | 65 |
| [FINN](/patterns/finn/) · markeder til annonser | 390 | 20 | 51 |

Vi valgte fire nettsteder der grensene lot seg lese. Mobil og desktop er to observasjoner av samme nettsted. I alle sju er pausen etter gruppen større. Hos Arbeidstilsynet er forskjellen bare fire piksler på bred skjerm. Der markerer også blå kontaktfelt skiftet. På mobil er forskjellen 48 piksler. Et fast forholdstall ville mistet den nyansen.

**Kontrollspørsmål**. Hvis siste kort ser ut til å høre til neste overskrift, juster avstanden innenfor gruppen først. Sjekk så felles kant, bakgrunn og overskrift. Gjenta i én kolonne før du endrer avstanden i hele designsystemet.

## Helheten

Les hele siden to ganger. Følg overskriftene og handlingene først. Kan man orientere seg, velge og gjennomføre? Se deretter på siden i liten skala. Hvilket motiv eller felt trekker oppmerksomheten først? Dersom det er et sekundært tilbud, prøv å dempe det før hovedbudskapet forstørres. [POWER](/patterns/power/) er et nyttig moteksempel med flere tydelige kampanjer. Oppdraget kan være å utforske flere tilbud.

## Hva gjenstår å teste?

I en lokal kopi av eksempelsiden for sykkelservice sammenligner vi tre varianter. Referansen beholder dagens åpne tjenestegruppe. Den ene varianten endrer bare denne til kort. Den andre beholder åpne tjenester og flytter elsykkelfakta fra etter til før innleveringsstegene.

Gi hver deltaker én tilfeldig variant. Be dem finne hvilke opplysninger de skal ha klare når elsykkelen viser en feil. Gi en egen gruppe en vanlig serviceoppgave. Registrer riktig svar uten hjelp, første valg og tid. Et tidligere faktaparti kan hjelpe elsykkelkunden og samtidig forsinke andre. Sammenlign hver endring med referansen, og rapporter mobil og bred skjerm separat.

Dette tester to konkrete designvalg. For å teste effekten av selve AI-oppskriften må vi i tillegg generere flere uavhengige utkast per oppdrag med samme modell, innhold, bilder og designsystem. Bruk henholdsvis ingen research, fryst v3 og v4. Skjul vilkårene ved vurdering og registrer oppgaveløsning, helhet og særpreg hver for seg. Ingen deltakere har vurdert sidene ennå.
