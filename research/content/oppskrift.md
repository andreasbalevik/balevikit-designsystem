---
title: Bygg ulike sider med de samme prinsippene
---

Start med én setning om hva leseren skal få til. Skriv deretter ett spørsmål per seksjon. Fjern seksjoner som gjentar et svar. Velg en struktur for hvert spørsmål fra katalogen i **balevikit-designsystemet**. Denne siden handler om enkeltsider; [helheten](/helhet/) viser hvordan sidene settes sammen til et komplett nettsted.

## Velg struktur etter innhold

| Prinsipp | Strukturer i designsystemet | Hva avgjør valget? |
|---|---|---|
| P3 · Gjør tilbudet gjenkjennelig | `opening.variant` kan være `text`, `split`, `background` eller `overlay` | Velg tekst for en kjent oppgave, todeling for et forklarende motiv, eget tekstpanel over et urolig foto eller tekst direkte på et rolig motiv med god kontrast. |
| P4 og P7 · Finn riktig oppgave | `oppgaver` uten variant, med `variant: open` eller med `variant: rows` | Kort skiller selvstendige valg. Åpne grupper samler beslektede valg. Rader kobler hver tittel til en forklaring som trenger plass. |
| P7 · Finn en kjent lenke | `mest-brukt`, `lenker`, `snarveier` | Prioritert liste for de vanligste valgene, grupper ved flere temaer, kort for noen få viktige mål. |
| P4 · Sammenlign fakta | `fakta` med `cards: true`, åpen liste eller åpen liste med `iconPosition: beside` | Behold enhet og verdi samlet. Bruk sideikon ved linjebryting. Kort og sideikon kan ikke kombineres. |
| P5 · Vis resultatet | `bilde`, `galleri`, `historie` | Ett avgjørende motiv, flere nødvendige vinkler eller en dokumentert utvikling. |
| P6 · Forklar veien videre | `steg`, `svar`, `aktuelt`, `utvalg` | Bruk rekkefølge for en prosess, åpne svar for valgfrie detaljer, datoliste for tid og kort for sammenligning. |
| P8 · Gjør neste steg lett | Lenke ved valget, `handling` eller kontakt i footer | Plasser handlingen der leseren har fått nok informasjon. |

## Velg hva som leder blikket

- Én prioritert sak med flere relaterte saker gir `hovedsak`.
- Ett motiv som forklarer flere lenker gir `bildetema`.
- Ett lite motiv per sak langs en felles tekstkant gir `bildeliste`.
- Når leseren velger dag først, bruk `kalender`.

[Se skjermbildene som ligger bak komposisjonene](/seksjonskomposisjoner/).

## Samme verksted, tre kombinasjoner

Behold de tre oppgavene «Sjekk sykkelen», «Finn feilen» og «Få hjelp med elsykkel», med samme forklaringer og lenker. Behold også fakta om innlevering og samme kontaktvalg. Prøv disse kombinasjonene i en skisse.

| Prioritet | Åpning | Oppgaver | Innlevering | Kontakt |
|---|---|---|---|---|
| Raskt valg | `text` | Kort | Åpen faktaliste | `handling` |
| Kjenne igjen problemet | `split` med nærbilde av drivverket | Rader | Fakta med sideikon | `handling` |
| Kjenne igjen stedet | `background` med verkstedfoto og tekstpanel | Åpen gruppe | Faktakort | `handling` |

I eksempelsidens mønsterkatalog under **Oppgavevalg** kan du åpne de tre strukturene med akkurat samme data. Slik velger du rader i en landingsside med en eksisterende destinasjon.

```yaml
sections:
  - pattern: oppgaver
    id: sykkelhjelp
    title: Hva trenger sykkelen?
    variant: rows
    items:
      - title: Finn feilen
        description: Du hører en ulyd når du tråkker.
        url: /sykkelverksted/#reparasjon
      - title: Få hjelp med elsykkel
        description: Motoren kobler ut i motbakker.
        url: /sykkelverksted/#elsykkel
```

## Før du velger neste seksjon

Se på forrige, nåværende og neste seksjon samtidig. Fyll ut setningen «Leseren går fra … til …, kjenner igjen … og ser forskjellen ved …». Eksempelvis går leseren fra oppgaver til nyheter, kjenner igjen kortkantene og ser fotografier der det før var ikoner. Ved overgang til arrangementer overtar datoene. [Se Digdir og to andre forløp](/komposisjon/).

Sjekk at samme relasjon overlever når kolonnene forsvinner. Hvis skiftet er utydelig, endre én ting og sammenlign. Behold originalen når den er tydeligst.

## Sjekk kombinasjonen

1. Hold innhold, rekkefølge og bilde fast. Sammenlign to strukturer. Hvilken gjør det lettest å velge riktig?
2. Hold strukturen fast. Bytt motiv og utsnitt. Se om bildet alene forklarer hvem tilbudet passer for eller hva man får.
3. Les naboseksjonene sammen. Behold like former når de hjelper leseren å sammenligne. Marker et oppgaveskifte med overskrift, motiv, tetthet eller gruppering.
4. Sjekk mobil, mellomstor og bred skjerm. Kontroller motiv, tekstkontrast, tastaturfokus og at hver forklaring følger riktig lenke ved zoom.
5. Noter valget og begrunnelsen i nettstedets DESIGN.md. Test oppgaveløsning og opplevd særpreg hver for seg.
