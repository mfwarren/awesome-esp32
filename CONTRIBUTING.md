# Suggest a project

[Open a suggestion](https://github.com/mfwarren/awesome-esp32/issues/new?template=suggest.yml) with a link to the source, the actual board used and one reason someone would want to try it. A demo or a build log is particularly helpful. Disclose any relationship to the maker or seller.

## Send a pull request

1. Check the catalog for an existing entry, including former repository names.
2. Add one line to [data/projects.psv](data/projects.psv). Keep the field order in its header. Use plain text, no pipe characters or embedded newlines. Use a direct GitHub owner/name, a concise unique title and an optional HTTPS link to a demo or companion resource.
3. Choose an existing topic and illustration from [scripts/art.py](scripts/art.py). Add an original illustration if none fits. If there is a suitable project photo or screenshot, add its source to the media catalog below.
4. List known chip IDs separated by spaces, with the primary chip first. Use 32 for the original ESP32. Mention exact modules, sensors, services and practical limitations. Cite the hardware evidence in your pull request.
5. Run `python3 scripts/build.py` and `python3 -m unittest discover -s tests -v`. Include the regenerated README. The deploy job refreshes repository stats.

## How to classify an entry

| Kind | What the reader gets |
| --- | --- |
| Build | A working device or firmware they can reproduce |
| Experiment | A technique with interesting limits or incomplete support |
| Library | A component to integrate into another project |
| Tool | A development environment, installer or diagnostic aid |

Beginner projects use ready-made boards or simple connections. Intermediate projects need wiring, configuration or some programming. Advanced entries may require custom hardware, specialist tools, training a model or controlled test conditions.

Please describe the smallest demonstrated result. Explain any gap between that and what the project hopes to do. We exclude unsubstantiated claims, link farms, paid placement and instructions for invasive or unauthorized use.

## No extra hardware

Add a row to [data/board-only.psv](data/board-only.psv) when a reader can do something useful with **one compatible development board and a USB cable**. Describe the specific demo in one or two sentences. This text appears on filtered cards and project pages.

An existing computer, phone, Wi-Fi network or software service is fine. Mention any such requirements, including Home Assistant or MQTT. Exclude demos that require a display, sensors, another board, external wiring, special peripherals or a particular accessory kit. If a larger build needs more parts, make the limits of the single-board demo explicit.

## Photos and screenshots

Use [data/media.psv](data/media.psv) for reviewed previews. The first row for a repository is the cover. Additional rows appear in the gallery in order. Keep the fallback illustration for every entry.

- Prefer a finished device in use, then a screenshot of the software running. Identify renders, example hardware and video thumbnails accurately. Skip logos, badges, stock art and private details.
- Link the original host over HTTPS. For GitHub files, use raw.githubusercontent.com with the full 40-character commit SHA. The build derives the file link and repository credit. For other sources, provide an explicit credit and a link to the creator’s page or video. Only reviewed hosts in the [media script](scripts/media.py) are accepted.
- Write a short caption that works as alt text. Leave the frame field empty for a centered cover, use two percentages such as `50% 35%` for a focal point or `contain` to show the entire frame. Check both the card and full image on a phone.
- Respect source terms and credits. Send a correction or removal request via [Issues](https://github.com/mfwarren/awesome-esp32/issues) with the project and image link.
