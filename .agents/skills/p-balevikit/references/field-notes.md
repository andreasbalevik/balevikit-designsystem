# Field notes

Use these checks when the project has the corresponding pattern.

| Observation | Prevention and check |
| --- | --- |
| A broad inventory produced repetitive home pages. | Keep a coverage ledger distinct from the page brief. Identify the visitor’s decisions first; combine relevant archetypes. Trace a visitor task through the headline, first two sections and action. Move material that adds no new value at that point. |
| A homepage stacked the same cards, fact lines and menu links on every level. | Avoid pages that add no value; repeat critical facts where useful. Core facts stay with the photo. `snarveier` does not repeat the menu. |
| Card crops mixed portrait and landscape, or every page used the same hero. | `assets.py` reports orientation and hero candidates. One crop per card row. Choose the opening for each task. Repeat a variant when it still works. |
| A page alternated white and grey and still passed measurement. | Plan `tone` and `surface` for each section. Inspect the rendered rhythm and contrast; no fixed surface count determines quality. |
| A header looked acceptable at one width and wrapped at another. | Check close to the breakpoint, including longer translated labels. Remove unhelpful repetition and shorten actions before changing shared behaviour. |
| A thumbnail passed the migration check and looked soft at full width. | Compare the original image with the browser's displayed width, pixel density and selected candidate. Review the actual crop. |
| Wide assets in a tall carousel left large empty areas. A hero crop sometimes hid the subject. | Inspect the rendered composition at mobile and desktop widths. Choose an appropriate aspect ratio and keep an uncropped view available where useful. |
| Source links have spaces, translated aliases or query parameters. | Encode URL paths for fetching. Verify built aliases and language prefixes, and record query-based redirects for the host. Verify real targets rather than relying on assumed Hugo behaviour. |
| A shared telephone field joined multiple numbers into an invalid link. | Keep one number per `tel:` link and inspect the rendered destination. Preserve alternate numbers on the contact page. |
| The source is reachable in one environment but certificate validation fails in another. | Check the environment's trust configuration or use an authorized browser or execution environment with valid certificate verification. |
