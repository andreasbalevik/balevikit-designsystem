# Eksempelsider med Balevikit

Tre eksempelsider bygd av forskingsfunna, med reelle Balevikit-mønster frå
`..`. Kvar side brukar berre mønster frå
`data/patterns.yaml` via `layout: landing`:

- `handverker.md` — lokal byggmeister (Sogn Snikkarlag-funna, P2/P4/P6/P8):
  oppgåver → steg → fakta → handling.
- `forsikring.md` — forsikring med kalkulator (If/Gjensidige-funna, P4/P6/P7/P8):
  valg → fakta → svar → handling.
- `handel.md` — byggevarehandel (XL-BYGG-funna, P4/P6/P8):
  oppgåver → utval → snarvegar → handling.

## Sjå sidene

Kopier filene inn i designsystemet sitt eksempelnettstad og bygg:

```sh
cp eksempel-balevikit/*.md ../exampleSite/content/
cd ../exampleSite && npm run build
```

Eller køyr `hugo server` der for å sjå sidene på `/handverker/`,
`/forsikring/` og `/handel/`.

Filene skriv ingenting til temaroten sjølve; dei ligg her til
gjennomgang før eventuell innlegging.
