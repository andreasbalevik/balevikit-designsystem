# Balevikit changes for customer sites

Compare the installed and target commits for the exact changes. This log starts with the upgrade from `f293d4f`.

## Unreleased

- **Pilot examples only.** Compare the deadline lookup, landscape with accommodation links and project list. Existing sites keep their opening.

- **Section and list links.** Internal entries now use Hugo relative permalinks to stay on the preview host. Check local overrides that depend on absolute URLs. No content migration required.
- **Example site only.** The workshop is a section with its own opening and repair page. Three separate pilot sites demonstrate navigation and direct entry with Designsystemet.

- **Example site only.** The bicycle workshop links to a standalone repair page using Digdir controls without a hero. Customer layouts stay unchanged. No migration required.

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
