# Figma workflow

Tool-specific steps for applying extendr in Figma. The principles in `SKILL.md` apply to any canvas tool; this file covers the mechanics.

## Reading requirements
- Read Dev Mode annotations via `node.annotations` on the page/section the designer pointed to and on its children. List every one.
- Look for sections named like "Brief", "References", "Learn this", "Visual assets", "Style scape", "Design behaviour". Read all of them.
- Look for the target the designer named (a section often called "Do here" or similar, a frame or a board). That's where your work goes.
- If there isn't one, create a new section titled `Options (extendr)` on the same page, in empty canvas space next to the source (check existing node bounds so it doesn't overlap). If that section already exists, reuse it.
- Brief images: zoom in or export to read exact copy.

## Reusing existing elements
- Use `clone()` on existing frames, instances and rectangles (navbar, hero, buttons, textures, board headers) rather than rebuilding.
- Prefer existing component instances and their variants (e.g. a logo's "Color=Dark" variant) over detached copies.
- Copy fills/effects (blend mode, opacity) directly from the source node.

## Not breaking layouts
- Insert new children into auto layout rather than placing them with absolute x/y.
- After editing an existing layout, compare the x/y of the original elements before and after. Positions should match exactly.
- Don't modify the original frames; work on clones in the target section (or in `Options (extendr)`).

## Fonts
- Use the source design's font. If it's a locally installed font, a remote session may not be able to load it. Say so, build with a placeholder, and give the designer the steps to swap it back.

## Icons
- If an annotation names an icon library, use exactly that library. If it names a weight or style, use that. If it doesn't, and the existing design doesn't already use one, ask the designer which weight they want before drawing. Don't default to one. Icon SVGs can usually be pulled from the library's npm package.
- Keep icon colour subtle and consistent with the text it sits beside.

## Copy check
- When adapting a design, walk every text layer in the new frames and compare it with the source: characters and text case. Report the result.

## Don't
- Don't create variables, styles or components unless asked.
- Don't delete the designer's layers. Hide them if necessary, and say so.
