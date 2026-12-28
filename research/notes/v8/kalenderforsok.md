# Samme tre fototurer i rader og kort

I [gjennomgangen av HI, Digdir og Arbeidstilsynet](datoledede-rader-og-kort.md) har to nettsteder like mange arrangementer og ulik presentasjon. Derfor prøvde vi to oppsett med de samme tre fototurene i Balevikit. Tittel, dato, klokkeslett, sted, beskrivelse og lenkemål kommer fra én seksjon i `exampleSite/content/fotoguide.md`.

## Hva vi målte

Kjør `exampleSite/tests/journey.cjs` mot et lokalt produksjonsbygg som beskrevet i temaets README. Åpne `/patterns/kalender/` og utvid «Vis de samme turene som kort». Tabellen viser høyden i CSS-piksler på de to listene i katalogen. Målingene kommer fra lokal Chrome med standardprofil og redusert bevegelse. Vindusbredden inkluderer katalogens meny og marger.

| Vindusbredde | Rader | Kort |
| ---: | ---: | ---: |
| 320 | 519 | 750 |
| 390 | 454 | 663 |
| 640 og 767 | 426 | 495 |
| 768 | 426 | 289 |
| 1024 og 1440 | 426 | 238 |

Når kortene får plass ved siden av hverandre, snur forskjellen i høyde. Radene gir datoen førsteplassen ved alle bredder. Kortene gir tittelen førsteplassen. Å bytte automatisk etter bredde vil derfor også endre hvilken opplysning leseren møter først. I forsøket velger redaktøren hva som bør stå først.

Kontrollen sammenligner titler, maskinlesbare datoer, tid og sted, lenkemål og tastaturrekkefølge. Den måler også kontrast på lenker og avsnitt. Testen dekker én fiktiv kalender med tre arrangementer.

## Neste forsøk

Gi én gruppe radene og en annen gruppe kortene. Fordel oppgaver og bredder likt. Be deltakerne først finne turen 2. mai eller oppgi møtestedet for «Finn linjene i vannet». Bytt hvilken oppgave som kommer først mellom deltakerne. Registrer første svar, tid og feilvalg. Fasit er «To bilder fra samme sted» og «På stien langs elva». Mål frem til svaret i oversikten fordi målsidene i eksemplet er fotoøvelser. Registrer om deltakeren forventet påmelding.

Vurder riktig svar før tidsbruk. Hvis kort gir minst like mange riktige datosvar og kortere tid, må vi revurdere rådet om rader for datooppslag. Gjenta med lange titler og åtte arrangementer før anbefalingen utvides. Ingen deltakere har prøvd disse oppgavene ennå.
