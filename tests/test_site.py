import sys
import xml.etree.ElementTree as ET
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from unittest import TestCase, mock
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from datetime import date

import build
import discover
from common import OUT, rows, slug
from media import catalog, photos
from refresh import weekly_change


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src"):
                self.links.append(v)


class Site(TestCase):
    @classmethod
    def setUpClass(cls):
        build.build()

    def test_every_internal_link(self):
        for page in OUT.glob("*.html"):
            links = Links()
            links.feed(page.read_text())
            for url in links.links:
                path = urlsplit(url)
                if path.scheme:
                    self.assertEqual(path.scheme, "https")
                else:
                    self.assertTrue((OUT / path.path).exists(), (page, url))

    def test_catalog(self):
        home = (OUT / "index.html").read_text()
        self.assertEqual(home.count("<article "), len(rows("projects")))
        for p in rows("projects"):
            link = slug(p["name"]) + ".html"
            self.assertIn('href="' + link + '"', home)
            self.assertIn("https://github.com/" + p["repo"], (OUT / link).read_text())
        for c in rows("chips"):
            guide = (OUT / ("chip-" + c["id"].lower() + ".html")).read_text()
            self.assertIn("<article ", guide)
            for p in rows("projects"):
                self.assertEqual(
                    'href="' + slug(p["name"]) + '.html"' in guide,
                    c["id"] in p["chips"].split(),
                )
        for svg in OUT.glob("*.svg"):
            ET.parse(svg)

    def test_no_extra_hardware(self):
        home = (OUT / "index.html").read_text()
        self.assertIn('id="bare"', home)
        self.assertEqual(home.count('data-bare="1"'), len(rows("board-only")))
        for p in rows("projects"):
            demo = build.board_demos.get(p["repo"])
            page = (OUT / (slug(p["name"]) + ".html")).read_text()
            self.assertEqual('class="starter"' in page, bool(demo))
            if demo:
                self.assertIn(escape(demo), home)
                self.assertIn(escape(demo), page)
                self.assertIn('href="./?bare=1"', page)
        for repo in (
            "francescopace/espectre",
            "ESPresense/ESPresense",
            "esphome/bluetooth-proxies",
        ):
            self.assertIn(repo, build.board_demos)
        self.assertNotIn("wled/WLED", build.board_demos)

    def test_gallery_and_cover(self):
        home = (OUT / "index.html").read_text()
        self.assertIn('id="images"', home)
        self.assertEqual(home.count('class="cover '), len(photos))
        for p in rows("projects"):
            page = (OUT / (slug(p["name"]) + ".html")).read_text()
            items = photos.get(p["repo"], [])
            self.assertEqual(page.count("<figure "), len(items))
            self.assertIn(f'src="{p["art"]}.svg"', page)
            self.assertEqual("<dialog " in page, bool(items))
            if items:
                self.assertIn(escape(items[0]["image"]), home)
                self.assertEqual(len({item["image"] for item in items}), len(items))
                for item in items:
                    self.assertIn(escape(item["source"]), page)
                    self.assertIn(escape(item["image"]), page)

    def test_untrusted_media(self):
        for url in [
            "http://example.org/test.png",
            "https://unknown.example/pic.jpg",
            "https://raw.githubusercontent.com/owner/repo/main/photo.jpg",
        ]:
            invalid = dict(rows("media")[0], image=url)
            with (
                mock.patch("media.rows", side_effect=[rows("projects"), [invalid]]),
                self.assertRaises(ValueError),
            ):
                catalog()

    def test_weekly_change(self):
        fresh = {"a": {"stars": 31}, "b": {"stars": 2}}
        history = {
            "2026-12-01": {"a": 10},
            "2026-12-02": {"a": 17},
            "2026-12-03": {"b": 1},
        }
        history = weekly_change(fresh, history, date(2026, 12, 9))
        self.assertEqual(fresh["a"]["week"], 14)
        self.assertNotIn("week", fresh["b"])
        self.assertNotIn("2026-12-01", history)
        self.assertEqual(history["2026-12-09"]["b"], 2)

    def test_dedup(self):
        hits = [
            ("A", "https://github.com/RUVNET/ruview"),
            ("B", "https://github.com/new/repo"),
            ("C", "https://github.com/New/repo/issues/1"),
            ("D", "javascript:alert()"),
        ]
        result = [("GitHub", hits, None)]
        seen = {}
        self.assertEqual(len(discover.shortlist(result, seen)), 1)
        self.assertFalse(discover.shortlist(result, seen))

    def test_atom_and_rss(self):
        now = discover.NOW.isoformat()
        for xml in [
            f'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>ESP32</title><published>{now}</published><link href="https://example.org"/></entry></feed>',
            f"<rss><channel><item><title>ESP32</title><pubDate>{now}</pubDate><link>https://example.org</link></item></channel></rss>",
        ]:
            with mock.patch.object(discover, "get", return_value=xml.encode()):
                self.assertEqual(
                    discover.feed("fixture", True), [("ESP32", "https://example.org")]
                )

    def test_x_is_optional(self):
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertNotIn("X", discover.sources())
        with (
            mock.patch.dict("os.environ", {"X_BEARER_TOKEN": "fixture"}),
            mock.patch.object(discover, "get", return_value=b'{"data":[{"id":"123"}]}'),
        ):
            self.assertEqual(
                discover.sources()["X"](),
                [("X post 123", "https://x.com/i/status/123")],
            )
