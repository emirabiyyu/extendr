# Handover check

Run this before every handover: a first round of options, a revision, or a single fix. Most corrections designers give are things this list would have caught. Answer each line honestly. If one fails, fix it, or report it as a deviation in the handover report.

## The check

**Requirements**
- [ ] The readback had a source map; nothing on the project's pages was skipped unread, and anything unclassified was asked about.
- [ ] Every lens question was answered from the sources, and each option says which source it follows (named references from the brief first).
- [ ] I went through every item on the brief readback (see `read-the-brief.md`), including each brief note and annotation, and each one is met or reported.
- [ ] I followed every tool or library an annotation names (icon set, font), in the weight or style the designer chose (asked, not assumed).

**Existing design untouched**
- [ ] Existing elements weren't restyled: colours, sizes, fonts and effects are the same as before.
- [ ] I checked positions numerically where I touched an existing layout, and nothing moved.
- [ ] I didn't delete any of the designer's layers. Anything I hid is listed in the report.
- [ ] Context (navbar, hero, page) uses copies of the designer's existing designs, not versions I drew.

**Nothing unrequested**
- [ ] The number of options is exactly what was asked for (or the default 3–4 if no number was given).
- [ ] No copy, subtitles, headlines or details beyond the source (formats, numbers, features).
- [ ] No neighbouring page sections added for context.
- [ ] No new interaction patterns (accordions, tabs, carousels).
- [ ] No tokens, variables, styles or components created.

**Matches the source**
- [ ] I compared copy character by character with the source, including text case.
- [ ] The font is the source's font, or I've flagged that it couldn't load and given the swap steps.
- [ ] Reference details match by measurement (proportions, line weight, spacing, placement), not just feel.
- [ ] Element sizes match the reference's scale (share of the panel, text sizes, whitespace), not the wireframe's placeholder sizes.
- [ ] Light/dark follows the reference for this kind of section; any dark element on a light section is a small accent at the reference's share.
- [ ] Every option stays inside the latest direction the designer gave.

**Claims are measured**
- [ ] Every visual claim in my report was measured in the file, and the number is in the report: emphasis (lifted, larger, highlighted), proportions, alignment, "matches".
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
