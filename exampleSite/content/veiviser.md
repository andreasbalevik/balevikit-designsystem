---
title: Utforsk temaverkstedet
layout: landing
description: Se hvordan du kan bygge opp en side, fra den første overskriften til det siste valget. Eksemplene bruker innhold fra en fototur og to verksteder.
opening:
  variant: text
  tone: neutral
  surface: default
sections:
  - pattern: lenkenett
    id: tema
    title: Hva vil du jobbe med?
    items:
      - {label: Overskrift og ingress, url: /patterns/budskap/}
      - {label: Bilder og utsnitt, url: /bilder/}
      - {label: Målgrupper, url: /patterns/malgrupper/}
      - {label: Snarveier, url: /patterns/snarveier/}
      - {label: Priser og fakta, url: /patterns/fakta/}
      - {label: Spørsmål og svar, url: /patterns/svar/}
      - {label: Kundehistorier, url: /patterns/historie/}
      - {label: Kontakt og bestilling, url: /patterns/handling/}
  - pattern: utvalg
    id: eksempler
    title: Tre måter å åpne en side på
    tone: support
    surface: subtle
    items:
      - title: Fototur langs elva
        url: /fototur/
        description: Et stort bilde viser hvor turen går.
        metadata: [{label: Første valg, value: Prøv fotoøvelsen}]
      - title: Sykkelverksted
        url: /sykkelverksted/
        description: Leseren kjenner igjen problemet før hun velger tjeneste.
        metadata: [{label: Første valg, value: Beskriv problemet}]
      - title: Mekanisk verksted
        url: /industri/
        description: To snarveier skiller dem som vil undersøke mulighetene fra dem som vil be om pris.
        metadata: [{label: Første valg, value: Se kapasitet eller be om pris}]
  - pattern: lenkespalter
    id: detaljer
    groups:
      - title: Før fototuren
        items:
          - {label: Utstyr, url: /fototur/#for-turen}
          - {label: Velg utsnitt, url: /fototur/#utsnitt}
          - {label: Fotoøvelse, url: /fototur/#oppgave}
      - title: Sykkelservice
        all: {label: Vis alle, url: /sykkelverksted/#arbeidet}
        items:
          - {label: Ettersyn, url: /sykkelverksted/#gjennomgang, note: Etter vinterlagring}
          - {label: Feil på elsykkelen, url: /sykkelverksted/#elsykkel, note: Finn fram merke og modell.}
      - title: Reservedeler
        all: {label: Vis oversikt, url: /industri/}
        items:
          - {label: Slik bestiller du en del, url: /industri/#bestilling, note: Ha mål og en tegning eller et bilde klart.}
          - {label: Kontroll av ferdige deler, url: /industri/#kontroll, note: Se hva målerapporten inneholder.}
  - pattern: hovedvalg
    id: bygg
    title: Bygg din egen side
    tone: support
    surface: tinted
    lead:
      title: Start med en hel landingsside
      description: Se hvordan oppgaver, fakta og neste steg henger sammen på en side for sykkelservice.
      url: /landingsside/
    items:
      - {label: Bla i mønsterkatalogen, url: /patterns/}
      - {label: Se enkeltkomponentene, url: /komponenter/}
      - {label: Sammenlign bakgrunner, url: /komponenter/#flater}
---
