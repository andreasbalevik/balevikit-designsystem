# Lokale forhåndsvisninger for v7

Pilotene bygger hele de to lokale kundesidene fra kopier med Balevikit-revisjon `77b7195`. Jostedal har to alternative innganger til modellvalget. Røyrvik prøver det samme beslutningsgrunnlaget med faglenker. [Briefen](BRIEF.md) beskriver oppgavene, og [resultatene](../../content/sideforlop.md) knytter dem til resten av researchen.

Kjør fra `research/`. Bygget bruker kundemappene `../../hugo-jostedal-industrier.no` og `../../hugo-royrvik-bygg-og-betong`, installerte npm-avhengigheter fra disse mappene og temaet i `..`. Det eksporterer den oppgitte temarevisjonen og bygger fra midlertidige kopier. Kjør verifikasjonen før du starter en vedvarende forhåndsvisning, siden begge bruker de samme portene.

```sh
ruby experiments/v7/build.rb
node experiments/v7/verify.cjs
node experiments/v7/verify.cjs --serve
```

| Utkast | Åpne |
| --- | --- |
| Jostedal A · velg kategori | [Lokal forhåndsvisning](http://127.0.0.1:1321/) |
| Jostedal B · samlet modelloversikt | [Lokal forhåndsvisning](http://127.0.0.1:1322/) |
| Røyrvik · direkte faglenker | [Lokal forhåndsvisning](http://127.0.0.1:1323/) |

Hugo-utgaven ligger under `experiments/v7/public/`, med målinger i `checks.json`. Skjermbildene ligger under `experiments/v7/public/screenshots/` ved nye tester. Opprinnelige opptak ligger i `static/screenshots/v7-pilot/`. Bygget kontrollerer ankere, ID-er, overskrifter og interne lenker for alle sider. Nettleserkontrollen bruker den lokale Chrome-installasjonen, det eksisterende Puppeteer-oppsettet og måleskriptet fra repoets `p-balevikit`.

Jostedal klargjør bare et lokalt utkast med testdata via den eksisterende e-postkomponenten. Den synlige kartlenken er tilgjengelig uten å laste inn det opprinnelige kartfeltet. Røyrvik kontrollerer telefonlenken uten å ringe. De produkt- og fagspesifikke kontaktadressene er pilotruter. Kildesidene har fremdeles generelle kontaktinnganger.
