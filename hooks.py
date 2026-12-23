"""MkDocs hooks: build the menu, the lesson lists and the lesson headers.

A lesson is any page in a field folder that has a `day:` number at the top.
Pages can use these markers, and they are filled in on every build:

    <!-- latest -->        the newest lessons
    <!-- fields -->        links to all the fields
    <!-- timeline -->      every lesson, newest first
    <!-- lessons -->       lessons of the current field
    <!-- diagram:NAME -->  the drawing in diagrams/NAME.svg
"""

import datetime as dt
import html
import re
import sys
from pathlib import Path

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.utils import get_relative_url

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

from fields import FIELDS  # noqa: E402

FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
MARKER = re.compile(r"<!--\s*(latest|fields|timeline|lessons|diagram:([\w-]+))\s*-->")
FIELD_NAMES = {folder: name for folder, name, _ in FIELDS}

lessons = []


def read_lessons(docs):
    found, days = [], {}
    for folder, name, _ in FIELDS:
        for path in sorted((docs / folder).glob("*.md")):
            if path.name == "index.md":
                continue
            where = f"{folder}/{path.name}"
            match = FRONT_MATTER.match(path.read_text(encoding="utf-8-sig"))
            try:
                meta = (yaml.safe_load(match.group(1)) if match else None) or {}
            except yaml.YAMLError as error:
                raise PluginError(f"{where}: the part between the --- lines is not valid.\n{error}")
            missing = [key for key in ("title", "day", "date") if not meta.get(key)]
            if missing:
                raise PluginError(f"{where}: missing {', '.join(missing)} at the top of the file.")
            if not isinstance(meta["day"], int):
                raise PluginError(f"{where}: day must be a number, like 12.")
            if type(meta["date"]) is not dt.date:
                raise PluginError(f"{where}: date must look like 2026-12-23.")
            if meta["day"] in days:
                raise PluginError(f"{where}: day {meta['day']} is already used by {days[meta['day']]}.")
            days[meta["day"]] = where
            found.append({
                "day": meta["day"],
                "date": meta["date"],
                "title": str(meta["title"]),
                "summary": str(meta.get("description") or ""),
                "folder": folder,
                "field": name,
                "src": where,
                "url": f"{folder}/{path.stem}/",
            })
    return sorted(found, key=lambda lesson: lesson["day"])


def on_config(config):
    docs = Path(config.docs_dir)
    lessons[:] = read_lessons(docs)
    nav = [{"Home": "index.md"}, {"Start here": "start-here.md"}, {"All lessons": "lessons.md"}]
    for folder, name, _ in FIELDS:
        pages = [f"{folder}/index.md"]
        pages += [{f"{x['day']:03d} · {x['title']}": x["src"]} for x in lessons if x["folder"] == folder]
        nav.append({name: pages})
    nav += [{"Roadmap": "roadmap.md"}, {"Glossary": "glossary.md"}, {"Tags": "tags.md"}]
    config.nav = nav
    return config


def nice_date(date):
    return f"{date.day} {date:%B %Y}"


def on_page_markdown(markdown, page, config, files):
    lesson = next((x for x in lessons if x["src"] == page.file.src_uri), None)
    if not lesson:
        return markdown
    page.meta.setdefault("description", lesson["summary"])
    minutes = max(1, round(len(re.findall(r"\w+", markdown)) / 180))
    summary = f'<p class="lead">{html.escape(lesson["summary"])}</p>\n\n' if lesson["summary"] else ""
    return (
        f'<p class="lesson-meta"><b>Day {lesson["day"]}</b>'
        f'<span>{html.escape(lesson["field"])}</span>'
        f'<time datetime="{lesson["date"]}">{nice_date(lesson["date"])}</time>'
        f"<span>{minutes} min read</span></p>\n\n"
        f'# {lesson["title"]}\n\n{summary}{markdown}'
    )


def lesson_list(items, page, empty):
    if not items:
        return f'<p class="empty">{empty}</p>'
    rows = []
    for x in items:
        href = get_relative_url(x["url"], page.url)
        rows.append(
            f'<li><a href="{href}"><span class="day">{x["day"]:03d}</span>'
            f'<span class="what"><strong>{html.escape(x["title"])}</strong>'
            f'<small>{html.escape(x["summary"])}</small></span>'
            f'<span class="when">{html.escape(x["field"])}<br>{nice_date(x["date"])}</span></a></li>'
        )
    return f'<ol class="lessons" reversed>{"".join(rows)}</ol>'


def field_list(page):
    rows = []
    for folder, name, summary in FIELDS:
        count = sum(x["folder"] == folder for x in lessons)
        label = "no lessons yet" if not count else f"{count} lesson{'s' if count > 1 else ''}"
        href = get_relative_url(f"{folder}/", page.url)
        rows.append(
            f'<li><a href="{href}"><strong>{html.escape(name)}</strong>'
            f"<span>{html.escape(summary)}</span><small>{label}</small></a></li>"
        )
    return f'<ul class="fields">{"".join(rows)}</ul>'


def diagram(name, page):
    path = ROOT / "diagrams" / f"{name}.svg"
    if not path.is_file():
        raise PluginError(f"{page.file.src_uri}: there is no drawing called diagrams/{name}.svg")
    return f'<figure class="drawing">{path.read_text(encoding="utf-8")}</figure>'


def on_page_content(content, page, config, files):
    newest = lessons[::-1]
    folder = page.file.src_uri.split("/")[0]

    def fill(match):
        kind = match.group(1)
        if match.group(2):
            return diagram(match.group(2), page)
        if kind == "latest":
            return lesson_list(newest[:5], page, "The first lesson is coming soon.")
        if kind == "timeline":
            return lesson_list(newest, page, "The first lesson is coming soon.")
        if kind == "fields":
            return field_list(page)
        mine = [x for x in newest if x["folder"] == folder]
        return lesson_list(mine, page, "No lessons here yet. The first one is on its way.")

    return MARKER.sub(fill, content)


def on_serve(server, config, builder):
    server.watch(str(ROOT / "diagrams"))
    server.watch(str(ROOT / "fields.py"))
    return server
