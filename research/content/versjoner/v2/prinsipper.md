---
title: Prinsipper — generelle og mappet
---

Generelle komposisjonsprinsipper, destillert fra 14 analyserte sider og
etterprøvd visuelt mot 9 skjermbilder. Formulert uten stedsnavn: hvert
prinsipp har fast ID, regel, hvorfor, Balevikit-mapping og dekningsstatus.
Kanonisk referanse for designsystemet — se også [oppskriften](/recipe/) og
[relasjonsmønstrene](/relations/).

## P1 — Ramme først

Regel: hver side åpner med header (logo + søk + meny + språk, pluss
innlogging/publikumsvelger der det finnes) og lukker med grupperte
footerlenker (om nettstedet / om virksomheten / kontakt / snarveier).
Hvorfor: besøkende leter etter rammen før innholdet; 7/11 offentlige har
header-kontroller, 7/11 gruppert footer.
Balevikit: `layout/header.html` (Hugo-meny, handlinger, språkvelger,
mobilmeny under 1024 px) + `layout/footer.html` (1–3 kolonner med kontakt,
lenker, åpningstider). Spenning: forskningen fant 3–4 grupper; temaet
støtter 1–3 kolonner + eget kontaktfelt — fjerde gruppe løses som kontakt.
Status: dekket.

## P2 — Oppgave før redaksjonelt

Regel: oppgaveinngang (tjenester, verktøy, søk) kommer før nyheter på
offentlige forsider; nyheter-først er et bevisst unntak, ikke default (8/11).
Hvorfor: besøkets jobb slår aktualitet.
Balevikit: prosess, ingen komponent — håndheves av rekkefølgen i
oppskriften og QA-portene. Status: dekket som regel, ingen komponent
trengs.

## P3 — Hero er en inngang, maks 2 CTA-er

Regel: hero er spørsmål, tittel eller kort misjon med 0–2 CTA-er; aldri
CTA-klynge (11/17). Søkehero bare når leting *er* oppgaven (2/11); ellers
header-søk + oppgavekort.
Balevikit: `components/hero.html` (`primary`/`secondary` CTA-er) med
variantene `hero/banner.html` og `hero/image.html`. Visuelt bekreftet:
mørk hero med personbilde (B2B), avrundet bilde-split med doble
publikums-CTA-er, bildehero med tjenestekort oppå. Status: dekket.

## P4 — Fast kort-anatomi, roterende presentasjon

Regel: kort = media ELLER ikon øverst → tittel som eneste lenke → maks
~30 ord → dato/meta der relevant → nøyaktig 1 CTA (12/17 3-kolonne, 11/12
1 CTA/kort). Presentasjonen (grid, tabs, liste) roterer; anatomien endres
aldri.
Balevikit: `components/card.html` håndhever dette allerede — tittel
påkrevd, `src` XOR `icon`, én destinasjon, `linkLabel` påkrevd ved
lenket innhold, overskriftsnivå 2–6. Bilder via
`components/images/image.html` (alt-tekst påkrevd). Status: dekket og
håndhevet i kode.

E-handel (2026-12-22, 3/3 nye sider): pris + rating erstatter
utdraget mellom tittel og CTA på produktkort; anatomien ellers uendret.

## P5 — Rytme: aldri to like vekter på rad

Regel: naboseksjoner avviker i form OG visuell vekt; maks ett
fullbredde-element per side (split-veksling 13/17, uttalt anti-mønster
5/11). Visuelt bekreftet: beige/fargede kortflater grupperer, oransje
datoblokker og røde varselrammer bærer tyngde.
Balevikit: `section-space` + `grid-12`/`container-page` for form;
`bg-dominant`/`bg-surface`/`bg-secondary` + `shadow-sm/md/lg` for vekt;
`rounded-lg` på kort. Spenning: temaet forbyr hover-løft — visuell vekt
kommer fra flate og farge, ikke elevasjon. Status: dekket.

## P6 — Homogene seksjoner, daterte ting som rader

Regel: én innholdstype per seksjon (nyheter, arrangementer, rapporter,
frister, ledige stillinger) — aldri blandet feed (7/11). Daterte elementer
er listerader med datoblokk + tittel + meta (6/11), visuelt bekreftet som
solide fargeblokker.
Balevikit: kort-grid for samlinger; rader bygges lokalt per nettsted
(f.eks. सेवices-lister med `border-b`, `check-item.html` for
ikonrader). Mangler: egen datoblokk- og fanekomponent — kandidat for ny
Balevikit-pattern. Status: delvis dekket.

## P7 — Lenkeoversikt etter etikettstyrke

Regel: selvsagte etiketter → bare temaord; forklaringskrevende →
ikonkort med tittel + én linje; 5+ grupper → faner over samme grid;
hjelpelenker → tette tekstlenker med pil. Visuelt bekreftet: sirkulære
ikon-sirkler foran emneetiketter, innrammede knapper for handlinger.
Balevikit: `components/icon.html` (Heroicons Outline via
`components/icon.html`, `size-8 text-primary` på kort) + `card.html`;
tekstlenker med `link-action` + `arrow-right`. Mangler: fanekomponent —
samme kandidat som P6. Status: delvis dekket.

## P8 — Stille avslutning

Regel: én rolig lukkeblokk (kontakt, navngitt person med direkte kontakt,
eller én-linjes nyhetsbrev) — aldri generisk CTA-klynge eller andre
banner (B2B navngitt kontakt 1/1; nyhetsbrev én linje 3/11).
Balevikit: footerens kontaktfelt + `params.phone_sms`; navngitt kontakt
bygges lokalt per nettsted. Mangler: nyhetsbrev-blokk og
publikums-toggle som gjenbrukbar pattern. Status: delvis dekket.

## Dekning begge veier

Komponenter uten prinsipp (beholdes, ingen regel trengs ennå): `faq.html`,
skjemaklasser (`.field*`), `to-top-button.html`, språkvelger, mobilmeny,
karusell, `prose-content.html`. Nye pattern-kandidater fra forskningen:
faner, datoblokk-rader, statistikkbar, nyhetsbrev-blokk,
publikums-toggle. Visuell verifisering 2026-12-22 (9 bilder): bekreftet
P1, P3–P5, P7; korrigert (Mattilsynet: fotohero + ikonetiketter, ikke
tekstliste; Kartverket: tjenestekort oppå heroen, ikke etter; CTA-er er
innrammede knapper, ikke fylte).
