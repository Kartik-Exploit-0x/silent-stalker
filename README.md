# SILENT STALKER — Experimental Hardware Preview

![SILENT STALKER product banner](media/banners/hero.webp)

[![Hardware · CERN OHL S v2](https://img.shields.io/badge/Hardware-CERN--OHL--S--2.0-087c99)](LICENSES/CERN-OHL-S-2.0.txt)
[![Software · GPL v3 only](https://img.shields.io/badge/Software-GPL--3.0--only-243b55)](LICENSES/GPL-3.0-only.txt)
[![Media · CC BY-SA 4.0](https://img.shields.io/badge/Media%20%26%20docs-CC--BY--SA--4.0-176a79)](LICENSES/CC-BY-SA-4.0.txt)

**Engineered from scratch. Open by design.** Kartikey Verma’s MINI CAM DRONE puts an ESP32-S3, inertial sensor, camera connector and four brushed motor channels on an X-shaped two-layer board.

> **V1.0 is an experimental prototype. Keep battery and USB disconnected.** The protection circuit requires correction or independent clearance. No warranty, certification or validated flight. Read [safety and assembly](SAFETY.md) first.

[Hardware evidence](docs/hardware.md) · [3D model](models/gltf/stalker.glb) · [Diagnostics](firmware/README.md) · [Validation](docs/validation.md) · [License map](LICENSE.md)

![Silent rotating reconstruction](media/animations/inspection.gif)

## Hardware downloads

[EasyEDA project](hardware/easyeda/Cam-Drone-ESP32-S3-N16R8.epro2) · [Schematic PDF](hardware/schematics/Cam-Drone-ESP32-S3-N16R8-Schematic.pdf) · [Assembly PDF](hardware/assembly/Cam-Drone-ESP32-S3-N16R8-Assembly.pdf) · [BOM spreadsheet](hardware/bom/Cam-Drone-ESP32-S3-N16R8-BOM.xlsx)

[Gerbers and drills](hardware/gerbers/mini-cam-drone-2-reference.zip) come from a separate KiCad export labeled MINI CAM DRONE 2. Its revision is unconfirmed. [Read the comparison](hardware/gerbers/README.md) before using these files for inspection.

## How the board works

The design calls for ESP32-S3-WROOM-1-N16R2. The author reports an installed N16R8 with 16 MB flash and 8 MB PSRAM. The workbook lists 73 parts. The four 8520 motors appear separately in assembly data.

The motors draw power directly from VOUT. The ESP32 controls each motor through a separate switch. Two smaller regulators supply the camera interface.

![Power from USB and the cell branches to the ESP32, camera and four motors. The ESP32 reads the IMU and controls the motor switches.](media/diagrams/power.svg)

| GPIO | Design connection |
| --- | --- |
| 2 / 1 / 3 / 39 | Q2–Q5 SI2302A-TP, H1–H4, SS12 clamps |
| 47 / 48 | MPU-6050 SDA / SCL |
| 19 / 20 | USB-C data via D2 |
| 21 / 40 | Status LED / buzzer |
| 4–13, 15–18 | U5 camera flex, see [pad order](docs/hardware.md) |
| 35–37 | MicroSD conflict with N16R8 memory |
| 38 | Voltage divider on a non-ADC pin |
| 0 / EN | Boot / reset |

These assignments describe source nets only. See [placement and routing data](hardware/pcb/board.json). The STEP model and fabrication review are pending.

| Component side | Reverse side |
| --- | --- |
| ![Top](media/renders/top.png) | ![Bottom](media/renders/bottom.png) |

![Exploded placement study](media/renders/exploded.png)

[Macro studies](media/renders) · [Animation posters](media/animations) · [Rebuild instructions](docs/reproduce.md)

The model uses source positions and approximate bodies. Display units are millimetres. Do not use it for machining or clearance sign-off.

## Reproduce the preview

In website, run `npm ci`, `npm run build` and `npm run preview` with Node 24. GitHub Pages is pending approval. The viewer works locally without a backend. In firmware, run `python -m platformio run` with [the pinned toolchain](firmware/README.md). Do not upload to V1.0.

## Attribution and terms

Cite Kartikey Verma, *SILENT STALKER*, v0.1.0-alpha, hardware V1.0. See [CITATION.cff](CITATION.cff). © 2025–2026 Kartikey Verma for original contributions. Hardware uses CERN-OHL-S-2.0, code GPL-3.0-only, original documentation and creative works CC-BY-SA-4.0. [Third-party rights and unresolved issues](THIRD_PARTY_NOTICES.md) remain separate.
