import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from check_lesson import check_files, check_text  # noqa: E402

TODAY = dt.date(2026, 12, 24)
GOOD = """---
title: "Ports"
day: 2
date: 2026-12-24
description: "What a port is."
tags: [basics]
---

## The idea

{words}

## How it works

```mermaid
flowchart LR
    A["You"] --> B["Port 443"]
```

## Example

A `<script>` tag in code is fine.

```html
<script>alert(1)</script>
```

## Try it

Look.

## Remember

- One

## Read more

- [RFC 6335](https://www.rfc-editor.org/rfc/rfc6335)

??? question "Quick check: what is a port?"
    A numbered door.
""".replace("{words}", "word " * 300)


class CheckTest(unittest.TestCase):
    def test_good_lesson(self):
        self.assertEqual(check_text(GOOD, TODAY), [])

    def test_problems_are_found(self):
        cases = {
            "drawing": GOOD.replace("```mermaid", "```text"),
            "Unsafe": GOOD + "\n<script>alert(1)</script>\n",
            "Unsafe HTML": GOOD + '\n<img src="x" onerror="go()">\n',
            "date": GOOD.replace("2026-12-24", "2026-12-01"),
            "Headings": GOOD.replace("## Example", "## Story"),
            "words": GOOD.replace("word " * 300, ""),
            "https link": GOOD.replace("(https://", "(http://"),
            "question": GOOD.replace("??? question", "Question"),
        }
        for expected, text in cases.items():
            with self.subTest(expected):
                self.assertTrue(any(expected in x for x in check_text(text, TODAY)), check_text(text, TODAY))

    def test_allowed_files(self):
        lesson, problems = check_files([
            ("A", "docs/networking/ports.md"), ("A", "diagrams/ports.svg"),
            ("M", "docs/roadmap.md"), ("M", "docs/glossary.md"),
        ])
        self.assertEqual((lesson, problems), ("docs/networking/ports.md", []))

    def test_other_files_are_refused(self):
        lesson = ("A", "docs/networking/ports.md")
        for change in [
            ("M", "hooks.py"), ("A", ".github/workflows/x.yml"), ("D", "docs/foundations/cia-triad.md"),
            ("M", "docs/foundations/cia-triad.md"), ("M", "docs/networking/index.md"),
            ("A", "docs/networking/../../x.md"), ("A", "docs/linux/second.md"), ("D", "docs/roadmap.md"),
        ]:
            with self.subTest(change):
                self.assertTrue(check_files([lesson, change])[1])


if __name__ == "__main__":
    unittest.main()
