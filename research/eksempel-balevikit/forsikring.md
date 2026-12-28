---
title: Samle forsikringane og sjå prisen
description: Samanlikn tre forsikringar med dei same eigenskapane, sjekk kva som påverkar prisen, og få svar på vanlege spørsmål.
layout: landing
opening:
  center: true
  primary: {label: Sjekk pris og kjøp, url: "#pris"}
  secondary: {label: Meld skade, url: "#skade"}
sections:
  - pattern: valg
    id: produkt
    title: Kva vil du samanlikne?
    tone: support
    surface: subtle
    items:
      - title: Bil
        url: "#pris"
        description: Ansvar, delkasko, kasko eller super.
        metadata: [{label: Eigenandel, value: "4 000–8 000 kr"}, {label: Pris frå, value: "312 kr/mnd"}]
      - title: Hus og hytte
        url: "#pris"
        description: Bygning, innbu og naturskade i eitt.
        metadata: [{label: Eigenandel, value: "4 000 kr"}, {label: Pris frå, value: "289 kr/mnd"}]
      - title: Reise
        url: "#pris"
        description: Heile verda, heile året, med avbestilling.
        metadata: [{label: Eigenandel, value: "0 kr"}, {label: Pris frå, value: "149 kr/mnd"}]
  - pattern: fakta
    id: pris
    title: Dette påverkar prisen din
    description: Dei same eigenskapane står i same rekkjefølgje på alle produktsidene.
    items:
      - {label: Eigenandel, value: Høgare eigenandel gir lågare pris.}
      - {label: Køyrelengd, value: Oppgi reell årleg køyrelengd for bil.}
      - {label: Samlerabatt, value: Inntil 18 % når du samlar tre eller fleire.}
  - pattern: svar
    id: sporsmal
    title: Spørsmål og svar
    items:
      - question: Kva skjer etter at eg trykkjer Sjekk pris?
        answer: Du svarar på nokre spørsmål om deg og det du vil forsikre, og får pris med ein gong. Kjøpet er ikkje bindande før du signerer.
      - question: Kan eg endre avtalen seinare?
        answer: Ja. Eigenandel, dekning og forfallsdato endrar du sjølv på Mine sider.
      - question: Korleis melder eg skade?
        answer: Logg inn og følg stega. Du får kvittering og saksnummer med ein gong.
  - pattern: handling
    id: skade
    tone: primary
    surface: strong
    title: Noko har skjedd?
    primary: {label: Meld skade no, url: "#skade"}
    secondary: {label: Sjå prisen først, url: "#pris"}
---
