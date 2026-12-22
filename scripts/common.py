import csv
import json
import os
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "public"
REPO = "https://github.com/mfwarren/awesome-esp32"
URL = "https://mfwarren.github.io/awesome-esp32/"


def rows(name):
    with (DATA / (name + ".psv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="|"))


def slug(name):
    return re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")


def chip(c):
    return "ESP32" if c == "32" else "ESP32-" + c


def guide(c):
    return (
        "https://docs.espressif.com/projects/esp-dev-kits/en/latest/"
        + chip(c["id"]).lower().replace("-", "")
        + "/"
        + c["board"].lower()
        + "/index.html"
    )


def get(url, token=None):
    headers = {"User-Agent": "Awesome-ESP32-directory/1.0"}
    if token:
        headers["Authorization"] = "Bearer " + token
    with urllib.request.urlopen(
        urllib.request.Request(url, headers=headers), timeout=18
    ) as response:
        return response.read(5_000_000)


def github(path):
    return json.loads(get("https://api.github.com/" + path, os.getenv("GITHUB_TOKEN")))
