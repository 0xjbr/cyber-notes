"""Cyber Notes helper: start a lesson, preview the site, publish it.

    uv run notes.py             show the menu
    uv run notes.py new         start today's lesson
    uv run notes.py preview     open the site on this computer
    uv run notes.py publish     check everything, then put it online

Programmed by Saud Aljabri
Copyright © 2026 Saud Aljabri. All rights reserved.
"""

import datetime as dt
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from fields import FIELDS

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
SITE = "https://0xjbr.github.io/cyber-notes/"

TEMPLATE = """---
title: {title}
day: {day}
date: {date}
description: {description}
tags: [basics]
---

## The idea

Explain it in one or two short sentences.

## How it works

```mermaid
flowchart LR
    A[First step] --> B[Second step]
    B --> C[Result]
```

Say what the drawing shows.

## Example

Give one example from real life.

## Try it

Something small and safe to do on your own computer.

## Remember

- First thing to remember
- Second thing to remember
"""


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def next_day(docs=DOCS):
    days = [0]
    for path in docs.glob("*/*.md"):
        match = re.search(r"^day:\s*(\d+)\s*$", path.read_text(encoding="utf-8-sig"), re.M)
        if match:
            days.append(int(match.group(1)))
    return max(days) + 1


def create_lesson(folder, title, description, docs=DOCS, today=None):
    slug = slugify(title)
    if not slug:
        raise ValueError("The title needs some English letters or numbers.")
    path = docs / folder / f"{slug}.md"
    if slug == "index" or path.exists():
        raise ValueError(f"There is already a page called {folder}/{slug}.md")
    text = TEMPLATE.format(
        # JSON strings are valid YAML, so titles with : or quotes are safe.
        title=json.dumps(title, ensure_ascii=False),
        description=json.dumps(description, ensure_ascii=False),
        day=next_day(docs),
        date=today or dt.date.today(),
    )
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def run(*command):
    return subprocess.run(command, cwd=ROOT).returncode == 0


def output(*command):
    return subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8").stdout.strip()


def new():
    # Get the lessons that were published automatically, so the day number is right.
    if not run("git", "pull", "--rebase", "--autostash", "--quiet"):
        print("Could not get the newest lessons from GitHub. The day number may be wrong.")
    print("\nWhich field?\n")
    for number, (_, name, _) in enumerate(FIELDS, 1):
        print(f"  {number:2}. {name}")
    choice = input("\nNumber: ").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(FIELDS):
        print("Please choose a number from the list.")
        return False
    title = input("Lesson title (English): ").strip()
    description = input("One-line summary (English): ").strip()
    try:
        path = create_lesson(FIELDS[int(choice) - 1][0], title, description)
    except ValueError as error:
        print(error)
        return False
    print(f"\nCreated {path}")
    if sys.platform == "win32":
        os.startfile(path)
    return True


def preview():
    print("\nOpening http://127.0.0.1:8000/cyber-notes/  Press Ctrl+C to stop.\n")
    try:
        return run(sys.executable, "-m", "mkdocs", "serve", "--open")
    except KeyboardInterrupt:
        return True


def publish():
    print("\nChecking the site...\n")
    if not run(sys.executable, "-m", "mkdocs", "build", "--strict", "--quiet"):
        print("\nNothing was published. Fix the problem above and try again.")
        return False
    changes = output("git", "status", "--porcelain", "--untracked-files=all")
    if changes:
        print("These files will go online, where anyone can read them:\n")
        print(changes)
        if input("\nPublish them? (y/n): ").strip().lower() != "y":
            print("Nothing was published.")
            return False
        message = input("Short note about this change (Enter for the default): ").strip()
        if not run("git", "add", "-A"):
            return False
        if not run("git", "commit", "-q", "-m", message or f"Notes for {dt.date.today()}"):
            return False
    if not (run("git", "pull", "--rebase", "--quiet") and run("git", "push", "--quiet")):
        print("\nYour work is saved on this computer, but it did not reach GitHub.")
        return False
    print(f"\nDone. The site updates in a minute or two: {SITE}")
    return True


ACTIONS = {"new": new, "preview": preview, "publish": publish}


def menu():
    while True:
        print("\nCyber Notes\n\n  1. New lesson\n  2. Preview\n  3. Publish\n  4. Exit\n")
        choice = input("Number: ").strip()
        if choice == "4":
            return True
        action = {"1": new, "2": preview, "3": publish}.get(choice)
        if action:
            action()


def main():
    if len(sys.argv) == 1:
        action = menu
    elif len(sys.argv) == 2 and sys.argv[1] in ACTIONS:
        action = ACTIONS[sys.argv[1]]
    else:
        print(__doc__)
        return 2
    try:
        return 0 if action() else 1
    except (KeyboardInterrupt, EOFError):
        return 1


if __name__ == "__main__":
    sys.exit(main())
