"""MkDocs hooks: build the menu, the lesson lists and the lesson headers.

A lesson is any page in a field folder that has a `day:` number at the top.
Pages can use these markers, and they are filled in on every build:

    <!-- latest -->        the newest lessons
    <!-- fields -->        links to all the fields
    <!-- timeline -->      every lesson, newest first
    <!-- lessons -->       lessons of the current field
    <!-- articles -->      longer articles, newest first
    <!-- diagram:NAME -->  the drawing in diagrams/NAME.svg

An article is any page in docs/articles with a title, a date and a description.
Articles also go into feed.xml, so other sites can import them.
"""

import datetime as dt
import html
import json
import re
import sys
from email.utils import format_datetime
from pathlib import Path
from urllib.parse import urljoin

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.utils import get_relative_url

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT))

from fields import FIELDS  # noqa: E402

FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
MARKER = re.compile(r"<!--\s*(latest|fields|timeline|lessons|articles|diagram:([\w-]+))\s*-->")
FIELD_NAMES = {folder: name for folder, name, _ in FIELDS}

# The person behind the site, in the form search engines read.
AUTHOR = {
    "@type": "Person",
    "name": "Saud Aljabri",
    "alternateName": "0xjbr",
    "url": "https://github.com/0xjbr",
    "sameAs": [
        "https://github.com/0xjbr",
        "https://x.com/0xjbr",
        "https://dev.to/0xjbr",
        "https://hackerone.com/0xjbr",
        "https://gitlab.com/0xjbr",
        "https://bsky.app/profile/0xjbr.bsky.social",
    ],
}

lessons = []
articles = []


def read_details(path, where, required):
    match = FRONT_MATTER.match(path.read_text(encoding="utf-8-sig"))
    try:
        meta = (yaml.safe_load(match.group(1)) if match else None) or {}
    except yaml.YAMLError as error:
        raise PluginError(f"{where}: the part between the --- lines is not valid.\n{error}")
    missing = [key for key in required if not meta.get(key)]
    if missing:
        raise PluginError(f"{where}: missing {', '.join(missing)} at the top of the file.")
    if type(meta["date"]) is not dt.date:
        raise PluginError(f"{where}: date must look like 2026-12-23.")
    return meta


def read_articles(docs):
    found = []
    for path in sorted((docs / "articles").glob("*.md"), reverse=True):
        if path.name == "index.md":
            continue
        where = f"articles/{path.name}"
        meta = read_details(path, where, ("title", "date", "description"))
        found.append({
            "date": meta["date"],
            "title": str(meta["title"]),
            "summary": str(meta["description"]),
            "image": meta.get("image"),
            "field": "Article",
            "src": where,
            "url": f"articles/{path.stem}/",
        })
    found.sort(key=lambda article: article["date"])
    for number, article in enumerate(found, 1):
        article["day"] = number  # shown as 001, 002... in the list
    return found


def read_lessons(docs):
    found, days = [], {}
    for folder, name, _ in FIELDS:
        for path in sorted((docs / folder).glob("*.md")):
            if path.name == "index.md":
                continue
            where = f"{folder}/{path.name}"
            meta = read_details(path, where, ("title", "day", "date"))
            if not isinstance(meta["day"], int):
                raise PluginError(f"{where}: day must be a number, like 12.")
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
    articles[:] = read_articles(docs)
    nav = [{"Home": "index.md"}, {"Start here": "start-here.md"}, {"All lessons": "lessons.md"}]
    nav.append({"Articles": ["articles/index.md"] + [{x["title"]: x["src"]} for x in articles[::-1]]})
    for folder, name, _ in FIELDS:
        pages = [f"{folder}/index.md"]
        pages += [{f"{x['day']:03d} · {x['title']}": x["src"]} for x in lessons if x["folder"] == folder]
        nav.append({name: pages})
    nav += [{"Roadmap": "roadmap.md"}, {"Glossary": "glossary.md"}, {"Tags": "tags.md"}, {"About 0xjbr": "about.md"}]
    config.nav = nav
    return config


def nice_date(date):
    return f"{date.day} {date:%B %Y}"


def byline(entry, page):
    if entry in articles:
        return f'<b>Article</b><span>By <a href="{get_relative_url("about/", page.url)}">Saud Aljabri (0xjbr)</a></span>'
    return f'<b>Day {entry["day"]}</b><span>{html.escape(entry["field"])}</span>'


def on_page_markdown(markdown, page, config, files):
    lesson = next((x for x in lessons + articles if x["src"] == page.file.src_uri), None)
    if not lesson:
        return markdown
    page.meta.setdefault("description", lesson["summary"])
    minutes = max(1, round(len(re.findall(r"\w+", markdown)) / 180))
    summary = f'<p class="lead">{html.escape(lesson["summary"])}</p>\n\n' if lesson["summary"] else ""
    return (
        f'<p class="lesson-meta">{byline(lesson, page)}'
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
        if kind == "articles":
            return lesson_list(articles[::-1], page, "The first article is coming soon.")
        mine = [x for x in newest if x["folder"] == folder]
        return lesson_list(mine, page, "No lessons here yet. The first one is on its way.")

    content = MARKER.sub(fill, content)
    article = next((x for x in articles if x["src"] == page.file.src_uri), None)
    if article:
        article["link"] = page.canonical_url
        article["html"] = for_feed(content, page.canonical_url)
    return content


def for_feed(content, address):
    """Article text as other sites need it: full addresses, no header, no heading marks."""
    content = re.sub(r'\A\s*<p class="lesson-meta">.*?</p>\s*<h1.*?</h1>\s*(<p class="lead">.*?</p>)?', "", content, flags=re.S)
    content = re.sub(r'<a class="headerlink".*?</a>', "", content, flags=re.S)
    return re.sub(
        r'\b(href|src)="(?!#|[a-z]+:)([^"]*)"',
        lambda m: f'{m.group(1)}="{urljoin(address, m.group(2))}"', content,
    ).strip()


def feed(items, site):
    rows = []
    for x in items:
        date = dt.datetime.combine(x["date"], dt.time(9), dt.timezone(dt.timedelta(hours=3)))
        rows.append(
            f"<item><title>{html.escape(x['title'])}</title><link>{x['link']}</link>"
            f'<guid isPermaLink="true">{x["link"]}</guid><pubDate>{format_datetime(date)}</pubDate>'
            f"<dc:creator>0xjbr</dc:creator><description>{html.escape(x['summary'])}</description>"
            f"<content:encoded>{html.escape(x['html'])}</content:encoded></item>"
        )
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" '
        'xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f"<channel><title>0xjbr: cybersecurity articles</title><link>{site}</link>"
        "<description>Longer cybersecurity articles by Saud Aljabri (0xjbr).</description><language>en</language>"
        f"{''.join(rows)}</channel></rss>\n"
    )


def on_post_build(config):
    (Path(config.site_dir) / "feed.xml").write_text(feed(articles[::-1], config.site_url), encoding="utf-8")


def on_page_context(context, page, config, nav):
    """Details for search engines and link previews, printed by overrides/main.html."""
    article = next((x for x in articles if x["src"] == page.file.src_uri), None)
    lesson = next((x for x in lessons if x["src"] == page.file.src_uri), None)
    entry, address = article or lesson, page.canonical_url
    author = {**AUTHOR, "@id": f"{config.site_url}about/#0xjbr"}
    if entry:
        schema = {
            "@type": "Article" if article else "LearningResource",
            "headline": entry["title"], "name": entry["title"], "description": entry["summary"],
            "datePublished": str(entry["date"]), "url": address, "inLanguage": "en",
            ("author" if article else "publisher"): author,
        }
    elif page.file.src_uri == "about.md":
        schema = {"@type": "ProfilePage", "url": address, "mainEntity": author}
    elif page.is_homepage:
        schema = {"@type": "WebSite", "name": config.site_name, "url": address, "description": config.site_description, "publisher": author}
    else:
        schema = None
    image = urljoin(config.site_url, (article or {}).get("image") or "assets/img/card.png")
    if article:
        schema["image"] = image
    context["seo"] = {
        "title": entry["title"] if entry else config.site_name if page.is_homepage else f"{page.title} | {config.site_name}",
        "description": page.meta.get("description") or config.site_description,
        "type": "article" if article else "website",
        "image": image,
        "schema": schema and json.dumps({"@context": "https://schema.org", **schema}, ensure_ascii=False).replace("<", "\\u003c"),
    }
    return context


def on_serve(server, config, builder):
    server.watch(str(ROOT / "diagrams"))
    server.watch(str(ROOT / "fields.py"))
    return server
