# Existing Balevikit sites

Read the site instructions, brief, local design decisions and installed theme guides first. Identify the active theme and how it is pinned. Never switch a submodule to a snapshot or migrate a different theme implicitly.

## Choose the requested scope

- **Sjekk nettsiden mot temaet** means a read-only audit against installed rules. Use a requested target for an upgrade assessment. Work in temporary copies, report deviations by page and stop before edits.
- **Oppgrader temaet** includes the snapshot, instructions and required compatibility changes only. Report optional design and editorial opportunities separately.
- **Oppgrader og tilpass nettsiden** also applies relevant design and writing changes to affected pages and languages. Preserve approved facts, prices, promises, identity and integrations. Resolve conflicts with the user before changing an agreed choice.

## Compare before changing the site

For a committed snapshot, run the following with a fresh temporary path outside the site. Use the verified theme checkout from [setup](designsystemet.md). Default HEAD is local. If asked for the latest upstream version, verify the upstream revision first. Set BALEVIKIT_REVISION to the resolved target commit when specified.

```sh
sh <skill-dir>/scripts/compare-theme.sh <site> <new-comparison-directory>
```

Read both revision files. Inspect local.diff for edits inside the installed theme and theme.diff for upstream changes. Compare the guides, changelog, components and styles even when the log is incomplete. Check the source repository's exampleSite dependency changes separately against the site's lockfile. Inspect site-level layout overrides, CSS, configuration and actual component calls. Map changed rules to affected pages, including existing text. If already current, skip replacement and still perform any requested review.

For a submodule compare its pinned commits and working tree directly. For a missing or preview baseline, report uncertainty, compare installed files directly and establish provenance before replacement. Never treat an export error as an empty diff.

## Verify and deliver

Capture the current result and test the candidate in a separate site copy. Retain a recoverable copy of the original snapshot, marker and affected site files. Use the complete target export so removed files disappear. Preserve local changes and resolve overlaps explicitly. Add the [site instructions](../scripts/site-agents.md) to the project root if absent, or merge the reference without replacing existing rules. Copy target-revision to .balevikit-theme-revision only with the matching snapshot.

Build into an empty directory and run the target revision's exampleSite/tests/check.py against it when available. Compare routes, changed pages and key tasks before and after. Check narrow and wide layouts, keyboard, images, contrast and integrations without transactions. For adaptation, apply the target guides and the visual review in step 4 of the skill. Report blocked checks. Apply verified changes only within the requested scope, checking for intervening edits, then rebuild and verify the final site.

Report old and new revisions, affected pages, inherited effects, local edits, exceptions, pending decisions, verification and rollback location. Never claim a deployment from a local build.
