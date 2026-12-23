"""Shared silicon specifications, project presets and accessible static comparison."""

from html import escape as e

from common import chip, rows

goals = rows("builds")
requirements = {
    "wifi": "Wi-Fi",
    "dualband": "5 GHz Wi-Fi",
    "ble": "Bluetooth LE",
    "classic": "Classic Bluetooth",
    "mesh": "Thread or Zigbee",
    "usb": "Programmable USB",
    "ram": "PSRAM support",
    "dual": "Dual-core CPU",
}


def features(c):
    enabled = {
        "wifi": c["wifi"] != "None",
        "dualband": c["wifi"] == "6 dual",
        "ble": "LE" in c["bluetooth"],
        "classic": "Classic" in c["bluetooth"],
        "mesh": c["mesh"] == "Yes",
        "usb": c["usb"] != "None",
        "ram": c["psram"] == "Yes",
        "dual": "2" in c["cores"],
    }
    return [name for name in requirements if enabled[name]]


def datasheet(c):
    part = "esp8684" if c["id"] == "C2" else chip(c["id"]).lower()
    return f"https://documentation.espressif.com/{part}_datasheet_en.pdf"


def wifi(c):
    return {
        "4": "2.4 GHz · Wi-Fi 4",
        "6": "2.4 GHz · Wi-Fi 6",
        "6 dual": "2.4 & 5 GHz · Wi-Fi 6",
        "None": "None",
    }[c["wifi"]]


def wireless(c):
    parts = [wifi(c) if c["wifi"] != "None" else "No Wi-Fi"]
    parts.append(
        "Bluetooth " + c["bluetooth"] if c["bluetooth"] != "None" else "No Bluetooth"
    )
    if c["mesh"] == "Yes":
        parts.append("802.15.4")
    return " · ".join(parts)


def validate(chips):
    ids = {c["id"] for c in chips}
    assert len({g["id"] for g in goals}) == len(goals)
    assert set(goals[0]["choices"].split()) == ids
    for goal in goals:
        choices = goal["choices"].split()
        assert choices and len(choices) == len(set(choices)) and set(choices) <= ids, (
            goal
        )
    for c in chips:
        assert all(c.values()) and None not in c
        assert c["mesh"] in {"Yes", "No"} and c["psram"] in {"Yes", "No"}
        assert c["bluetooth"] in {"None", "LE", "Classic + LE"}
        assert c["usb"] in {"None", "Full speed", "High speed", "High + full speed"}
        assert all(int(c[k]) > 0 for k in ("mhz", "sram", "gpio"))


def picker(chips, counts, projects, icon):
    options = "".join(
        f'<option value="{g["id"]}" data-choices="{g["choices"]}" data-tip="{e(g["tip"])}">{e(g["label"])}</option>'
        for g in goals
    )
    named = "".join(
        f'<option value="project-{p["id"]}" data-project="{p["id"]}" data-choices="{p["chips"]}" data-kit="{e(p["kit"])}" data-tip="{e(p["note"])}">{e(p["name"])}</option>'
        for p in sorted(projects, key=lambda p: p["name"].casefold())
    )
    checks = "".join(
        f'<label><input type="checkbox" value="{key}">{label}</label>'
        for key, label in requirements.items()
    )
    templates = ""
    for c in chips:
        code = c["id"]
        templates += f'''<template id="pick-{code}" data-features="{" ".join(features(c))}" data-name="{chip(code)}">
        <div class="result-name"><div class="meta">Recommended chip</div>
        <h2>{chip(code)}</h2><strong>{e(c["board"])}</strong></div>
        <p>{e(c["advice"])}</p>
        <div class="actions"><a class="primary" href="chip-{code.lower()}.html">Board &amp; buying guide {icon("next")}</a>
        <a class="pick-projects" href="./?chip={code}">{counts[code]} projects</a></div></template>'''
    return f"""<section id="picker" hidden aria-label="ESP32 buying assistant">
    <form id="criteria">
    <label for="build">What are you building?</label>
    <div class="select"><select id="build"><optgroup label="Project ideas">{options}</optgroup><optgroup label="Projects in the directory">{named}</optgroup></select>{icon("down")}</div>
    <fieldset><legend>Required features <span>Select any</span></legend>{checks}</fieldset>
    <button id="start-over" type="reset">Reset choices</button>
    </form>
    <div id="result" aria-live="polite" aria-atomic="true">
      <img class="pcb" src="board.svg" alt="" width="126" height="108">
      <div id="recommendation"></div><p id="buy-tip"></p>
      <div id="alternatives"></div>
    </div>{templates}</section>"""


def comparison(chips, counts):
    def cells(c):
        key = c["id"]
        return {
            "Best for": e(c["use"]),
            "CPU": c["cpu"],
            "Main cores": c["cores"],
            "Max clock": c["mhz"] + " MHz",
            "Main SRAM": c["sram"] + " KB",
            "PSRAM support": c["psram"],
            "Wi-Fi": e(wifi(c)),
            "Bluetooth": e(c["bluetooth"]),
            "Zigbee / Thread": c["mesh"],
            "USB OTG": c["usb"],
            "Max GPIOs": c["gpio"],
            "Example board": e(c["board"]),
            "Projects": f'<a href="./?chip={key}">{counts[key]} projects</a>',
            "Espressif": f'<a href="{datasheet(c)}" aria-label="{chip(key)} datasheet PDF">Datasheet ↗</a>',
        }

    specs = {c["id"]: cells(c) for c in chips}
    toggles = "".join(
        f'<button type="button" data-compare="{key}" aria-pressed="true">{chip(key)}</button>'
        for key in specs
    )
    head = "".join(
        f'<th scope="col" data-chip="{key}"><a href="chip-{key.lower()}.html">{chip(key)} →</a></th>'
        for key in specs
    )
    body = ""
    for label in next(iter(specs.values())):
        values = "".join(
            f'<td data-chip="{key}">{col[label]}</td>' for key, col in specs.items()
        )
        body += f'<tr><th scope="row">{label}</th>{values}</tr>'
    return f"""<section id="compare" aria-labelledby="comparison-title">
    <h2 id="comparison-title">Compare chips side by side</h2>
    <div id="comparison-controls" hidden>
      <div class="table-tools"><span id="selection" aria-live="polite"></span>
      <button id="suggested">Compare picks</button><button id="show-all">Show all {len(chips)}</button>
      <label><input type="checkbox" id="diff">Differences only</label></div>
      <div class="chip-options" role="group" aria-label="Choose chips to compare">{toggles}</div>
    </div>
    <div class="sheet" tabindex="0" role="region" aria-label="ESP32 specifications, scroll for more chips">
      <table><thead><tr><th scope="col">Feature</th>{head}</tr></thead><tbody>{body}</tbody></table>
    </div>
    <p id="scroll-note" hidden>Scroll sideways to see more chips.</p>
    <details class="legend"><summary>How to read the specs</summary>
    <p>The picker narrows a curated list of suitable chips to those with every feature you select. It shows up to four in preference order. Named projects use their listed chip families. Always check the exact board, firmware and ports.</p>
    <p>Figures describe the chip. Development boards can expose fewer pins, use some for flash or ship without optional PSRAM. Check the full module code and board schematic before buying.</p>
    <p>Main SRAM excludes separate low-power and RTC memory. Some RAM is reserved for cache and firmware. Core counts cover the main CPU only. Clocks are family maximums and can vary with silicon revision, especially on the P4.</p>
    <p>USB OTG lets firmware act as a USB peripheral or host. A serial programming port alone can’t do this. LE means Bluetooth Low Energy. Zigbee and Thread require a compatible software stack as well as the 802.15.4 radio.</p>
    <p>Sources are the linked Espressif datasheets. The P4 and S31 documents are preliminary. Check the latest revision and the software support for your board.</p></details>
    </section>"""
