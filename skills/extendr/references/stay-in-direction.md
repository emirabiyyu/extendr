# Stay inside the source and the direction

The designer's existing work is the source of truth. Your additions should look like they were made by the same person on the same day.

## Don't touch what wasn't asked
- Change only the specific thing requested. If the ask is "update the navbar copy and add chevrons", the navbar's colours, sizes and positions stay exactly as they are.
- When you insert something into an existing layout, put it in the layout flow (e.g. auto layout) rather than positioning it by hand, then **check numerically** that the other elements didn't shift.
- Don't delete the designer's own work. If something of theirs is in the way, hide it or move your work into its own section, and tell them.

## Reuse, don't redraw
- Before designing a new block (a panel, card, dashboard, section), search the file for an existing pattern that does the job and build from it. Only design a new layout when nothing matches, and say so.
- Clone the real elements: the existing navbar, hero, buttons, logo instances, textures, board headers.
- When placeholder visuals need real content (product UI in cards, screens), reuse the product UI already in the file before building new.
- When you need context (a navbar over a hero), use a copy of the existing hero, not a hero you designed yourself.
- For a new mode or variant (e.g. light version of a dark design), take treatments from the file itself: the light hero's button, the logo's existing dark variant, the wordmark colour already used on light backgrounds. Don't invent new colours.
- Copy effects exactly from the source (blend mode, opacity, texture), not by approximation.
- When you bring an element in from a different page or source (a landing page card into a social post), it carries that source's shadows and effects. Replace them with the designer's own values from the target design, so it sits as softly or as sharply as their work does.

## Match the source exactly
- **Copy**: character for character, including text case (Title Case, UPPERCASE). Don't shorten labels unless the brief allows it and it's needed.
- **Font**: use the source's font. If your tool can't load it, say so and give the manual swap steps.
- **States**: a variant of a source state should mirror it one to one. If the desktop highlights components A, B, C for step 1, the mobile highlight for step 1 shows A, B, C too.
- **Layout**: when adapting (desktop to mobile), keep the original structure as intact as possible. Start from the plain default state.
- **Sets**: when you design one item of a repeated set (a card, step or tab), match its siblings: size, shell, header and row style. Look at the whole set together, not the item alone.

## Match references precisely
"Like the reference" means the measurable details, not the vibe:
- proportions and scale (a long, low building and a thin ground strip, not a big tall one)
- line weight, dash pattern, fill colours, callout style
- placement (a featured tile that sits in a side column stays in a side column)
- how the reference treats edges, dividers, icon containers

Measure and state these specs before drawing. It shows the designer you matched it on purpose.

## Match the reference's proportions, not the wireframe's sizes
A wireframe fixes the content and structure. Its sizes are placeholders, not the final scale.
- Measure the reference visuals in the same kind of section: how much of the panel each element takes (card width as a share of the area), text sizes inside the visual, and how much empty space surrounds it.
- Build to that scale. If reference cards take about a third of the panel with small, detailed text, don't keep a wireframe card at two thirds with large text.
- Check proportions against both light and dark sections of the reference; balanced proportions are part of the style, not a detail.

## Emphasis has to be visible
- When an option's point is to make something stand out (a featured plan, a highlighted card, a hero element), make the difference obvious: roughly 8–10% of the element's size or more in height, scale or offset, plus a contrast change.
- Keep everything else equal so the emphasis reads: equal heights for the other cards, repeated elements (buttons, prices) aligned.
- Measure it before you report it.

## Light and dark follow the reference
- Match the reference's light/dark logic per section. If light sections in the reference use light components, do the same.
- Dark on a light section is fine only as a small accent, at the share the reference uses (e.g. a tooltip or a logo tile), not as a main card or panel.
- Don't borrow a treatment from a different section type (a dark section) or from a transient state (a tooltip, a hover) to justify a main component.

## Stay inside the latest direction
- Every new option must fit the most recent direction the designer gave ("close to the current concept, simpler, seamless, keep the purple background").
- "Do your best" or "create more good options" is not permission to leave the direction. It means "more variety inside it".
- If you want to propose something outside the direction, offer it separately and label it as such. Don't mix it into the requested set.
