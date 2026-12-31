# Balevikit changes for customer sites

Compare the installed and target commits for the exact changes. This log starts with the upgrade from `f293d4f`.

## Unreleased

- **Source checkout.** Research notes, agent skills and unused example data are no longer part of this repository. Customer sites that pin a theme commit are unchanged. Sites that copy the theme should keep using the files listed in README.md. No customer migration is required.

- **Optional photo framing.** Set `ratio` on a secondary photo in `hovedsak` or an item in `bildeliste` to preserve a meaningful composition. Check the crop beside its text on phones. The default crops remain unchanged. No migration is required.

- **Optional calendar cards.** Use `variant: cards` on `kalender` when readers start with the event name. The default date rows stay unchanged. Review title wrapping, date, venue and focus order. No migration is required.
- **Example site only.** The workshop links each service to a directly accessible contact page with a matching email subject. General contact remains available.

- **Inherited contact fix.** The email link keeps the configured subject if JavaScript is disabled or the script fails to load. No migration is required. Check any customer override of the contact template or script.
- **Optional task layout.** Try `variant: responsive` on `oppgaver` for compact rows on narrow screens and open groups on wider ones. Compare the same links at `/patterns/oppgaver/` and try the full page at `/landingsside/`. Existing layouts stay unchanged. No migration is required.

- **Design guidance.** The theme includes the research principles in `PRINSIPPER.md`. Review P5 and P8 when composing a journey or revising an existing one.

- **Example site only.** Each pattern now has its own overview, code and accessibility pages. The searchable index links to related alternatives. Existing customer pages need no migration.

- **Optional editorial sections.** Compare `hovedsak`, `kalender`, `bildetema` and `bildeliste` at `/fotoguide/`. Existing customer pages keep their layouts. No migration is required. Review photo crops, dates and link order when adopting the patterns.

- **Optional link compositions.** Try `lenkenett`, `lenkespalter` and `hovedvalg` at `/veiviser/`. Review long labels, deadlines and keyboard order at phone and wide widths. No migration is required. Link lists now display an item’s optional `note` below its link.

- **Optional task rows.** Set `variant: rows` on `oppgaver` to align each task with its explanation. Compare the three structures in the pattern catalogue. Review wrapping on phones and keyboard focus on each link. Existing sites keep their current presentation and need no migration.

- **Optional composition.** Use `variant: open` on `oppgaver` for unboxed service links and `iconPosition: beside` on an open `fakta` list to align values with their labels. Review the service and photo examples at mobile and desktop widths. Existing layouts keep their defaults. No migration is required.

- **Site instructions.** The theme now includes AGENTS.md and this log. Existing sites can link their root AGENTS.md to the installed theme's AGENTS.md. No page edits are required.

## f293d4f → 7e5e7b6

- **Inherited.** Shared landing sections use Digdir colour tokens. Buttons and links on strong and dark surfaces use the section contrast colours. Review local colour overrides and check contrast on rendered pages.
- **Design.** Use `tone` and `surface` to group related sections and emphasise a decision. Existing `dark` and `tinted` flags still work. Check the sequence on mobile and desktop before changing it.
- **Content.** Optional highlights, points, captions and price labels can make facts easier to compare. Avoid repeating the surrounding text and preserve the customer's wording for prices.
- **Components.** Landing pages can include a gallery. Check image crops and alternative text if adopting it.
