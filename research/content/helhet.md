---
title: Slik bygger du et komplett nettsted
---

**Et nettsted skal hjelpe leseren videre mellom sidene.** Bruk oppskriften
til å velge informasjonsstruktur, sidetyper, seksjoner og lenkemål.
[Pilotene for Jostedal og Røyrvik](/sideforlop/) viser hvordan grepene kan
prøves fra forside og direkte inngang til en konkret handling.

## 1. Sett skjelettet: header og footer

26 av 28 forløp starter med header, 24 av 28 slutter med footer. Avvikene er
registreringsvarianter, ikke moteksempler. Skjelettet er det mest stabile
funnet i hele materialet.

- **Header:** logo, navigasjon og kontaktvei på samme sted på alle sider
  (P1). Søk i toppfeltet på 21 av 28 sider. CTA-knapp i header på 17 av 28 —
  tilbud, Sjekk pris eller Logg inn. Segmentvelger (Privat/Bedrift) der
  målgruppene har ulike tilbud ([If](/patterns/if/),
  [Gjensidige](/patterns/gjensidige/)).
- **Footer:** grupperte lenker etter behov, ikke etter org.kart — 36
  footerpunkter nevner lenker, og gruppert footer er standard i
  KOMMUNE_STAT. Kontaktinfo og sosiale lenker hører hjemme her (12 av 28 har
  sosiale ikoner). Ingen CTA-banner i footeren: 9 sider sier det eksplisitt,
  resten viser det i praksis.

## 2. Bestem informasjonsstrukturen

Leserens valg kommer først ([komposisjonsretningen](https://github.com/andreasbalevik/hugo-design-patterns-research/blob/0764ae82591c2219a7c641d2aed45af145d42ad0/RETNING.md)). Tre innganger dekker
nesten alt materialet:

- **Navigasjon** for kjente navn: lenkenett eller lenkespalter etter tema.
- **Søk** for kjente ting med ukjent plassering: søkefelt i header, eller
  søk-først som hos [FINN](/patterns/finn/).
- **Oppgaver** for situasjoner leseren kjenner igjen: kort, åpne grupper
  eller rader (P7). Oppgave før nyheter på 9 av 11 offentlige forsider (P2).

Sidebeholdningen et komplett nettsted trenger, etter
[sidevariasjonen](/sidevariasjon/): forside, produkt- eller prisside,
kategorilisting, finner (butikk/kontakt), skjemaoppgave, redaksjonell side
og tom tilstand. Hver sidetype får sin konstruksjon — malen til forsiden
styrer ikke undersidene.

## 3. Bygg hver sidetype etter sin oppgave

- **Forside:** stemning eller tilbud øverst, oppgaveinngang før nyheter,
  maks to handlinger i heroen (15 av 28). Én tung flate per side, aldri to
  fullbredde-bannere (9 av 28).
- **Produkt- og prisside:** CTA-hero + USP-rad + sammenligningstabell + FAQ
  + gjentatt CTA nederst. Pris bak kalkulator der prisen må regnes ut.
- **Kategorilisting:** filter-sidefelt + gjenbrukte kort + SEO-panel.
  Kortanatomien er identisk med forsiden.
- **Finner:** søk + liste med åpningstid/sted + kart eller direktenummer.
  Navngitt kontakt slår sentralbord ([Sogn Snikkarlag](/patterns/sognsnikkarlag/)).
- **Skjemaoppgave:** overskrift + lenkeliste, samme footer. Ingen bilder,
  ingen kort.
- **Redaksjonell side:** hovedsak med ingress + mindre saker, eller
  bildeliste der skanning er oppgaven.

## 4. Komponer seksjonene

Todeling er det vanligste grepet (23 av 28) og kortgrid det nest vanligste
(14 av 28). [Velg struktur etter innhold](/oppskrift/): tekst for kjent
oppgave, todeling for forklarende motiv, kort for sammenlignbare valg, steg
for prosess, datoliste for tid. Les tre seksjoner i sammenheng — behold
venstrekant eller felles form der sammenligning hjelper, og marker
oppgaveskifte med motiv, avstand eller gruppering
([komposisjon](/komposisjon/), [seksjonskomposisjoner](/seksjonskomposisjoner/)).

## 5. Knytt elementene sammen

[Bilder, lenker og handlinger](/relations/) skal virke sammen, ikke pynte
hver for seg: ett motiv per gruppe, samme utsnitt i sammenlignbare kort,
samme metadata i samme rekkefølge ([Maxbo](/patterns/maxbo/),
[Gjensidige](/patterns/gjensidige/)). Én handling per enhet — fire kort med
hvert sitt mål slår ett kort med fire lenker. Gjentatte moduler (CTA-kort,
tilbakemelding, footer) er rammen som gjør at kroppen kan variere
([Fremtind](/patterns/fremtind/)).

## 6. Hold den røde tråden fra besøk til mål

Den naturlige tråden er oppgavens vei gjennom nettstedet, ikke forsidens
rekkefølge:

1. **Ankomst:** leseren kjenner igjen tilbudet på tre sekunder (P3) og ser
   veien videre — søk, oppgave eller kjent lenke.
2. **Valg:** sammenlignbare alternativer med samme egenskaper i samme
   rekkefølge (P4). Prøv struktur med samme innhold før ny variant.
3. **Fordypning:** tabell, filter eller forklaring der oppgaven krever det —
   her får undersiden bryte med forsiden.
4. **Handling:** én tydelig handling der leseren har fått nok informasjon
   (P8), gjentatt nederst på lange sider. Alternativ kontakt (telefon,
   skjema) står ved siden av, aldri i veien.
5. **Etter mål:** bekreftelse, kvittering eller saksnummer — og samme
   header/footer, så leseren vet hvor hun er.

## 7. Sjekk helheten før lansering

- Samme oppgave kan løses fra forside, søk og footer — prøv alle tre veiene.
- Hver side har maks én tung flate; resten er kort, lister eller tekst.
- Mobil stabler tekst over bilde; forklaringen følger lenken ved zoom.
- Tastatur, kontrast og alternativ tekst er kontrollert på hver mal.
- Noter hvert valg med begrunnelse i nettstedets DESIGN.md, og test
  oppgaveløsning og opplevd særpreg hver for seg.
