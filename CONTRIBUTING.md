# Suggest a project

[Open a suggestion](https://github.com/mfwarren/awesome-esp32/issues/new?template=suggest.yml) with a link to the source, the actual board used and one reason someone would want to try it. A demo or a build log is particularly helpful. Disclose any relationship to the maker or seller.

## Send a pull request

1. Check the catalog for an existing entry, including former repository names.
2. Add one line to [data/projects.psv](data/projects.psv). Keep the field order in its header. Use plain text, no pipe characters or embedded newlines. Use a direct GitHub owner/name, a concise unique title and an optional HTTPS link to a demo or companion resource.
3. Choose an existing topic and illustration from [scripts/art.py](scripts/art.py). Add an original illustration if none fits. Do not copy images from the project.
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
