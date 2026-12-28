---
name: x-design-patterns-research
description: "Research web composition across real sites and distill reusable layout patterns. Use when asked to check/analyse sites, build a pattern library, or compose a page from researched patterns. Not for single-site rebuilds (use p-balevikit) or coding without patterns."
license: Balevik
disable-model-invocation: true
---

# Goal

A designer can justify a composition using observed layouts, evidence counts and real design-system components. Keep observations separate from validated rules. Never invent layout evidence.

## Research one site

For an inspection, report only what the supplied URL, screenshot or code supports. Update the library only for authorized collection work. For authorized collection, if the project carries a `sites.yml` list with per-site pattern files and a recipe summary (e.g. `research/ inside balevikit-designsystemet`), follow its `LOOP.md` within the authorized scope. Release steps require explicit authorization.

After completing and verifying a research release, summarize the version and ask whether to update Balevikit for it. Follow the theme handoff in `LOOP.md` after approval. Skip the question if the user has already approved the handoff for that version.

- **Classification for storage.** Assign exactly one archetype and one category from [taxonomy](references/taxonomy.md). If none fits, stop and ask — do not invent a value.
- **Observable structure.** Record section flow top-to-bottom, layout primitives per section, component anatomy (icon placement, word count, CTA count), and anti-patterns (what is deliberately avoided). Also record relations inside each section per [relation patterns](references/relations.md): image presentation (full-bleed / split / media-top / featured-first), link-overview anatomy, and CTA placement. Apply [Model the Domain](https://github.com/andreasbalevik/copilot-skill/blob/main/skills/c-principle-model-the-domain/SKILL.md): name the pattern, its valid states, and what it excludes.
- **For library updates.** Update the project's pattern library per [library schema](references/pattern-library.md): add the site to `analyzed_sites`, add new patterns with `seen_count: 1` or increment `seen_count` and `confidence_score` on matches. Promote a pattern to `standard_rules` at 3+ sightings in one category, to `core_principles` at 3+ sightings across categories.
- **For rules.** Every stored pattern needs a `design_system_ref` to a real component or token. An unmapped observation stays a note, never a rule.

Apply [Map vs. Territory](https://github.com/andreasbalevik/copilot-skill/blob/main/skills/c-principle-map-vs-territory/SKILL.md): one site is territory, not the map. A single observation never overrides a weighted pattern.

For journeys across pages, record the starting URL, link label, resolved destination and what changes there. Compare direct entry with the route from the site when possible. An HTTP status alone cannot establish visible content, retained choices or task success. Report blocked steps and separate journey samples from homepage counts.

## Design from patterns

When asked to compose a page or section from content:

- Follow the visitor from entry to outcome. Compare what each page adds, what repeats and how a direct visitor finds the next step.
- Use [observations](references/recipe.md) and [relations](references/relations.md) as options. Choose the structure freely within the site's design system (Digdir Designsystemet for Balevikit). Explain important choices and distinguish new proposals from observed patterns.

## Done

An inspection distinguishes observations from gaps. For a library update, verify sources, counts and component mappings. Cite evidence for claims about observed layouts. Never promote invented categories or unmapped observations.
