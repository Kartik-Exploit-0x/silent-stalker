# SILENT STALKER

![SILENT STALKER product banner](media/banners/hero.webp)

[![Hardware · CERN OHL S v2](https://img.shields.io/badge/Hardware-CERN--OHL--S--2.0-087c99)](LICENSES/CERN-OHL-S-2.0.txt)
[![Software · GPL v3 only](https://img.shields.io/badge/Software-GPL--3.0--only-243b55)](LICENSES/GPL-3.0-only.txt)
[![Media · CC BY-SA 4.0](https://img.shields.io/badge/Media%20%26%20docs-CC--BY--SA--4.0-176a79)](LICENSES/CC-BY-SA-4.0.txt)

I built a micro-drone around a two-layer PCB that doubles as the frame. Follow one arm from the center of the board and you’ll see the motor driver, the two-pin header, and finally the cutout that holds an 8520 motor.

I called the project **MINI CAM DRONE** when I started drawing it in EasyEDA. That name stuck around in the files. This is my first hardware revision, and I haven’t validated flight yet.

> **Keep USB and the battery disconnected on V1.0.** I found a problem with the battery protection wiring around U2, Q1 and R5. I’ve [documented the connections](SAFETY.md) so you can check them against the schematic.

![Silent rotating reconstruction](media/animations/inspection.gif)

## My design files

[EasyEDA project](hardware/easyeda/Cam-Drone-ESP32-S3-N16R8.epro2) · [Schematic PDF](hardware/schematics/Cam-Drone-ESP32-S3-N16R8-Schematic.pdf) · [Assembly PDF](hardware/assembly/Cam-Drone-ESP32-S3-N16R8-Assembly.pdf) · [BOM spreadsheet](hardware/bom/Cam-Drone-ESP32-S3-N16R8-BOM.xlsx)

I’ve kept the [Gerbers and drill files](hardware/gerbers/mini-cam-drone-2-reference.zip) separate. They came from a KiCad export called MINI CAM DRONE 2. The [pad names match](hardware/gerbers/README.md), but I can’t confirm the exact revision. Please don’t send this set for fabrication.

## How I wired the board

The four motors draw power from VOUT. I used a separate SI2302A MOSFET for each motor so the ESP32 can switch them individually. The controller runs on 3.3 V, and the camera connector gets its own 1.5 V and 2.8 V supplies.

![Power from USB and the cell branches to the ESP32, camera and four motors. The ESP32 reads the IMU and controls the motor switches.](media/diagrams/power.svg)

## What I’d change on the next board

**The microSD pins.** I drew the schematic for an ESP32-S3-WROOM-1-N16R2, then fitted an **N16R8** with 16 MB of flash and 8 MB of PSRAM. That matters because the N16R8 uses GPIO35–37 for its memory. Those are the same three pins I routed to the card slot.

**The battery monitor.** I routed the midpoint of R23 and R24 to GPIO38. That pin has no ADC, so I’ll need to move the divider to an analog input before I can read the voltage.

The protection circuit comes first. If you’re reviewing my layout, I’d especially appreciate a second pair of eyes on the path from CN2 through SW2 and the connections around U2.

## Pin map

I took these assignments from the PCB nets. I still need to check continuity on the physical board.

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

[Full pin map and power paths](docs/hardware.md) · [Placement and routing data](hardware/pcb/board.json)

## A closer look

| Component side | Reverse side |
| --- | --- |
| ![Top](media/renders/top.png) | ![Bottom](media/renders/bottom.png) |

![Exploded placement study](media/renders/exploded.png)

The component positions come from my EasyEDA layout. The package shapes and propellers are approximate. Use the [3D model](models/gltf/stalker.glb) to explore the board and the [assembly drawings](hardware/assembly/Cam-Drone-ESP32-S3-N16R8-Assembly.pdf) to check part references.

[Close-ups](media/renders) · [Animations](media/animations) · [How to rebuild the model](docs/reproduce.md)

## Running the viewer locally

With Node 24 installed, run these commands from the repository root.

```sh
cd website
npm ci
npm run build
npm run preview
```

The [diagnostic firmware](firmware/README.md) builds with PlatformIO. So far I have build results for both configurations. I haven’t run them on the board. **Don’t flash V1.0.** See [what I’ve checked](docs/validation.md) for the details.

## Using my work

I’ve licensed my hardware designs under [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt), my code under [GPL-3.0-only](LICENSES/GPL-3.0-only.txt), and my documentation and media under [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt). See the [license map and warranty disclaimer](LICENSE.md) and [third-party notices](THIRD_PARTY_NOTICES.md).

If you use this design in your research, please [cite the project](CITATION.cff).

**Kartikey Verma** · © 2025–2026
