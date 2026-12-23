# Cyber Notes

One cybersecurity idea a day, in simple English, with drawings.

**Read it here: https://0xjbr.github.io/cyber-notes/**

## Write a lesson

You need [uv](https://docs.astral.sh/uv/) and git. On Windows, double-click `notes.bat` and choose:

1. **New lesson**: pick a field, type a title and a one-line summary. The page opens in your editor with the day number and date filled in.
2. **Preview**: see the site on your computer. It refreshes when you save.
3. **Publish**: checks the site, shows what will go online, then pushes it. GitHub updates the site in a minute or two.

On other systems use `uv run notes.py`.

## Add drawings

**A diagram written as text** works inside any lesson:

````markdown
```mermaid
flowchart LR
    A[You] --> B[Website]
```
````

There is a [list of Mermaid diagram types](https://mermaid.js.org/intro/).

**A picture or screenshot**: put it next to the lesson and add `![What the picture shows](my-picture.png)`.

**A hand-made drawing**: save it as `diagrams/my-drawing.svg` and add `<!-- diagram:my-drawing -->`. The drawings there follow the light and dark colours of the site.

## Useful boxes

```markdown
!!! tip "Good to know"
    Text inside the box, with four spaces in front.

??? question "What is a port?"
    The answer stays hidden until someone clicks.
```

## Where things are

| Path | What it is |
| --- | --- |
| `docs/<field>/` | The lessons |
| `diagrams/` | SVG drawings |
| `fields.py` | The list of fields in the menu |
| `hooks.py` | Builds the menu and lesson lists |
| `docs/assets/css/site.css` | Colours and layout |

---

Programmed by Saud Aljabri
Copyright © 2026 Saud Aljabri. All rights reserved.
