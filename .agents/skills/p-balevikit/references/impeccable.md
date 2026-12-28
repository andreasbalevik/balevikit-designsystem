# Impeccable for Balevikit websites

Use the installed Impeccable Shape and Critique references when available. The Balevikit theme's design and writing guidance defines the visual and implementation constraints for these projects.

## Shape before building

Answer these questions in the project brief. Start with the source evidence and label material inferences. Keep answers short.

- **Purpose and people.** Who arrives here, in what situation, and what problem are they trying to solve?
- **Outcome.** What must visitors understand first? What is the primary decision or action, and how can we tell if the page supports it?
- **Specificity and proof.** What is distinctive about this business? Which existing facts, products, photos or other evidence show it?
- **Content and states.** What real content, languages and assets must the page carry? Which variations affect the design, such as a long translated label, an unavailable booking option or a product with no usable image?
- **Direction and constraints.** What should visitors see first on each page, including when they arrive directly? What remains unknown?

Choose the direction from visitor decisions and the material you have. If composition is unclear, sketch the first screen and section sequence before committing to the layout. Use these questions inside the one-URL workflow. Use the full interactive Shape command when the user requests a collaborative design decision.

## Natural flow

Use these questions to review the whole journey. Record the evidence and explain any inapplicable checks. Fix problems and repeat the review.

1. **Orientation.** Do the first screen and menu make the main offer easy to find?
2. **Next step.** Does each action help the visitor move forward? Follow the link, including any handoff to an external service. Check the exact destination and what the label promises.
3. **Evidence.** Can a visitor see the deciding facts, relevant image and action together? Check the mobile reading order.
4. **Comparison.** Can visitors compare alternatives in the same order without losing a meaningful difference to an image crop?
5. **Page structure.** Do shortcuts save effort? Remove intermediate pages that repeat the same choices.
6. **Consistency.** Are facts consistent across headings, cards, details and languages? Keep useful repetition. Trace conflicts to their sources and report unresolved claims.
7. **Composition.** Read the full page at a glance. Where do repeated cards, similar headings or equally weighted bands hide a change of purpose? Try a different grouping, image scale or supporting colour. Keep the change only if it clarifies the next decision.

Editorial lift uses the same pass. Replace a dry source line with a scannable headline and the concrete proof the inventory supports. "A lovely location" stays unsupported until the source gives a distance, a neighbour or a view. "Check-in 15:00" stays a fact; it moves next to booking, not ahead of the reason to stay. Cards show `badge` or `price` when the source has a status or a price. Hero `highlights` and fact cards use verified trust points. A closing band offers a second path, phone or email, when that contact is verified.

## Critique after building

Use Impeccable's Critique playbook for the rendered draft when available and compatible with the run's authorization and tools. In a single-agent or constrained workflow, apply its rubric as a browser review and label it as such. Record which routes and widths you actually reviewed and any unavailable checks.

Look at screenshots above the fold and after scrolling. Before looking at detector results, walk a realistic visitor journey and judge:

- **Specificity and composition.** Does the first screen communicate this customer's offer? Does it have a clear focal point? Check how images, spacing, typography and colour guide attention, including changes between sections.
- **Hierarchy and effort.** Can visitors find the next step? Read headings and actions in order. Look for competing actions, ambiguous labels, repetitive information and overloaded menus. Check long translated labels near the breakpoint.
- **Image quality.** Compare the current resource and crop with the original and the rendered dimensions. Check the subject, sharpness and aspect ratio at each relevant width. Use the `assets.py` report for pixel size, orientation and low-resolution flags.
- **Usability and accessibility.** Try navigation, keyboard focus, language switching and the relevant intact flows. Review contrast on actual backgrounds, including `strong` and `dark` bands. Check responsive behaviour. Avoid submitting real forms or initiating transactions.

When available, run the detector on representative built HTML and use its findings as additional evidence. A detector cannot assess the visual story. For each significant issue, record the route, viewport, visible evidence, effect on the visitor and fix. Reopen the affected pages after fixes and record the outcome. Keep a compact critique in the delivery record.

### Automatic review before delivery

The agent owns the whole loop. Use the Impeccable rubric as a routine review within p-balevikit. Do not start an interactive critique or request preference votes for reversible decisions. When alternatives could change the design, compare them against the same visitor task and use the stronger treatment. Use the installed Impeccable playbook if explicitly requested and permitted.

1. Read the site as a visitor in a hurry. Read only the headings, actions and image subjects first. Then read all copy against the inventory. Name the question each section answers. Run the [seven flow checks](#natural-flow). Move evidence to the subject it describes, remove unhelpful repetition, shorten labels, demote archive material and remove unsupported claims. Check the handoff from each page to its next destination.
2. Inspect the entire rendered journey in screenshots at phone, intermediate and desktop widths. Scroll until lazy images are loaded. Open galleries, step through the slides and verify fullscreen images before measuring. Wait for responsive images to finish loading at each width. Include transitions, navigation, end of page and footer. Check tablet widths where columns change. Check long headings, widows, competing focal points, uneven rows, empty space, baseline alignment, changes in alignment without separation, adjacent surfaces that merge unrelated content, a page that only alternates white and grey, and actions detached from their subject. On phones check whether a portrait introduces its speaker and whether an image delays the first decision.
3. Run `measurePage(document, innerWidth)` from `scripts/measure.js` on each reviewed page and width after scrolling. The function returns `observations`, `warnings` and `surfaces` (`tone`, `surface`, `bg`, `fg`). Shared surfaces and repeated action targets are observations. Assess whether grouping helps comparison and whether a repeated link advances the task. Record actual problems in `open`. Inspect warnings in context and fix material issues or record a justified exception. Use theme defaults for recurring defects, customer content for wording and sequence, and exampleSite to demonstrate shared fixes. Within a customer-only assignment keep changes local and report needed shared improvements. The browser call is the check for a rendered draft. `node <skill-dir>/scripts/measure.js --self-test` and `node <skill-dir>/scripts/measure.js <fixture.html>` exercise the same warnings on fixture HTML.
4. Rebuild after changes. Revisit the whole affected journey, including adjacent sections and all affected widths. Try keyboard navigation and a realistic next action. Check that improving the phone has not hurt desktop or vice versa. Repeat until no material issues remain. If a check is blocked or a material issue remains, name it and withhold presentation-ready status.
5. One polish pass after the scripts are clean: rhythm, crop, proximity and any flow check that was weak. Rebuild and rerun the checks that pass could affect.

Run `python3 <skill-dir>/scripts/review.py <public-dir> --plan` to print a review template for the build. Save your completed JSON outside public. Set `archetype` to the applicable list from `BRIEF.md` or `[]` when none fits. For each listed route provide browser measurements in views, concrete editorial and visual observations and any findings still open. Use a short reason under exceptions for any measured warning you have confirmed is intentional. Cover all routes on small sites. For large sites the plan includes every declared journey step and samples each distinct path group. Add any missing page types, languages, high-value journeys and edge cases. Never reuse old evidence after a changed build. Finish with `python3 <skill-dir>/scripts/review.py <public-dir> --check <review.json>`. The checker verifies coverage and consistency of the recorded evidence. Only the visual and editorial review can judge quality.

### Journey evidence

Put one fenced JSON block in BRIEF.md. Name each task and language separately. Use unique names and ordered local paths from the build. Keep anchors and queries in the steps. A single-page task may use one path.

```journeys
{
  "Request a quote for model A (English)": ["/en/", "/en/products/", "/en/products/a/", "/en/contact/a/"],
  "General contact (English)": ["/en/", "/en/contact/"]
}
```

Both commands read BRIEF.md beside the public directory. For a temporary build pass `--brief /path/to/BRIEF.md` to both. Older briefs without this block keep the ordinary page sample.

For each journey record what happened when following the links in `followed`, what remained visible on direct entry to the detail and action pages in `direct`, and what reached the final action in `outcome`. Inspect the prepared email subject, phone target or external handoff without submitting or calling. Check anchors and query state in the browser. Keep unresolved problems in the affected page's `open` list. The checker verifies the ordered paths, page coverage and presence of notes. It cannot confirm the browser interactions.
