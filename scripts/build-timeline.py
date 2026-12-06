#!/usr/bin/env python3
"""Build TIMELINE.md, the README timeline section, and the index.html
Timeline block from docs/timeline/*.md.

Stdlib only. Run from anywhere: python3 scripts/build-timeline.py
Each entry is docs/timeline/YYYY-MM-DD-slug.md with frontmatter:
  title, url, author, date (YYYY-MM-DD)   required
  org, pr, note                           optional
Entries are sorted oldest to newest (date, then file name).
"""
import datetime
import html
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ENTRIES = os.path.join(ROOT, "docs", "timeline")
REPO = os.environ.get("GITHUB_REPOSITORY", "angelaedora/software-factory")
START, END = "<!-- timeline:start -->", "<!-- timeline:end -->"
README_MAX = 8  # above this, README shows the latest few and links to TIMELINE.md
README_TAIL = 5
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
REQUIRED = ("title", "url", "author", "date")


def parse_value(raw):
    raw = raw.strip()
    if raw.startswith('"'):
        return json.loads(raw)
    if raw.startswith("'") and raw.endswith("'"):
        return raw[1:-1].replace("''", "'")
    return raw


def load(path):
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise ValueError("missing frontmatter")
    meta = {}
    for line in m.group(1).split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        k, sep, v = line.partition(":")
        if not sep:
            raise ValueError("bad frontmatter line: %r" % line)
        meta[k.strip()] = parse_value(v)
    for k in REQUIRED:
        if not meta.get(k):
            raise ValueError("missing required field: " + k)
    meta["_date"] = datetime.date.fromisoformat(meta["date"])
    if meta.get("pr"):
        meta["pr"] = int(meta["pr"])
    return meta


def entries():
    out, errors = [], []
    for name in sorted(os.listdir(ENTRIES)):
        if not re.match(r"\d{4}-\d{2}-\d{2}-.+\.md$", name):
            continue
        try:
            meta = load(os.path.join(ENTRIES, name))
            if not name.startswith(meta["date"]):
                raise ValueError("file name date does not match date field")
            meta["_file"] = name
            out.append(meta)
        except Exception as e:  # collect all problems, then fail
            errors.append("%s: %s" % (name, e))
    if errors:
        sys.exit("Invalid timeline entries:\n  " + "\n  ".join(errors))
    out.sort(key=lambda e: (e["_date"], e["_file"]))
    return out


def esc(s):
    return s.replace("[", "\\[").replace("]", "\\]")


def render(items):
    """One blockquote: GitHub draws the vertical line, each entry starts with a dot."""
    blocks = []
    for e in items:
        who = e["author"] + (", " + e["org"] if e.get("org") else "")
        when = "%s %d" % (MONTHS[e["_date"].month - 1], e["_date"].year)
        if e.get("pr"):
            when += " · [PR #%d](https://github.com/%s/pull/%d)" % (e["pr"], REPO, e["pr"])
        blocks.append("> ● **[%s](%s)**<br>%s<br>%s" % (esc(e["title"]), e["url"], who, when))
    return "\n>\n".join(blocks)



def html_esc(s):
    return html.escape(s, quote=True)


def render_html(items):
    """Full-list HTML for the Pages site. Markers are included."""
    lis = []
    for e in items:
        who = e["author"] + (", " + e["org"] if e.get("org") else "")
        when = "%s %d" % (MONTHS[e["_date"].month - 1], e["_date"].year)
        pr = ""
        if e.get("pr"):
            href = "https://github.com/%s/pull/%d" % (REPO, e["pr"])
            pr = ' <a class="tl-pr" href="%s">PR #%d</a>' % (html_esc(href), e["pr"])
        lis.append(
            "    <li>\n"
            '      <a class="tl-title" href="%s">%s</a>\n'
            '      <p class="tl-who">%s</p>\n'
            '      <p class="tl-when">%s%s</p>\n'
            "    </li>"
            % (html_esc(e["url"]), html_esc(e["title"]), html_esc(who), html_esc(when), pr)
        )
    inner = "\n".join(lis)
    return (
        "%s\n"
        '<section id="timeline">\n'
        "  <h2>Timeline</h2>\n"
        "  <p>The talks and papers behind this guide, oldest to newest.</p>\n"
        '  <ol class="timeline">\n'
        "%s\n"
        "  </ol>\n"
        "</section>\n"
        "%s" % (START, inner, END)
    )


def update_marked(path, block, required=True):
    """Replace the START..END span in path with block. Idempotent."""
    if not os.path.exists(path):
        if required:
            sys.exit("Missing %s" % path)
        return
    text = open(path, encoding="utf-8").read()
    if START in text and END in text:
        pre, rest = text.split(START, 1)
        _, post = rest.split(END, 1)
        new = pre.rstrip("\n") + "\n\n" + block + post
    elif required:
        sys.exit("%s is missing %s / %s markers" % (path, START, END))
    else:
        new = text.rstrip("\n") + "\n\n" + block + "\n"
    write_if_changed(path, new)



def write_if_changed(path, content):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != content:
        open(path, "w", encoding="utf-8", newline="\n").write(content)


def main():
    items = entries()
    if not items:
        sys.exit("No entries in docs/timeline/")
    timeline = (
        "# Timeline\n\n"
        "The talks and papers behind this repo, oldest to newest. "
        "Generated by `scripts/build-timeline.py` from `docs/timeline/`; do not edit by hand.\n\n"
        "**Add a source:** create `docs/timeline/YYYY-MM-DD-slug.md` with frontmatter "
        "`title`, `url`, `author`, `org`, `date` (and optionally `pr`, `note`). "
        "After merge, the `timeline` workflow regenerates this file, the README section, and the Timeline on the Pages site; "
        "to preview locally run `python3 scripts/build-timeline.py`.\n\n"
        + render(items) + "\n"
    )
    write_if_changed(os.path.join(ROOT, "TIMELINE.md"), timeline)

    shown = items if len(items) <= README_MAX else items[-README_TAIL:]
    section = "%s\n## Timeline\n\n" % START
    if len(items) > len(shown):
        section += "Latest %d of %d sources. The full list is in [TIMELINE.md](TIMELINE.md).\n\n" % (len(shown), len(items))
    section += render(shown) + "\n\nAdd a source by adding a file under `docs/timeline/`; see [TIMELINE.md](TIMELINE.md).\n" + END
    update_marked(os.path.join(ROOT, "README.md"), section, required=True)
    update_marked(os.path.join(ROOT, "index.html"), render_html(items), required=True)
    print("Timeline: %d entries" % len(items))


if __name__ == "__main__":
    main()
