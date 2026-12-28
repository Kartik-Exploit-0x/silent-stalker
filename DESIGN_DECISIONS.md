# Design notes

## Why the PCB looks like an X

I used the board itself as the frame. Each arm carries the motor connections out to a circular mount. The mount shapes are part of the motor footprints in EasyEDA, so reading just the four board outline paths leaves the ends of the arms open.

## Which files I use

I use the EasyEDA project for component positions and net names. I keep the KiCad Gerbers separate because their revision field reads `rev?`. The [comparison](hardware/gerbers/README.md) explains what matches.

## What the renders show

The placements come from the layout. I don’t have verified STEP models for the parts, so the renders use approximate shapes. For a pin number or connector orientation, check the original drawings.
