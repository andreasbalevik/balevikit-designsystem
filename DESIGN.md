---
name: Balevik IT Design System
description: Shared design philosophy, tokens and composition rules for Balevikit Hugo sites built on Digdir Designsystemet. Palettes and fonts are per-customer Theme Builder profiles.
---

# Balevik IT Design System

<!-- impeccable:design-map -->
Name: Balevik IT Design System
Components (19): Digdir component, Button, Alert, Card, Heading, Paragraph, Link, Skip link, Dialog, Details, Divider, Breadcrumbs, Search, Table, Tag, Badge, Chip, List, Pagination, Header and footer, Hero, Actions and forms
Map: DESIGN.md
Map: PRINSIPPER.md
Map: writing-content.md
Map: assets/css/styles.css
Map: layouts/partials/design/css.html
Map: assets/css/custom.css
Map: exampleSite/designsystemet.config.json
Map: layouts/partials/components/section.html
Map: layouts/partials/components/images/image.html
Full: .impeccable/design-full.md (read a section when you need its detail)

## Establish the customer profile

Before choosing surfaces, identify a detail specific to this business and its visitors. Compare approved material, signage, logo versions and repeated site elements. A seasonal offer or a strong colour in a photograph can dominate a screenshot. Check which cues remain across pages and at phone width.

Record the source, exact value, intended use and approval status for primary, neutral and support in the customer brief. Explain type, corners, density and image direction. Mark a proposed palette provisional when the evidence is weak. Preserve approved identities on upgrades.

Use one Theme Builder profile. Compare two surface treatments with the same photograph, then change only the subject. Check contrast, focus and recognition below the opening. Research v6, P9 compares three examples in `content/versjoner/v6/identitet.md` in the Hugo research project. The examples describe observed use and do not prescribe customer colours.

## Surfaces

Landing sections share one colour source: `layouts/partials/layout/section-attrs.html`. Set `tone` (`neutral`, `primary`, `support`) and `surface` (`default`, `subtle`, `tinted`, `strong`, `dark`) in front matter or in the partial dict. The partial writes `data-color`, `data-surface` and, for `dark`, `data-color-scheme="dark"`. CSS in `assets/css/styles.css` paints those attributes with Digdir semantic tokens only (`--ds-color-background-*`, `--ds-color-surface-*`, `--ds-color-base-*` and their text pairs).

`strong` and `dark` invert `.ds-button` and `.ds-link` to the section's contrast pair so a primary button does not disappear into a primary band. Cards and fact cards inside the band keep their own surface.

Backwards compatible flags, applied only when `surface` is omitted:

- `tinted: true` → support / tinted (the previous `bg-surface` band)
- `dark: true` → primary / dark (the previous dark hero)
- `quiet: true` on facts → no band, smaller heading, hairline

Choose surfaces to group related content and draw attention to the next decision. Use a strong or dark band when it improves emphasis. Check the rendered contrast and rhythm at narrow and wide widths.

## Compose the first draft

Start with the real heading, longest useful description, photograph and next action. Sketch the opening and two neighbouring sections together. Mark the edge they share, what should draw the eye first and where the visitor changes task. Keep this short in the site's DESIGN.md.

| Decision | What to look for | What to try |
| --- | --- | --- |
| Width | A background can reach the window edges while headings, images and groups share the page margins. | Trace the left edge through three sections. Remove accidental double padding. Limit the length of prose independently. |
| Space | A label sits closer to its value than to the next fact. A heading introduces the group below it. | Adjust the gap inside the group first. Reserve the largest gaps for a change of subject. |
| Balance | The visitor can identify the subject of the photo and find its action at the same glance. | Compare a split opening with a panorama. Check the crop with the actual title and both button labels. A dark photo can dominate even half a row. |
| Copy | Parallel choices answer the same question in the same order. | Read the longest translation. Move secondary explanation to its destination before forcing equal heights. Keep prices, conditions and meaningful differences visible. |
| Rhythm | The change from comparing options to checking details is visible at a glance. | Try a change in grouping, alignment or surface. Related sections can share a colour. Avoid a series of equally prominent bands. |
| Icons | A familiar symbol helps someone find a topic. The text makes sense on its own. | Give the symbol its own space next to a multiline group. Compare with plain text when the symbols look alike. |

### Choose a structure for each decision

Keep the same words, links and item order while comparing structures. Then hold the structure still and try another photograph. Record which change made it easier to recognise the offer or find the next action.

| Decision | Structures available in the catalogue | How to choose |
| --- | --- | --- |
| Recognise the offer | `text`, `split`, `background`, `overlay` | Use text when the task is clear. Give the photograph space when the place or result is the reason to choose. Use a separate panel when the subject competes with text. |
| Find a task | `oppgaver` as cards, `open`, `rows` or `responsive` | Cards separate alternatives. Open groups keep related choices together. Rows align each task with its explanation. Try `responsive` for short peer choices when the mobile list needs clearer separation and less space. |
| Compare facts | `fakta` as cards, an open group or an open group with `iconPosition: beside` | Keep units beside values. Put the icon beside multiline content. Use cards when each fact needs a distinct boundary. |
| Explore a result | `bilde`, `galleri`, `historie` | Use one captioned subject, several views or a documented sequence depending on the evidence. |

Adjacent sections may share a structure. Keep comparable items aligned and let the subjects distinguish them. Check the subject and the link at phone and wide widths. If a crop loses essential information, change the crop or move the image beside the text. Keep essential meaning in text when using decorative backgrounds.

### Decide whether the catalogue needs a new pattern

Describe the reader's decision and the elements that must stay together. Compare the closest example in the catalogue with the proposed section using the same content. Then try a different photograph in the same layout to see how much of the difference comes from the subject.

- **Reuse** the pattern when changing the content or crop is enough. Try a different sequence of existing sections when the problem is the journey.
- **Add a variant** when the task and relationships stay the same but the presentation changes. The same tasks can use cards or rows in `oppgaver`.
- **Add a section composition** when readers need a different relationship. A single list becomes `lenkespalter` when each topic needs its own heading, overview action and entries with deadlines. Reuse the link components.
- **Add a component** only when the existing parts cannot express the required behaviour or semantics.

For a catalogue addition, document the closest alternative and the condition that changes the choice. Show the section in a complete page and review both transitions at narrow and wide widths. Follow [the catalogue workflow](README.md#maintaining-the-pattern-catalogue).

### Compose a group of links

Decide what the reader needs to distinguish before choosing the frame. Compare the examples on `/veiviser/` in the example site.

| Reader needs | Pattern | Keep together |
| --- | --- | --- |
| Recognise a familiar name | `lenkenett` | One heading and a flat set of links in reading order |
| See which list a deadline belongs to | `lenkespalter` | Group heading and overview link, then each item and its note |
| Understand two or three independent routes | `snarveier` | Short title, explanation and navigation arrow |
| Compare options using the same facts | `utvalg` | Heading, optional overview link and cards with consistent metadata |
| Start with one recommended route | `hovedvalg` | One explanatory card beside lighter alternatives |

Let groups grow independently when a title wraps. Stack whole groups on narrow screens. Compare the longest link and its note with the next item. Keep the overview action with the group it opens.

### Let the subject determine the structure

Compare the sections on `/fotoguide/` with the same three photographs. Choose `hovedsak` when one story deserves a larger image and its own introduction. Use `bildetema` when a photograph identifies a group of destinations. Use `bildeliste` for peers when the reader needs to scan titles. If the next decision is about availability, let a date block lead each row with `kalender`. Keep the date, time and place together at phone width. For a choice driven by activity, try `kalender` with `variant: cards`. Hold the dates, venues and links fixed. Ask which activity fits a particular date and then when a named activity takes place. Check both tasks before changing the default. Use `aktuelt` for a publication date with less visual emphasis.

Check the focal point at thumbnail size, the reading order in one column and the longest heading at 200% zoom. The section examples use fictional event dates and local photographs. The research notes in `hugo-design-patterns-research/content/seksjonskomposisjoner.md` distinguish observations from these adaptations.

### Compare layouts with the same content

For a service list, write down what separates the choices. Keep titles, explanations, order and destinations fixed while comparing two plausible layouts. Use the longest real translation. Check the group beside the preceding introduction and the next action.

- Names alone identify the destination. Try `lenkenett` or a short link list.
- One choice has a clear priority. Try `hovedvalg` and explain the priority in the brief.
- Peers need a sentence each. Try `oppgaver` with `rows` for aligned explanations or `open` for short independent groups. Compare `responsive` when the stacked groups take too much space on a phone. Check the last width before the columns change.
- Photos show differences that matter to the choice. Compare `valg` with the text-only alternative. Check that the identifying detail survives the mobile crop.

At `/patterns/oppgaver/` expand the alternatives, then follow a link on `/landingsside/`. Record which label the reader chose, what they expected, and what the destination retained. A shorter list measures space saved. Check task success separately with readers.

### Review a transition

Read three neighbouring sections together. Name the decision that changes, the visual cue that stays and the cue that changes. For example, keep the left edges of service and news cards aligned, replace icons with photographs and let dates lead the event rows that follow.

At phone width, check whether the last item still belongs visually to its own group. Compare the space inside that group with the pause before the next heading. A change of surface may already mark the boundary. Adjust one cue at a time and keep the original if it reads more clearly.

Research v4 examined seven selected transitions on four sites. Each showed more space after the group than between rows. The ratios varied across sites and widths. Use this as a review question. Keep the existing spacing scale. See `hugo-design-patterns-research/content/versjoner/v4/komposisjon.md` for the measurements and limits.

### Two ways to compose a journey

**A stay by the fjord.** Let a wide view establish the place. Give camping and cabins equal image areas with distinct subjects. Use a shared heading and surface for facts that apply to both. If the price wraps awkwardly in four narrow columns, compare two columns using the same facts. Keep each choice with its own action when the columns collapse.

**A bicycle service.** Lead with what the workshop can help with. Give each problem a recognisable heading and one short explanation. Use an open group when the items belong together. Change the surface as the visitor moves from recognising a problem to describing it. On a phone, read the instructions immediately before the contact fields.

Before repeating the layout, compare two treatments of the weakest transition on the homepage or a representative detail page. Keep the content fixed to see what the layout changes. Review both pages at phone, intermediate and wide widths. Record the visible difference and the reason for the choice. Keep the original when it works better.

## Review the whole page

Read [the current research principles](PRINSIPPER.md) before choosing the page sequence. P5 gives the check for a visible change of task, and P8 gives the check for a choice carried to its destination.

Use the catalogue to compare available components. Derive the site's sequence from its content and the visitor's decisions. Full-site experiments, competing compositions and their evidence belong in the research repo. In the theme catalogue, use the smallest rendered example that makes a component's purpose, alternatives and behaviour clear.

Keep comparable choices recognisable. At a change of task, review the preceding, current and following sections together. Identify what the reader learns here, what remains familiar and what makes the change visible. Compare one change in heading, image, spacing, grouping or surface at a time when the transition is unclear.

When the visitor chooses a named product, service or place, check that the destination visibly carries the choice into the next action. Verify both the click and direct entry. If an external destination requires another choice, describe what happens at the handoff or provide a verified direct link.

Read the headings and actions in sequence. What decision does each section help the visitor make? Combine a shortcut grid with the answers when both fit on one screen. Keep useful facts near the decision, even if they appeared earlier.

Compare a full-page view with the same journey on a phone. Check where image and text switch order, whether neighbouring sections compete, and whether the next action still belongs with its evidence. On the example home page the supporting tint connects the photo to its explanation. The stronger primary surface marks the hands-on test. Try both profiles, including hover, press and keyboard focus. Fix the weakest transition and check the journey again.
