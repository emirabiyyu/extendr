# Tool mechanics: any tool

The workflow above is the same in every design tool. What changes is how each step is done. This part describes the abilities the workflow needs, so you can follow it in a tool this file doesn't name. If a later part covers the tool you're in, use that part for the details and this one for anything it leaves out.

## Before you start
Find out which tool you're in and which of the abilities below you have. Don't assume an ability you haven't checked. In the brief readback, add one line: `Tool: <name> · Can't do here: <abilities missing, or "none">`.

## The abilities

| Ability | What the workflow uses it for | If the tool can't do it |
|---|---|---|
| **List what's on a page** (items, names, sizes, pages in the file) | Finding sources cheaply before reading them | Ask the designer to point to the brief, references and existing designs, and say so in the readback |
| **Read text and notes** (text layers, annotations, comments, sticky notes) | Reading every requirement, including the ones in notes | Ask the designer to paste the notes into the chat. Never assume there are none |
| **See the canvas** (screenshot or rendered view) | Reading references and brief images, checking your own work | Work from structure and text only, and tell the designer you couldn't check the result visually |
| **Copy an existing element** (duplicate, clone, instance) | Building options from the designer's real elements instead of redrawing them | Rebuild using the exact values read from the source (font, size, colour, spacing, effects), and list it as a rebuild in the report |
| **Create a work area** (section, board, frame, artboard) | The "Options (extendr)" work area, kept apart from the designer's frames | Place options in clearly empty space beside the source, label each one, and say where they are |
| **Read exact values** (position, size, colour, font, effects) | Matching the source and measuring every claim in the report | Don't claim "matches", "aligned" or "lifted". Describe what you did and ask the designer to check |
| **Edit without moving things** (auto layout or constraints, exact positions) | Adding to a layout without shifting existing elements | Make the smallest change possible, then compare positions before and after |

## Rules that hold in every tool
- The designer's original frames are never edited. Work on copies.
- Nothing is deleted. If something has to go, hide it and say so.
- No tokens, variables, styles or components unless the designer asks, whatever the tool calls them.
- Use the fonts, colours and assets already in the file. If a font won't load, say so and explain how to swap it back.
- If the tool's own AI features (image generation, auto-layout suggestions) may cost credits or change the design on their own, ask first.
- If an ability is missing, say it once in the readback and once in the handover report. Don't silently produce a weaker result.
