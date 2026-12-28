---
title: If
source_url: https://www.if.no/
screenshot_desktop: /screenshots/if-desktop.png
screenshot_mobile: /screenshots/if-mobile.png
archetype: ECOMMERCE
category: FORSIKRING (provisional)
analysed_at: 2026-12-22
confidence: high
---

## Flyt
header > hero_split > shortcut_row > product_tiles > section_cta > article_cards > trust_split > benefit_split > business_split > report_article > footer

## Primitiver
- header layout=list density=logo+segmentnav(Privat/Bedrift/Landbruk/Store)+søk+handlekurv+Logg-inn spacing=tight
- hero_split layout=2-col-split density=heading+ingress+1-cta+rabatt-bubble+mood-image spacing=generous
- shortcut_row desktop_columns=3 density=3service-links(Mine-sider/Meld-skade/Kundeservice) spacing=medium
- product_tiles desktop_columns=3 density=3product-photos+label+arrow spacing=medium
- article_cards desktop_columns=3 density=3cards/image+tittel+utdrag+1-lenke spacing=medium
- trust_split layout=2-col-split density=image+kåring-påstand+1-lenke spacing=generous
- benefit_split layout=2-col-split density=tekst+1-lenke+image spacing=generous
- business_split layout=2-col-split density=tekst+1-lenke spacing=generous
- report_article layout=1-col-band density=heading+lang-utdrag+1-lenke spacing=generous
- footer layout=list density=4grouped-link-cols+country-links+legal spacing=tight

## Anatomi
- header icons=none ctas=1 note=segmentnav øverst, Logg-inn dominant blå knapp, handlekurv-ikon
- hero-split icons=none ctas=1 note=sesong-tekst venstre, stemningsbilde høyre, rund rabatt-bubble overlapp
- shortcut-card icons=above ctas=0 note=ikon+label+pil, hele radboks er lenke, ingen CTA-knapp
- product-tile icons=none ctas=0 note=produktfoto+navn+pil-ned, ingen pris på forsiden
- section-cta icons=none ctas=1 note=en enslig blå knapp samler produktfeltet
- article-card icons=none ctas=1 note=bilde+tittel+utdrag+Les-lenke, redaksjonelt magasin-stoff
- trust-split icons=none ctas=1 note=kåring-påstand (best i test) + Priser-lenke
- footer icons=none ctas=0 note=grupperte lenkekolonner (Jeg-vil/Bra-å-vite/Om-If/Kontakt), ingen CTA-banner

## Anti-mønstre
- never pris på produktflis; kjøp starter med Sjekk-pris, aldri åpen prisliste på forsiden
- never ett hero-budskap; forsiden bærer sesong-hilsen, ikke kampanje-salg
- never produktgrid som e-handel; tre produktbilder + én samle-CTA, ikke kort-med-pris
- never tillit nederst; kåring (best i test) ligger midt i flyten, ikke ved footer
- never generisk lukk; footer er grupperte tjenestelenker, ingen CTA-banner

## Undersider (fra manifest)
- https://www.if.no/privat — Privat: identisk med front (front videresender til /privat-innhold), samme flyt
- https://www.if.no/en/private — English: samme struktur på engelsk (kun desktop-screenshot observert)
- https://www.if.no/privat/forsikring — Alle forsikringer: kategorilisting (kun tittel observert i fetch, layout ikke analysert)
- https://www.if.no/privat/forsikring/bilforsikring — Bilforsikring: produktside med hero+USP-punkter+Sjekk-pris-CTA, tab-ankre (dekning/skadehjelp), 4 fordels-punkter, dekningsmatrise (Ansvar/Delkasko/Kasko/Super), prisfaktorer, FAQ, elbil-seksjon (layout inferred fra tekstuthenting)

## Relasjoner
- Bilde: stemningsfoto øverst i splits (katt under juletre, hund+eier), produktfoto på fliser (bil, stue, hjerte)
- Bilde: vekslende beige split-bånd som rytmebrytere mellom hvite kortfelt
- Lenker: snarvei-bokser med ikon+pil for selvbetjening, redaksjonelle kort for magasin-stoff, grouped links i footer
- Lenker: produktfliser lenker til produktside, artikkelkort til magasin, splits til kåring/fordel Bedrift
- CTA: nøyaktig 1 blå knapp per felt (hero, samle-CTA etter produkter); resten er tekstlenker med pil
- CTA: Sjekk-pris er eneste kjøps-CTA; aldri gjentatt kjøpsknapp per produkt på forsiden

## Sammenligning (mot gjensidige, desktop-opptak)
- Likt: segmentnav Privat/Bedrift/Landbruk, sesong-hero (jul), samlerabatt-budskap, snarvei til Meld-skade/Mine-sider/Kundeservice, kårings-tillit midt i flyten, gruppert lenke-footer
- Forskjell hero: If er lys 2-kolonne tekst/media med rabatt-bubble; Gjensidige er fullbredde bilde + mørk navy tekstflate med versaler
- Forskjell produktinngang: If bruker 3 store produktfoto-fliser; Gjensidige bruker pille-knapper (Bil/MC/Person/Hus/Innbo/Hund/Reise) + samlet-tilbud
- Forskjell midtfelt: If har 3 redaksjonelle artikkelkort (magasin); Gjensidige har 3 fordelskort (Kundebytte/18%-rabatt/skadeoppgjør) + pensjonskalkulator-banner
- Forskjell selvbetjening: Gjensidige har «Kunde hos oss?» pilleke-liste; If har 3 snarvei-bokser øverst

## Uavklart
- Samtykke-håndtering ikke observert (screenshots foreligger ferdig fanget)
- Mobil bekreftet linear stacking (fliser og splits stables, tekst over bilde); pikselmålinger er inferred
- Bilforsikring-side: tabell/faneblad-JS og kalkulatorflyt ikke klikkverifisert, layout inferred fra tekst
- /privat/forsikring-listing og /en/private: kun tittel/struktur observert, ikke analysert
- Mine-sider/handlekurv/kasseflyt ikke analysert
- Kategori: FORSIKRING (provisional) — låst taksonomi dekker ikke forsikring; foreslått etter REISELIV-presedens. Samme vurdering gjelder gjensidige og fremtind
- Archetype: ECOMMERCE — transaksjonelt salg på nett (Sjekk pris og kjøp, handlekurv, priskalkulator), ikke ren info
