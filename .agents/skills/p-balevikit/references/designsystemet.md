# Theme setup and customer profiles

The starter uses the current shared theme source under `~/Development/privat/hugo/balevikit-designsystemet`. Pass a second argument or set `BALEVIKIT_THEME_DIR` when the same theme is checked out elsewhere. Use the shared source when making an improvement intended for later drafts, and verify existing consumers of the affected pattern.

## Profile from one URL

1. Find the customer's identity in the logo, existing visual material and suitable photography. `scripts/assets.py --logo` lists dominant colours that are neither white nor grey. Choose a primary colour for actions, a neutral for text and structure and a quieter supporting colour. If the evidence is weak, choose a provisional profile grounded in the business and note it in the brief. The starter colours are placeholders.
2. Choose typography and `borderRadius` from the customer's identity and task. The archetypes are flexible starting points, not prescribed pairings. Record the choice in the customer DESIGN.md. Keep content and visual profile independent. Share the profile across languages unless the identity requires variants.

## Theme Builder export and snapshots

Use [Digdir’s Theme Builder](https://theme.designsystemet.no/no). Import a config with one lowercase site name, primary, neutral and support scales, typography and borderRadius. Validate, edit the theme and take the exported JSON from “Ta i bruk tema”. Keep the semantic status colours. Use a local config and CLI when the builder is unavailable and report that the visual round trip remains unchecked. Never ship the generic starter palette as the customer identity.

```sh
BALEVIKIT_CONFIG=/path/to/export.json sh <skill-dir>/scripts/start.sh <new-project-dir>
```

The starter selects the profile and CSS output directory. Keep the config, site lockfile and generated CSS. Regenerate after changes. Check the active name, primary action and contrast after regeneration. Keep custom fonts local. Use the installed snapshot's README for component and pattern contracts.

The default is a snapshot of committed HEAD without exampleSite. Pin another commit with BALEVIKIT_REVISION. If HEAD lacks layouts/landing.html or data/patterns.yaml and the working tree has both, use that checkout for a clearly labelled local draft. For local testing of unpublished changes only, set BALEVIKIT_PREVIEW=1 instead and report the preview marker in .balevikit-theme-revision. Never commit on the user's behalf without authorization. For upgrades follow [the upgrade workflow](upgrade.md). Compare with the recorded revision and installed files, preserve overrides, review dependency changes and test in a copy before switching. Keep the old snapshot for rollback. Existing submodules retain their pinned workflow until explicitly migrated.

## Component ownership

Start with the shared theme repository's `exampleSite/layouts/component-catalog.html`. Run its example site and open `/komponenter/` when selecting or changing standard controls. Check the normal, invalid and keyboard states. If Digdir already provides a pattern the catalogue lacks, consider adding a shared partial before inventing a project-only control.

Use the theme's shared action-link partial for navigation styled as a Digdir button and the notice partial for static information that merits emphasis. Reuse the native skip link from the base layout. Use `components/contact-email.html` when a draft has a verified recipient and no submission backend. It validates input and creates an email draft. Keep the existing delivery method where one is confirmed. Consult [Digdir components](https://designsystemet.no/no/components) for fields, alerts and other controls. For new interactive patterns, check required behaviour, keyboard access, labelling and whether a web component is needed. Balevikit owns customer-specific composition and its existing image, gallery and section implementations. Keep layout utilities separate from a Digdir component's style and interactions.

## Compose the page

Order content around the visitor’s decisions. Within a section, put the subject, its facts and its action together. Alternate image-led sections, grouped choices and quieter information when those treatments fit the content. Review the rendered page from top to bottom. Change a repeated grid or a row of equally loud sections when it hides the next decision.

## Choose the opening

Name the first useful thing visitors can see or do. Try putting it in the opening itself. If a hero only points to the same content below it, compare a direct start. The landing default is a fallback, never a design recommendation.

- Known task: let the visitor act. A deadline lookup can sit beside routes for booking and follow-up. A short text opening works when explanation is the main need.
- Several choices: show the differences near the links. A shared landscape can frame a choice of stays. Keep the choices readable without the image.
- A subject that needs to be seen: try a split with the subject intact. Use a separate banner when the full scene matters. Compare a solid panel on a busy image with an overlay only when contrast and crops work.
- Evidence or specific details: try the project, specification or answer immediately below the title. A dedicated hero may add nothing.

These are examples. Use project layouts and Digdir controls for other relationships. Check real content at phone and desktop widths. Does an image still explain the choice? Can visitors reach the first useful item directly? Keep a repeated opening when it helps orientation.

## Surface rhythm

Every section and hero takes `tone` and `surface` through the theme's section attributes.

| Axis | Values |
| --- | --- |
| `tone` | `neutral`, `primary`, `support` |
| `surface` | `default`, `subtle`, `tinted`, `strong`, `dark` |

`primary` and `support` are the customer's colours from Theme Builder. `neutral` is structure and text. `default` is the page ground. `subtle` and `tinted` separate neighbouring bands. `strong` and `dark` are contrast anchors: use one when the visitor is ready to act or when a proof band should stand apart. `default` on two tones can compute to the same white; inspect whether adjacent sections remain clear.

Choose surface levels and hero variants according to content, hierarchy and identity. Strong or dark bands can provide emphasis where useful, but no surface count or hero pairing is mandatory. `opening.variant` accepts `text`, `split`, `background`, and `overlay`.

Older front matter still works:

| Legacy field | Behaviour without an explicit surface |
| --- | --- |
| `tinted: true` | `surface: tinted`, default `tone: support` |
| `dark: true` | `surface: dark`, default `tone: primary` |
| `quiet: true` on `fakta` | compact bordered layout when no tone, surface, tinted or dark is set; it does not set a surface |

An explicit tone overrides the legacy default tone. Prefer explicit fields in new drafts.

Record the visual choices in `BRIEF.md`. The review report uses an `archetype` list and per-route rendered evidence generated by `review.py --plan`; copy each browser measurement into its corresponding view.

The optional `landing` layout supplies a hero. A project layout can instead start with a price table, a title and prose, or the task itself. The following fields apply to the landing example.

```yaml
---
title: Leilighet
description: Se bilder og praktisk informasjon før du bestiller.
layout: landing
opening:
  variant: text
sections:
  - pattern: galleri
    title: Bilder
    images:
      - src: images/room.jpg
        alt: Stue
---
```

Place the image in `assets/images/room.jpg` (a Hugo resource), and use actual existing image paths and verified descriptions in a customer draft.

## Pattern fields

Confirm these names against the pinned snapshot before use. They are the composition fields from the design-system upgrade.

| Pattern | Fields that carry scan value |
| --- | --- |
| Opening | Under `opening`, use `variant: text`, `split`, `background` or `overlay`; the three image variants require `src`. Optional `alt`, `eyebrow`, `description`, `highlights`, `primary` and `secondary` are supported; actions need `label` and `url`. Split photos can take `frame` and `caption`. |
| `valg` / `utvalg` cards | Section needs `title` and `items`; item needs `title`, and may use `description`, `src`, `alt`, `url`, `badge`, `price` and `metadata` (list of `label` and `value`). `eyebrow`, `tone` and `surface` belong on the section. |
| `fakta` | Requires `title` and `items`, each with `label` and `value`; optional `icon` and `url` on a fact that has a destination. For multiline values try `iconPosition: beside` on the section to align the text under its label. Use `cards: true` separately for proof cards. Keep the list next to its subject. |
| `galleri` | Supply `title` and `images` with `src` and `alt`. Use images from Hugo assets or the page bundle. |
| `bilde` | `eyebrow`, `points` for a short checklist, `caption` under the photo, `tone`, `surface`. |
| `handling` | `tone`, `surface`. Two actions when both are real: the primary next step, plus a verified phone or email. The label and the destination describe the same step. |
| `steg` | Step text can contain a markdown link when a step has a real destination. |
| `kontroll` | `images` as a strip of up to three proof photos, plus `url` when the strip leads to the source document or gallery. |
| `snarveier` / `oppgaver` | `tone`, `surface`. Repeat a menu link when context helps visitors choose. For `oppgaver`, compare `variant: open` with the default cards when short headings and distinct icons can carry the group. Compare `rows` for aligned explanations and `responsive` for compact phone rows that become open groups. Check the installed theme supports the variant. Keep the default on older snapshots. |

## Compare the hardest choice

Record one consequential choice in the brief. Identify what readers use to distinguish the alternatives, the longest label and whether photos carry useful evidence. Compare two plausible layouts with the same content, order and links. Check the width just before the columns change, keyboard order and the selected destination. Prefer a simple link list for familiar names, a named priority for one main choice, and equivalent treatment for peers. Record the observed difference and any uncertainty. A reduction in list height alone cannot establish better task completion.

For events, keep the task fixed across widths. Start with date-led `kalender` rows for date lookup. Compare `variant: cards` when visitors know the activity name. Verify the installed revision supports the variant. Compare title, date, time, place and link order at both widths. Three events alone do not justify either choice.

When a particular service changes what the visitor should provide, keep a direct URL for that service’s contact step. Derive the action, heading and email subject from the same service record. Test the draft without typing the service name into the message, then check the fallback link with scripts blocked and confirm general contact stays available.

## Domain archetypes

Use, combine or skip these examples. The examples below are options, not required page structures. The order below is the visitor's questions, not a quota of components. Skip a step the source cannot support. Do not invent a step to fill the list.

### Hospitality / Stay

Apartments, cabins, camping, hotels. The visitor is asking whether they want to stay, which unit fits, what the place is like, then how to book.

- **Homepage.** a `background` opening or `overlay` with the place and one same-page action to the units. Then `valg`: 2–4 units, one landscape crop, at most a few badges (people, bedrooms, size, the one view or feature). Then `bilde`: the neighbourhood with distances and one link onward. Then `handling` on `strong` or `dark`: the booking path, plus the two or three practical facts that remove the last doubt.
- **Overview.** A comparison the cards did not make (beds, access, view, price path). With only two or three units, a table can replace a second copy of the card grid.
- **Detail.** a `split` opening with the strongest interior or view, the core facts, and the booking action. Then `galleri`, interior and view before plans. Then the equipment and terms that were not on the card. Close with that unit's booking action and a link to a different unit.

### B2B Product / Manufacturer

Industrial equipment, catalogues, specified products. The visitor is asking whether this is the right kind of product, which model, which proof, then how to ask for an offer.

- **Homepage.** a `background` opening or `overlay` with the product and verified proof in `highlights` (origin, standard, certification). Then `utvalg` of real categories. Then `bilde` and `kontroll` or `fakta` for production, documents and service. Then `handling`: phone plus a form or email, and what the customer should send.
- **Overview.** Category intro, then each model as one group: photo, model name, use and the specification table together. Do not split the table away from the model.
- **Detail.** a `split` opening with the product photo and the deciding specs. Specifications and documents next. Offer or service action last, including a sibling model when one is a better fit.

### Local Service / Trade

Workshops, trades, clinics, local businesses. The visitor is asking whether this shop does the job, whether to trust it, then how to get in touch.

- **Homepage.** a `background` opening or `overlay` with the service, the place, and a direct call or booking action. Then the few services people actually buy. Then trust: approvals, guarantee, hours, local proof (`kontroll`, `fakta` or `bilde`). Then `steg` or `handling` with the contact path and a map when the source has one.
- **Overview.** Services compared by when a customer needs them, not a second copy of the homepage cards.
- **Detail.** a `split` opening with the work or the place and the facts that decide the job (area served, certification, typical duration). Process and price evidence next. Booking or phone last.

### Organization / Editorial

Associations, consultants, informational sites. The visitor is asking whether this is for them, which topic, then what to do or read.

- **Homepage.** a `background` opening, `overlay` or `text`: who it is for and one primary task. Then topics that are not a copy of the menu. Then one proof band (a case, a method, a membership fact) with the fact beside the claim. Then the real action.
- **Overview.** Criteria the homepage cards omitted: who it is for, time, price, prerequisite.
- **Detail.** Open with `split` when a photo carries the subject, otherwise `background`. The variant can match the homepage when appropriate. The facts required to act sit with that opening. `snarveier` only for tasks missing from the menu. End on the action and a sibling topic.

## Pattern placement

Compare these examples with the page's actual job. Any combination or custom layout using Designsystemet is valid.

| Pattern | Use when | Reconsider when |
| --- | --- | --- |
| a `split` opening / `background` / `overlay` | A sharp photo explains the offer faster than text. A split opening can place photo and core facts together. | There is no sharp, relevant photo. Use `text` then, and say so in the brief. A text opening can work when it serves the visitor and image evidence is unavailable. |
| `valg` | The visitor compares 2–4 peers (units, packages) with the same fields and the same image crop. | The row mixes portrait and landscape, or the cards repeat a list already on the page. |
| `utvalg` | A set of categories, each with a way to a richer overview. | The “see all” page would only repeat these cards, or the business has two or three items total. |
| `fakta` | Decision limits (capacity, hours, approval, price) sit with the thing they describe. | Repetition obscures rather than helps a decision, or facts are detached from their subject. |
| `bilde` | A photo plus one or two short paragraphs and a checklist carry place, atmosphere, process or quality. | The section is only navigation. |
| `galleri` | The visitor needs several rooms, angles or details of one unit or product. | The first frame is a tall facade or a diagram that pushes the rest of the page down. Start with the strongest interior, product or view. |
| `steg` | Order matters, and each step has an actor (book, claim, book a visit). | The items are parallel facts or benefits. |
| `kontroll` | A status, quality or certificate claim needs visual proof, including a short image strip. | The band is a general warning with no document, photo or status behind it. |
| `snarveier` / `oppgaver` | A complex service has many tasks that are not in the top menu. | The links repeat the menu. On a small hospitality or local site, use `bilde` for place and character. A naked shortcut row that only duplicates the menu is not a section. |
| `handling` | The visitor has the proof needed to act. The label matches the heading and the destination. A second action is a verified phone or email. | The button circles back to a page that repeats the current cards, or it asks for a booking before the visitor has seen the offer. |
| Prose / table | An overview compares several items across many properties, or a detail page describes rooms, equipment or specifications. | The content was forced into generic cards because the page uses a landing layout. |
| `svar` | A question only part of the audience has. | Everyone needs the fact to decide. Put that fact in the open, on the unit or product. |

## Example: Fjord Apartments

For a draft scenario, compare the three apartments on the homepage using verified capacity, bedrooms and distinguishing features. Give each detail page a relevant image, gallery and its own verified Airbnb link. Avoid an overview that merely repeats the comparison. The source makes conflicting claims about whether 19C has fjord views; do not choose either claim without confirmation. Record the contradiction and unresolved fact for the customer. Do not change the live customer site as part of this scenario.
