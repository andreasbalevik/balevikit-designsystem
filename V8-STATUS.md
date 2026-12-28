# V8 · Arbeidslogg for neste økt

Målet er å finne ut når samme innhold bør ha ulik presentasjon på smal og bred skjerm. Dette er et forsøk i arbeidskopien. Ingen utgivelse eller endring i kundebygg.

## Runde 1 · Utgangspunkt

- Temaets utgangspunkt er 77b7195. Det lå allerede endringer i AGENTS.md, README.md, DESIGN.md og CHANGELOG.md, samt usporede PRINSIPPER.md og .agents/. Bevar dem. Standard eksport av temaet leser HEAD.
- Research ligger i research med V7 som siste lokale versjon. Tallene fra ulike utvalg må holdes atskilt. V8 her betegner forsøket.
- Tidligere kontroll med Jostedal B tok med 12 av 88 sider med to navngitte reiser. Den ordinære stikkprøven tok med fem. Dette måler dekning.

## Runde 2 · Gjennomført

- Sammenlign samme tre sykkeloppgaver med åpne grupper, rader, kort og responsiv visning. Behold lenker, tekster og rekkefølge.
- Kontroller at kontakt kan åpnes med riktig emne ved skriptfeil.
- Sammenhold med lagrede opptak i research. Skill observerte strukturer fra antakelser om hva leseren får til.

## Runde 3 · Resultat og kontroll

- `oppgaver` støtter valgfri `variant: responsive`. Sammenlign i `/patterns/oppgaver/` og åpne YAML fra `/patterns/oppgaver/kode/`. Katalogen og `/landingsside/` deler eksempelinnhold. Tre valg beholder radskillene frem til 48rem, øvrige frem til 40rem. Eksisterende valg er uendret.
- Ved 390 px målte vi 418 px for åpne grupper og 364 px for den responsive listen. Ved 1440 px målte begge 129 px. Minste målte kontrast for lenker og forklaringer i oppgavegruppen på hele landingssiden var 5,93:1. Dette gjelder standardprofilen.
- `contact-email` viser en lenke med emne før skriptet starter. Testen prøver også blokkert og avslått JavaScript. Ved første prøve måtte besøkende selv skrive «Elsykkel» i meldingen. Runde 4 endret dette.
- Skillen i `.agents/skills/p-balevikit/references/designsystemet.md` beskriver nå sammenligning av to oppsett. Den installerte skillen er lenket hit.
- Researchens nye filer ligger i [valgstrukturer](research/notes/v8/valgstrukturer.md), [utprøving](research/notes/v8/utproving.md) og de to skriptene nedenfor. 11 av 30 mønsterfiler har begge registreringene. Inspiser treffene manuelt før de brukes. Fire utvalgte nettsteder har åtte dokumenterte opptak.

### Gjenta fra temaroten

```sh
(cd research && python3 -B scripts/check.py && python3 -B scripts/analyze_choice_layouts.py && python3 -B scripts/compare_choices.py)
(cd exampleSite && python3 tests/build.py)
git diff --check
```

For nettlesertesten, bygg og start en lokal tjener fra exampleSite i en egen terminal.

```sh
cd exampleSite
dest=$(mktemp -d)
npm run build -- --destination "$dest" && python3 -m http.server 13782 --bind 127.0.0.1 --directory "$dest"
```

Fra temaroten på denne maskinen kan testen bruke samme Puppeteer-installasjon som researchen.

```sh
NODE_PATH="$PWD/research/scripts/screenshots/node_modules" CHROMIUM_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node exampleSite/tests/journey.cjs http://127.0.0.1:13782/
```

Testene passerte ved 320, 390, 640, 767, 768, 1024 og 1440 px. Testen følger tastaturveien fra Elsykkel til et lokalt utkast. Ingen e-post ble sendt. Det er ikke gjennomført deltakerprøve, skjermlesertest eller full kontroll av alle fargeprofiler.

## Runde 4 · Valg gjennom hele besøket

- Kontakt i eksempelverkstedet bruker nå tre direkte adresser fra `exampleSite/data/workshop.yaml`. Testen følger Elsykkel med tastatur, sjekker riktig målavsnitt og neste Tab, og skriver bare «Motoren stopper.» i meldingen. Emnet inneholder Elsykkel. Den tester alle tre direkteadresser, generell kontakt og e-postlenker med skript avslått og blokkert. Løsningen i eksemplet er valgfri. Den endrer ingen eksisterende kundesider.
- [Sammenligning av HI, Digdir og Arbeidstilsynet](research/notes/v8/datoledede-rader-og-kort.md) og [lokal prøve med tre turer](research/notes/v8/kalenderforsok.md). På `/patterns/kalender/` kan du nå sammenligne datoliste med `variant: cards`. Radene var kortest ved 390 px, kortene ved 1440 px. Brukeroppgaven avgjør hva som bør komme først.
- I fotoguiden ble det stående utsnittet vist kvadratisk. Sekundærbilder i `hovedsak` og bilder i `bildeliste` kan nå få egen `ratio`. Vi kontrollerte at portrettet vises i 80 × 120 og nabobildet i 80 × 80.
- Kjør de samme kommandoene som i runde 3. Byggtesten passerer for 88 sider, 6 kontaktskjemaer og 25 mønstre. Nettlesertesten omfatter også kalenderen og kontakt med alle sju bredder i standardprofilen.
- Med samme NODE_PATH og CHROMIUM_PATH som over, kjør `node exampleSite/tests/task_counts.cjs` uten en annen parallell Hugo-bygging. 2, 4 og 7 oppgaver × 8 bredder × 2 tekststørrelser passerte. Testen setter rotens skriftstørrelse til 200 % og dekker ikke full nettleserzoom. Sju valg gir en siste rad med ett element. Vi beholdt lik bredde fordi ingen tjeneste er prioritert.

## Neste økt

1. Les AGENTS.md og research/AGENTS.md i samme repo. Standardeksporten tar fortsatt utgangspunkt i siste commit.
2. Gjennomfør deltakerprøven i kalenderforsok.md når deltakere er tilgjengelige. Før det kan forsøket utvides med én og åtte turer, en lang tittel og et manglende sted.
3. Prøv tre bildegrupper i bildetema ved 768 px og full nettleserzoom. Sammenlign sju like valg med meningsfulle grupper der innholdet gir grunnlag for gruppering.
4. Kontroller en ny kundekopi med preview og navngitte reiser før utgivelse. Ingen kundesider, utgivelsesnumre eller Git-commits er endret.

## Runde 5 · Samlet arbeidsområde

Arbeid i temaroten på `main`. Researchen ligger i `research/` med egne Hugo-innstillinger og egne versjoner. Begge skills er samlet i `.agents/skills/`. Kjør `make check`, `make visual-test` og ved behov `make pilot-test`. Se README for forutsetninger. V8 er fortsatt et forsøk.

Importen bygger på arbeidskopien til `andreasbalevik/hugo-design-patterns-research` ved `e3b42ea81f646a66c19aab31a28e2f001bf64aa7` inkludert lokale researchendringer og upubliserte filer. Ved sammenslåingen tok vi også inn GitHub-versjonen `9aabe62`, inkludert den publiserte V6-studien og utgivelsestesten. V6 følger det publiserte arkivet. Det tidligere identitetsutkastet ligger i research/notes. Se det gamle GitHub-repoet for historikk og andreasbalevik/skytemaal for det separate prosjektet. Nye V7-testopptak legges i den ignorerte byggmappen. Opprinnelige skjermbilder og versjonsfiler er bevart.
