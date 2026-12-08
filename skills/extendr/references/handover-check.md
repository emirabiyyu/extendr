# Handover check

Run this before every handover: a first round of options, a revision, or a single fix. Most corrections designers give are things this list would have caught. Answer each line honestly. If one fails, fix it, or report it as a deviation in the handover report.

## The check

**Requirements**
- [ ] The readback had a source map; nothing on the project's pages was skipped unread, and anything unclassified was asked about.
- [ ] Every lens question was answered from the sources, and each option says which source it follows (named references from the brief first).
- [ ] I went through every item on the brief readback (see `read-the-brief.md`), including each brief note and annotation, and each one is met or reported.
- [ ] I followed every tool or library an annotation names (icon set, font), in the weight or style the designer chose (asked, not assumed).
- [ ] Every icon comes from the design's own icons or a library the designer named or confirmed. None is drawn by me, none is a typed character, and no other library's icons are left in my clones.
- [ ] If a new requirements source arrived during the session, earlier options were compared with it and anything that no longer matches is fixed or reported.
- [ ] For a complex task flow (several screens or states, branching, a multi-step tool, interaction logic), the designer confirmed my text plan before I designed, and I built that plan (`task-flow.md`).
- [ ] I read the annotations on every element I cloned (annotations travel with clones). Each one is met, or the report says why an option departs from it.

**Existing design untouched**
- [ ] Existing elements weren't restyled: colours, sizes, fonts and effects are the same as before.
- [ ] I checked positions numerically where I touched an existing layout, and nothing moved.
- [ ] I didn't delete any of the designer's layers. Anything I hid is listed in the report.
- [ ] Context (navbar, hero, page) uses copies of the designer's existing designs, not versions I drew.

**Clones cleaned**
- [ ] Every clone fits its new content: no logos or names left from the old context, no carousel dots or indicators that no longer match, button labels match the brief, and leftover cards and buttons are hidden (and listed).
- [ ] Text I changed still fits: no overflow or overlap (text in absolutely positioned layouts doesn't reflow), and headlines break well (no single word alone on a line, no more lines than the source needs).
- [ ] No visual leftover I found is handed over unfixed (an empty panel, a stray shape). Fix it in this pass; reporting it isn't enough.
- [ ] Placeholders look like placeholders. Real copy from another customer or context isn't used as a silent stand-in; a stand-in is labelled on the canvas, not only in the report.

**Nothing unrequested**
- [ ] The number of options is exactly what was asked for (or the default 3–4 if no number was given).
- [ ] No copy, subtitles, headlines or details beyond the source (formats, numbers, features).
- [ ] No neighbouring page sections added for context.
- [ ] On a page or multi-section option, every section maps to a brief item; anything else is labelled as an addition, on the canvas and in the report.
- [ ] No new interaction patterns (accordions, tabs, carousels).
- [ ] No tokens, variables, styles or components created.

**Matches the source**
- [ ] I compared copy character by character with the source, including text case.
- [ ] The font is the source's font, or I've flagged that it couldn't load and given the swap steps.
- [ ] Reference details match by measurement (proportions, line weight, spacing, placement), not just feel.
- [ ] Element sizes match the reference's scale (share of the panel, text sizes, whitespace), not the wireframe's placeholder sizes.
- [ ] Light/dark follows the reference for this kind of section; any dark element on a light section is a small accent at the reference's share.
- [ ] Every option stays inside the latest direction the designer gave.
- [ ] Each new block names its source item in the file, or says "new layout" (I searched the file first).
- [ ] An item I designed in a repeated set matches its siblings (size, shell, header, row style); I screenshotted the whole set together.
- [ ] No center dot "·" in anything I wrote: canvas copy, labels, layer and frame names, notes, the report.

**Claims are measured**
- [ ] Every visual claim was measured in the file, and the number is in the report: emphasis (lifted, larger, highlighted), proportions, alignment, layout ("alternating", "centred"), "matches". This covers everything I write: the report, notes cards on the canvas and frame names.
- [ ] Emphasis is clearly visible: the emphasised element differs by roughly 8–10% of its size or more (e.g. a featured card at least ~40px taller on each side of a ~420px card).
- [ ] Repeated elements line up across options and cards (buttons, prices, badges), checked by position.
- [ ] If something couldn't be measured, I describe what I did instead of claiming the result.

**Placement**
- [ ] The work sits where the designer pointed. If they didn't name a place: everything is in one "Options (extendr)" section, with a header, one row per round, a notes column, a label above each frame, a notes card per option and even spacing (`working-in-options.md`). No extra sections unless the designer asked.
- [ ] It's on copies and doesn't cover their frames.

## The handover report

End every handover with this format. Keep each line short.

```
Done: <what was made, and where (section/board name)>

| Option | What it is | What makes it different |
|---|---|---|
| A | ... | ... |
| B | ... | ... |

Recommendation: <option + one-sentence reason> (only if you have one)

Brief check: <each requirement or note → met / how>
Deviations: <anything that departs from the brief or source, and why> (or "none")
Open questions: <ambiguous readings you chose, conflicting sources, pre-launch checks> (or "none")
```

Report deviations honestly. "Matches", "lifted", "balanced" and "aligned" are only true if you measured them.
