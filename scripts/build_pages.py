"""Build the generated parts of the site before Quarto renders it.

Quarto runs this automatically (see `pre-render` in _quarto.yml), so you never
need to run it by hand. It writes three files that the pages include:

  _announcements.md   every file in announcements/, newest first
  _schedule.md        the week-by-week rows on the Schedule page
  _schedule-data.html the schedule as data, for the "This week" box

Files that start with an underscore are not rendered as pages of their own.
"""
import datetime as dt
import html
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SHOW_ON_FRONT = 5   # newest announcements shown in full; older ones fold away


def read_front_matter(path):
    text = path.read_text(encoding="utf-8")
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        meta = yaml.safe_load(fm) or {}
    return meta, body.strip()


def as_date(value, where):
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    try:
        return dt.date.fromisoformat(str(value).strip())
    except ValueError:
        raise SystemExit(f"{where}: date should look like 2027-01-11, got {value!r}")


# ---------------------------------------------------------------- announcements
def announcement_block(meta, body, path):
    date = as_date(meta.get("date"), path.name)
    title = meta.get("title", "")
    pinned = bool(meta.get("pinned", False))
    classes = ".announcement" + (" .pinned" if pinned else "")
    pin = '<span class="ann-pin">Pinned</span>' if pinned else ""
    return (
        f'::: {{{classes} data-date="{date.isoformat()}"}}\n'
        f'```{{=html}}\n<div class="ann-meta"><span>{date:%a %b} {date.day}, {date.year}</span>{pin}</div>\n```\n'
        f"### {title} {{.unnumbered .unlisted}}\n\n{body}\n\n:::\n"
    )


def build_announcements():
    items = []
    for path in sorted((ROOT / "announcements").glob("*.md")):
        if path.name.startswith("_"):      # _TEMPLATE.md and friends
            continue
        meta, body = read_front_matter(path)
        if meta.get("draft"):
            continue
        items.append((as_date(meta.get("date"), path.name), bool(meta.get("pinned")), path.name, meta, body, path))

    items.sort(key=lambda t: (t[0], t[2]), reverse=True)
    pinned = [i for i in items if i[1]]
    rest = [i for i in items if not i[1]]
    front, older = rest[:SHOW_ON_FRONT], rest[SHOW_ON_FRONT:]

    out = [announcement_block(m, b, p) for *_, m, b, p in pinned + front]
    if not items:
        out.append("_No announcements yet._\n")
    if older:
        out.append(f'::: {{.older-announcements}}\n```{{=html}}\n<details class="older-announcements"><summary>Older announcements ({len(older)})</summary>\n```\n')
        out += [announcement_block(m, b, p) for *_, m, b, p in older]
        out.append("```{=html}\n</details>\n```\n:::\n")
    (ROOT / "_announcements.md").write_text("\n".join(out), encoding="utf-8")


# --------------------------------------------------------------------- schedule
def build_schedule():
    data = yaml.safe_load((ROOT / "schedule.yml").read_text(encoding="utf-8"))
    first = as_date(data["first-monday"], "schedule.yml first-monday")
    rows, js_weeks = [], []
    rows.append(
        '```{=html}\n<div class="schedule-head"><div>Week</div><div>Monday</div>'
        "<div>Wednesday</div><div>Reading</div><div></div></div>\n```\n"
    )
    for w in data["weeks"]:
        n = int(w["week"])
        mon = as_date(w["dates"], f"week {n}") if "dates" in w else first + dt.timedelta(weeks=n - 1)
        wed = mon + dt.timedelta(days=2)
        span = f"{mon:%b} {mon.day} – {wed:%b} {wed.day}" if mon.month != wed.month else f"{mon:%b} {mon.day}–{wed.day}"
        if w.get("unit"):
            rows.append(f'```{{=html}}\n<div class="unit-label">{html.escape(w["unit"])}</div>\n```\n')
        tags = "".join(f'<span class="tag tag-{t}">{t}</span>' for t in w.get("tags", []))
        buttons = []
        for link in w.get("links", []):
            text = html.escape(link["text"])
            if link.get("href"):
                buttons.append(f'<a class="btn-course" href="{html.escape(link["href"])}">{text}</a>')
            else:
                buttons.append(f'<span class="btn-course soon">{text} · soon</span>')
        rows.append(
            f'::: {{.week-row #week-{n} data-start="{mon.isoformat()}"}}\n'
            f'```{{=html}}\n<div class="wk"><b>Week {n}</b>{span}<div>{tags}</div></div>\n```\n'
            f'::: {{.day}}\n[Mon]{{.day-name}}\n\n{w.get("mon", "")}\n:::\n'
            f'::: {{.day}}\n[Wed]{{.day-name}}\n\n{w.get("wed", "")}\n:::\n'
            f'::: {{.reading}}\n{w.get("reading", "")}\n:::\n'
            f'```{{=html}}\n<div class="links">{"".join(buttons)}</div>\n```\n'
            f":::\n"
        )
        js_weeks.append({"week": n, "start": mon.isoformat(), "mon": w.get("mon", ""),
                         "wed": w.get("wed", ""), "reading": w.get("reading", "")})

    (ROOT / "_schedule.md").write_text("\n".join(rows), encoding="utf-8")
    (ROOT / "_schedule-data.html").write_text(
        "<script>window.COURSE_WEEKS = " + json.dumps(js_weeks, ensure_ascii=False) + ";</script>\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    build_announcements()
    build_schedule()
