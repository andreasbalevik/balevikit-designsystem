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

## Review the whole page

Read the headings and actions in sequence. What decision does each section help the visitor make? Combine a shortcut grid with the answers when both fit on one screen. Keep useful facts near the decision, even if they appeared earlier.

Compare a full-page view with the same journey on a phone. Check where image and text switch order, whether neighbouring sections compete, and whether the next action still belongs with its evidence. On the example home page the supporting tint connects the photo to its explanation. The stronger primary surface marks the hands-on test. Try both profiles, including hover, press and keyboard focus. Fix the weakest transition and check the journey again.
