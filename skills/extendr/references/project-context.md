# Project context file

Every project ends up needing the same facts at the start of each session: where the file is, which item plays which role, what the annotations say, which fonts fail. Without a saved file, they're rebuilt from scratch every time, and the designer has to repeat them.

## When to offer it
- After the first brief readback on a project is confirmed, if the project has no context file yet, **offer once** to save one. Don't write it without a yes.
- If the designer says no, don't offer again on that project.
- In Claude Code, the context file is the `CLAUDE.md` in the project's folder (create it, or add a section to an existing one). In other tools, use whatever the tool keeps as project instructions or memory, or a markdown file the designer chooses.

## When to read and update it
- At the start of every later session on the project, read it first. Then check only what's new in the file: new sections, new annotations, a newer round.
- Update it, after telling the designer, when a fact in it changes: a new source, a role that was wrong, a font that now loads, a client decision that replaces an earlier one. Add the date.
- Keep it to facts that stay true across sessions. What happened in one session belongs in session notes, not here.

## Template

```markdown
# <Project>: project context
Last updated: <date>. Read this first in every session, then check the file for anything newer.

## The project
- Client and product: <what they make or do, in one or two lines>
- Audience: <if the brief says>
- Current focus: <the page, section or deliverable being worked on>
- Out of scope / not started: <pages or parts the brief excludes>

## File
- Tool and file: <name, link or key> · Page(s): <the project's pages> · Other pages belong to other projects: <yes/no>

## Source map
| Role | Item (name and ID) | Notes |
|---|---|---|
| Brief | | |
| Brand guidelines / style reference | | |
| References / moodboard | | <named sites or brands> |
| Existing design | | the source to clone from |
| Wireframe | | |
| Target ("Do here") | | where new work goes |

## Annotations (word for word)
- <item>: "<annotation text>"

## Copy sources
- <copy document, brief text, or call transcript>: use word for word, never invent copy. For transcripts: names and URLs confirmed with the designer: <list>.

## Fonts and tool quirks
- <font that fails to load> → <workaround: clone existing nodes with the exact text, or a placeholder the designer swaps>
- <any other tool limit found on this file>

## How to work here
- <the designer's standing instructions for this project, e.g. the icon library and weight they chose>

## Client feedback log
- <date>: "<feedback, word for word>" → <what it changed>

## Open questions
- <waiting on the designer or the client>
```
