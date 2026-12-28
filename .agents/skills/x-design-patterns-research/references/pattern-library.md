# Pattern library schema and weighting

The library is one project-owned file (e.g. `design-patterns.json`).
It separates raw observations (`analyzed_sites`) from distilled wisdom
(`core_principles`, category `standard_rules`).

## Minimal shape

```json
{
  "meta": { "version": "1.0", "total_sites_analyzed": 0 },
  "design_system_mapping": {
    "tokens": { "spacing_medium": "gap-6 / 24px" },
    "components": { "service_grid": "<Grid cols={3}>" }
  },
  "core_principles": [
    {
      "id": "prin_list_readability",
      "rule": "List with 3+ items in a text column: left-aligned icons, generous item spacing.",
      "anti_pattern": "No centered bullet lists.",
      "design_system_ref": "icon_list",
      "confidence_score": 3
    }
  ],
  "categories": {
    "BYGG_HANDVERK": {
      "archetype": "LOCAL_SERVICE",
      "sites_count": 0,
      "recommended_flow": ["hero_split", "trust_bar", "service_grid", "contact_cta"],
      "patterns": []
    }
  },
  "analyzed_sites": []
}
```

## Pattern entry

- `id`, `rule` (what to do), `anti_pattern` (what never happens),
  `layout` (e.g. `2-col-split`, `3-col-card-grid`, `single-col-narrow`),
  `density` (word count, CTA count, spacing note),
  `design_system_ref` (required for promotion), `seen_count`,
  `confidence_score`, `sources` (URLs).

## Weighting

- New pattern: `seen_count: 1`, `confidence_score: 1`.
- Repeat in same category: `seen_count += 1`, `confidence_score += 1`.
- 3+ sightings in one category: promote to that category's
  `standard_rules` and extend `recommended_flow` when order repeats.
- 3+ sightings across categories: promote to `core_principles`.
- Contradiction: keep both entries, lower the weaker score, note the
  conflict. Majority never deletes minority evidence.

## Design-system mapping

`design_system_mapping` holds the project's real tokens and components
(Tailwind classes, React/Vue components, Figma variables). Fill it before
research so observations map to something buildable. An unmapped pattern
cannot be used in Design mode.
