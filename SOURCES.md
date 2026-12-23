# Sources and reuse

The first catalog was assembled on 22 December 2026. Three directories helped surface projects. Each repository carries a CC0 1.0 dedication for its collection.

| Directory | License | What it helped surface |
| --- | --- | --- |
| [s0lness/awesome-esp32](https://github.com/s0lness/awesome-esp32) | [CC0](https://github.com/s0lness/awesome-esp32/blob/main/LICENSE) | Wearables, desk companions, developer tools and the importance of exact board names |
| [hector6872/awesome-esp32](https://github.com/hector6872/awesome-esp32) | [CC0](https://github.com/hector6872/awesome-esp32/blob/main/LICENSE) | Display projects, creative interfaces and visual discovery |
| [agucova/awesome-esp](https://github.com/agucova/awesome-esp) | [CC0](https://github.com/agucova/awesome-esp/blob/main/LICENSE) | Frameworks, firmware and libraries spanning several chip generations |

[CC0](https://creativecommons.org/publicdomain/zero/1.0/) applies only to rights held by the person making the dedication. Each linked project has its own terms. Check those before reusing code, designs, documentation, media or branding. Directory inclusion implies no endorsement or commercial permission. This repository has no separate outbound license yet.

Project descriptions and fallback illustrations are original to this directory. Technical claims come from the linked projects and have not all been reproduced on hardware. Difficulty reflects editorial judgment. Chip tags indicate documented examples or targets and are intentionally non-exhaustive. A chip match alone does not guarantee board compatibility.

## Further references

- [Awesome Python](https://github.com/vinta/awesome-python) inspired the combination of a browsable README and a searchable site. [Awesome JavaScript](https://github.com/sorrycc/awesome-javascript) informed the status labels.
- [RuView](https://github.com/ruvnet/RuView), [ESP-CSI](https://github.com/espressif/esp-csi), [ESP-SDR](https://github.com/ESPARGOS/esp-sdr) and [NoModem](https://github.com/jonathanmuller/NoModem) provide primary project documentation. Radio experiments may require special authorization or a test lab. Respect privacy and obtain consent for sensing projects.
- [Espressif development kits](https://www.espressif.com/en/products/devkits), [SoC portfolio](https://dl.espressif.com/public/Espressif-SoC-Portfolio-2026.pdf) and the individual board guides linked from each chip page are the references for hardware selection.
- GitHub supplies repository stars, archive status and push dates. Dates and stars describe a whole repository, including other platforms. Distributor links are unpaid searches. No stock or price is guaranteed.

## Project images

The [media catalog](data/media.psv) points to images hosted by project maintainers, hardware makers, documentation sites and demo videos. Each gallery caption links to its source. Images remain with their respective owners. The site does not bundle third-party image files. Loading a preview contacts the image host directly, with the referring page withheld. The image count includes examples, screenshots, video previews and labeled renders.

The FluidBox, Cardputer CSI, esp-gbx and IRis previews come via [hector6872’s gallery](https://github.com/hector6872/awesome-esp32/tree/main/media). The WLED table runner is [Erin St Blaine’s Adafruit build](https://learn.adafruit.com/animated-neopixel-table-runner-with-wled). The [Cybobox project by NPUZTY](https://github.com/NPUZTY/cybobox) specifies [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Recheck restrictions before adding any commercial features.

For corrections or removal, [open an issue](https://github.com/mfwarren/awesome-esp32/issues) with the relevant project and image URL.

## Chip specifications and buying advice

The [comparison table](https://mfwarren.github.io/awesome-esp32/chips.html#compare) links each chip to its individual Espressif datasheet. The 23 December 2026 review used the family datasheets for clocks, memory, package pin limits, radios and USB capabilities. Use the [ESP8684 datasheet](https://documentation.espressif.com/esp8684_datasheet_en.pdf) for C2. The [C61](https://documentation.espressif.com/esp32-c61_datasheet_en.pdf) sheet lists 30 programmable GPIOs, which differs from the earlier portfolio chart. Check revision-specific limits on the [P4](https://documentation.espressif.com/esp32-p4_datasheet_en.pdf) and the preliminary [S31](https://documentation.espressif.com/esp32-s31_datasheet_en.pdf).

Project presets are editorial recommendations. Examples draw on [ESPectre](https://github.com/francescopace/espectre), [ESPHome Bluetooth proxies](https://github.com/esphome/bluetooth-proxies), [WLED](https://github.com/wled/WLED), [ESP-SDR](https://github.com/ESPARGOS/esp-sdr) and the [A2DP hardware notes](https://github.com/pschatzmann/ESP32-A2DP/wiki/Supported-Hardware). Check the project’s supported targets and board schematic before ordering. The picker does not check stock or prices.
