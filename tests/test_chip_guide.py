import sys
from html import escape
from pathlib import Path
from unittest import TestCase

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import chip_guide
from common import rows, slug


class ChipGuide(TestCase):
    def setUp(self):
        self.chips = rows("chips")
        self.projects = rows("projects")
        self.counts = {
            c["id"]: sum(c["id"] in p["chips"].split() for p in self.projects)
            for c in self.chips
        }
        self.flags = {c["id"]: set(chip_guide.features(c)) for c in self.chips}

    def matches(self, build, *features):
        goal = next(g for g in chip_guide.goals if g["id"] == build)
        return [
            c for c in goal["choices"].split() if self.flags[c].issuperset(features)
        ]

    def test_capabilities(self):
        self.assertEqual(self.matches("mesh")[0], "H2")
        self.assertEqual(self.matches("mesh", "wifi")[0], "C6")
        self.assertEqual(self.matches("mesh", "dualband"), ["C5"])
        self.assertEqual(self.matches("usb", "dualband"), [])
        self.assertEqual(self.matches("speaker", "classic")[0], "32")
        self.assertNotIn("classic", self.flags["S3"])
        self.assertNotIn("wifi", self.flags["P4"])
        self.assertNotIn("usb", self.flags["C3"])
        self.assertNotIn("ble", self.flags["S2"])
        self.assertIn("usb", self.flags["S2"])
        self.assertIn("classic", self.flags["S31"])

    def test_all_projects_preserve_required_hardware(self):
        for p in self.projects:
            p["id"] = slug(p["name"])
        picker = chip_guide.picker(
            self.chips, self.counts, self.projects, lambda name: ""
        )
        for p in self.projects:
            self.assertIn(
                f'data-project="{p["id"]}" data-choices="{p["chips"]}" data-kit="{escape(p["kit"])}"',
                picker,
            )
        for goal in chip_guide.goals:
            self.assertIn(f'value="{goal["id"]}"', picker)
        for c in self.chips:
            self.assertIn(f'id="pick-{c["id"]}"', picker)

    def test_comparison_contains_all_chips_before_javascript(self):
        markup = chip_guide.comparison(self.chips, self.counts)
        self.assertEqual(markup.count('scope="col"'), len(self.chips) + 1)
        for c in self.chips:
            self.assertIn(chip_guide.datasheet(c), markup)
            self.assertIn(f'data-compare="{c["id"]}"', markup)
            self.assertIn(f'data-chip="{c["id"]}">{c["sram"]} KB', markup)
            self.assertIn(f'data-chip="{c["id"]}">{c["mhz"]} MHz', markup)
