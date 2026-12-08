# Figma workflow

Tool-specific steps for applying extendr in Figma. The principles in `SKILL.md` apply to any canvas tool; this file covers the mechanics.

## Finding and reading sources
Follow the tiers in `read-the-brief.md` ("Find the sources first"). The Figma mechanics:

**Tier 1, metadata scan (one call per page, no screenshots).**
- `figma.root.children` for the page list (names only; don't load every page). Skip covers and `---` dividers. Note archive, trash, playground and WIP pages as archived: open them only if the lens needs history, and never clone from them.
- On the project's page, for each top-level node: type, name, size, and counts of image fills, text layers, words and annotations. `findAllWithCriteria({types:['TEXT']})` is fast; count annotations by walking `node.annotations` on the node and its children.
- If another page might belong to the project, scan it in a separate call (switch pages at most once per call).

**Tier 3, reading.**
- Dev Mode annotations: `node.annotations` on every source and its children, not only the target. That includes the pages you'll clone sections from. List every one.
- Screenshots at low scale first (`node.screenshot({scale: 0.2–0.4})`); zoom only to read exact copy (brief images) or to measure.
- For huge reference sections, list their children and screenshot a few representative ones.

**Tier 4, unclassified items.** A thumbnail each, and a search of their text layers for requirement language.

**Staying inside the budget.**
- Combine everything one page needs into one `use_figma` call (scan, text search, the screenshots that matter). Fan pages out in parallel calls.
- Search text before screenshotting: `findAllWithCriteria({types:['TEXT']})` filtered by the section's words (e.g. "FAQ", "frequently", "pricing", "plan") finds the same section on other pages and breakpoints.
- Long page screenshots (moodboard references): screenshot the whole image at a scale that makes it about 900 px tall to locate sections, then zoom only into the part you need.
- Skip groups the lens doesn't need (a "Products" group of app screenshots for a marketing-section task).

**Keyword list (living).** Match names fuzzily: case-insensitive, partial, tolerant of typos ("elemsnts", "asets"). Every entry comes from a real file; add new ones when a source was missed.
- Brief / instructions: brief, notes, requirements, scope, instructions, please, convert, work on, need to be designed, needs to be designed, to design, content, copy, sitemap
- Feedback: feedback, updated, update, revision, version, v2, changes
- Style / brand reference: style scape, stylescape, style guide, guideline, guidelines, brand, brand elements, brand direction, design language, design behaviour, design behavior, visual assets, learn this, references, reference, ref, assets, elements, current
- Moodboard / inspiration: moodboard, mood, inspiration, inspo, example, examples
- Target: do here, work here, please work on this, need to be designed
- Earlier rounds: option, options, concepts, variants, round
- Archived / rejected (learn from, never copy): archive, archived, trash, old, unused, rejected, deprecated, playground, wip, exploration, explorations
- Existing design (format and page names): 1:1, 4:5, 9:16, 16:9, desktop, mobile, tablet, homepage, landing, page, secondary pages, batch, nav bar and footer, dev ready

## Work canvas
- Look for the target the designer named (a section often called "Do here" or similar, a frame or a board). That's where your work goes.
- If there isn't one, build the work canvas from `working-in-options.md` on the same page:
  - One `figma.createSection()` named `Options (extendr)`, fill near black (e.g. #060606) or #454545, placed in empty space beside the source (check every top-level node's bounds so nothing overlaps). Reuse it for later rounds and grow it downwards; never add a second section unless asked.
  - Header: title (e.g. Inter Tight 56, white) at padding/72; subtitle (e.g. Inter 24, white at 60%) below it.
  - Each round is a row. Notes column on the left (about 640 px wide for 1080-wide frames): eyebrow (Inter Semi Bold 22, an accent colour, letter spacing 2), title (Inter Medium 44, white), bullets (Inter 24, white at 70%). Frames start 160 px to the right of the column.
  - Label (e.g. Inter Medium 24, white at 75%) 50 px above each frame.
  - Notes card (single-frame options; for multi-frame options the row's notes column replaces it): auto layout, vertical, white, radius 16, padding 56, gap 24, fixed to the frame's width; mono eyebrow, a title, hairline dividers, then CONCEPT / BUILT FROM / NOTES. Align the cards across the row, 80 px under the tallest frame.
  - About 300 px between rows. Resize the section to its content plus the padding.
  - Use fonts the file already has; check with `listAvailableFontsAsync` first.

## Reusing existing elements
- Use `clone()` on existing frames, instances and rectangles (navbar, hero, buttons, textures, board headers) rather than rebuilding.
- Prefer existing component instances and their variants (e.g. a logo's "Color=Dark" variant) over detached copies.
- Copy fills/effects (blend mode, opacity) directly from the source node.
- Annotations travel with clones. After cloning, walk `node.annotations` on the clones and their children, and treat what you find as requirements.
- Read `layoutMode` on the sections you'll edit before changing text. In `NONE` (absolute) layouts, longer text doesn't reflow; it overflows or overlaps, so set widths and positions yourself.
- Cloning from another page: read the `effects` on the designer's own nodes in the target design (e.g. their icon circles, pills, cards) and apply those values to the clone, scaled to its size. Don't keep the source page's shadows or glows.

## Placeholder photos
- If a design needs a photo the tool can't add, reuse a photo from the designer's existing work as a placeholder.
- Name the layer so it says so ("Photo (placeholder)") and list it under ASSETS in the option's notes and in the handover report.
- Offer image generation only if it costs nothing, or after the designer agrees (it may use paid credits).

## Not breaking layouts
- Insert new children into auto layout rather than placing them with absolute x/y.
- After editing an existing layout, compare the x/y of the original elements before and after. Positions should match exactly.
- Don't modify the original frames; work on clones in the target section (or in the `Options (extendr)` section).

## Fonts
- Use the source design's font. If it's a locally installed font, a remote session may not be able to load it. Say so, build with a placeholder, and give the designer the steps to swap it back.
- Before editing any text, load every font it uses. If one fails, don't edit that text (the script stops mid-way). Reuse it by cloning an existing node that already holds the exact text, or build with a placeholder font, and say which text needs the swap.

## Icons
- Never draw icons yourself. Icons come from a source the designer chose: the icons already in the design, or the library an annotation names. If there is neither, ask which icon library (and weight) to use in the readback's questions, and don't place any icon until the designer confirms.
- If an annotation names an icon library, use exactly that library. If it names a weight or style, use that. If it doesn't, and the existing design doesn't already use one, ask the designer which weight they want before drawing. Don't default to one. Icon SVGs can usually be pulled from the library's npm package.
- Once a library is named, it covers every icon in your work: no typed characters (flags, arrows, emoji) used as icons, and icons from other libraries inside your clones are replaced with the named library's, without asking. List any the library can't supply.
- Keep icon colour subtle and consistent with the text it sits beside.

## Copy check
- When adapting a design, walk every text layer in the new frames and compare it with the source: characters and text case. Report the result.
- With a long brief, check by script: loop over the brief's strings, find each one in every option, and confirm it is visible (not inside a hidden layer). Report what's missing.

## Failed scripts
- A script that errors rolls back entirely, including changes it made before the error. Assume nothing from it was applied, and re-check every intended change after the retry.

## Don't
- Don't create variables, styles or components unless asked.
- Don't delete the designer's layers. Hide them if necessary, and say so.
