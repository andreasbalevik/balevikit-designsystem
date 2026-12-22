# Balevikit changes for customer sites

Compare the installed and target commits for the exact changes. This log starts with the upgrade from `f293d4f`.

## Unreleased

- **Optional composition.** Use `variant: open` on `oppgaver` for unboxed service links and `iconPosition: beside` on an open `fakta` list to align values with their labels. Review the service and photo examples at mobile and desktop widths. Existing layouts keep their defaults. No migration is required.

- **Site instructions.** The theme now includes AGENTS.md and this log. Existing sites can link their root AGENTS.md to the installed theme's AGENTS.md. No page edits are required.

## f293d4f → 7e5e7b6

- **Inherited.** Shared landing sections use Digdir colour tokens. Buttons and links on strong and dark surfaces use the section contrast colours. Review local colour overrides and check contrast on rendered pages.
- **Design.** Use `tone` and `surface` to group related sections and emphasise a decision. Existing `dark` and `tinted` flags still work. Check the sequence on mobile and desktop before changing it.
- **Content.** Optional highlights, points, captions and price labels can make facts easier to compare. Avoid repeating the surrounding text and preserve the customer's wording for prices.
- **Components.** Landing pages can include a gallery. Check image crops and alternative text if adopting it.
