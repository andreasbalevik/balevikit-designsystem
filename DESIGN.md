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

Vary the pair down the page. A front page with four or more sections should not sit on two greys. Keep one `strong` or `dark` band for the choice or the closing action, and use `primary` or `support` for a light tint around it. `default` is the quiet white rest.
