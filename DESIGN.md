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

## Colours

Choose the accent from the client’s logo or brand. Use it sparingly so the main action is easy to find. Let photographs and the setting guide the surrounding colours.

| Visual role | Use | Tailwind pair |
| --- | --- | --- |
| `dominant` | Page and header | `bg-dominant text-on-dominant` |
| `surface` | Quiet grouping within a page | `bg-surface text-on-surface` |
| `secondary` | A distinct section or footer | `bg-secondary text-on-secondary` |
| `accent` | Primary action | `bg-accent text-on-accent` |

Give unrelated clients distinct colour families for `surface` and `secondary`. Compare active sites before proposing colours and show the options side by side before opening a PR. Balevik IT, Balestrand Fjord Angling and Fjord Apartments already use pale fjord blue with dark navy. For a new workshop, try warm stone and graphite.

Keep headings and body text in the foreground colour of their surface. Use size, weight and spacing to make supporting information quieter. The [profile loader](layouts/partials/design/css.html) uses Digdir-generated colour roles. Check contrast for the actual text, surfaces and states in the rendered site.

## Typography

The default is self-hosted Inter. Set `font_heading` and `font_body` independently to `sans` (Inter) or `serif` (Georgia). Language selection is independent of these choices.

| Role | Treatment |
| --- | --- |
| Page title | `text-4xl`, balanced lines |
| Section and subsection headings | `text-3xl` and `text-2xl` |
| Compact card title | `text-xl` regardless of heading level |
| Hero introduction | `text-lg md:text-xl` |
| Section introduction | `text-lg` |
| Body text and lists | `text-base`, regular weight |
| Labels and supporting details | `text-sm` |

Use semibold headings and choose their HTML level from the document structure. Give an introduction larger type only when it summarises the section. Keep the rest of the text at the same readable size throughout the page.

## Layout and spacing

Align the header, sections and footer to the shared container. Centre long text in `max-w-2xl` (42rem). Let photographs and tables use the wider frame. At the default 18px root, the reading column is up to 756px wide.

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
| `hero` | Wide opening photograph with responsive crops |
| `banner` | Shallow 5:1 image above the page title |
| `column` | Landscape image beside text |
| `card` | Comparable images in a grid |
| `square` | Portrait or detail in a fixed square |
| `thumbnail` | Small landscape preview |

Use consistent proportions for comparable subjects. Adjust `anchor` when a centred crop cuts off the subject. Set `sizes` to match the displayed width when the layout differs from the preset. See the crop comparisons in `/en/bilder/`.

Use local Heroicons Outline through `components/icon.html`. Keep the stroke consistent and pair unfamiliar symbols with visible labels.

## Components

Reuse the [shared partials](layouts/partials/) shown in `/en/komponenter/`. Use one implementation for identical patterns across pages and CMS previews.

### Header and footer

Keep the main menu short and use labels visitors recognise. Below 1024px the menu button stays at the far right. The language selector moves inside the menu when space runs out. Group contact details, useful links and opening hours into one to three footer columns.

### Hero

Choose the opening that best supports the task.

| Situation | Opening |
| --- | --- |
| A destination or experience with space for text in the photograph | Image panel in `components/hero.html` |
| The subject needs to remain fully visible | Text beside the image, as on the demo home page |
| A short message stands on its own | Plain `banner` variant |
| Visitors need immediate access to prices, contact details or an article | Compact page title |

Keep the introduction to two short sentences at most. Position text clear of faces and products. Preserve the contrast overlay behind the entire text panel as it grows. Move text below the photograph on small screens when the crop leaves too little room.

### Actions and forms

Use a filled button for the primary action (“Request a quote”), an outline for a useful alternative (“See examples”) and an underlined link for further reading. Give adjacent buttons matching heights and corners, allowing labels to wrap. Use Tailwind classes directly. On a dark photograph, a light filled button can give the clearest emphasis.

When the accent blends into the background, add a border and offset focus outline in the surface foreground. See `/en/komponenter/#demo-colors`.

Place a short enquiry form where the question arises. Give longer bookings a dedicated page. Use `.field`, `.field-input` and `.field-error` with visible labels and specific error messages. Each site owns its fields, submission and validation.

### Cards, galleries and prose

- Start with open columns or simple dividers. Use `components/card.html` for independent choices. Give each card a title, an optional image or icon, and at most one destination. Keep rounding moderate and use a fine border or subtle shadow.
- Use `components/images/carousel.html` for several views of one subject. Place images side by side when visitors need to compare them.
- Render Markdown with `components/prose-content.html`. Keep page titles and interactive controls outside the prose.

## Page composition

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

The [sample photo walk](exampleSite/layouts/eksempelside/list.html) at `/en/eksempelside/` moves from an invitation through practical details, exercises, a crop comparison and questions. Its [page design guide](exampleSite/docs/eksempelside/DESIGN.md) shows how local choices build on the shared philosophy. Try new combinations there before introducing shared components.

## Responsive design and accessibility

Every site must meet WCAG 2.2 AA. Verify the finished page with its actual content and palette.

- Stack columns in reading order. Check long translations, enlarged text and narrow screens for clipping, cramped controls and lost content.
- Keep navigation and controls usable by keyboard with visible focus and generous tap targets. Check essential navigation without JavaScript.
- Measure text, links, controls and focus indicators against their actual backgrounds in normal, hover and focus states. Check the weakest point of gradients, transparent layers and photographs. Pair colour cues with text or shape.
- Give informative images alternative text that conveys their purpose. Use empty `alt` for decorative images and keep essential information available as text.
- Keep elements stationary on hover and focus. Respect reduced motion preferences.
