#!/usr/bin/env python3
"""Build a single-file extendr skill from skills/extendr/.

Output: dist/extendr/SKILL.md, a self-contained skill (frontmatter + workflow +
every reference file inlined). Use it on tools that take one .md file (Figma's
agent) or a lone SKILL.md (zip the dist/extendr folder).

The source of truth stays skills/extendr/. Re-run after every change (also rebuilds dist/extendr.zip):
    python3 dist/build.py
"""
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "skills" / "extendr"
OUT = ROOT / "dist" / "extendr" / "SKILL.md"

# Order of the inlined parts, and the title each one gets.
PARTS = [
    ("read-the-brief.md", "Read the brief"),
    ("project-context.md", "Project context file"),
    ("task-flow.md", "Plan complex task flows in text first"),
    ("stay-in-direction.md", "Stay inside the source and the direction"),
    ("no-unrequested.md", "Add nothing that wasn't asked for"),
    ("working-in-options.md", "Working in options"),
    ("handover-check.md", "Handover check"),
    ("any-tool.md", "Tool mechanics: any tool"),
    ("figma-workflow.md", "Tool mechanics: Figma (only when working in Figma)"),
]
PARTS_DIR = ROOT / "dist" / "parts"  # portable-only parts; skills/ is never edited
TITLES = {f: t for f, t in PARTS}


def link(fname: str) -> str:
    return f'the "{TITLES[fname]}" part of this file'


def rewrite_links(text: str) -> str:
    text = re.sub(r"`?references/([a-z-]+\.md)`?", lambda m: link(m.group(1)), text)
    text = re.sub(r"`([a-z-]+\.md)`",
                  lambda m: link(m.group(1)) if m.group(1) in TITLES else m.group(0), text)
    text = text.replace("`SKILL.md`", "the workflow at the top of this file")
    return text


def demote(text: str) -> str:
    """Push every heading down one level so each part nests under '# Part'."""
    out, in_code = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"#{1,5} ", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def main() -> None:
    skill = (SRC / "SKILL.md").read_text()
    fm_end = skill.index("\n---", 3) + 4
    body = skill[fm_end:]
    frontmatter = (PARTS_DIR / "header.md").read_text().rstrip()
    # The folder skill's tool note points straight at Figma; route by tool instead.
    body = re.sub(r"## Tool notes\n.*", "## Tool notes\nFind out which tool you're in. Read `any-tool.md` first, then the part for your tool if there is one (`figma-workflow.md` for Figma).\n", body, flags=re.S)

    intro = (
        "\n\n> Single-file edition. Everything the skill needs is in this file: the workflow first, "
        "then each detailed part. Where the workflow says \"Details\", read that part before doing the step.\n"
        "> Works in any design tool: the workflow and rules are the same everywhere; only the last parts "
        "(tool mechanics) depend on the tool.\n"
    )
    sections = [frontmatter, intro, rewrite_links(body).rstrip()]
    for fname, title in PARTS:
        src = PARTS_DIR / fname if (PARTS_DIR / fname).exists() else SRC / "references" / fname
        text = src.read_text()
        text = re.sub(r"\A# .*\n", "", text)  # drop the file's own title
        sections.append(f"\n\n---\n\n# Part: {title}\n" + demote(rewrite_links(text)).rstrip())

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("".join(sections) + "\n")
    leftovers = re.findall(r"[a-z-]+\.md", OUT.read_text().split("\n---\n", 1)[1])
    print(f"wrote {OUT} ({len(OUT.read_text().split())} words)")
    zpath = OUT.parent.parent / "extendr.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(OUT, "extendr/SKILL.md")
    print(f"wrote {zpath}")
    if leftovers:
        print("unresolved file references:", sorted(set(leftovers)))


if __name__ == "__main__":
    main()
