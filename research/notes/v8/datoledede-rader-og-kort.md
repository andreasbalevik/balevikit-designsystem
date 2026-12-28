# Datoledede rader og arrangementskort

Sammenligning av forsidenes lokale desktop- og mobilopptak fra Havforskningsinstituttet (HI), Digdir og Arbeidstilsynet. Opptakene er 1440 px og 390 px brede. Spørsmålet er når datoen bærer oversikten, og når et arrangement får en mer selvstendig kortflate.

## Observerte forskjeller

| Kilde og valggruppe | Bred skjerm | Mobil | Belegg |
| --- | --- | --- | --- |
| **HI · Kommende arrangementer** | To datoledede rader: dag/måned og tid står i en smal venstredel; tittel og sted står ved siden av. Et eget mørkeblått seksjonsbånd leder til hele arrangementoversikten. | De to arrangementene står fortsatt som rader med dato, tid, tittel og sted. De er skilt med linjer, uten bilde eller individuell kortflate. | [Desktop](../../static/screenshots/hi-desktop.png), [mobil](../../static/screenshots/hi-mobile.png); [mønsterfil: Flyt, Primitiver, Anatomi](../../content/patterns/hi.md#primitiver). |
| **Digdir · Arrangement** | Tre rader i én liste. Gul datoblokk ligger til venstre for tittel, tid, sted, emner og eventuell ekstern merking. | Hvert arrangement får en synlig ramme; datoen blir et gult toppbånd, metadata følger under tittelen. Det er fortsatt datoen som åpner hvert element. | [Desktop](../../static/screenshots/digdir-desktop.png), [mobil](../../static/screenshots/digdir-mobile.png); [mønsterfil: Primitiver og Komposisjon](../../content/patterns/digdir.md#primitiver). |
| **Arbeidstilsynet · Lære noe nytt?** | Tre like store hvite kort ligger side om side i et gult felt. Format/arena, tittel, dato, klokkeslett og sted står samlet i hvert kort. | Kortene stables loddrett. Hvert arrangement beholder sin egen flate og hele tekst-/metadataenhet; datoen står sammen med tid og sted i kortinnholdet. | [Desktop](../../static/screenshots/arbeidstilsynet-desktop.png), [mobil](../../static/screenshots/arbeidstilsynet-mobile.png); [mønsterfil: Primitiver, Anatomi og Komposisjon](../../content/patterns/arbeidstilsynet.md#primitiver). |

## Kort sammenligning: arrangementer og redaksjonelle saker

I alle tre opptakene står bildebaserte nyhetssaker i kort med foto, tittel og noe mer kontekst. Det gjør kontrasten innen hvert nettsted synlig:

- **HI:** de prioriterte nyhetssakene har foto og utdrag; kommende arrangementer bruker kompakte dato/tid/tittel/sted-rader. Rapporter er enda tettere: rapporttype, dato og lenketittel uten bilde. Mobilopptaket viser samme forskjell etter at innholdet er stablet.
- **Digdir:** nyheter har bilde, dato, tittel og utdrag. Arrangementene har dato, tittel, tid, sted og emne. De får ikke nyhetskortets bilde, men får en datoblokk som kan leses før resten.
- **Arbeidstilsynet:** både nyheter og arrangementer ligger i kortform, men bare nyhetskortene har foto. Arrangementskortene bruker format, tittel og tid/sted-data. På mobil blir de én kolonne, mens hvert kort fortsatt er et samlet arrangement.

En forskjell som er verdt å holde fast ved: Digdir har også tre arrangementer, men bruker datoledede rader der Arbeidstilsynet bruker tre kort. Antall elementer alene forklarer altså ikke den observerte forskjellen. Kildene viser ikke om den skyldes prioritering, komponentvalg, innholdslengde eller en lokal designprofil.

## Avgrenset arbeidshypotese

- Prøv en **datoledet liste** når dato/rekkefølge er første skille leseren trenger, og tittelen med et lite sett metadata kan leses i samme linje eller blokk. Behold en tydelig datoankring når listen blir smal.
- **Arrangementskort** er en observert variant når hvert arrangement får sin egen flate. Ikke anta at mange metadatafelt alene krever kort: Digdir viser dato, tid, sted, emne og ekstern merking i en rad. Arbeidstilsynet viser samme type arrangement som kort. Test strukturen med samme innhold før du velger.
- Prøv **bildekort** for redaksjonell sak når motiv, tittel og utdrag sammen gir nødvendig kontekst. At en sak er datert, betyr ikke i seg selv at den trenger en datoledet rad.
- Ikke la skjermbredde alene bestemme innholdsprioritet. Digdir endrer datoens plassering fra venstre felt til toppbånd, mens HI holder listeformen og Arbeidstilsynet holder kortformen.

Dette er forslag til videre prøve, ikke en validert regel. Arbeidstilsynet viser at en datoledet rad ikke er den eneste observerte formen for arrangementer. HI har bare to synlige kommende elementer; Digdir og Arbeidstilsynet har tre hver. Tre er for få sider til å forklare årsaken.

## Unntak og usikkerhet

- Opptakene dokumenterer bare sidene og tilstandene vist. De fastslår ikke at kortene eller radene er ett semantisk lenkemål, eller hvordan skjermleser-/tastaturflyten oppfører seg.
- Cookie-dialogen på HI dekker deler av toppen i begge opptak. Arrangement og rapportseksjoner ligger lenger ned og er synlige. HI-filens eldre `Uavklart`-tekst sier at layout ikke var visuelt kontrollert; den senere Komposisjon-delen viser til skjermbildene. Her bruker vi bare det som faktisk er synlig i de lokale bildene.
- Digdir og Arbeidstilsynet har også tekstbaserte rapport-/kontaktfelt. Kort er ikke et generelt svar for alt innhold som har metadata.
- Dette er tre norske offentlige nettsteder fanget 22. desember 2026. Utvalget er lite og ikke tilfeldig. Det sier ikke hvilken struktur som gir raskest eller sikrest oppgaveløsing.

## Test som kan endre anbefalingen

Bygg rad- og kortversjoner av samme kommende-arrangement-gruppe, med samme titler, datoer, klokkeslett, steder, emner og lenketekst. Prøv dem ved 1440 px og 390 px med oppgaver som krever å (1) finne neste arrangement, (2) finne et bestemt sted eller tema og (3) finne én lang tittel. Tilfeldig fordel visningsrekkefølge. Mål riktig valg, første feilklikk og tid til åpning. Gjenta med én, tre og åtte elementer, lange titler og manglende sted. Se særlig om datofeltet forblir koblet til riktig tittel ved linjebrudd. Kontroller tastatur og 200 % zoom separat. Hvis kort gir like raskt og sikkert oppslag som rader selv med mange korte arrangementer, eller rader gjør det vanskeligere å skille rike arrangement fra hverandre, må arbeidshypotesen justeres.
