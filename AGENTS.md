# Working with Balevikit

Use the guides shipped with the installed theme revision. In a customer project, read the site's AGENTS.md, DESIGN.md and BRIEF.md when present. Preserve customer facts, languages, integrations and intentional design choices. Flag conflicts before changing an agreed requirement.

- For layout and visual changes, follow [DESIGN.md](DESIGN.md) and [the research principles](PRINSIPPER.md) when available. Check [README.md](README.md) and [the pattern catalogue](data/patterns.yaml) before adding custom markup. Prefer shared components and the site's Digdir profile.
- When extending the pattern catalogue, follow [the decision guide](DESIGN.md#decide-whether-the-catalogue-needs-a-new-pattern) and [catalogue workflow](README.md#maintaining-the-pattern-catalogue). Explain when to choose the closest alternative.
- Before writing, rewriting or translating reader-facing text, follow [writing-content.md](writing-content.md), including its whole-page review. Include controls, metadata and alternative text.
- For upgrades, compare the installed and target revisions, including [CHANGELOG.md](CHANGELOG.md) and both guides. Check local overrides and affected pages. Keep optional patterns optional.

Build the affected site and check changed pages at narrow and wide widths, including contrast, keyboard navigation and the main visitor task. Report gaps and intentional exceptions.

When changing this theme, update the relevant guide and record customer-visible changes under Unreleased in CHANGELOG.md. Distinguish inherited effects, required migration and optional editorial or design review. Move entries under the release tag or commit range when released.

## Research in the source checkout

When the research directory is present, use research/AGENTS.md and research/LOOP.md for evidence collection and releases. Read the research skill in .agents/skills/x-design-patterns-research. Keep frozen versions intact. Run make check from the repository root to validate both sites and the principle handoff. Run make visual-test for changed layouts. Use make principles-sync only for an agreed update. Customer exports contain the generated principles and theme files. The full research project stays in the source checkout.
