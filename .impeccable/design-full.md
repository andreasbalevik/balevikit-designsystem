---
name: Balevik IT Design System
description: Shared design philosophy, tokens and composition rules for Balevikit Hugo sites built on Digdir Designsystemet. Palettes and fonts are per-customer Theme Builder profiles.
---

# Balevik IT Design System

## Overview

Balevik IT sites share a Scandinavian approach to layout. Generous space, clear type and natural photography make the business feel approachable. Visitors should quickly see what the business offers, who it serves and how to take the next step.

| Shared across sites | Chosen for each client |
| --- | --- |
| Header, footer and navigation behaviour | Logo, menu labels, languages and contact details |
| Type hierarchy, spacing and reading width | Fonts, brand colours and photography |
| Component behaviour and accessibility | Content, section order and primary action |

Start with the visitor’s main task and the client’s existing identity. A workshop might lead with booking a service, while a fishing guide might first show what a day on the water looks like. Preserve established user flows when making small changes.

### Site and page design guides

This guide defines the theme’s shared design philosophy. A site can add its own `DESIGN.md` to explain how its brand, audience and content shape the experience. A page can have a more specific guide when it needs a distinct composition, photographic treatment or emphasis. Local guides inherit the shared principles and describe the choices that are specific to their scope.

Local choices can be bold when they serve the visitor. Dark photography can set the mood for an experience page. It still needs readable text, a clear next step and a layout that works on small screens. When a proposal materially undermines those principles, explain the consequence and suggest a way to preserve the intended effect.

See [writing guidance](writing-content.md) for copy, [styles.css](assets/css/styles.css) for exact values and [AGENTS.md](AGENTS.md) for project checks.

## Colors

Choose the accent from the client’s logo or brand. Use it sparingly so the main action is easy to find. Let photographs and the setting guide the surrounding colours.

| Visual role | Use | Tailwind pair |
| --- | --- | --- |
| `dominant` | Page and header | `bg-dominant text-on-dominant` |
| `surface` | Quiet grouping within a page | `bg-surface text-on-surface` |
| `secondary` | A distinct section or footer | `bg-secondary text-on-secondary` |
| `accent` | Primary action | `bg-accent text-on-accent` |

Give unrelated clients distinct colour families for `surface` and `secondary`. Compare active sites before proposing colours and show the options side by side before opening a PR. Balevik IT, Balestrand Fjord Angling and Fjord Apartments already use pale fjord blue with dark navy. For a new workshop, try warm stone and graphite.

Keep headings and body text in the foreground colour of their surface. Use size, weight and spacing to make supporting information quieter. The [profile loader](layouts/partials/design/css.html) uses Digdir-generated colour roles. Check contrast for the actual text, surfaces and states in the rendered site.

Colours, font family and corner radius live in the site's `designsystemet.config.json`, never in theme CSS: set palette colours for `primary`, `neutral` and `support` (the theme's surface aliases read the `support` scale), `typography.fontFamily` and `borderRadius`, then regenerate with `npm run design:generate`. Name additional scales after the client's world (Digdir allows custom scale names, e.g. a place or material) and use them through `data-color` where a section needs its own palette; components inherit the nearest `data-color`. Site-level overrides of the alias tokens go in the site's `assets/css/custom.css`, which the theme imports after its own tokens. Regenerate and re-check contrast after every profile change.

Theme aliases in [styles.css](assets/css/styles.css) map the generated scales to roles: `--color-primary`, `--color-dominant`, `--color-surface`, `--color-secondary`, `--color-accent` and `--color-ink`, each with a matching `on-*` foreground. The surface aliases read the `support` scale; the palette values themselves come from the customer profile. Examples from [exampleSite/designsystemet.config.json](exampleSite/designsystemet.config.json): the `kunde` profile uses primary `#265b57`, neutral `#293230` and support `#a09174`; the `verksted` profile uses `#A43815`, `#302923` and `#BD9865`. Neither profile is the theme default — new sites start from the client's own colours in Theme Builder.

## Typography

Typography comes from Digdir, not from theme-local sizes. The generated profile carries the type tokens (`--ds-font-family`, `--ds-heading-*`, `--ds-body-*`, `--ds-line-height-*`, `--ds-font-weight-*`), and the `ds-heading` / `ds-paragraph` / `ds-label` / `ds-validation-message` components apply them. Bare headings and Markdown prose use the same tokens through the base styles in [styles.css](assets/css/styles.css): `h1`–`h6` map to heading `2xl`–`xs`, body text to paragraph `md`. Never set font sizes, weights or line-heights in layout code; if a size looks wrong, the role is wrong, not the pixels.

| Role | Element and class | Digdir size |
| --- | --- | --- |
| Page title | `<h1 class="ds-heading">` | `2xl` |
| Section heading | `<h2 class="ds-heading">` | `xl` |
| Subsection | `<h3 class="ds-heading">` | `lg` |
| Compact heading (cards) | heading element by structure | `sm` |
| Introduction that summarises a section | `<p class="ds-paragraph">` | `lg` |
| Body text and lists | `<p class="ds-paragraph">` | `md` (default) |
| Supporting details, captions, dates | `<p class="ds-paragraph">` | `sm` |
| Form label / validation | `ds-label` / `ds-validation-message` | component default |

Choose the HTML level from the document structure and the `data-size` from the visual role; the two are independent in Digdir. Give an introduction larger type only when it summarises the section. Keep the rest of the text at the same readable size throughout the page.

The font family itself is not part of the Digdir library: set `typography.fontFamily` in `designsystemet.config.json` and self-host the font files in the site (the theme bundles Inter; a customer font replaces it, and the site then sets `params.font_preload = false` and preloads its own file). Digdir components are tested with Inter, so test other families in the rendered site, including weights, tabular figures and lowercase `l` distinction. The theme enables Inter's tailed `l` (`cv05`) by default. One family per site is the norm — create hierarchy with size and weight, not a second family. The root font size stays at the browser default (100%): Digdir tokens are rem values designed for a 16px root, so do not reintroduce a percentage root or pixel sizes.

## Layout and spacing

Align the header, sections and footer to the shared container. Centre long text in `max-w-2xl` (42rem). Let photographs and tables use the wider frame.

Use [section.html](layouts/partials/components/section.html) for shared sections. Its spacing replaces the container’s vertical padding.

| Spacing | When to use it |
| --- | --- |
| `sm` | Closely related facts or a short closing action |
| `md` | A self-contained section such as a service overview |
| `lg` | A photograph or message that needs room to stand out |

Within a section, use Tailwind’s spacing scale in 0.25rem steps. Keep the heading, explanation and action closer together than neighbouring groups. Align comparable items along common edges. Give a group even padding unless the composition calls for a different balance.

## Photography and iconography

Use the client’s own photographs when available. A wide view establishes the place, people at work make the service personal, and close-ups reveal craftsmanship. Omit an image if it adds nothing to the explanation.

Choose a preset in [image.html](layouts/partials/components/images/image.html) for the space the photograph occupies.

| Preset | Use |
| --- | --- |
| `banner` | Full-width centred cover crop, 338 px high through 768 px, 352 px through 1024 px and 448 px above that |
| `full` | Whole image at its original aspect ratio |
| `square` | Portrait or detail in a fixed square |
| `thumbnail` | Small landscape preview in 3:2 |

The `hero`, `column` and `card` presets remain available for their specific component layouts. Banner and Full share uncropped source files.

Use consistent proportions for comparable subjects. Fixed-ratio cropping uses Hugo's smart crop by default, so the window follows the subject instead of the geometric centre — no per-image anchor tuning for ordinary photographs. Pass `anchor` only when smart crop is wrong, such as `Top` for a screenshot. Set `sizes` to match the displayed width when the layout differs from the preset. See the crop comparisons in `/bilder/` in the example site.

Use local Heroicons Outline through `layouts/partials/components/icon.html`. Keep the stroke consistent and pair unfamiliar symbols with visible labels.

## Components

Reuse the [shared partials](layouts/partials/) shown in `/komponenter/`. Use one implementation for identical patterns across pages and CMS previews.

Every control is either a Digdir component (loaded as CSS from `@digdir/designsystemet-css` plus the site profile) or a Balevikit partial that renders one. Do not build a second implementation of a Digdir control in Tailwind or site CSS; if a Digdir pattern needs behaviour the CSS alone cannot give (combobox, date picker, toast), the site owns that behaviour explicitly in its brief instead of improvising markup.

| Digdir component | In this theme | Notes |
| --- | --- | --- |
| Button | `layouts/partials/components/action-link.html` (`ds-button`) | Link semantics; filled primary, outline secondary. Form submit buttons use `ds-button` directly. |
| Alert | `layouts/partials/components/notice.html` (`ds-alert`) | Static editorial notice; `data-color` info/success/warning/danger. |
| Field, Label, Input, Textarea, Validation message | `layouts/partials/components/contact-email.html` (`ds-field`…) | For site-owned forms reuse the same classes; never the legacy `.field*` utilities. |
| Card | `layouts/partials/components/card.html` (`ds-card`) | Linked choice, image/icon card, or shortcut entry card (`shortcut` true). |
| Heading, Paragraph | `ds-heading` / `ds-paragraph` directly in layouts | See Typography. `data-size` by role. |
| Link | `ds-link` directly | Inline and secondary links. |
| Skip link | In base layout (`ds-skip-link`) | Do not duplicate. |
| Dialog | Native `<dialog>` + `ds-dialog` classes | As in the carousel fullscreen viewer; the browser owns modality and focus return. |
| Details | Native `<details>` + `ds-details` | FAQ and disclosures; no JavaScript needed. |
| Divider | `<hr class="ds-divider">` | Only when spacing or colour change does not already separate content. |
| Breadcrumbs | `ds-breadcrumbs` markup in the page layout | Use on deep content pages, not as a second menu on the front page. |
| Search | `ds-search` form markup in the layout | One search entry in the header; a large search card on the front page only when search is the main task. |
| Table | `ds-table` inside prose or a section | Wide frame; caption and header cells required. |
| Tag, Badge, Chip | `ds-tag` / `ds-badge` / `ds-chip` directly | Status and category labels only — never decoration. |
| List | `ds-list` where list semantics need styling | Otherwise plain prose lists. |
| Pagination | `ds-pagination` markup in list layouts | Link list with `aria-current` on the active page. |
| Avatar, Avatar stack, Skeleton, Spinner, Tooltip, Popover, Dropdown, Toggle group, File upload, Checkbox, Radio, Switch, Select, Error summary, Fieldset | Digdir classes directly in site layouts | Use the documented markup; keep behaviour native where possible (checkbox/radio groups, file input, popover attribute). |
| Combobox, Suggestion, Date picker, Toast | Not provided | Need JavaScript behaviour beyond CSS. Add only with a plan for keyboard access, labelling and focus, recorded in the site brief. |

Balevikit owns what Digdir does not: header, footer and navigation behaviour, the hero openings, editorial sections, responsive images (`layouts/partials/components/images/image.html`), galleries (`layouts/partials/components/images/carousel.html`), prose rendering and page composition. Site-specific composition stays in site layouts; promote a pattern to a shared partial only when a second site needs the same behaviour.

Start with the [component catalogue](exampleSite/layouts/component-catalog.html). Use its working Digdir examples for standard interactions. Run the catalogue before changing a shared control so you can compare normal, error and keyboard focus states.

### Header and footer

At 1024px and above, allow 96px for the header content, a 56px logo and 16px main menu labels. Keep the compact 68px mobile row. These heights exclude the divider and can grow when content wraps. Keep the main menu short and use labels visitors recognise. Below 1024px the menu button stays at the far right. The language selector moves inside the menu when space runs out. Group contact details, useful links and opening hours into one to three footer columns.

### Hero

Choose the opening that best supports the task.

| Situation | Opening |
| --- | --- |
| A destination or experience with space for text in the photograph | `overlay` with even spacing, or `tall` for extra space above the text |
| The subject needs to remain fully visible | `split` with text beside the image, as on the demo home page |
| A short message stands on its own | `text` on the support surface, or with `surface: dark` / `dark: true` |
| Visitors need immediate access to prices, contact details or an article | Compact page title |

Keep the introduction to two short sentences at most. Position text clear of faces and products. Preserve the contrast overlay behind the entire text panel as it grows. Move text below the photograph on small screens when the crop leaves too little room.

### Actions and forms

Use a filled button for the primary action (“Request a quote”), an outline for a useful alternative (“See examples”) and an underlined link for further reading. Give adjacent buttons matching heights and corners, allowing labels to wrap. Use Tailwind classes directly. On a dark photograph, a light filled button can give the clearest emphasis.

When the accent blends into the background, add a border and offset focus outline in the surface foreground. See `/komponenter/#tilstander`.

Place a short enquiry form where the question arises. Give longer bookings a dedicated page. Use Digdir's `ds-field`, `ds-label`, `ds-input` (or `ds-textfield` patterns) and `ds-validation-message` with visible labels and specific error messages. Each site owns its fields, submission and validation.

### Cards, galleries and prose

- Start with open columns or simple dividers. Use `layouts/partials/components/card.html` (rendered as Digdir `ds-card`) for independent choices. Give each card a title, an optional image or icon, and at most one destination. For entry-point grids of equivalent tasks, use the shortcut variant (`shortcut` true: icon in a tinted circle beside the title) without images or long descriptions.
- Use `layouts/partials/components/images/carousel.html` for several views of one subject. Place images side by side when visitors need to compare them.
- Render Markdown with `layouts/partials/components/prose-content.html`. Keep page titles and interactive controls outside the prose.

## Page composition

### Build a page (the recipe)

Build every page in this order. The steps are fixed; the choices inside them are the client's.

1. **Start from the business, not from a template.** Name the main visitor tasks, the one action the front page must make easy, and the material the business is proud of (people at work, the place, the product close up, documented results). That strongest material decides the visual direction; everything quieter supports it. Infer what the evidence does not settle, mark it as a draft assumption in the brief, and revisit it against the rendered page on a narrow screen.
2. **Set the identity in the profile.** Palette colours (required keys `primary`, `neutral`, `support`; additional named scales only when a section truly needs its own palette), `typography.fontFamily` with self-hosted font files, and `borderRadius` — all in `designsystemet.config.json`, regenerated after every change. Check contrast in the rendered site, not in the config.
3. **Compose the front page as an entry page, not a brochure.** The proven order is: header → one strong opening (hero, task search or chatbot entry, chosen from the Hero table below) → a grid of 3–6 entry cards named after visitor tasks ("Hva kan vi hjelpe deg med?"), never after departments → a quiet row of secondary links (forms, regulations, news archive) → one tinted "current" section (news, events or seasonal updates, dated) → footer. Skip blocks the content cannot fill; do not pad. A floating action card over the hero photograph (one prioritised task, e.g. reporting or booking) is the strongest opening when exactly one task dominates.
4. **Compose detail pages around one decision.** Banner image or compact title first, then the facts needed to choose (prices, requirements, steps), then trust evidence (people, references, results), then one clear action. Keep each fact in one primary home; summaries point to detail, they do not duplicate it.
5. **Let section backgrounds carry the rhythm.** Set `tone` (`neutral`, `primary`, `support`) and `surface` (`default`, `subtle`, `tinted`, `strong`, `dark`) per section. On a front page with four or more sections, use at least three different surfaces, including one `strong` or `dark` band, and let `primary` or `support` appear as a light tint. Vary width and density before adding another colour, and follow a large photograph with a quieter explanation. Comparable items share proportions and align on common edges. `tinted: true` and `dark: true` still resolve to support/tinted and primary/dark.
6. **Check the rendered page end to end** on narrow, intermediate and wide screens: heading order reads sensibly, the first action is reachable without scrolling past decoration, image subjects survive the mobile crop, and focus states survive every surface colour.

The example home page combines a split hero, a card section, text with an image, two-column text and a final call to action. For a photo-led opening and task shortcuts, use `layouts/partials/components/photo-opening.html` and `layouts/partials/components/task-links.html`. Use the optional banner action for a separate, important task. It sits below the image on narrow screens. Use task links for comparable destinations with useful labels and short optional descriptions. Add secondary material only when it helps the visitor.

### Individual expression per site

Shared components must not produce identical sites. What stays common is behaviour, accessibility and the Digdir component set; what varies is identity and composition:

- **Palette and roles:** which profile colours carry dominant/surface/secondary, whether the accent is loud or used only for the primary action, and whether extra named scales appear in sections (`data-color`).
- **Typography:** one font family per site when the evidence supports it, set in the profile — weight contrast instead of a second family (see Typography).
- **Opening:** photo-led, text-led, search-led or task-led hero; portrait or landscape subject; dark or quiet treatment.
- **Rhythm and density:** section order, spacing choices (`sm`/`md`/`lg`), grid versus open columns, where the one strong image sits.
- **Imagery and illustration:** the client's own photography first; a consistent icon/illustration style in entry cards (theme Heroicons are the default starting point, a client illustration set replaces them in the same slots).
- **Language:** menu labels, link text and form wording in the client's voice (see [writing guidance](writing-content.md)).

Before proposing colours or a layout for a new client, compare the active sites side by side and make at least the opening type, section rhythm and accent placement visibly different from unrelated clients. Sameness across unrelated businesses is a defect; sameness of behaviour across pages of one site is the point.

Give each section one question to answer. Choose the sequence according to what visitors need before they can act.

| Visitor question | Useful presentation |
| --- | --- |
| Which option suits me? | Side-by-side choices or a short list |
| What will I see? | Photographs with specific captions |
| How does it work? | Numbered steps or a timeline |
| What should I know before booking? | Key facts in a definition list, then optional questions |
| Can I trust the provider? | Named references, people at work or documented results |
| What can I do next? | A short invitation and one clear action |

Review neighbouring sections together. Follow a large photograph with a quieter explanation. Vary width, placement and information density before adding another background colour. Reserve colour changes for meaningful transitions.

The example site demonstrates the pieces: `/komponenter/` shows controls in normal, invalid and focus states, and `/bilder/` compares every image preset, custom ratio and width behaviour on one photograph. Run the catalogue before introducing a new shared component, and try new page combinations in a site layout before promoting them to the theme.

### Choosing a pattern

Build each site’s own profile in [Theme Builder](https://theme.designsystemet.no/no). Compare alternatives in the catalogue and keep the customer's choice in their project. Pick Digdir controls and interaction guidance first. Let Tailwind handle layout. Shared corner sizes use the generated radius tokens.

The [theme pattern guide](data/patterns.yaml) and [landing layout](layouts/landing.html) work independently of exampleSite. Give each section a visitor question and a source. Start with the offer and next step, then show the facts that change a decision. Leave supplementary detail for later. Allow soft hyphens in long compound headings and check at narrow widths.

Use `/patterns/` to match a reader’s question to a composition. A component handles one job. A pattern combines components and ordinary HTML to answer a question. A page orders those answers around the visitor’s next decision.

- Open with audience cards when each group has a distinct route. Use the same outlined cards for a few shortcuts on a light surface. For frequent destinations that need no description, use a featured link list.
- Use metadata cards for a selection from a larger collection. Link to the whole collection beside the heading. A short centred statement with a secondary action can introduce the story behind the work.
- Use grouped links for familiar destinations. Give each choice a short explanation when visitors need help recognising their situation.
- Put decisive limits in a visible fact list. Reserve expandable answers for optional detail. Number steps only when order matters.
- When comparing offers, present the same facts in the same order. For updates, let dates and titles carry the list.
- Show how a claim holds up through a specific customer outcome or an explanation of how the work is checked.

Review the whole composition against `/fototur/`, `/sykkelverksted/` and `/industri/`. Choose the opening, order and density that fit this visitor. Keep examples in the catalogue until repeated use makes a shared component useful.

### Rhythm across a page

After the main message, group the visitor's next choices before longer supporting material. A useful home page can move from a photograph and short introduction to quick links, then to one illustrated explanation, then to a quieter text or contact section. Product or service choices can use cards where the visitor needs to compare similar items. Use a different composition when the next section asks a different question.

Sketch the section order before writing templates. For each section, name the visitor's question, the heading, the next useful action and the visual treatment. When several sections have the same weight or repeat the same card grid, combine related content or vary width and density. Use colour changes for meaningful boundaries. Read headings and actions in order, then scroll the whole rendered page on mobile and desktop to check the transitions.

### Composition defaults

The theme enforces these defaults in its partials. Override them in a site layout only with a reason tied to the content:

- **Heading size follows importance.** Landing hero titles render at `xl`; ordinary section headings at `lg`; group headings and quiet (archive or supporting) sections at `md`. Pick the smaller size when the content is subordinate, even if the markup level stays `h2`.
- **Grids avoid a trailing singleton.** Three comparable items form one row from `md`; pairs stay together; larger counts only use three columns when the last row would not be left with one item (`layouts/partials/components/item-grid.html`).
- **Same-surface neighbours get a hairline.** Consecutive sections on the default surface are separated by a subtle top border inside the container (steps, FAQ and text-with-image patterns). Reserve background colour changes for meaningful transitions.
- **Portraits introduce their speaker.** On narrow screens the portrait comes first, centred, with the heading immediately below; from `md` it sits beside the text on the chosen side.
- **Split sections favour content.** Steps, FAQ and history use a narrower heading column than content column from `md` (`1fr` / `2fr`), so the heading does not strand half the row.
- **Quiet sections stay quiet.** `quiet: true` on facts demotes the heading, tightens the padding and separates with a hairline, for retired or supporting information. It does not set a surface. An explicit `tone` or `surface` on the same section paints that band and keeps the smaller heading.
- **Screenshots stay uncropped.** Card items with `uncropped: true` keep the full browser capture as evidence; the card links to the live site for detail. Label login-gated tools as internal and crop to the working surface instead of showing a full-page void.
- **Prose pages keep a reading measure.** Generic page and single layouts constrain the article to `max-w-3xl`, centred, at every width.

### Image banner

Use the responsive `banner` preset above a heading when a wide photograph establishes place, people or context. Keep headings and actions on a solid surface below it. On mobile, verify that the crop retains the subject and that the first decision still appears early. If a wide crop loses the subject or the source lacks resolution, select a better crop or a different image treatment. Use empty alt text for decorative imagery and a useful description for informative imagery.

## Responsive design and accessibility

Every site must meet WCAG 2.2 AA. Verify the finished page with its actual content and palette.

- Stack columns in reading order. Check long translations, enlarged text and narrow screens for clipping, cramped controls and lost content.
- Keep navigation and controls usable by keyboard with visible focus and generous tap targets. Check essential navigation without JavaScript.
- Measure text, links, controls and focus indicators against their actual backgrounds in normal, hover and focus states. Check the weakest point of gradients, transparent layers and photographs. Pair colour cues with text or shape.
- Give informative images alternative text that conveys their purpose. Use empty `alt` for decorative images and keep essential information available as text.
- Keep elements stationary on hover and focus. Respect reduced motion preferences.
