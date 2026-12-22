"""Reviewed external images, with local illustrations for missing or offline media."""

import re
from html import escape as e
from urllib.parse import urlsplit

from art import draw
from common import OUT, rows

HOSTS = {
    "raw.githubusercontent.com",
    "github.com",
    "img.youtube.com",
    "www.openhasp.com",
    "cdn-learn.adafruit.com",
    "raspiaudio.com",
    "trmnl.com",
    "www.espressif.com",
}


def catalog():
    result = {}
    projects = {p["repo"] for p in rows("projects")}
    for item in rows("media"):
        repo, image = item["repo"], item["image"]
        parsed = urlsplit(image)
        if (
            repo not in projects
            or parsed.scheme != "https"
            or parsed.netloc not in HOSTS
            or not item["caption"]
        ):
            raise ValueError(f"Check media entry for {repo}: {image}")
        if not re.fullmatch(r"(?:contain|\d{1,2}% \d{1,2}%)?", item["frame"]):
            raise ValueError(f"Invalid framing for {repo}")
        if parsed.netloc == "raw.githubusercontent.com":
            owner, project, revision, path = parsed.path.lstrip("/").split("/", 3)
            if not re.fullmatch("[a-f0-9]{40}", revision):
                raise ValueError(f"Pin {image} to a commit")
            item["credit"] = item["credit"] or f"{owner}/{project}"
            item["source"] = (
                item["source"]
                or f"https://github.com/{owner}/{project}/blob/{revision}/{path}"
            )
        if not item["credit"] or not item["source"].startswith("https://"):
            raise ValueError(f"Provide a credit and source for {image}")
        result.setdefault(repo, []).append(item)
    return result


photos = catalog()


def picture(item, lazy=True):
    return f'''<img class="photo" src="{e(item["image"])}" alt="{e(item["caption"])}"
        loading="{"lazy" if lazy else "eager"}" decoding="async" referrerpolicy="no-referrer">'''


def art(p, detail=False):
    svg, color = draw(p["art"])
    (OUT / (p["art"] + ".svg")).write_text(svg)
    fallback = (
        f'<img class="drawing" alt="" width="360" height="174" src="{p["art"]}.svg">'
    )
    items = photos.get(p["repo"], [])
    start = f'<div class="art" style="background-color:{color}">{fallback}'
    if not items:
        return start + "</div>"
    if not detail:
        frame = items[0]["frame"]
        mode = "fit" if frame == "contain" else ""
        position = frame if "%" in frame else "50% 50%"
        count = (
            f'<span class="total"><svg class="i" aria-hidden="true"><use href="icons.svg#images"/></svg>{len(items)}</span>'
            if len(items) > 1
            else ""
        )
        return (
            start
            + f'<div class="cover {mode}" style="--focus:{position}">{picture(items[0])}{count}</div></div>'
        )
    slides = thumbs = ""
    for n, item in enumerate(items):
        label = e(item["caption"])
        hidden = "hidden" if n else ""
        slides += f'''<figure {hidden}><button class="enlarge" aria-label="Enlarge image {n + 1}">{picture(item, n > 0)}
        <span><svg class="i" aria-hidden="true"><use href="icons.svg#expand"/></svg></span></button>
        <figcaption>{label} <a href="{e(item["source"])}">{e(item["credit"])} ↗</a></figcaption></figure>'''
        if len(items) > 1:
            thumbs += f'''<button aria-label="View image {n + 1}. {label}" aria-pressed="{str(n == 0).lower()}">
            <img src="{e(item["image"])}" loading="lazy" decoding="async" referrerpolicy="no-referrer" alt=""></button>'''
    return f'''<div class="gallery">{start}</div>
    <div class="slides" aria-live="polite">{slides}</div><div class="thumbs">{thumbs}</div>
    <dialog aria-label="{e(p["name"])} image viewer"><button class="close" aria-label="Close viewer" autofocus>×</button>
    <img alt="" referrerpolicy="no-referrer"><div class="viewer-row">
    <button class="prev" aria-label="Previous image">←</button>
    <div aria-live="polite"></div>
    <button class="next" aria-label="Next image">→</button></div></dialog></div>'''
