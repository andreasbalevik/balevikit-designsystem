# Loop: research → release → adapt (kanonisk runbook)

Arbeidsløpet går fra nye kilder til en verifisert researchversjon. Ved
ferdigstilt versjon spør vi om funnene også skal overføres til temaet.
Se `AGENTS.md` for filmal og `scripts/patterns.yml` for mønsterdefinisjoner.

## Steg 1 — Finn arbeid (`make pending`)

`python3 scripts/check.py` melder PENDING (mangler analyse), STALE (>180 dager)
og NOSHOT (mangler skjermbilde/manifest). Alt annet er ferdig arbeid.

## Steg 2 — Fang evidens

`node scripts/screenshots/capture.mjs --slug <slug>` fanger forside +
inntil 4 undersider (desktop+mobil) og skriver `<slug>.manifest.json`.
Samtykke avvises alltid (Avvis, aldri Godta). Er skjermbilder blokkert
(bot-wall), bruk tekstuthenting og merk `screenshots: blocked` i `sites.yml`.

## Steg 3 — Analyser og skriv mønsterfil

Les lokale skjermbilder + manifest først, hent URL-en, dekonstruer struktur
(flyt, primitiver, anatomi, anti-mønstre) og klassifiser med låst taksonomi
(se skillen `x-design-patterns-research`). Skriv `content/patterns/<slug>.md`
per mal i `AGENTS.md`, inkludert Relasjoner- og Undersider-seksjoner.

### Kontroller komposisjonen

Sammenlign samme tre sammenhengende felt på bred skjerm og mobil. Noter hva som holder dem sammen, hva som skiller dem og hva som mangler i opptaket under Komposisjon i mønsterfilen. Registrer synlige kolonner separat fra antall kort. Ved nye opptak må målepunktene i `scripts/measure_composition.py` sjekkes manuelt på nytt. Kjør med Python 3 og enten macOS sips eller Pillow. Behold måling, tolkning og testresultat adskilt.

Kjør `ruby scripts/composition_trial.rb` med installert exampleSite i temaroten for tre tilfeldig nummererte sider. Server den utskrevne katalogen lokalt. Fasit ligger i en separat JSON-fil ved siden av katalogen.

Ved analyse av visuell identitet, sammenlign logo, gjentatte farger, typografi, motiv og handlinger i begge bredder. Oppdater [identitet](content/identitet.md) med kilder, avvik og usikkerhet. Skill dokumenterte profilverdier fra forslag.

## Steg 4 — Tell på nytt (deterministisk)

Kjør `ruby scripts/recount.rb --write` og deretter `ruby scripts/recount.rb` for å kontrollere tabellen. Ruby bruker standardbiblioteket YAML. Ett treff per nettsted og regel i `scripts/patterns.yml`. Tre treff i en kategori gir standard, tre fordelt på flere gir kjerne. Behold moteksempler.

Kjør `python3 scripts/audit_variation.py` separat for nabopar. Sammenlign bare registrerte naboer med entydig kobling mellom Flyt og Primitiver. Skill treff på enkeltkort i hero fra treff på selve åpningen.

## Steg 5 — Revider prinsipper ved behov

- Nytt mønster over terskel: legg til i `core_principles`/kategori-regler
  og vurder om `content/prinsipper.md` (P1–P9) trenger ny ID eller skjerpet regel.
- Prinsipp under terskel etter nye data: nedgrader til observasjon, behold
  historikken — slett aldri evidens.
- Ny kategori-kandidat: merk provisional, spør brukeren før taksonomiendring.
- Skriv endringen i `content/prinsipper.md` med dato og belegg.

## Steg 6 — Release (`make release`)

Frys analysen: kopierer oppskrift/prinsipper/relasjoner/`sites.yml` til
`content/versjoner/vN/`, stiller `status.json` (skjema under), bumpen
`data/latest.json`. Fyll `status.json` (statuser, kandidater, notater),
bygg med `hugo --gc`. Publiserte versjoner redigeres aldri.

### status.json-skjema (`scripts/status-schema.json`)

`version` (int) · `date` (YYYY-MM-DD) · `sites_analyzed` (int) ·
`principles[]`: {`id` (P+n), `status` (new|changed|unchanged|retired),
`mapping` (temapartialsom stier, tom = prosess/lokal regel),
`theme_status` (covered|partial)} · `candidates[]`: {`id`, `evidence`,
`recommendation`} · `notes` (string). `make check` validerer nyeste versjon.

Når statusfilen er ferdig og `make check` har passert, oppgi den nye versjonen og oppsummer hvilke prinsipper eller funn som er relevante for Balevikit. Spør deretter «Vil du at jeg også oppdaterer Balevikit-designsystemet med endringene fra vN?» Spør ved ferdigstilt utgivelse. Hvis brukeren allerede har godkjent overføringen for den aktuelle versjonen, gå direkte til steg 7.

## Steg 7 — Oppdater Balevikit etter godkjenning

Bruk temaroten `..` og les AGENTS.md, DESIGN.md og data/patterns.yaml. Vurder endringene i den avtalte utgivelsen mot eksisterende komponenter. Bruk `python3 scripts/check_designsystem.py --sync-principles` for å oppdatere temaets `PRINSIPPER.md` når `content/prinsipper.md` samsvarer med prinsippene i versjonen. Kjør deretter `python3 scripts/check_designsystem.py` for å kontrollere kopien og stiene i siste status.json. Beskriv variantvalg i DESIGN.md og dokumenter synlige endringer i CHANGELOG.md.

Bygg i designsystemets exampleSite med `python3 tests/build.py`. For å kontrollere variantene i bygget katalog kjører du `npm run build` der og deretter `python3 scripts/check_designsystem.py ../exampleSite/public/patterns/oppgaver/index.html` fra research/. Kontroller også mobil, stor skjerm, tastatur og kontrast. Noter udekkede punkter. Dette repoet har ingen npm-kommando for synkronisering.

## Ferdig når

Researchversjonen er ferdig når `make check` har passert og versjon, status og tellinger er kontrollert. Oppsummer og avklar overføring til Balevikit. Når overføringen er godkjent, kontroller også komponentstier og eksempelsiden i steg 7. Behold tidligere versjoner uendret.
