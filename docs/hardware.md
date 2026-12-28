# My V1.0 board notes

I started this design as MINI CAM DRONE on 27 October 2025. My schematic, assembly table and BOM still list the ESP32-S3-WROOM-1-N16R2. I fitted an N16R8 with 16 MB of flash and 8 MB of PSRAM. I haven’t verified the memory sizes in firmware yet.

## Power paths

CN2 pin 1 feeds SW2 then VOUT. CN2 pin 2 is B−. USB1 VIN feeds TP4056 U1, whose BAT pin shares VOUT. U2 DW01A and Q1 FS8205A are intended for protection. Their wiring blocks power-up. U3 XC6220B331PR-G supplies +3.3VC. Two ME6211 devices derive 1.5 V and 2.8 V from VOUT for U5. Motor headers draw VOUT directly. The ESP32 gates four low-side switches. No current or endurance rating has been established.

## GPIO and net cross-check

These are design connections from PCB PAD_NET records, checked against schematic net labels. They are not continuity or runtime tests.

| GPIO | Connection | Evidence or limitation |
| --- | --- | --- |
| 2, 1, 3, 39 | Q2–Q5 SI2302A-TP gates, respectively | H1–H4 switched returns, SS12 D5–D8. GPIO3 is a strap. Physical motor order unverified. |
| 47, 48 | MPU-1 SDA, SCL | MPU-6050 pads 24, 23. AD0 grounded. R12/R13 pull up. |
| 4, 5, 6, 7 | U5 pads 3, 5, 7, 9 | OV2640 connector intent. Verify flex orientation and signal functions. |
| 16, 15, 17, 18 | U5 pads 12, 13, 14, 16 | Reset and power-down are resistor biased. |
| 13, 12, 11, 10, 9, 8 | U5 pads 17 through 22 | Camera sensor and lens not in workbook. |
| 19, 20 | USB D−, D+ through D2 | USBLC6-2SC6 to USB1. |
| 35, 36, 37 | CARD1 pads 3, 5, 7 | Reserved for octal PSRAM on N16R8. Pad 2 goes to R15, no GPIO chip select established. |
| 38 | R23/R24 midpoint | Two 100 kΩ resistors divide VOUT. GPIO38 has no ADC. |
| 21, 40 | R21 to IO2 status LED, BUZZER1 | IO2 is a designator. GPIO2 drives Q2. Buzzer marked 2.731 kHz. |
| 0, EN | Boot and Reset1 | Active-low switches. EN is not a GPIO. |

See Espressif’s [GPIO table](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html) and [octal memory assignments](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/esp-hardware-design-guidelines-en-master-esp32s3.pdf).

## Assembly reconciliation

I counted 77 placements across the two sides of the PCB. The spreadsheet lists 73 parts in 34 rows. The four 8520 motors account for the difference. Boot1 corresponds to Boot, Green-yellowLed1 to IO2. I’m treating those names as likely matches. You’ll find the four motor mounts under M1–M4 in the assembly drawings. Do not order directly from this list. Confirm cell, camera, propellers and motor wiring separately.

The nominal stack sums to about 1.600 mm including masks. There are 594 top and 255 bottom straight segments, two copper arcs, 75 vias and two GND pours. The visualization uses straight chords for the two short copper arcs and excludes pours, exact hole plating and silk. It samples motor-slot arcs at intervals of at most three degrees, bridges path gaps up to 0.1271 mm and cleans self-intersections. Body dimensions, lead forms, motor heights, propellers, shield graphics, solder and colors are illustrative. No vendor solids, lens or battery are represented. Check RF clearance independently.

The [alternate MINI CAM DRONE 2 export](https://github.com/Kartik-Exploit-0x/silent-stalker/tree/main/hardware/gerbers) includes a KiCad job file, 16 Gerber files and two drill files. Revision equivalence and completeness are unconfirmed. No fabrication set or STEP export is approved.
