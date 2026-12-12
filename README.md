# extendr

Design-assistant skills for AI agents. **extendr** creates design options using your existing design foundations (your styles, components, brief and references) without reinventing them. Point it at a section of your file, say what you need, and it builds labelled options next to your work, without touching your designs.

Built from real client design sessions. Status: draft (v0.2.22).

---

## What you can ask for

- **Layout options** for a section: *"Give me 3 layout options for this FAQ section"*
- **Variants of an option you like:** *"I like option B, make 2 more like it"*
- **A new section** that fits an existing page: *"Design the footer, the brief is in the annotations"*
- **Adaptations:** a mobile version of a desktop section, a light version of a dark design
- **Social posts or illustrations** that follow your moodboard and existing style
- **Small edits:** *"Add the headline from the brief to the dropdown"*, *"add chevrons to the navbar"*

It's built for work that **already has foundations**: an existing design, a brief, a moodboard or references. It isn't meant for starting a brand or product from nothing.

---

## What you need

1. **Claude Code** (CLI, desktop app or IDE extension), **Codex**, or another AI agent that supports skills.
2. **Figma connected to your agent**, using Figma's official plugin or MCP server, signed in to your Figma account.
3. **Edit access** to the Figma file you want to work in. extendr writes its options into the file.

## Install

**Quickest: one command (Codex, Claude Code, Cursor and other agents)**
```
npx skills add emirabiyyu/extendr -g
```
It asks which agent you use and copies the skill into the right folder. `-g` installs it for all your projects; leave it out to install it only in the current project. You need [Node.js](https://nodejs.org) for `npx`. Restart your agent afterwards.

**As a Claude Code plugin**
```
/plugin marketplace add emirabiyyu/extendr
/plugin install extendr@extendr
```

**Or copy the skill folder**
```
git clone https://github.com/emirabiyyu/extendr
cp -r extendr/skills/extendr ~/.claude/skills/
```

Restart Claude Code afterwards. The skill is picked up automatically when you ask for design options or edits; you can also call it directly with `/extendr` (installed as a plugin, it may show as `/extendr:extendr`).

**Manual import (Figma's agent and other tools)**

Some tools only accept a single file. Use [`dist/extendr/SKILL.md`](dist/extendr/SKILL.md): the whole skill in one file, with a part for any design tool plus a Figma part. Upload it as is (rename it if the tool asks for another name). If a tool wants a zip or a skill folder, download `extendr.zip` from the [latest release](https://github.com/emirabiyyu/extendr/releases/latest).

The single file is generated from `skills/extendr/` with `python3 dist/build.py`, so it always has the same rules. It hasn't been tested on tools other than Claude Code yet; if you try it somewhere, an issue saying what worked helps.

---

## Prepare your file (5 minutes)

extendr reads everything it can find, so the more of your thinking is in the file, the closer the first round lands. None of this is required, but each item helps:

| Put this in the file | Why it helps |
|---|---|
| **The brief**: a text block, a screenshot of the client's message, or its own page | The content and the rules. Copy is used word for word, never invented |
| **Annotations** (Figma Dev Mode) on the parts that matter | The deciding details: *"use icons from Phosphor"*, *"client doesn't like this style"* |
| **References and a moodboard**, as a section or a page | The direction it has to stay inside. Name the sites or brands in your brief and it will look for them |
| **Your existing designs** (other sections, pages, breakpoints) | Its style source: fonts, colours, components, shadows, spacing |
| **A target**, e.g. a section called "Do here" (optional) | Where you want the work. Without one, it creates its own work area |

**Briefs outside the file count too.** Paste a chat or an email, or attach a call transcript or voice note (.srt, .txt). It reads them like any other brief and checks odd names or URLs with you, since speech-to-text often gets them wrong.

**Names don't need to be tidy.** It recognises briefs, references, moodboards, wireframes and existing designs by their content and structure as well as their names. If something is unclear, it asks.

**Worth knowing:**
- Figma **comments** may not be readable by the tools. If a requirement lives in a comment, paste it into your message or turn it into an annotation.
- In a file with **one client per page**, it stays on your page and won't look at other clients' pages. In a file where one project spans pages (Brief, Moodboard, Wireframe, Design…), it reads the pages the task needs.
- Pages or sections named **archive, old, rejected, WIP, playground** and similar are read only to learn what was already tried. Nothing is copied from them.

---

## How to use it

**1. Send a link and a request.** Copy the link to the section or frame (right-click → Copy link to selection) and say what you need:

```
Give me 3 layout options for this FAQ section
https://www.figma.com/design/<file>?node-id=<section>
```

Say the number if you have one; otherwise you'll usually get 3–4.

**2. Check the brief readback.** Before designing, it posts a short summary of what it found: where your brief, references and existing designs are, what each one says about the task, the requirements it will follow, and any open questions. Correct anything here; it's the cheapest moment to fix a misunderstanding.

For a **flow with several steps or states** (a form, a checkout, an estimator, onboarding, tabs), it also posts a short text plan of the steps and waits for your OK before designing, so a wrong idea is caught in one message instead of after a full build.

**3. Look at the options in Figma.** If you didn't name a target, everything goes into one section called **Options (extendr)** next to your work:

- a header saying what the round is
- one row per round, newest at the bottom
- a label above every frame (*"A - Desktop 1440 - Split layout"*)
- notes for every option: the concept, what it was built from, placeholders and deviations

Your original designs are never edited; options are built on copies.

**4. Read the handover report.** It lists the options, which one it recommends and why, how the brief was met, anything that deviates, and open questions. Visual claims ("lifted", "balanced", "matches") come with measured numbers.

**5. Give feedback and iterate.**
- *"I like option B, make 2 more like it"* builds variants of B, not a new start.
- Corrections become rules for the rest of the session (*"no dark components on light sections"* applies to every later option).
- If you send a **new brief mid-session** (copy, a new annotation, a transcript), it re-checks the earlier options against it and tells you what no longer matches before going on.
- Be specific when you can (*"the featured card isn't lifted enough"*), but short reactions work too.

---

## Good to know

- **It adds nothing you didn't ask for:** no invented copy, extra sections, new interaction patterns, or design tokens and components (unless you ask).
- **Photos:** if a design needs a photo it can't add, it reuses one of yours as a labelled placeholder. Generating images may cost Figma AI credits, so it asks first.
- **Fonts:** it uses your file's fonts. A locally installed font may not load in a remote session; it will say so and tell you how to swap it back.
- **Icons:** it never draws its own. It uses the icons already in your design or the library you named, and if there's neither, it asks. Once you name a library, every icon in its work comes from it: no emoji or typed symbols as icons. If you didn't name a weight, it asks which one you use.
- **Project memory:** after the first brief readback on a project, it offers once to save a short project context file (where the brief, references and designs are, and which fonts fail), so later sessions start without you repeating anything. It only writes it if you say yes.

---

## How it works (in short)

1. **Find the sources, then read them** with a few focused questions about the task, not a scan of everything.
2. **Stay inside your source and direction:** copies of your elements, your proportions, your light/dark logic, your effect values.
3. **Add nothing unrequested.**
4. **Work in options**, in an organised work area, and iterate on the one you pick.
5. **Check its own work before handing over**, measuring every visual claim.
6. **Read feedback carefully** and apply it everywhere it applies.

The full rules live in [`skills/extendr/`](skills/extendr/SKILL.md); Figma-specific steps are in [`references/figma-workflow.md`](skills/extendr/references/figma-workflow.md).

## Updates and feedback

**Where the rules come from.** Every rule in extendr comes from a real correction a designer gave an assistant during a client project ("don't restyle the navbar", "the featured card isn't lifted enough"). When the same kind of correction shows up again, it becomes a rule. Only the general pattern is published; client names, copy and file details never are.

**Versions.** extendr is a draft (0.2.x) and is still being tested on real projects, so behaviour can change between versions. New versions are published as [releases](https://github.com/emirabiyyu/extendr/releases) with a short note of what changed.

**Getting updates.**
- Installed with `npx skills add`: run `npx skills update -g` (leave out `-g` if you installed it for one project).
- Plugin: run `/plugin` in Claude Code and update `extendr` from there.
- Copied folder: `git pull` in your clone, then copy `skills/extendr` into `~/.claude/skills/` again.
- Single file: download `dist/extendr/SKILL.md` or the latest release's `extendr.zip` again and re-upload it.

**Help it improve.** If extendr did something a designer had to correct, or a rule seems wrong or missing, [open an issue](https://github.com/emirabiyyu/extendr/issues) with:
1. what you asked for,
2. what it did,
3. what you expected instead.

Leave out client names and confidential details; a description of the situation is enough.
