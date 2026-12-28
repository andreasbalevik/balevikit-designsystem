---
title: Kantega
source_url: https://www.kantega.no/
archetype: SAAS_PRODUCT
category: KONSULENT_B2B
analysed_at: 2026-12-22
confidence: high
screenshot_desktop: /screenshots/kantega-desktop.png
screenshot_mobile: /screenshots/kantega-mobile.png
---

## Flyt
hero > intro_positioning > service_grid > project_grid > quote_person > summer_cta > blog_grid > careers_split > courses_events > contact_person_cta

## Primitiver
- hero layout=single-col-narrow density=~26w/0cta/2img spacing=generous
- intro_positioning layout=single-col-narrow density=~42w/2cta spacing=generous
- service_grid layout=3-col-card-grid density=6cards/1section-cta spacing=medium
- project_grid layout=list density=4cases/1explicit-cta spacing=medium
- quote_person layout=single-col-narrow density=~22w/0cta spacing=generous
- summer_cta layout=2-col-split density=~42w/2cta spacing=generous
- blog_grid layout=3-col-card-grid density=3cards/1section-cta spacing=medium
- careers_split layout=2-col-split density=~50w/2cta spacing=generous
- courses_events layout=2-col-split density=2cards/2cta spacing=medium
- contact_person_cta layout=single-col-narrow density=~35w/2cta spacing=generous

## Anatomi
- hero icons=none ctas=0 note=H1+subcopy+2 people photos
- intro_positioning icons=none ctas=2 note=heading+para+dual text links
- service_grid icons=none ctas=7 note=5 service title+desc links+section link+contact card
- project_grid icons=none ctas=1 note=4 cases client-tag+title+desc; only first explicit CTA in fetch
- quote_person icons=none ctas=0 note=blockquote+name/role attribution
- summer_cta icons=none ctas=2 note=eyebrow+heading+para+photo
- blog_grid icons=none ctas=1 note=3 cards Blogg-tag+title+excerpt+author/date
- careers_split icons=none ctas=2 note=eyebrow+heading+para+photo
- courses_events icons=none ctas=2 note=2 image cards Arrangementer/Kurs each 1 CTA
- contact_person_cta icons=none ctas=2 note=named sales director email+phone no form in fetch

## Anti-mønstre
- never blog/editorial before service+project proof in flow
- never service list ending without contact CTA card
- never consecutive conversion banners without intervening proof/content section
- never generic unnamed final CTA; final contact names person+role+direct contacts
- never pricing/cart/search hero on this consultancy homepage
- never dense paragraph wall for services/projects/blog; each grouped into repeated cards/list items

## Mapping
- hero -> hero_people + spacing_section
- intro_positioning -> intro_cta_pair
- service_grid -> service_grid + service_contact_card
- project_grid -> project_grid + case_card
- quote_person -> quote_person
- summer_cta -> cta_banner
- blog_grid -> blog_grid + editorial_card
- careers_split -> careers_split
- courses_events -> event_course_cards
- contact_person_cta -> contact_person_cta

## Relasjoner
- Bilde: 2-kolonne split tekst/media
- Bilde: mennesker/folk på bilde (hero/sitat)
- CTA: nøyaktig 1 per kort
- CTA: på seksjonsnivå («se alle») i tillegg til kort
- CTA: navngitt person med direkte kontakt

## Uavklart
- Header/nav/footer not present in fetched markdown, so FLOW starts at observed hero; header/footer existence not invented.
- Exact visual column counts, spacing scale, and icon rendering not verifiable from markdown fetch; layouts/spacing inferred from content grouping/order in fetched text.
- Possible JS-rendered carousel/interaction for 2 hero images and any hero primary CTA not present in fetched text cannot be confirmed or excluded.
- Image-to-text grouping for quote_person/summer_cta inferred from markdown order around blockquote and photo.

## Komposisjon · 22. desember 2026

**Introduksjon → presentasjon → tjenester**

[Bredt opptak](/screenshots/kantega-desktop.png) · Et portrett til høyre og et gruppefoto til venstre bytter side. Tjenestene står åpent på rosa flate med illustrasjon og tekst.

[Mobil](/screenshots/kantega-mobile.png) · Bildene ligger over hvert sitt budskap. I tjenestelisten flyttes illustrasjonen til venstre for den samlede teksten. Flere senere motiv er uskarpe.

Ved avvik fra tidligere teksttolkning gjelder opptaket for synlig plassering.
