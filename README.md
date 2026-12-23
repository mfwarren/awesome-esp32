# Awesome ESP32

**[Explore the interactive directory](https://mfwarren.github.io/awesome-esp32/)** · [Find a board](https://mfwarren.github.io/awesome-esp32/chips.html) · [Compare 11 chips](https://mfwarren.github.io/awesome-esp32/chips.html#compare) · [Suggest a project](https://github.com/mfwarren/awesome-esp32/issues/new?template=suggest.yml)

66 projects, libraries and experiments for the ESP32. Pick a goal below or search the site by board, skill level and parts you already have.

## Start with a question

- [What works with no extra hardware?](https://mfwarren.github.io/awesome-esp32/?bare=1) Try [ESPectre](https://mfwarren.github.io/awesome-esp32/espectre.html) for Wi-Fi motion sensing or [ESPresense](https://mfwarren.github.io/awesome-esp32/espresense.html) for Bluetooth proximity.
- [Can Wi-Fi detect movement through a wall?](https://mfwarren.github.io/awesome-esp32/ruview.html) Compare RuView with [Espressif’s CSI examples](https://mfwarren.github.io/awesome-esp32/esp-csi.html).
- [Can a Wi-Fi chip act as an LTE modem?](https://mfwarren.github.io/awesome-esp32/nomodem.html) See NoModem’s lab experiment and the [receiver it builds on](https://mfwarren.github.io/awesome-esp32/esp-sdr.html).
- [Where can you start with a ready-made board?](https://mfwarren.github.io/awesome-esp32/?level=Beginner) Try a watch that counts your steps or a pixel clock that reads your notifications.

[Browse 57 projects with photos or screenshots](https://mfwarren.github.io/awesome-esp32/?images=1)

## Browse by interest

[AI & vision](#ai--vision) · [Audio](#audio) · [Displays](#displays) · [Games](#games) · [Home](#home) · [Lighting](#lighting) · [Radio](#radio) · [Robotics](#robotics) · [Sensing](#sensing) · [Tools](#tools) · [Wearables](#wearables)

## Chip guides

[ESP32-S3](https://mfwarren.github.io/awesome-esp32/chip-s3.html) · [ESP32](https://mfwarren.github.io/awesome-esp32/chip-32.html) · [ESP32-C3](https://mfwarren.github.io/awesome-esp32/chip-c3.html) · [ESP32-C6](https://mfwarren.github.io/awesome-esp32/chip-c6.html) · [ESP32-P4](https://mfwarren.github.io/awesome-esp32/chip-p4.html) · [ESP32-C5](https://mfwarren.github.io/awesome-esp32/chip-c5.html) · [ESP32-H2](https://mfwarren.github.io/awesome-esp32/chip-h2.html) · [ESP32-S2](https://mfwarren.github.io/awesome-esp32/chip-s2.html) · [ESP32-C2](https://mfwarren.github.io/awesome-esp32/chip-c2.html) · [ESP32-C61](https://mfwarren.github.io/awesome-esp32/chip-c61.html) · [ESP32-S31](https://mfwarren.github.io/awesome-esp32/chip-s31.html)

Chip tags are starting points. Check the linked hardware notes before buying a board. The project name opens its source repository.

## AI & vision

- **[TinyPoems](https://github.com/jeonghopark/esp32-ai)** · Press a button to generate a poem entirely on a pocket computer. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/tinypoems.html)
- **[XiaoZhi](https://github.com/78/xiaozhi-esp32)** · Build a voice companion that can answer aloud and control connected devices. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/xiaozhi.html)
- **[ESP-Detection](https://github.com/espressif/esp-detection)** · Train a small detector to tell when a cat or dog walks into frame. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-detection.html)
- **[ESP-WHO](https://github.com/espressif/esp-who)** · Read QR codes or run a vision model directly on a camera board. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-who.html)
- **[ESP32-CAM Recorder](https://github.com/s60sc/ESP32-CAM_MJPEG2SD)** · Make a garden camera that saves clips to a card for browser playback. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp32-cam-recorder.html)
- **[ESP32 Camera](https://github.com/espressif/esp32-camera)** · Capture frames from a camera sensor and convert them to JPEG or RGB. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp32-camera.html)
- **[ESP-DL](https://github.com/espressif/esp-dl)** · Run quantized neural networks on a microcontroller, including text recognition. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-dl.html)

## Audio

- **[ESP-SR](https://github.com/espressif/esp-sr)** · Listen for a wake word locally before switching on a voice interface. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-sr.html)
- **[Walkie-Talkie](https://github.com/atomic14/esp32-walkie-talkie)** · Make two push-to-talk handsets that send voice packets directly to each other. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/walkie-talkie.html)
- **[MIDI Synth](https://github.com/marcel-licence/esp32_basic_synth)** · Play chords on a polyphonic synthesizer built around one microcontroller. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/midi-synth.html)
- **[Squeezelite](https://github.com/sle118/squeezelite-esp32)** · Turn an old pair of powered speakers into a network music player. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/squeezelite.html)
- **[ESP32-A2DP](https://github.com/pschatzmann/ESP32-A2DP)** · Stream music from a phone into a DIY Bluetooth speaker. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp32-a2dp.html)
- **[AudioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)** · Decode internet radio streams or local music files and feed a digital amplifier. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/audioi2s.html)

## Displays

- **[FluidBox](https://github.com/V4C38/esp32-fluidbox)** · Tilt a pocket screen and watch hundreds of simulated particles slosh against the glass. [Experiment · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/fluidbox.html)
- **[Plane Radar](https://github.com/MatixYo/ESP32-Plane-Radar)** · Watch nearby flights cross a round radar screen centered on your location. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/plane-radar.html)
- **[ESP32Lib](https://github.com/bitluni/ESP32Lib)** · Draw sprites and 3D graphics directly on a VGA monitor. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp32lib.html)
- **[ESP32 TV](https://github.com/atomic14/esp32-tv)** · Stream video with synchronized sound to a miniature television. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp32-tv.html)
- **[AWTRIX 3](https://github.com/Blueforcer/awtrix3)** · Give a pixel clock its own apps for weather, messages and live counters. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/awtrix-3.html)
- **[InkSight](https://github.com/datascale-ai/inksight)** · Build a paper-like desk dashboard that can change from weather to artwork. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/inksight.html)
- **[TRMNL](https://github.com/usetrmnl/trmnl-firmware)** · Study how a commercial e-paper dashboard spends most of its life asleep. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/trmnl.html)
- **[OpenEPaperLink](https://github.com/OpenEPaperLink/OpenEPaperLink)** · Give retired electronic shelf labels a second life as wireless information displays. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/openepaperlink.html)
- **[LVGL](https://github.com/lvgl/lvgl)** · Make a touch interface with sliders, charts and animated transitions. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/lvgl.html)
- **[TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)** · Draw smooth gauges and sprites on small color displays. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/tft-espi.html)
- **[Cybobox](https://github.com/NPUZTY/cybobox)** · Float a jellyfish over your desk with an LCD and a beam-splitting prism. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/cybobox.html)
- **[Tintinha](https://github.com/raphaelbs/tintinha)** · Let a tiny ink drop wear headphones whenever your calendar says you’re in a meeting. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/tintinha.html)

## Games

- **[ESP_8_BIT](https://github.com/rossumur/esp_8_bit)** · Turn an original ESP32 into a retro console that generates composite video. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-8-bit.html)
- **[esp-gbx](https://github.com/zhing2006/esp-gbx)** · Play handheld games with an emulator that translates instructions to RISC-V on the fly. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-gbx.html)
- **[CYD Todo](https://github.com/gventino/cyd-todo)** · Turn a to-do list into quests on a small touchscreen. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/cyd-todo.html)
- **[Pocket Pet](https://github.com/frolic/pocket-pet)** · Raise a tiny pixel pet on your wrist. Your real steps help your companion grow. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/pocket-pet.html)

## Home

- **[ESPectre](https://github.com/francescopace/espectre)** · Detect movement in a room using changes in Wi-Fi signals. See the motion trace in your browser or use it to trigger a light. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/espectre.html)
- **[ESPresense](https://github.com/ESPresense/ESPresense)** · Use Bluetooth signals to tell when your phone or watch is near your desk, then automate the room in Home Assistant. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/espresense.html)
- **[ESPHome Bluetooth Proxy](https://github.com/esphome/bluetooth-proxies)** · Bring a distant Bluetooth LE sensor within reach of Home Assistant by relaying its data over Wi-Fi. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/esphome-bluetooth-proxy.html)
- **[IRis](https://github.com/nruizneiman/IRis)** · Learn infrared commands and put several remotes into one handheld. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/iris.html)
- **[ESPHome](https://github.com/esphome/esphome)** · Bring a homemade sensor into Home Assistant with a short YAML file. [Tool · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/esphome.html)
- **[Tasmota](https://github.com/arendst/Tasmota)** · Control a smart device locally through its own web page or MQTT. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/tasmota.html)
- **[HomeSpan](https://github.com/HomeSpan/HomeSpan)** · Create a custom HomeKit accessory that pairs directly with Apple Home. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/homespan.html)
- **[openHASP](https://github.com/HASwitchPlate/openHASP)** · Design a wall-mounted touchscreen for lights, scenes and room controls. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/openhasp.html)
- **[ESP Zigbee SDK](https://github.com/espressif/esp-zigbee-sdk)** · Build a switch and a light that talk over Zigbee. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-zigbee-sdk.html)
- **[ESP-Matter](https://github.com/espressif/esp-matter)** · Build a Matter accessory and commission it into a smart home. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-matter.html)
- **[PrintBridge](https://github.com/DWCD-Bingo/ESP32-PrintBridge)** · Give a USB-only laser printer Wi-Fi printing without keeping a PC awake. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/printbridge.html)

## Lighting

- **[WLED](https://github.com/wled/WLED)** · Paint a moving sunset across an LED strip and adjust it from your phone. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/wled.html)
- **[FastLED](https://github.com/FastLED/FastLED)** · Program color palettes, gradients and animations for addressable LEDs in C++. [Library · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/fastled.html)

## Radio

- **[NoModem](https://github.com/jonathanmuller/NoModem)** · Run a 4G LTE stack on the S3’s Wi-Fi radio without a separate modem chip. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/nomodem.html)
- **[Meshtastic](https://github.com/meshtastic/firmware)** · Send text messages across a trail using a mesh of small LoRa radios. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/meshtastic.html)
- **[ESP-SDR](https://github.com/ESPARGOS/esp-sdr)** · See the radio samples that a Wi-Fi chip usually keeps to itself. [Experiment · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-sdr.html)
- **[ESP Web SDR](https://github.com/ESPARGOS/esp-web-sdr)** · Explore a live radio spectrum and waterfall right in your browser. [Tool · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/esp-web-sdr.html)
- **[ESP32Drop](https://github.com/s-iwaki-d/ESP32Drop)** · Send a photo from an Apple share sheet straight to a microcontroller. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp32drop.html)
- **[ESP-NOW](https://github.com/espressif/esp-now)** · Connect a battery-powered switch to a light without a Wi-Fi router. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-now.html)
- **[Zigbee on S3](https://github.com/daniloc/esp32s3-zigbee-sdr)** · Watch an S3 join a Zigbee network by processing radio waveforms in software. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/zigbee-on-s3.html)

## Robotics

- **[MicroLink Crawler](https://github.com/GEH00073/MicroLink_Crawler)** · Drive a palm-sized rover on 3D-printed tracks and see the world from floor level. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/microlink-crawler.html)
- **[ESP-Drone](https://github.com/espressif/esp-drone)** · Explore the control loop that keeps a tiny quadcopter level. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-drone.html)
- **[FluidNC](https://github.com/bdring/FluidNC)** · Give a CNC machine a browser interface for jogging axes and running jobs. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/fluidnc.html)
- **[Gesture Rover](https://github.com/Mustafa-git05/Gesture-Rover)** · Steer a rover by turning your wrist and use your fingers to change direction. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/gesture-rover.html)

## Sensing

- **[RuView](https://github.com/ruvnet/RuView)** · Detect movement from tiny changes in Wi-Fi signals, even when a wall blocks the view. [Experiment · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/ruview.html)
- **[ESP-CSI](https://github.com/espressif/esp-csi)** · Plot how a room changes the path of a Wi-Fi signal as someone walks by. [Library · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-csi.html)
- **[Cardputer CSI](https://github.com/skizzophrenic/Cardputer-CSI-Human-Detector)** · Put a live Wi-Fi motion display on a pocket computer with a keyboard. [Experiment · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/cardputer-csi.html)
- **[OpenRUNN](https://github.com/lpolasek/OpenRUNN)** · Turn each pass of a treadmill belt into speed and distance data for a running app. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/openrunn.html)
- **[Tempmeter](https://github.com/AideaHandesen-dvs/tempmeter)** · Read the temperature of a room from a tiny web server on the sensor itself. [Build · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/tempmeter.html)

## Tools

- **[GPIO Viewer](https://github.com/thelastoutpostworkshop/gpio_viewer)** · Watch the pins of a running Arduino sketch change state in a browser. [Tool · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/gpio-viewer.html)
- **[ESP Web Tools](https://github.com/esphome/esp-web-tools)** · Add a browser-based firmware installer to your project page. [Tool · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-web-tools.html)
- **[esp-hal](https://github.com/esp-rs/esp-hal)** · Write bare-metal Rust for an Espressif chip and control its peripherals. [Library · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/esp-hal.html)
- **[MicroPython](https://github.com/micropython/micropython)** · Experiment with pins and sensors from a live Python prompt. [Tool · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/micropython.html)
- **[Arduino ESP32](https://github.com/espressif/arduino-esp32)** · Start with an Arduino sketch and explore examples for the peripherals on your board. [Tool · Beginner · hardware](https://mfwarren.github.io/awesome-esp32/arduino-esp32.html)
- **[ESP-IDF](https://github.com/espressif/esp-idf)** · Go straight to Espressif’s own examples for networking, sleep modes and peripherals. [Tool · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/esp-idf.html)

## Wearables

- **[The Badge](https://github.com/curisama/The-Badge)** · Wear a round Bluetooth touchpad that doubles as an air mouse. [Build · Intermediate · hardware](https://mfwarren.github.io/awesome-esp32/the-badge.html)
- **[Bike Computer](https://github.com/lspr98/bike-computer-32)** · Follow a GPX route over an offline map from your handlebars. [Build · Advanced · hardware](https://mfwarren.github.io/awesome-esp32/bike-computer.html)

## How this list stays current

A daily [discovery run](https://github.com/mfwarren/awesome-esp32/actions/workflows/discover.yml) gathers leads for human review. Repository activity on the website refreshes independently of editorial selection.

[Contribute](CONTRIBUTING.md) · [Sources and licensing](SOURCES.md) · [Maintainer guide](MAINTAINING.md) · [Matt Warren](https://www.mattwarren.co/)
