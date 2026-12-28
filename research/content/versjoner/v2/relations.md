---
title: Relasjonsmønstre
---

# Relation patterns: how elements compose inside a section

Section order alone produces templates. These patterns describe the
relationships *within* a section: where the image sits relative to text and
CTA, how a link overview is built, and what job each variant serves.
Query by job ("add an image", "add a link overview"), then apply the
category variant. Counts below are from 17 analysed sites
(11 `PUBLIC_INFO`/`KOMMUNE_STAT`, 1 `SAAS_PRODUCT`/`KONSULENT_B2B`,
2 `EDITORIAL`/`REISELIV`, 3 `ECOMMERCE`/provisional);
keyword matchers over per-site evidence, method in the research log.

## Job index

| Job | Default pattern (public) | Category variant |
| --- | --- | --- |
| Show an offering image | Media-top card or split (below) | B2B: people photos (1/1) |
| Link overview (services/tasks) | Icon cards, icon above title (6/11) | Tabs when 5+ groups (Kystverket) |
| Link overview (topics) | Bare topic labels 1–2 words (2/11) | — |
| Dated items (events, deadlines, vacancies) | Date block + title + meta rows (4/11) | B2B: date/time/place text block |
| Bullet/fact list | Numbered/bulleted items (2/11) | — |
| Act after reading | 1 CTA per card (11/12) + optional section close | B2B: named-person contact (1/1) |
| Help while reading | Helper CTA under H1 (2/11) | — |

## Image presentation

Relations, strongest first:

1. **Split media+text** (2-col split sections on 10/11 public, 1/1 B2B).
   Media and copy share a row; use for featured promos, advice, campaigns,
   reports/stats panels. The split is the rhythm-breaker between grids.
2. **Media-top card** (6/11): image on top, then title link, excerpt, date.
   One CTA per card. Same orientation/crop for cards in a row.
3. **Full-bleed image** (5/11): hero or the single promo banner. Never two in
   a row, at most one per page (see recipe). Toll puts tool cards *over* the
   full-bleed hero; Kartverket's hero is image-only with no headline.
4. **Featured-first** (2/11): one large feature + smaller teasers in the same
   section (Kartverket, Kystverket). Use when one story outranks the rest.
5. **Icon/illustration above title** (6/11): for service/task cards —
   the icon carries recognition, one short line carries meaning.
6. **Image-as-link, no text** (1/11, HI service links) and **banner image
   above heading** (1/11, Lillestrøm promo): single-site variants; use only
   when the label is already known from context.

B2B variant (Kantega, 1/1): people's photos in hero, portrait with quote —
trust comes from faces, not statistics.

## Link overviews

Choose by label strength, not by taste:

- **Labels self-evident** (Dyr/Mat/Fisk…): bare topic labels, 1–2 words,
  no description (Mattilsynet, Landbruksdirektoratet tiles, 2/11).
- **Labels need explaining**: icon card, icon above title, title + one line,
  whole card is the link (statistics text says whole-card on 2/11 explicitly,
  but card-as-link anatomy is the norm). 3 cols, medium spacing (5/11).
- **Many groups (5+)**: tabs over the same card grid (Kystverket, 1/11) —
  anatomy unchanged, navigation added on top.
- **Utility links** (forms, regulations, recalls): tight text-link row/list
  directly under the task sections (Mattilsynet, Landbruksdirektoratet).
- **Dated links**: date block + title link + meta, as list rows, never in
  the news card grid (4/11: events, deadlines, announcements, vacancies).
- **Close the section** with one "see all / show more" link (4/11) instead
  of repeating card CTAs. Emergency help goes first in the grid
  (Lillestrøm 24h guard) and repeats in contact/footer.

## CTA placement relations

- Exactly **1 CTA per card** (11/12). The card's title is usually that link.
- **Section-level close** ("Se alle nyheter") is separate from card CTAs
  (Digdir pattern; 4/11 by keyword).
- **Helper CTA under the H1** (chatbot/KI, 2/11) when help *is* the task.
- **Dual hero CTAs** only as audience routing (Enova Forbruker/Bedrift,
  Toll PRIVAT/BEDRIFT cards), never as general choice.
- B2B close: **named person** with role + direct email/phone (Kantega, 1/1);
  a generic contact block is the public-category equivalent.

## Category gaps

`BYGG_HANDVERK` (Maxbo), `HELSE_VELVAERE` (Apotek 1) and `HANDEL_RETAIL`
(FINN.no) have **one analysed site each** (2026-12-22, all provisional).
Observed ecommerce variants, still single-site evidence:

- Product card: image on top → name → **price + rating** → card link
  is the CTA (no excerpt, no separate button).
- Hero is a campaign row (Maxbo), a single campaign banner (Apotek 1),
  or a bare search field (FINN) — never a pitch with a CTA cluster.
- Category entry is icon tiles where labels are self-evident; guides
  (Maxbo prosjekter) stay in their own homogeneous grid, never mixed
  with the product grid.

When asked to design for these categories: cite the single-site
variants above as provisional, and fall back to the archetype default
(`LOCAL_SERVICE` ≈ public task patterns) where they are silent. Never
present a hypothesis as a researched pattern.
