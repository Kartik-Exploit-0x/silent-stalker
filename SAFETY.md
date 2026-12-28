# Protection and assembly hold

**Do not connect a battery, charger, USB cable or external power to V1.0. Do not flash or run the prototype.** Remove propellers and disconnect motors before any handling or future bench work. Treat this experimental design as unverified and provided without warranty. Flight validation is pending.

The PCB ties U2 pin 5 (VCC) to B− and pin 6 to GND. R5 connects VOUT to B− through 100 Ω. Q1 has unassigned pads 2 and 5 in the archive. Compare the fitted parts, package numbering and polarity with the [DW01A reference circuit](https://download.bastelgarage.ch/Datasheet/DW01A_Datasheet.pdf). The protection function cannot be relied on. The switch does not isolate charger output from VOUT.

## Unpowered inspection

Compare the print and board revision. Inventory each side against assembly pages 1 and 2. Check pin-one marks, diode polarity, battery connector orientation, flex contacts, USB shell, antenna overhang and motor slot fit. Inspect QFN pads and bridges under magnification. Trace continuity on the disconnected board against the net data. Record discrepancies before installing a cell or motors.

Have a qualified reviewer reconcile the protection topology, charge current and thermal design, USB backfeed, cell limits, rail tolerances, motor stall current and gate states during reset. Require a corrected schematic, layout review, DRC and independent bench clearance before energizing. For later cleared fixtures use mechanical restraint, current limiting, eye protection and an independent power cutoff. Stop on heat, unexpected movement or supply anomalies. Never rely on firmware as a disconnect.
