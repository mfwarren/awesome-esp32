"""Generate a GitHub-native directory and static, individually linkable pages."""

import json
import re
import shutil
from html import escape as e
from urllib.parse import quote

import chip_guide
from common import DATA, OUT, REPO, ROOT, URL, chip, guide, rows, slug
from media import art, photos

projects = rows("projects")
chips = rows("chips")
board_entries = rows("board-only")
board_demos = {entry["repo"]: entry["demo"] for entry in board_entries}
stats = json.loads((DATA / "stats.json").read_text())
topics = sorted({p["topic"] for p in projects})
kinds = ["Build", "Experiment", "Library", "Tool"]
levels = ["Beginner", "Intermediate", "Advanced"]
ids = [c["id"] for c in chips]


def icon(name):
    return f'<svg class="i" aria-hidden="true"><use href="icons.svg#{name}"/></svg>'


def page(file, title, desc, body, section="projects"):
    nav = "".join(
        f'<a href="{href}" data-nav="{key}" class="{"active" if key == section else ""}">{label}</a>'
        for key, href, label in [
            ("projects", "./", "Projects"),
            ("chips", "chips.html", "Chip guide"),
            ("saved", "./?saved=1", icon("save") + 'Saved <span id="tally"></span>'),
        ]
    )
    assets = (
        '<link rel="stylesheet" href="guide.css"><script defer src="guide.js"></script>'
        if file == "chips.html"
        else ""
    )
    content = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · Awesome ESP32</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{URL}{file if file != "index.html" else ""}">
<link rel="icon" href="icon.svg"><link rel="stylesheet" href="style.css?v=3"><script defer src="app.js?v=3"></script>{assets}
</head><body><header><div class="wrap"><a class="brand" href="./"><img src="icon.svg" alt="" width="35" height="35">Awesome ESP32</a>
<nav>{nav}</nav><a class="github" href="{REPO}">GitHub {icon("arrow")}</a></div></header>
<main class="wrap">{body}</main>
<footer class="wrap"><span>Curated by <a href="https://www.mattwarren.co/">Matt Warren</a></span>
<a href="{REPO}/issues/new?template=suggest.yml">Suggest a project {icon("arrow")}</a>
<a href="{REPO}/blob/main/SOURCES.md">Sources &amp; credits</a></footer></body></html>'''
    (OUT / file).write_text(content, encoding="utf-8")


def save(p):
    return f'<button class="save" data-save="{p["id"]}" aria-pressed="false" aria-label="Save {e(p["name"])}">{icon("save")}</button>'


def cards(items):
    out = ""
    for p in items:
        fact = stats.get(p["repo"], {})
        stars = fact.get("stars", 0)
        pretty = f"{stars / 1000:.1f}k" if stars >= 1000 else str(stars)
        cs = p["chips"].split()
        hardware = chip(cs[0]) + (f" +{len(cs) - 1}" if len(cs) > 1 else "")
        tags = " · ".join([p["topic"], p["kind"]])
        if fact.get("archived"):
            tags += " · Archived"
        demo = board_demos.get(p["repo"], "")
        attrs = {
            "bare": int(bool(demo)),
            "id": p["id"],
            "images": len(photos.get(p["repo"], [])),
            "topic": p["topic"],
            "level": p["level"],
            "kind": p["kind"],
            "chip": p["chips"],
            "stars": stars,
            "week": fact.get("week", ""),
            "pushed": fact.get("pushed", ""),
            "created": fact.get("created", ""),
            "search": demo + " " + " ".join(p.values()) + " " + " ".join(map(chip, cs)),
        }
        data = " ".join(f'data-{k}="{e(str(v))}"' for k, v in attrs.items())
        out += f'''<article {data}>{art(p)}{save(p)}
<div class="copy"><div class="meta">{e(tags)}</div>
<h2><a href="{p["id"]}.html">{e(p["name"])}</a>{icon("next")}</h2><p><span class="summary">{e(p["summary"])}</span><span class="trial">{e(demo)}</span></p>
<div class="details"><span>{icon("chip")}{hardware}</span><span>{p["level"]}</span>
<span title="{stars:,} GitHub stars">{icon("star")}{pretty if fact else "—"}</span></div></div></article>'''
    return '<div class="grid">' + out + "</div>"


def select(key, label, values):
    options = "".join(f'<option value="{e(k)}">{e(v)}</option>' for k, v in values)
    return f'<label class="select"><select aria-label="{label}" id="{key}">{options}</select>{icon("down")}</label>'


def home():
    search = (
        '<label class="search">'
        + icon("search")
        + '<input id="q" type="search" aria-label="Search projects" placeholder="Search projects, boards, libraries…"><kbd>/</kbd></label>'
    )
    filters = select("chip", "Chip", [("", "All chips")] + [(i, chip(i)) for i in ids])
    for key, label, opts in [
        ("topic", "All categories", topics),
        ("level", "All levels", levels),
    ]:
        filters += select(key, label, [("", label)] + [(o, o) for o in opts])
    tabs = "".join(
        f'<button data-kind="{v}" aria-pressed="{str(v == "").lower()}">{name}</button>'
        for v, name in zip(
            [""] + kinds, ["All", "Builds", "Experiments", "Libraries", "Tools"]
        )
    )
    sorts = [
        ("", "Editor’s picks"),
        ("stars", "Most stars"),
        ("pushed", "Recently active"),
        ("created", "Newest repos"),
    ]
    if any("week" in fact for fact in stats.values()):
        sorts.append(("week", "Stars gained · 7d"))
    sort = select("sort", "Sort projects", sorts)
    desc = f"Explore {len(projects)} hand-picked ESP32 projects, experiments and tools across {len(chips)} chip families."
    page(
        "index.html",
        "Project explorer",
        desc,
        f"""
<section class="intro"><div><h1>Find your next build<span>.</span></h1><p>{desc}</p></div>
<button id="random" class="primary">{icon("shuffle")} Surprise me</button></section>
<div id="filters">{search}{filters}</div>
<div class="bar"><div class="tabs">{tabs}</div><div class="right"><div class="options">
<label><input id="bare" type="checkbox" aria-describedby="bare-info">No extra hardware</label>
<label><input id="images" type="checkbox">With images</label></div>
<span id="count" aria-live="polite"></span><button id="clear" hidden>Reset</button>{sort}</div></div>
<p id="bare-info" hidden>Try these with one compatible development board and a USB cable. Some need a computer, phone, Wi-Fi router or software such as Home Assistant.</p>
<div id="empty" hidden></div>{cards(projects)}""",
    )


def project_page(p):
    fact = stats.get(p["repo"])
    source = "https://github.com/" + p["repo"]
    info = ""
    if fact:
        status = "Archived · " if fact["archived"] else ""
        if "week" in fact:
            status += f"{fact['week']:+,} stars in 7 days · "
        info = f"""<small>{status}{fact["stars"]:,} GitHub stars · Last push {fact["pushed"]} · Checked {fact["checked"]}</small>"""
    link_label = "Watch demo" if "youtube.com/watch" in p["demo"] else "Companion link"
    extra = (
        f'<a class="secondary" href="{e(p["demo"])}">{link_label} {icon("arrow")}</a>'
        if p["demo"]
        else ""
    )
    hardware = "".join(
        f'<a class="pill" href="chip-{c.lower()}.html">{chip(c)} {icon("next")}</a>'
        for c in p["chips"].split()
    )
    demo = board_demos.get(p["repo"])
    starter = (
        f'<aside class="starter"><a href="./?bare=1">No extra hardware {icon("next")}</a><p>{e(demo)}</p></aside>'
        if demo
        else ""
    )
    related = sorted(
        (q for q in projects if q != p),
        key=lambda q: (
            4 * (q["topic"] == p["topic"])
            + 2 * (p["chips"].split()[0] in q["chips"].split())
            + (q["kind"] == p["kind"])
        ),
        reverse=True,
    )
    if p["id"] == "nomodem":
        related.sort(key=lambda q: q["id"] not in ("esp-sdr", "esp-web-sdr"))
    page(
        p["id"] + ".html",
        p["name"],
        p["summary"],
        f'''
<a class="back" href="./">← All projects</a>
<section class="feature"><div>{art(p, detail=True)}{save(p)}</div>
<div><div class="meta">{e(p["topic"])} · {p["kind"]} · {p["level"]}</div><h1>{e(p["name"])}</h1>
<p>{e(p["summary"])}</p><div class="actions"><a class="primary" href="{source}">View repository {icon("arrow")}</a>{extra}</div>{info}</div></section>
<section class="notes"><div><h2>What you’ll need</h2><p>{e(p["kit"])}</p><div class="actions">{hardware}</div><a class="back" style="margin:0" href="chips.html?build=project-{p["id"]}">Check chip compatibility →</a>{starter}</div>
<div><h2>Before you start</h2><p>{e(p["note"])}</p></div></section><h2>Explore related projects</h2>{cards(related[:3])}''',
    )


def chip_pages():
    counts = {}
    items = ""
    for c in chips:
        key = c["id"]
        name = chip(key)
        file = f"chip-{key.lower()}.html"
        matches = [p for p in projects if key in p["chips"].split()]
        counts[key] = len(matches)
        items += f'''<a class="board" href="{file}"><div class="meta">{c["cpu"]} · {len(matches)} projects</div>
<h2>{name} {icon("next")}</h2><strong>{e(c["use"])}</strong><p>{e(chip_guide.wireless(c))}</p></a>'''
        page(
            file,
            name,
            c["use"],
            f'''<a class="back" href="chips.html#guides">← Chip guide</a><section class="boardintro">
<div class="meta">{c["cpu"]} · {e(chip_guide.wireless(c))}</div><h1>{name}</h1><h2>{e(c["use"])}</h2><p>{e(c["note"])}</p>
<h3>{c["board"]}</h3><div class="actions"><a class="primary" href="{guide(c)}">Espressif guide {icon("arrow")}</a>
<a class="secondary" href="https://www.digikey.com/en/products/result?keywords={quote(c["board"])}">Find on DigiKey {icon("arrow")}</a>
<a class="secondary" href="https://www.mouser.com/c/?q={quote(c["board"])}">Find on Mouser {icon("arrow")}</a></div>
<a href="{chip_guide.datasheet(c)}">Chip datasheet (PDF) ↗</a><br>
<small>Distributor searches are unpaid. Verify the module suffix, board revision and availability.</small></section>
<h2>{len(matches)} projects for {name}</h2>{cards(matches)}''',
            "chips",
        )
    page(
        "chips.html",
        "Which ESP32 should I buy?",
        "Find a development board for your project and compare ESP32 processors, memory, Wi-Fi, Bluetooth, USB and GPIOs side by side.",
        f"""
<section class="intro guide-intro"><div><h1>Which ESP32 should I buy<span>?</span></h1><p>Pick a project, check the features you need and compare {len(chips)} chip families.</p></div>
<a class="secondary" href="#compare">Compare specs ↓</a></section>
{chip_guide.picker(chips, counts, projects, icon)}
{chip_guide.comparison(chips, counts)}
<div id="guides"><h2>All chip guides</h2><p>See board options, where to buy and projects for each family.</p></div>
<div class="grid">{items}</div>""",
        "chips",
    )


def readme():
    lines = [
        "# Awesome ESP32",
        "",
        f"**[Explore the interactive directory]({URL})** · [Find a board]({URL}chips.html) · [Compare {len(chips)} chips]({URL}chips.html#compare) · [Suggest a project]({REPO}/issues/new?template=suggest.yml)",
        "",
        f"{len(projects)} projects, libraries and experiments for the ESP32. Pick a goal below or search the site by board, skill level and parts you already have.",
        "",
        "## Start with a question",
        "",
        f"- [What works with no extra hardware?]({URL}?bare=1) Try [ESPectre]({URL}espectre.html) for Wi-Fi motion sensing or [ESPresense]({URL}espresense.html) for Bluetooth proximity.",
        f"- [Can Wi-Fi detect movement through a wall?]({URL}ruview.html) Compare RuView with [Espressif’s CSI examples]({URL}esp-csi.html).",
        f"- [Can a Wi-Fi chip act as an LTE modem?]({URL}nomodem.html) See NoModem’s lab experiment and the [receiver it builds on]({URL}esp-sdr.html).",
        f"- [Where can you start with a ready-made board?]({URL}?level=Beginner) Try a watch that counts your steps or a pixel clock that reads your notifications.",
        "",
        f"[Browse {len(photos)} projects with photos or screenshots]({URL}?images=1)",
        "",
        "## Browse by interest",
        "",
        " · ".join(
            f"[{t}](#{t.lower().replace(' ', '-').replace('&', '')})" for t in topics
        ),
        "",
        "## Chip guides",
        "",
        " · ".join(f"[{chip(i)}]({URL}chip-{i.lower()}.html)" for i in ids),
        "",
        "Chip tags are starting points. Check the linked hardware notes before buying a board. The project name opens its source repository.",
        "",
    ]
    for t in topics:
        lines += ["## " + t, ""]
        for p in projects:
            if p["topic"] == t:
                lines.append(
                    f"- **[{p['name']}](https://github.com/{p['repo']})** · {p['summary']} [{p['kind']} · {p['level']} · hardware]({URL}{p['id']}.html)"
                )
        lines += [""]
    lines += [
        "## How this list stays current",
        "",
        "A daily [discovery run]("
        + REPO
        + "/actions/workflows/discover.yml) gathers leads for human review. Repository activity on the website refreshes independently of editorial selection.",
        "",
        "[Contribute](CONTRIBUTING.md) · [Sources and licensing](SOURCES.md) · [Maintainer guide](MAINTAINING.md) · [Matt Warren](https://www.mattwarren.co/)",
        "",
    ]
    return "\n".join(lines)


def build():
    assert len(set(ids)) == len(ids)
    chip_guide.validate(chips)
    assert len(board_entries) == len(board_demos), "Duplicate board-only entry"
    assert board_demos.keys() <= {p["repo"] for p in projects}, (
        "Unknown board-only project"
    )
    assert all(entry["demo"] and None not in entry for entry in board_entries)
    seen = set()
    for p in projects:
        assert None not in p and all(v for k, v in p.items() if k != "demo"), p
        p["id"] = slug(p["name"])
        assert p["id"] and p["id"] not in seen and p["repo"].lower() not in seen, p
        assert (
            re.fullmatch(r"[\w.-]+/[\w.-]+", p["repo"])
            and p["kind"] in kinds
            and p["level"] in levels
        ), p
        assert set(p["chips"].split()) <= set(ids) and (
            not p["demo"] or p["demo"].startswith("https://")
        ), p
        seen.update([p["id"], p["repo"].lower()])
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "site", OUT)
    home()
    chip_pages()
    for p in projects:
        project_page(p)
    (ROOT / "README.md").write_text(readme(), encoding="utf-8")
    (OUT / "sitemap.txt").write_text(
        "".join(URL + p.name + "\n" for p in sorted(OUT.glob("*.html")))
    )
    print(
        f"{len(projects)} projects, {len(chips)} guides, {len(list(OUT.glob('*.html')))} pages"
    )


if __name__ == "__main__":
    build()
