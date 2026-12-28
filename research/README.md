# Design Patterns Research

Internt forskningsprosjekt: kartlegger komposisjonsmønstre på ekte nettsider
og koker dem ned til én oppskrift ([recipe](content/recipe.md)) for å bygge
gode sider uten å gjenta seg selv. Kryss mot
[`x-design-patterns-research`](../.agents/skills/x-design-patterns-research/SKILL.md)
for metoden (taksonomi, vekting, designsystem-kobling).

Les [Fra observasjon til seksjonskomposisjon](RETNING.md) for valg av mønster, sammenligning av varianter og vurdering av hele sider.

Kjør kommandoene nedenfor fra `research/` med mindre annet er oppgitt. Fra temaroten kan du kjøre `make check` for begge nettstedene. [V8-forsøkene](notes/v8/) og [V7-arbeidsnotatene](notes/v7/) ligger utenfor Hugo-innholdet. Oppdater arbeidsfiler her i stedet for i det tidligere research-repoet.

## Oppsett

| Fil/Mappe | Rolle |
|---|---|
| `sites.yml` | Liste over sider som skal analyseres (`enabled: true` = med i triggen) |
| `content/patterns/<slug>.md` | Mønstre per enkelt side (klassifisering, flyt, primitiver, anatomi, anti-mønstre, uavklart) |
| `content/recipe.md` | Funn og tellinger fra `ruby scripts/recount.rb --write` |
| `content/oppskrift.md` | Kombinasjoner for `balevikit-designsystemet` |
| [Visuell identitet](content/identitet.md) | Fargebruk, typografi og bilder på tvers av bransjer |
| `content/prinsipper.md` | Generelle prinsipper (P1–P9) mappet mot Balevikit — kanonisk for designsystemet |
| `content/relations.md` | Relasjonsmønstre: jobb → sammensetning (bilde, lenker, CTA) |
| `scripts/check.py` | Deterministisk trigger-halvpart: lister PENDING/STALE sider |
| `content/versjoner/vN/` + `data/latest.json` | Frosne, publiserte analyseversjoner. Kjør `make release` og `make check`. Spør om overføring til Balevikit når utgivelsen er ferdig. |
| `static/screenshots/` | Frosset visuell evidens: fullside desktop+mobil for forside + inntil 4 undersider per side, med `<slug>.manifest.json` (`make screenshots`) |
| `Makefile` | `make pending` / `make research` / `make build` / `make serve` |

## Trigger

```bash
make pending     # hvilke sider mangler analyse eller er >180 dager gamle?
make research    # skriver prompten du limer inn i agenten
```

Lim prompten inn i agent-chatten (krever skillen `x-design-patterns-research`).
Agenten henter pending sider, skriver mønsterfiler og oppdaterer tellingene i
`content/recipe.md` — arbeidsflyten står i [AGENTS.md](AGENTS.md).

Legge til en ny side? Én blokk i `sites.yml` med `slug`, `name`, `url`,
`category_hint`, `enabled: true` — så `make pending`.

## Hugo

Minimal Hugo uten tema (internt verktøy; bytt til balevikit-tema om det skal
publiseres). `make build` bygger til `public/`, `make serve` serverer på
127.0.0.1:1314.

## v6 · Fra første valg til riktig sted

[Studien](content/nettsted.md) skiller de 23 forsidene i registeret fra [15 nye lenkeveier](content/brukerreiser.md). De fem bransjene er utvalg for denne studien. De endrer ikke taksonomien i sites.yml.

Kjør `make check` og `python3 scripts/check_designsystem.py`. Ved neste versjon kopierer `make release` alle analysekapitler rett under content/ unntatt filer med innledende understrek. Det omfatter nettsted.md og nye kapitler. Fyll ut status.json før publisering. Testen bruker en midlertidig kopi og lar tidligere versjoner ligge.
