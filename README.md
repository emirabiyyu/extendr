# extendr

Design-assistant skills for AI agents, built from real client design sessions.

## Skills

| Skill | What it does | Status |
|---|---|---|
| [`extendr`](skills/extendr/SKILL.md) | Extends existing designs without reinventing them. Reads every annotation, brief note and reference first; stays inside the designer's direction and source; adds nothing unrequested; works in options. | Draft (v0.2.12) |
| `from-scratch` | Open-ended briefs with no existing design. | Planned |

## How extendr works

1. **Find the sources, then read them.** Starts from the page you point to and reads the file type from the page names (one project per page, or one project across Brief / Moodboard / Wireframe pages). Classifies everything it finds (brief, references, moodboard, existing design, wireframe, target…) by name, content and structure, since real files are rarely named well. A task lens (the 3–5 questions this task needs answered) and a small call budget keep the reading focused. Then a brief readback: source map, what each source says about the task, requirements with their sources, ambiguities.
2. **Stay inside the source and direction.** Work on copies, don't restyle or reposition. Match references precisely, including their proportions and light/dark logic; wireframe sizes are placeholders.
3. **Add nothing unrequested.** No invented copy, extra sections, interaction patterns or design-system scaffolding.
4. **Work in options.** Exact counts, where the designer points. If they don't name a place, everything goes into one organised `Options (extendr)` section: a header, one row per round, labels, notes. Single-frame options (a post, a section, one card) sit side by side with a notes card under each; multi-frame options (a carousel, a flow, states, breakpoints) get one row each with notes on the left. Iterate on the option they pick.
5. **Run the handover check, then report.** A checklist before every handover (sources used, nothing moved, nothing unrequested, copy parity, and every visual claim measured, e.g. "lifted" or "balanced"), then a report with options, deviations and open questions.
6. **Read feedback carefully.** When the designer corrects their own message, the latest one counts; narrow corrections stay narrow.

Tool-specific steps (currently Figma) live in `skills/extendr/references/`.

## Install

**Claude Code plugin**
```
/plugin marketplace add emirabiyyu/extendr
/plugin install extendr@extendr
```

**Or copy the skill folder**
```
git clone https://github.com/emirabiyyu/extendr
cp -r extendr/skills/extendr ~/.claude/skills/
```

## How it grows

Every rule comes from a real correction a designer gave an assistant during a project. New sessions add evidence; when a pattern repeats, the skill is updated. Client names, copy and file details are removed before anything is published.
