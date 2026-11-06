# extendr

Design-assistant skills for AI agents, built from real client design sessions.

## Skills

| Skill | What it does | Status |
|---|---|---|
| [`extendr`](skills/extendr/SKILL.md) | Extends existing designs without reinventing them. Reads every annotation, brief note and reference first; stays inside the designer's direction and source; adds nothing unrequested; works in options. | Draft (v0.1) |
| `from-scratch` | Open-ended briefs with no existing design. | Planned |
| `design-taste` | Visual judgement: minimal, no redundant decoration. | Planned |

## How extendr works

1. **Read everything first.** Annotations, brief notes, brief images, references, then list them back as a checklist.
2. **Stay inside the source and direction.** Work on copies, don't restyle or reposition, match references precisely.
3. **Add nothing unrequested.** No invented copy, extra sections, interaction patterns or design-system scaffolding.
4. **Work in options.** Exact counts, in the section the designer points to; iterate on the one they pick.
5. **Check against the brief point by point.** Copy, text case, positions; report deviations honestly.
6. **Read feedback carefully.** Ambiguous reactions aren't approval; narrow corrections stay narrow.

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
