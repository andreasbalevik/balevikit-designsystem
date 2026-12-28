---
title: Oppskrift — de vitale fem
---

# Oppskrift — de vitale fem

Koket ned fra 17 analyserte sider (11 `PUBLIC_INFO`/`KOMMUNE_STAT`, 1 `SAAS_PRODUCT`/`KONSULENT_B2B`, 2 `EDITORIAL`/`REISELIV`, 3 `ECOMMERCE`/provisorisk). Detalj per side ligger under [Mønstre per side](/patterns/). Tellingene under markørene oppdateres av research-triggeren.

COUNTS:START

| Mønster | Område | Treff |
|---|---|---|
| `pat_two_col_split_alternation` | ALL | 13 |
| `pat_three_col_card_grid` | ALL | 12 |
| `pat_grouped_footer_columns` | PUBLIC_INFO | 11 |
| `pat_hero_max_two_cta` | ALL | 11 |
| `pat_utility_before_news` | PUBLIC_INFO | 8 |
| `pat_no_second_fullbleed_banner` | ALL | 8 |
| `pat_homogeneous_sections` | PUBLIC_INFO | 7 |
| `pat_header_controls_search_menu_lang` | PUBLIC_INFO | 7 |
| `pat_news_card_anatomy` | ALL | 7 |
| `pat_service_cards_icon_title_desc` | PUBLIC_INFO | 6 |
| `pat_equal_weight_links_no_single_hero_cta` | PUBLIC_INFO | 6 |
| `pat_events_reports_dated_lists` | PUBLIC_INFO | 6 |
| `pat_audience_toggle` | PUBLIC_INFO | 3 |
| `pat_stats_numbers_only` | PUBLIC_INFO | 3 |
| `pat_compact_newsletter_near_end` | PUBLIC_INFO | 3 |
| `pat_alert_task_prominent` | PUBLIC_INFO | 3 |

Kjerprinsipper (alle kategorier): `pat_three_col_card_grid` (12), `pat_two_col_split_alternation` (13), `pat_news_card_anatomy` (7), `pat_no_second_fullbleed_banner` (8), `pat_hero_max_two_cta` (11).

COUNTS:END

## Reiseliv (under arbeid, n=2, foreløpig kategori)

Sognefjord og Visit Norway passer ikke i låst taksonomi; begge er midlertidig
plassert som `REISELIV` under `EDITORIAL`. Felles trekk (ikke promoterte mønstre):

- Inspirasjon før oppgave: stemningshero (misjon/video, 0 CTA) åpner, booking
  samles i egne seksjoner lenger ned — motsatt av offentlig «oppgave først».
- Foto bærer gjenkjennelsen: ingen ikon-kort; fotokreditt synlig som tillit.
- todelt kortsystem: inspirasjonskort (bilde+tittel+utdrag, intern lenke) vs
  booking/partnerkort (bilde+navn+ekstern lenke) — aldri blandet i samme grid.
- Stedsportal: mange like bildekort der bildet er navigasjonen (19 fjordbygder).
- Sesong erstatter Aktuelt: «Reis nå!» grupperer etter tid, ikke tema; ingen datolister.
- Nyhetsbrev er én linje, ikke seksjon. Priser vises ikke på forsiden.
- Skjermbilder er bot-blokkert for begge; evidens er tekstuthenting (medium confidence).



Distilled from 17 analysed sites (11 `PUBLIC_INFO`/`KOMMUNE_STAT`, 1 `SAAS_PRODUCT`/`KONSULENT_B2B`, 2 `EDITORIAL`/`REISELIV`, 3 `ECOMMERCE`/provisional).
Counts are from [design-patterns.json](design-patterns.json). The five rules below
are the vital few: they carry the skeleton, order and rhythm of every good page.
Everything else is a conditional module chosen by content, never stacked by habit.

## The vital 5 (the 20%)

1. **Shell first.** Header with logo + search + menu (+ language, + login/account,
   + audience toggle when two audiences exist) and a grouped-link footer
   (3–4 columns: about the site / about the organisation / contact / shortcuts).
   Header controls 7/11, grouped footer 7/11 (10/11 have a footer).
2. **Hero is a task entry, not a pitch.** A question heading, a title, or short
   mission copy — with 0–2 CTAs, never a CTA cluster. Primary task entry sits in
   or directly under the hero (service cards, tool cards, or search field).
   Hero ≤2 CTA on 8/12; hero-search variant only 2/11, so default to header
   search + task entry, use hero-search only when finding things *is* the task.
3. **Tasks before editorial.** Task/service entry precedes news on 9/11 public
   front pages. The visitor's job outranks Aktuelt. News-first (HI, Kystverket)
   is a deliberate editorial exception, not a default.
4. **Card anatomy is fixed; presentation rotates.** Whatever the section, a card
   is: media/icon on top → title as the one link → one short line (≤ ~30 words)
   → date/meta where relevant. 1 CTA per card. Icon-above-title service cards
   6/11, 3-column grids 8/11, news-card anatomy 4/11 (strict matcher).
5. **Rhythm: never two equal weights in a row.** Alternate layout primitives
   (grid ↔ 2-col split ↔ list ↔ single-column) and media weight between adjacent
   sections. At most one full-bleed/promo banner per page, never two in a row.
   Split alternation 11/12, no-second-banner 5/12 (stated as anti-pattern).

## Partial order, not a template

Fix only this order; everything between task entry and footer is content-driven:

`header → hero/task entry → tasks → [proof and editorial, any order] → close → footer`

- **Entry** and **tasks** are always first: they answer "what is this, what can I do?"
- **Middle** sections are ordered by the visitor's next decision, not by habit.
- **Close** is one quiet block (contact, newsletter, or a single CTA) — never a
  second hero.

## Assign layout by job, not by section name

| Job of the block | Use | Never |
| --- | --- | --- |
| Enter / find | Question hero + header search, or split hero (text + media) | Marketing pitch, hero CTA cluster |
| Do a task (services, tools) | Icon card grid, 3 cols; topic list only if labels are self-evident (Mattilsynet exception) | Text-only rows, prose wall |
| Prove / trust | Stat row (numbers+labels only), featured split, dated reports list | Prose paragraphs of numbers |
| Read news | Homogeneous news grid/list, image-top cards, 1 CTA/card | Mixed feed with events/jobs/deadlines |
| Act by date | Dated list rows: date block + title link + meta (events, deadlines, vacancies) | Deadlines buried in footer |
| Alert / report | Prominent banner or header menu entry, repeated only if safety-critical | Footer-only alert link |
| Close | Named contact, contact triple, or one-line newsletter prompt + 1 CTA | Generic unnamed CTA, second banner |

## Anti-repetition rules

1. **One signature per page.** Pick at most one conspicuous section (full-bleed
   promo, featured split, stat bar). The rest stay quiet grids/lists.
2. **No adjacent twins.** Neighbouring sections must differ in primitive *and*
   weight. Two 3-col grids in a row need a split, list or single-column between.
3. **Rotate the variant, keep the anatomy.** Hero variant (split / search /
   image+tools / title-only), task presentation (icon grid / tabs / list) and
   close (contact person / newsletter / CTA banner) rotate by primary task —
   card anatomy and counts never change.
4. **Conditional modules are chosen, not collected.** Audience toggle, hero
   search, stats, alerts, deadlines, vacancies: include only when the content
   carries that job. A page with all modules is a failure, not completeness.
5. **Density budget.** Cards ≤ ~30 words, hero ≤ ~25 words, stat blocks no prose,
   one section-link per section beyond card links.

## Generation steps

1. Classify the page (archetype + category). Apply the partial order above.
2. List content blocks; label each with its job from the table. Drop blocks with
   no job.
3. Map job → layout. Check counts: hero CTA ≤2, CTA/card =1, ≤1 full-bleed.
4. Order the middle by visitor decision; run the rhythm check (rule 2) and the
   one-signature check (rule 1). If two neighbours collide, swap order or change
   one variant — never invent a new component.
5. Close with one quiet block; finish with grouped footer columns.

## QA gates (fail = rebuild, do not patch)

- [ ] Task entry before any news/editorial (unless deliberate editorial front page)
- [ ] Hero CTA ≤2; no CTA cluster; no repeated hero CTA down the page
- [ ] No two adjacent sections share primitive + weight; ≤1 full-bleed banner
- [ ] Every card: media/icon top, title link, ≤~30 words, exactly 1 CTA
- [ ] One homogeneous section per content type; dated things are dated lists
- [ ] Exactly one signature section; conditional modules only where content has that job
- [ ] Footer: 3–4 grouped link columns; header carries search/menu/language/login

