# Agent instructions — design-patterns research project

This project turns real websites into composition patterns and one distilled
recipe. Follow the [`x-design-patterns-research` skill](../.agents/skills/x-design-patterns-research/SKILL.md); this file owns only the
project layout and trigger workflow.

For section composition and catalogue work, follow [RETNING.md](RETNING.md). Compare the closest alternative and review the section with its neighbours.

## Trigger workflow

1. Run `python3 scripts/check.py` (or `make pending`). It lists `PENDING`
   (enabled in `sites.yml`, no pattern file) and `STALE` (>180 days) sites.
2. For each pending/stale site, capture screenshots first (`node scripts/screenshots/capture.mjs --slug <slug>` captures front + up to 4 nav-discovered subpages, rejects consent via Avvis, never Godta, writes `<slug>.manifest.json`) (`node scripts/screenshots/capture.mjs --slug <slug>` rejects consent via Avvis, never Godta), then read the local screenshots and fetch the URL and deconstruct structure:
   section flow, layout primitives, component anatomy, anti-patterns.
   Classify with the skill's locked taxonomy — never invent a value.
3. Write `content/patterns/<slug>.md` using the template below, including the Relasjoner section (image presentation, link anatomy, CTA placement).
4. Recompute pattern counts from all pattern files and update the counts
   between the markers in `content/recipe.md` (`COUNTS:START`/`COUNTS:END`).
   Promote patterns at ≥3 sightings (category standard) or ≥3 across
   categories (core principle). Keep contradictions as contradictions.
5. Run `python3 scripts/check.py && hugo --gc` and report what changed.

## Release loop

When principles, counts or candidates changed since the last release:

1. Run `make release` (bumps `data/latest.json`, freezes recipe/prinsipper/relations/sites.yml under `content/versjoner/vN/`, scaffolds `status.json`).
2. Edit `content/versjoner/vN/status.json`: set each principle to new/changed/unchanged/retired, list candidates with evidence and recommendation, write notes.
3. Verify the research release with `make check`. The version is published with the site.
4. Once the version is complete, summarize the changes and ask the user whether to update `..` for that version. After approval, follow [LOOP.md](LOOP.md), step 7. Ordinary research edits do not trigger this question.
5. Never edit a published version; new findings go in the next release.

## Pattern file template

```markdown
---
title: <Site name>
source_url: <url>
screenshot_desktop: /screenshots/<slug>-desktop.png
screenshot_mobile: /screenshots/<slug>-mobile.png
archetype: <PUBLIC_INFO|LOCAL_SERVICE|SAAS_PRODUCT|ECOMMERCE|EDITORIAL>
category: <locked category>
analysed_at: YYYY-MM-DD
confidence: high|medium|low
---

## Flyt
<slug > slug > … top-to-bottom>

## Primitiver
- <section> — layout, density (words/CTA count), spacing

## Anatomi
- <component> — icons, CTA count, note

## Anti-mønstre
- <what is deliberately avoided>

## Undersider (fra manifest)
- <subpage url + label: which patterns repeat or break vs front>

## Relasjoner
- <image presentation / link anatomy / CTA placement observed on this site>

## Uavklart
- <not observed: JS states, truncated fetch, inferred visuals>
```

## Rules

- Evidence only: never invent structure a fetch did not show. Text extraction
  is not a screenshot — mark inferred layout/spacing as inferred.
- One file per site, slug must match `sites.yml`.
- The recipe counts are derived, never hand-edited numbers without recounting
  from the pattern files.
