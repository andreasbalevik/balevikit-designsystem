---
name: Balevik IT Design System
description: Shared design philosophy, tokens and composition rules for Balevikit Hugo sites built on Digdir Designsystemet. Palettes and fonts are per-customer Theme Builder profiles.
---

# Balevik IT Design System

<!-- impeccable:design-map -->
Name: Balevik IT Design System
Components (19): Digdir component, Button, Alert, Card, Heading, Paragraph, Link, Skip link, Dialog, Details, Divider, Breadcrumbs, Search, Table, Tag, Badge, Chip, List, Pagination, Header and footer, Hero, Actions and forms
Map: DESIGN.md
Map: writing-content.md
Map: assets/css/styles.css
Map: layouts/partials/design/css.html
Map: assets/css/custom.css
Map: exampleSite/designsystemet.config.json
Map: layouts/partials/components/section.html
Map: layouts/partials/components/images/image.html
Full: .impeccable/design-full.md (read a section when you need its detail)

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

### Two ways to compose a journey

**A stay by the fjord.** Let a wide view establish the place. Give camping and cabins equal image areas with distinct subjects. Use a shared heading and surface for facts that apply to both. If the price wraps awkwardly in four narrow columns, compare two columns using the same facts. Keep each choice with its own action when the columns collapse.

**A bicycle service.** Lead with what the workshop can help with. Give each problem a recognisable heading and one short explanation. Use an open group when the items belong together. Change the surface as the visitor moves from recognising a problem to describing it. On a phone, read the instructions immediately before the contact fields.

Before repeating the layout, compare two treatments of the weakest transition on the homepage or a representative detail page. Keep the content fixed to see what the layout changes. Review both pages at phone, intermediate and wide widths. Record the visible difference and the reason for the choice. Keep the original when it works better.

## Review the whole page

Read the headings and actions in sequence. What decision does each section help the visitor make? Combine a shortcut grid with the answers when both fit on one screen. Keep useful facts near the decision, even if they appeared earlier.

Compare a full-page view with the same journey on a phone. Check where image and text switch order, whether neighbouring sections compete, and whether the next action still belongs with its evidence. On the example home page the supporting tint connects the photo to its explanation. The stronger primary surface marks the hands-on test. Try both profiles, including hover, press and keyboard focus. Fix the weakest transition and check the journey again.
