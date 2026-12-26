# Balevikit for Designsystemet

This Hugo theme uses Digdir's generated profiles and component CSS. Hugo and Tailwind handle page composition. The initial layout, navigation, image and translation partials are carried forward from the Balevikit theme under its included license.

In the client project, set `params.design_profile` to a generated profile name. Mount `node_modules/@digdir/designsystemet-css/dist/src/index.css` at `assets/css/digdir.css`. Store generated CSS at `assets/css/profiles/<name>.css`. The base layout loads the component CSS and profile together. The site's npm lockfile pins the generator and the component CSS.

Use `components/action-link.html` for primary and secondary navigation actions styled as Digdir buttons. Use `components/notice.html` for static editorial notices, and keep the Digdir skip link in the base layout. The page layouts, galleries, responsive images and editorial sections remain Balevikit patterns. Tailwind utilities style layout, and resolve the generated colours through the theme's semantic aliases. Define profile colours in the generator configuration. Verify both theme CSS and contrast in the rendered page after an upgrade.

## Images

See `/bilder/` for four common choices in `components/images/image.html`. Use `preset` set to `banner` for a centred full-width crop, `full` to retain the original proportions, `square` for 1:1 or `thumbnail` for a small 3:2 preview. For an opening banner, `components/photo-opening.html` also sets loading priority. Existing `hero`, `column` and `card` crops remain available.

## Contact email

Render `components/contact-email.html` with `email` and `subject`. Pass a unique `id` if the page has multiple instances. The reusable component supports English, German, Bokmål and Nynorsk, with labelled Digdir inputs, validation messages and an email draft link. It does not have a submission backend. The visitor reviews and sends the draft from their email app. The existing contact email remains available when JavaScript is disabled.

## Component catalogue

The example project shows the components in normal, invalid and keyboard focus states. Its banner, shortcuts, split section and quieter examples demonstrate how to vary composition with the same theme.

```sh
cd exampleSite
npm ci
npm run design:generate
npm run dev
```

Open `/komponenter/`. The contact example uses an example address and prepares a draft locally. The catalogue lives in the example project and customer sites only include the components they use.

### Project layouts

Use Digdir Designsystemet throughout. The theme supplies optional examples. A project can define its own Hugo layouts and use the shared base, components and profile without a hero, section sequence or catalogue registration. The fields under `layout: landing` apply only to that layout.

Follow [the workshop](exampleSite/layouts/landing-workshop.html) to [a repair page](exampleSite/content/sykkelverksted/reparasjon.md). Its [project layout](exampleSite/layouts/repair.html) places Markdown beside the contact form and links back to the service choices. Try entering directly at `/sykkelverksted/reparasjon/`.

### Page sections

See [the complete home layout](exampleSite/layouts/home.html) for working Hugo calls and the catalogue at `/komponenter/#flater`, `/komponenter/#hero` and `/komponenter/#seksjoner` for the rendered variants. Each partial under `layouts/partials/components/` accepts a dictionary with a title and optional section ID (`id`). Use `description` for plain text and pass actions as dictionaries with `label` and `url`.

| Partial | Options |
| --- | --- |
| `hero.html` | Use `text` for a solid surface or `split` for a side image. Set `tone` and `surface` (below) on any variant. `dark: true` still selects primary / dark, and `tinted: true` still selects support / tinted. Use `background` for a solid text panel or `overlay` for text directly on a dimmed photograph. Set `tall` to true on `overlay` for more space above the text. All image variants require `src`. Background photos are decorative. Optional `eyebrow` (small label), `highlights` (a trust strip of text or `{text, icon}`), and on `split` a `frame` plus `caption` around the photo. Pass `page` for a title fallback, `sectionHeading` for an h2, and optional `primary` and `secondary` actions. Existing image and banner calls retain their original layouts. |
| `text-image.html` | Requires `description` and `src`. Choose `imageSide` of `left` or `right` (default). Text comes first on mobile. Set `portrait: true` for a small circular portrait. Optional `eyebrow`, `points` (strings or `{text, icon}`), image `caption`, `tone` / `surface`, and `primary` action. `tinted: true` remains support / tinted. |
| `text-section.html` | Requires `description`. Choose `variant` of `left` (default), `center` or `columns` for a heading beside the text. Optional `tone` and `surface`. |
| `card-section.html` | Pass `items` as a slice of standard card dictionaries. Each needs a title and can include an image or icon, plus optional `badge` and `price` pills. A linked card shows a quiet arrow and underlines the title on hover. Optional section `eyebrow`, `tone` and `surface`. The section sets card headings to h3. |
| `cta.html` | Requires `primary` or `secondary`, or both, for a dual action. Add `eyebrow` for a short category above the heading. Optional `tone` and `surface`. With neither `tone`, `surface` nor a legacy flag, the band stays support / tinted. |

Pass `page` for page resources and `alt` for informative images. Use `components/photo-opening.html` for a full-width banner and `components/task-links.html` for task shortcuts.

### Patterns

Open `/patterns/` to choose a composition by reader need. Each pattern has an overview, source and accessibility guidance at `/patterns/<id>/`, `/patterns/<id>/kode/` and `/patterns/<id>/tilgjengelighet/`. The example site's content adapter builds those pages from the catalogue. Add a matching entry to `exampleSite/data/pattern_docs.yaml` with a use case, alternative ID, decision criterion and concrete check. Existing fragment URLs still point to their entries and open the overview with JavaScript. Copy the snippet into a page layout, replace the example text, links and images, and keep IDs unique. Use the landing opening for the page title. Patterns within the page use section headings.

Use `eyebrow` above a hero title. For an audience choice, pass `audiences` to the text hero as a slice of cards with `title`, `url` and optional `description`. It uses the same `navigation` cards as the light shortcut example.

For `card-section`, pass `all` as a label and URL dictionary to link to a complete overview. Each linked card can use `navigation` set to true for an outlined shortcut or `metadata` as a slice of label and value dictionaries for facts. For a shorter list, set `featured` to true on `link-list` to show arrows.

The following theme partials take a non-empty `items` slice. The calling layout supplies the heading, spacing and surface.

| Partial | Each item |
| --- | --- |
| `components/link-list.html` | `label` and `url` |
| `components/facts.html` | `label` and `value` as text. Optional `icon` and `url` (a `.facts-link`). For an open list, omit `iconPosition` to keep the icon in the label or set `iconPosition: beside` on the section to align wrapped values under their labels. Use `cards: true` on its own for fact cards. |
| `components/steps.html` | Text in reading order. Markdown links are rendered, so a step can point straight at a booking or a form. |
| `components/details-group.html` | `question` and `answer` as text |
| `components/content-list.html` | `title` and `url`, optional `description` and ISO date (`YYYY-MM-DD`). Supply items in display order. |

### Surfaces

Every landing section reads `tone` and `surface` from one partial, `layouts/partials/layout/section-attrs.html`. Colours are Digdir semantic tokens (`data-color`, `data-surface`, and `data-color-scheme="dark"`). No section background uses a hex value.

| `surface` | What it paints |
| --- | --- |
| `default` | `background-default` |
| `subtle` | `background-tinted` |
| `tinted` | `surface-tinted` |
| `strong` | `base-default` with `base-contrast` text. Buttons and links switch to the contrast pair. |
| `dark` | Dark scheme, `surface-tinted`, with the same button and link contrast. |

`tone` is `neutral`, `primary` or `support`. On a strong or dark band, primary and secondary buttons and `.ds-link` take their colours from the section so the label stays WCAG AA against the band. Cards inside the band keep their own surface.

Existing content keeps working:

- `tinted: true` is support / tinted.
- `dark: true` is primary / dark.
- `quiet: true` on facts still drops the band, uses the smaller heading and a hairline.

Choose surfaces to group related content and draw attention to the next decision. Use a strong or dark band when it improves emphasis. Check the rendered contrast and rhythm at narrow and wide widths.

The [reader questions and guidance](data/patterns.yaml) belong to the theme. The [renderer](layouts/partials/patterns/render.html) only accepts known patterns. The [catalogue](exampleSite/content/patterns.md) maps IDs to example pages. See the [photo guide](exampleSite/content/fotoguide.md) for the four editorial patterns. They accept an optional section description and an optional `all` link with label and url. The link compositions share their YAML with [the complete guide page](exampleSite/content/veiviser.md) at `/veiviser/`. Use the theme selector above the header to compare the generated Fjord and Verksted profiles.

#### Maintaining the pattern catalogue

1. Apply [the decision guide](DESIGN.md#decide-whether-the-catalogue-needs-a-new-pattern). Keep variants under the existing ID. For a new composition, choose a stable ID in the relevant reader group in `data/patterns.yaml`. Reuse components in the theme renderer.
2. Map the ID to a complete example page in `exampleSite/content/patterns.md`. The preview and copyable YAML use the first matching entry in that page’s `sections`. If there is no matching entry, supply a working Hugo example in `exampleSite/layouts/partials/patterns/<id>.html`.
3. In `exampleSite/data/pattern_docs.yaml`, explain the use case in `use`, link the closest alternative by ID in `other`, complete the phrase “Velg … når” in `when` and give a specific accessibility test in `check`. For example, verify that a wrapped link still reads together with its deadline.
4. The content adapter generates Oversikt, Kode and Tilgjengelighet. Run `python3 tests/build.py` from `exampleSite/`. Check search, the alternative link, the copied example and the full page with a keyboard and at phone and desktop widths.

Compare the three example pages at `/fototur/` (photography), `/sykkelverksted/` (task shortcuts) and `/industri/` (capabilities, process and a customer story). All three use fictional content.


## Draft from one URL

Use p-balevikit with the existing public URL. The skill inventories content, chooses an identity, imports the customer's own [Theme Builder](https://theme.designsystemet.no/no) export and prepares the site. Use one theme with primary, neutral and support scales. The example profiles are for comparison. Generate each customer's CSS locally and keep site content, config and lockfile outside the pinned Hugo theme. Test an upgrade on a copy first.

For either content/_index.md or a detail page, opt in with this front matter. Ordinary Markdown follows the opening and precedes sections. Existing layouts remain available.

```yaml
---
layout: landing
title: Sykkelservice
description: Avtal innlevering før du kommer.
opening:
  variant: text
  primary: {label: Se hva du trenger, url: "#levering"}
sections:
  - pattern: steg
    id: levering
    title: Før innlevering
    items:
      - Beskriv problemet.
      - Avtal en tid.
---
```

The opening uses the page title and description and accepts text (default), split, overlay or background hero options. Each section takes a pattern, optional unique id and title (group titles for lenker). Use plain text and the component fields above.

| Pattern | Fields |
| --- | --- |
| budskap, malgrupper | Text hero options. Supply audiences for malgrupper. |
| galleri | images with src and alt from assets or the page bundle. Optional description and carousel preset. |
| bilde | Text-image options including src, alt, description, optional eyebrow, points and caption |
| oppgaver | id and items with title, url and optional icon and description. Set `variant: open` to group the title and description beside the icon without card borders. Use `variant: rows` for one task per row, with the description below the link on phones and alongside it on wider screens. Omit the variant for cards. Compare the same items at `/patterns/oppgaver/`. |
| valg, snarveier, utvalg | Card-section items. Use navigation for shortcuts, metadata for facts, and badge or price for a short pill. |
| fakta | items with label, value and optional icon and url. Section options include `quiet`, `cards` and `iconPosition` as described above. |
| steg, svar, aktuelt, mest-brukt | items for steps (markdown links), details-group, content-list or link-list |
| lenker | groups with title and link-list items |
| hovedsak | A lead with title, url, src, alt and optional description beside secondary items. Give each item a title and url, with optional src and alt, meta and description. |
| bildetema | Two or three items with title, src, alt and links (label and url). Each image introduces a group of links. |
| bildeliste | Items with title, url, src, alt and optional meta and description. |
| kalender | Items with title, url and date (YYYY-MM-DD) in reading order. Use meta for time and venue and description for additional details. |
| lenkenett | One title and a flat list of items with label and url. The links follow row order across up to three columns. |
| lenkespalter | Two or three groups, each with title, items and optional all (label and url). Each item takes label, url and optional note for a deadline or condition. Group headings replace the section title. |
| hovedvalg | One title, a lead card with title and url, and items with label and url for secondary choices. |
| historie | items containing paragraphs in reading order. Defaults to neutral / strong. |
| kontroll | description, notice, optional images (three across from the small breakpoint) and url |
| handling, sentrert | CTA options with a primary action, a secondary action, or both |

Any section can set `tone` and `surface`. `tinted: true` and `dark: true` still resolve as above.

Run `npm run design:generate`, `npm run build` and `python3 tests/build.py` in exampleSite. The same checker accepts a customer's built public directory. Check real tasks, profile, imagery, mobile layout, keyboard and external integrations in the browser separately.

For the optional button contrast test, install Python Playwright and its Chromium browser. Serve the example site with `npm run dev` and run `python3 tests/contrast.py http://localhost:1313/`. The test checks both profiles and all three tones on strong and dark surfaces in normal, hover and active states.

## Customer site upgrades

Point the site's root AGENTS.md to [the installed theme instructions](AGENTS.md) under `themes/balevikit-designsystemet/`. Keep customer decisions in the site. Review [changes for customer sites](CHANGELOG.md) alongside the actual guide and component differences. With `p-balevikit`, request a read-only audit, a technical upgrade or an upgrade with design and content adaptation.

### Three independent pilot sites

From `exampleSite`, run `npm ci`, `npm run design:generate`, then `python3 tests/pilots.py /tmp/balevikit-pilots` with Hugo Extended 0.160.1 or newer. Choose a new output directory. Serve each subdirectory separately, e.g. `python3 -m http.server --directory /tmp/balevikit-pilots/fag`. The three roots are `bil` (inspection), `camp` (accommodation) and `fag` (supplier evidence). The examples point to external providers. No transactions are simulated.

With Playwright and Chromium installed, run `python3 tests/pilot_browser.py /tmp/balevikit-pilots`. Set `CHROMIUM_PATH` to a local executable if needed. This checks direct entries and tabs from each home page to one detail at three widths. It does not follow external links or submit forms.

#### How the pilot openings differ

![Mobile views of inspection tasks, a camping choice and supplier projects](docs/openings.jpg)

- [Inspection](exampleSite/pilots/bil/layouts/_default/home.html) puts the deadline lookup beside three routes for visitors at different stages.
- [Camping](exampleSite/pilots/camp/layouts/camp-home.html) uses a landscape from the theme for atmosphere. It illustrates the guide as a whole. It does not depict a named campsite. A solid panel groups the options. On a phone the photograph moves above them.
- [Supplier projects](exampleSite/pilots/fag/layouts/fag-home.html) opens directly on the project list, with a short introduction.

The first drafts all used a text hero. These revisions demonstrate choices after review. Reuse an opening where the same relationship recurs.
