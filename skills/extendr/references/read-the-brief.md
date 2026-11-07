# Read the brief

The brief is the full set of requirements, and it's usually spread across several places. Designers put the deciding detail wherever it occurs to them, often in an annotation rather than the main brief text.

## Where requirements hide
- **Annotations and comments** on the section, frame or element. These are often the most specific ("use icons from this library", "these look like buttons and the font is too large for a badge", "the client doesn't like this style").
- **Brief notes.** A brief often has bullet content plus notes underneath ("link columns: keep dropdown order, shorten labels only if needed"). The notes are requirements too.
- **Brief images.** Screenshots or exported frames that contain the exact copy to use.
- **References.** Linked sites, screenshots, moodboards, style scapes, "visual assets / learn this" sections, brand guidelines, "design behaviour" pages.
- **Coloured lines or markers** that tie a reference to an option ("red line = option 1").
- **The existing design.** It defines the style, components and copy you must stay consistent with.

## How to read
1. Read every annotation on the page or section the designer pointed to. Don't stop at the first relevant one.
2. Read the brief text and every note under it.
3. Open each reference and note the specific things it shows: layout, spacing, opacity, line weight, colours, proportions, icon style, where things sit.
4. If a reference is a live website, reading its CSS/HTML gives exact values (spacing, opacity, radius, shadows) instead of guesses.
5. List it all back to the designer as a brief readback before starting (format below).

## The brief readback
Post this before designing. Every line says where it came from, so a missed source is easy to spot. Keep going after posting it, unless there are open questions (a choice only the designer can make) or an ambiguity would change the whole approach. In that case, wait for the answer first.

```
Brief readback

Task: <what I'm making, how many options>
Work goes in: <the section/frame/board the designer named, or the "Options (extendr)" section if they didn't>

Requirements:
- <requirement> (<source: annotation on X / brief note / brief image / Reference N / existing design>)
- ...

Ambiguities:
- <the two possible readings> → I'm going with <reading>, because <reason>. Say if you meant the other.

Questions (I'll wait for these):
- <a choice only the designer can make, e.g. which weight from the named icon library>

Sources read: <list of annotations, brief parts and references I opened>
```

Example:
```
Brief readback

Task: navbar mega menu, 4 options
Work goes in: "Do here"

Requirements:
- Icons: library X (annotation on navbar section)
- Content exactly as in the brief image; no subtitles (brief image)
- Icons on group titles only (Reference 1)
- Featured tile in a side column (References 2 and 3)
- Link columns: dropdown order; shorten labels only if needed (brief note)
- Navbar: existing design, change only copy and add chevrons (brief)

Ambiguities:
- "Brand block on the right" could mean the right-hand reference or placing the block on the right → I'm going with the reference, because the red line points to it. Say if you meant the other.

Questions (I'll wait for these):
- Library X comes in several weights (Thin, Light, Regular, Bold…). Which one do you want?

Sources read: 3 annotations on the navbar section, brief text + 2 notes, brief image, References 1–3, existing hero navbar
```

The readback becomes the checklist for the handover check (`handover-check.md`).

## When something is ambiguous
- If two readings are possible, pick the one that best fits the brief, **say which reading you chose**, and offer the alternative.
- If a reference detail is unclear, look at the reference again before building. One designer's "the bottom seems to continue" meant "bleeds off the frame edge", not "connects across posts". Re-checking would have caught it.
- If two sources disagree (e.g. a label differs between the brief and an existing menu), flag it and ask which one wins.
- If the file already holds a designed version of the section you were asked to design from a wireframe, treat it as the visual reference, and ask which one is current (the wireframe's content or the designed version).
- If an annotation names a library but not the variant (an icon library with several weights or styles, a font family with several cuts), don't pick one yourself. Ask the designer which one they chose, unless the annotation or the existing design already shows it.
