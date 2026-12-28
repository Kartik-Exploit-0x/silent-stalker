# Offline diagnostics

Use Python 3.13 with PlatformIO Core 6.2.0. Install with python -m pip install platformio==6.2.0, enter firmware and run python -m platformio run. The pinned Espressif32 platform 6.10.0 uses Arduino-ESP32 2.0.17 with bundled Wire, QIO flash and OPI PSRAM. The DevKit target is a compilation profile. Do not upload to V1.0.

Only after independent clearance on an isolated, corrected fixture, the 115200 serial console accepts newline-delimited id (chip and memory sizes), led (GPIO21), scan (I²C ACKs) and imu (raw axes and temperature). A missing ACK requires checking supply, SDA/SCL, pull-ups and AD0 with power removed. Unexpected memory size requires checking module marking and memory profile. Do not treat an ACK as a sensor calibration.

The default bench environment omits motor commands. Compile the separate fixture target with python -m platformio run -e fixture. Remove all propellers, disconnect motors and verify gate traces on a scope first. Only on a cleared restrained fixture with an independent cutoff, PROPS OFF TEST 1 requests one 2 ms gate pulse for H1. The last digit selects H1–H4. This is not speed control. Reset transients and pulse timing remain untested.

Storage and battery ADC tests are blocked by routing. Camera capture awaits a confirmed flex pinout. No stabilization, tracking or flight firmware is provided.

