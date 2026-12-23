"""Check the lesson of the day before it is published.

Compares the staged files (git add -A) with origin/main.
"""

import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

import yaml

from fields import FIELDS
from hooks import FRONT_MATTER, read_lessons

ROOT = Path(__file__).resolve().parent
FOLDERS = "|".join(re.escape(folder) for folder, _, _ in FIELDS)
LESSON = re.compile(rf"docs/({FOLDERS})/(?!index\.md)[a-z0-9-]+\.md")
DRAWING = re.compile(r"diagrams/[a-z0-9-]+\.svg")
SHARED = {"docs/roadmap.md", "docs/glossary.md"}
HEADINGS = ["The idea", "How it works", "Example", "Try it", "Remember", "Read more"]
UNSAFE = re.compile(r"<\s*(script|iframe|object|embed|form|foreignObject|style|link|meta)\b|\son\w+\s*=|javascript:", re.I)
CODE = re.compile(r"^(`{3,}|~{3,}).*?^\1[ \t]*$|`[^`\n]+`", re.S | re.M)


def check_files(changes):
    """changes: list of (status, path). Returns (lesson path or None, problems)."""
    problems = []
    lessons = [path for status, path in changes if status == "A" and LESSON.fullmatch(path)]
    for status, path in changes:
        allowed = (
            (status == "A" and (LESSON.fullmatch(path) or DRAWING.fullmatch(path)))
            or (status == "M" and path in SHARED)
        )
        if not allowed:
            problems.append(f"{path}: this file may not be changed by a daily lesson ({status})")
    if len(lessons) != 1:
        problems.append(f"Expected exactly one new lesson, found {len(lessons)}")
    return (lessons[0] if len(lessons) == 1 else None), problems


def check_text(text, today):
    problems = []
    match = FRONT_MATTER.match(text)
    if not match:
        return ["The details between the --- lines are missing"]
    meta, body = yaml.safe_load(match.group(1)), text[match.end():]
    if not meta.get("description"):
        problems.append("description is missing")
    tags = meta.get("tags")
    if not isinstance(tags, list) or not 1 <= len(tags) <= 4:
        problems.append("Use one to four tags")
    date = meta.get("date")
    if type(date) is not dt.date or abs((date - today).days) > 1:
        problems.append(f"date should be today ({today})")

    prose = CODE.sub(" ", body)
    found = [x.strip() for x in re.findall(r"^##\s+(.+)$", prose, re.M)]
    if [x for x in found if x in HEADINGS] != HEADINGS:
        problems.append(f"Headings must include, in this order: {', '.join(HEADINGS)}")
    if re.search(r"^#\s", prose, re.M):
        problems.append("Remove the # title line, the site adds it")
    words = len(re.findall(r"[A-Za-z']+", prose))
    if not 220 <= words <= 1000:
        problems.append(f"The lesson has {words} words, aim for 300 to 700")
    if "```mermaid" not in body and "<!-- diagram:" not in body:
        problems.append("Add at least one drawing")
    if "??? question" not in prose:
        problems.append("Add a quick check question")
    if not re.search(r"\]\(https://", prose.split("## Read more")[-1]):
        problems.append("Add at least one https link under Read more")
    if UNSAFE.search(prose):
        problems.append("Unsafe HTML outside a code block")
    return problems


def main():
    result = subprocess.run(
        ["git", "diff", "--cached", "--no-renames", "--name-status", "origin/main"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    )
    changes = [tuple(line.split("\t", 1)) for line in result.stdout.splitlines()]
    lesson, problems = check_files(changes)
    for _, path in changes:
        if DRAWING.fullmatch(path) and UNSAFE.search((ROOT / path).read_text(encoding="utf-8")):
            problems.append(f"{path}: scripts are not allowed in drawings")
    if lesson:
        today = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date()
        problems += [f"{lesson}: {x}" for x in check_text((ROOT / lesson).read_text(encoding="utf-8"), today)]
        every = read_lessons(ROOT / "docs")
        mine = next(x for x in every if f"docs/{x['src']}" == lesson)
        expected = max([x["day"] for x in every if x is not mine], default=0) + 1
        if mine["day"] != expected:
            problems.append(f"{lesson}: day should be {expected}")
        if f"]({mine['src']})" not in (ROOT / "docs/roadmap.md").read_text(encoding="utf-8"):
            problems.append("docs/roadmap.md: tick the topic and link the lesson")
    if problems:
        print("Not ready:\n" + "\n".join(f"  - {x}" for x in problems))
        return 1
    print(f"Ready: Day {mine['day']}: {mine['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
