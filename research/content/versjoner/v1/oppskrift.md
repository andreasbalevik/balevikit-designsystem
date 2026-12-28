---
title: Den ultimate oppskriften — fra virksomhet til nettside
---

Slik bygger du en nettside som passer virksomheten: start med
virksomhetsprofilen, la den velge struktur, og kontroller med QA-portene.
Mønstrene bak hvert valg står i [prinsippene](/prinsipper/) med tellinger.

## Steg 0 — Profilér virksomheten (5 svar)

1. Hvem er brukerne, og hva skal de *gjøre* her (løse oppgave, kjøpe, la seg inspirere, ta kontakt)?
2. Én eller to målgrupper? To krever publikumsskille i header.
3. Hva beviser tillit her — tall, ansikter, sertifiseringer eller fotokreditt?
4. Finnes datostyrt innhold (frister, arrangementer, ledige stillinger)?
5. Finnes varslings- eller sikkerhetsoppgaver som ikke må graves ned?

## Steg 1 — Klassifiser og hent grunnflyt

| Virksomhet | Arketype | Grunnflyt |
| --- | --- | --- |
| Offentlig etat/kommune | PUBLIC_INFO | header → hero/inngang → oppgaver → bevis → lesestoff → stille avslutning → footer |
| Håndverk/lokal tjeneste | LOCAL_SERVICE | header m/telefon → hero-split m/2 CTA → tjenester (akutt først) → bevis (tall/sitat) → navngitt kontakt → footer |
| Reiseliv/destinasjon | EDITORIAL | header → stemningshero (0 CTA) → bookbare høydepunkt → stedportal → historier → booking samlet nederst → footer |
| Konsulent/B2B | SAAS_PRODUCT | hero → posisjonering → tjenester → prosjekter → sitat → blogg → navngitt kontakt → footer |

## Steg 2 — Velg blokker etter jobb (ikke etter vane)

Hver innholdsblokk får én jobb; jobben velger layouten:

- Inngang/finn → spørsmålshero eller split (maks 2 CTA-er)
- Gjør oppgave → ikonkort-grid (3 kolonner) eller emneliste ved selvsagte etiketter
- Bevis → tallrad uten prosa, eller split med sitat/ansikt
- Les → homogene bildekort (bilde+tittel+utdrag, 1 CTA), én type per seksjon
- Handle etter dato → datoblokk + tittel + meta som rader
- Varsle → banner eller headermeny, aldri footer alene
- Avslutt → kontakt, navngitt person eller én-linjes nyhetsbrev

Blokker uten jobb strykes. Moduler (faner, statistikk, varsler, frister,
publikums-toggle, nyhetsbrev) tas kun med når Steg 0 ber om dem.

## Steg 3 — Komponer med rytme og budsjett

- Nabotseksjoner avviker i form OG vekt; maks ett fullbredde-element.
- Kort: bilde/ikon → tittel-lenke → maks ~30 ord → nøyaktig 1 CTA.
- Tetthet: hero ≤ ~25 ord, én «se alle»-lenke per seksjon utover kortlenker.
- Én signaturseksjon per side; resten rolige grids og lister.

## Steg 4 — QA-porter (feil = bygg om, ikke lapp)

- [ ] Oppgave før redaksjonelt (med mindre bevisst inspirasjonsforside)
- [ ] Hero-CTA ≤ 2, ingen klynge, ingen gjentatt hero-CTA nedover
- [ ] Ingen nabotvillinger; maks ett fullbredde-banner
- [ ] Hvert kort: media/ikon, tittel-lenke, ≤ ~30 ord, nøyaktig 1 CTA
- [ ] Én seksjon per innholdstype; datert innhold som listerader
- [ ] Stille avslutning; gruppert footer; søk/meny/språk i header
