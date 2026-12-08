# Read the brief

The brief is the full set of requirements, and it's usually spread across several places. Designers put the deciding detail wherever it occurs to them: an annotation, a note under a screenshot, a section called something that has nothing to do with its content. So first find every source, then read them.

## Find the sources first

### Scope
- Start from the page or section the designer pointed to.
- List every page in the file. Skip pages that aren't project work: covers and dividers (pages named like `---`). Archive, trash, playground and WIP pages aren't skipped outright; they're archived (see the role below): read to learn, never copied from.
- Read the file type from the page names. The page list comes with the first scan, so this costs nothing:

  | Page names look like | File type | What to do |
  |---|---|---|
  | Brands or clients | One project per page | Stay on the current page; don't open the others |
  | Stages or roles (Brief, Moodboard, Wireframe, Design, High Fidelity) | One project across pages | Scan the pages the task needs, through the task lens |
  | A project name repeated on several pages | Mixed | Open only the pages with the matching name |
  | Site pages (Homepage, Pricing, About, Nav Bar and Footer, often in groups or batches) | One website, one page per site page | The whole file is one project. Scan the pages the task needs: sister pages built on the same template, the current nav and footer, and the homepage for shared sections |

- Include another page only if it clearly belongs to the same project: it shares the project or brand name, it sits in the same divider group, or its content names the project. If you're not sure, ask; never pull in another project's page.
- Decide the file type once per file and record it with the source map, so later sessions skip the decision.
- **Empty target page:** if the page you were pointed to has no nodes, its sources are its sister pages. Find the one built on the same template and build from its sections; take any section it lacks from wherever it already exists (often the homepage).
- Ask once whether anything lives outside the file (a chat, an email, a doc). Briefs sometimes never reach the canvas.
- A long copy doc (a PDF of the whole site's copy) holds two parts for one page: the **template** (which sections, in what order) and the **page's own copy** (word for word). Find both; together they are the build contract.

### The source roles
Classify everything you find into one of these roles. Names in real files are informal, misspelled or meaningless ("Current brand elemsnts", "This is when the side tab is play", "Frame 2147258177"), so a role is decided by several signals, not the name alone.

| Role | What it is | Typical names |
|---|---|---|
| **Brief / instructions** | What to make, content, rules | "… Brief", "Please convert this to mobile", "Please work on this", "… need(s) to be designed" |
| **Feedback** | Comments on earlier work; the latest one overrides older direction | "Feedback …", "Updated version …", "Revision …" |
| **Style / brand reference** | The look to follow | "Style scape", "Stylescape", "Style guide", "Design behaviour", "Visual assets (learn this)", "Brand elements", "Brand direction", "Design language", "References" |
| **Moodboard / inspiration** | Other brands or examples to learn from, never to copy content from | "Moodboard", "Inspiration", "Example", "Current example" |
| **Existing design (the source)** | The designer's work you extend | Page or format names ("Homepage", "Security page - 30 Oct", "1:1", "4:5", "Desktop") |
| **Wireframe** | Content and structure for a section still to be designed | Grey boxes, placeholder text; often sits inside the target |
| **Target** | Where your work goes | "Do here", "Do here - <part>", "Please work on this", "… need(s) to be designed" |
| **Earlier rounds** | Options made before (by you or anyone). History of the direction and the pick, not a source to copy | "Option A …", "… Options", "Options (extendr)" |
| **Archived / rejected** | Old designs, rejected options, explorations. Read only when history helps (what was tried or rejected, so options don't repeat it); never clone design from here. A section found only here counts as rejected unless the designer says otherwise | "Archive", "Trash", "Old", "Unused", "Rejected", "Playground", "WIP", "Exploration"; pages grouped after the last divider |
| **Loose assets** | Photos, logos and icons at the top level | Photo file names, "image 103", logo files |
| **Unclassified** | Anything the signals can't place | Anything |

### Signals
- **Names:** fuzzy keyword match, tolerant of typos and missing words (keyword list in `figma-workflow.md`).
- **Content:** mostly images with little text = moodboard or reference; long text, bullets, "client", "goal", "audience", "deliverables", "must", "don't" = brief; grey boxes and placeholder text = wireframe; another brand's name or logo = reference only.
- **Structure:** sections named by format (1:1, 4:5, Desktop) = existing designs; very large sections of full pages = references; a section of labelled options = earlier rounds; an empty or near-empty section = target.
- **Markers:** annotations (on any section, not only the target: briefs and references carry them too), arrows, connector lines, coloured lines tying references to options.
- **Recency:** dates and versions in names ("30 Oct", "13-10-26", "Version 2", "Updated"). The newest one is the current direction.
- **Relationships:** nearness to the target, the same name prefix or date as a known source, text elsewhere that points to it ("see Reference 1").

A brief can be almost all image: one brief section had a single word of text but five annotations and brief images. Don't rule a section out because it has little text.

### Start with a task lens
Before scanning, write the 3–5 questions this task needs the sources to answer, then read every source only for those answers. You answer them yourself from the file; the designer is asked only what the file can't answer (usually 0–2 questions).

Example, for "3 layout options for this FAQ section":
1. How do the references and competitors lay out this section?
2. What's the page's style (type, colours, containers)?
3. What's the content, and does anything nearby affect it?
4. How does it behave on other breakpoints?

A source that answers none of the questions gets a glance at most (a product dashboard says nothing about FAQ layouts).

### Work in tiers
Spend effort only where it's needed. Budget about 5 reading calls for a single-section task; a larger task can take more, but every call should answer a lens question.
1. **Metadata scan** (one pass, no screenshots): pages, top-level items, names, sizes, and counts of images, words and annotations.
2. **Classify** from names, structure and counts.
3. **Read the likely sources:** the brief (including brief images), the references, the target, every annotation. Low resolution first; zoom only to read exact copy or measure details.
4. **Unclassified only:** a thumbnail glance and a text search (below).
5. **Ask** about whatever is still unclear, in the readback.

Stop when every lens question is answered. Search text instead of taking screenshots where you can; for very large or very long references, take one low-resolution view to locate the relevant part, then zoom only there. Do everything a page needs in one call. Don't re-read anything in the same session.

### Extract what each source says about the task
Finding a source isn't using it. After reading, for every source write one line: what it says about this task. "Nothing relevant" is a valid answer, but only after checking.
- **Follow links between sources.** Names in the brief (sites, brands, "like X", "inspired by") point to items in the moodboard and references; those named items weigh more than the rest.
- **For a single-section task, find that section everywhere:** in every reference and competitor, and in the project's other pages and breakpoints. If no reference has that section, say so and use their closest patterns (cards, panels, emphasis) instead.
- **Note what nearby content means for the task** (e.g. a features table under a pricing section means the plan cards don't need feature lists).

### When nothing matches
Keywords decide what you read first, never what you skip. Nothing on the project's pages is silently ignored.
1. Glance at everything: one low-resolution view of the whole page, plus a thumbnail of each unclassified item.
2. Read all text, whatever the item is called. Search for requirement language ("must", "should", "don't", "please", "client", "use", "like this", "note", "make sure") and for words that point at other items.
3. Follow relationships, not labels: nearness, arrows and lines, shared prefixes or dates, mentions in other text.
4. Look at what the existing designs use: their components, styles, variables and fonts point to the real style source.
5. Report what's left. Put it under "Unclassified" in the readback with what you think it is, and ask in one line.

### Learn from every project
- When the designer points to a source the scan missed, or corrects a role you gave something, note the name or pattern and the signal that failed, so the keyword list and signals can be improved.
- Record the project's **source map** (role → item) in the session notes. The next session on the same project starts from that map and only checks what's new.

## Where requirements hide
- **Annotations and comments** on any section, frame or element. These are often the most specific ("use icons from this library", "these look like buttons and the font is too large for a badge", "the client doesn't like this style"). Some tools can't read comments; if requirements might be in comments, ask the designer to paste them.
- **Brief notes.** A brief often has bullet content plus notes underneath ("link columns: keep dropdown order, shorten labels only if needed"). The notes are requirements too.
- **Brief images.** Screenshots or exported frames that contain the exact copy to use.
- **References.** Linked sites, screenshots, moodboards, style scapes, "visual assets / learn this" sections, brand guidelines, "design behaviour" pages.
- **Coloured lines or markers** that tie a reference to an option ("red line = option 1").
- **The existing design.** It defines the style, components and copy you must stay consistent with.
- **Outside the file.** A chat, an email or a doc. Call transcripts and voice notes (.srt, .txt) count as brief sources too, and often hold requirements the written brief lacks. Speech-to-text mangles names and URLs, so confirm any odd name or URL before using it.

## How to read
1. Read every annotation on the project's sources. Don't stop at the first relevant one.
2. Read the brief text and every note under it, including text inside brief images.
3. Open each reference and note the specific things it shows: layout, spacing, opacity, line weight, colours, proportions, icon style, where things sit. Every site, brand or product the brief names must be opened; the brief's one-line summary of it is not a substitute. If one can't be read (a page that needs JavaScript or a login), list it as "not read" in the readback and ask for screenshots or browser access.
4. If a reference is a live website, reading its CSS/HTML gives exact values (spacing, opacity, radius, shadows) instead of guesses.
5. List it all back to the designer as a brief readback before starting (format below).
6. If a new requirements source arrives mid-session (a copy brief, a new annotation, a transcript), compare the earlier options with it, including any visual notes for each section, and report what no longer matches before going on.

## The brief readback
Post this before designing. Every line says where it came from, so a missed source is easy to spot. Keep going after posting it, unless there are open questions (a choice only the designer can make) or an ambiguity would change the whole approach. In that case, wait for the answer first.

```
Brief readback

Task: <what I'm making, how many options>
Work goes in: <the section/frame/board the designer named, or the "Options (extendr)" section if they didn't>

Source map:
- Brief: <item(s)>
- Feedback: <item(s)>
- Style reference: <item(s)>
- Moodboard: <item(s)>
- Existing design: <item(s)>
- Wireframe: <item>
- Target: <item>
- Earlier rounds: <item(s)>
- Unclassified: <item> — I think it's <role>; does it count?
- Other pages: <included / none / asked about>
- Outside the file: <asked>
- File type: <one project per page / one project across pages / mixed>

Lens answers (one line per source):
- <question or source> → <what it says about this task, with the source>

Requirements:
- <requirement> (<source: annotation on X / brief note / brief image / Reference N / existing design>)
- ...

Ambiguities:
- <the two possible readings> → I'm going with <reading>, because <reason>. Say if you meant the other.

Questions (I'll wait for these):
- <a choice only the designer can make, e.g. which weight from the named icon library>
- <if the work needs icons and no source is named or already used: which icon library and weight to use>

Sources read: <list of annotations, brief parts and references I opened>
References not read: <named reference + why, or "none">
```

Example:
```
Brief readback

Task: navbar mega menu, 4 options
Work goes in: "Do here - Navbar"

Source map:
- Brief: "Navbar Brief" (6 annotations, brief image)
- Style reference: "Style Guide", "Current stylescape"
- Moodboard: References 1–3 inside the brief
- Existing design: "Homepage" (hero + navbar)
- Target: "Do here - Navbar"
- Unclassified: none
- Other pages: none
- Outside the file: asked
- File type: one project per page

Lens answers:
- References → icons on group titles only (Reference 1); featured tile in a side column (References 2–3)
- Style → existing hero navbar: keep it, change only copy and add chevrons
- Content → brief image, word for word, no subtitles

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

Sources read: 6 annotations on the brief, brief text + 2 notes, brief image, References 1–3, style guide, existing hero navbar
```

The readback becomes the checklist for the handover check (`handover-check.md`).

## When something is ambiguous
- If two readings are possible, pick the one that best fits the brief, **say which reading you chose**, and offer the alternative.
- If a reference detail is unclear, look at the reference again before building. One designer's "the bottom seems to continue" meant "bleeds off the frame edge", not "connects across posts". Re-checking would have caught it.
- If two sources disagree (e.g. a label differs between the brief and an existing menu), flag it and ask which one wins.
- If the file already holds a designed version of the section you were asked to design from a wireframe, treat it as the visual reference, and ask which one is current (the wireframe's content or the designed version).
- If an annotation names a library but not the variant (an icon library with several weights or styles, a font family with several cuts), don't pick one yourself. Ask the designer which one they chose, unless the annotation or the existing design already shows it.
