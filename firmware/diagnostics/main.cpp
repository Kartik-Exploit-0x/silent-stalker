// SPDX-FileCopyrightText: 2025-2026 Kartikey Verma
// SPDX-License-Identifier: GPL-3.0-only
#include <Arduino.h>
#include <Wire.h>

// Only for a separately cleared fixture. No output commands at startup.
constexpr int gates[] = {2, 1, 3, 39};
void setup() {
  for (int pin : gates) { pinMode(pin, OUTPUT); digitalWrite(pin, LOW); }
  Serial.begin(115200);
}
void loop() {
  if (!Serial.available()) { delay(10); return; }
  String cmd = Serial.readStringUntil('\n');
  cmd.trim();
  if (cmd == "id") {
    Serial.printf("%s rev %u flash=%u PSRAM=%u bytes\n", ESP.getChipModel(),
      ESP.getChipRevision(), ESP.getFlashChipSize(), ESP.getPsramSize());
  } else if (cmd == "led") {
    pinMode(21, OUTPUT); digitalWrite(21,HIGH); delay(200); digitalWrite(21,LOW);
  } else if (cmd == "scan" || cmd == "imu") {
    if (!Wire.begin(47,48,100000)) { Serial.println("I2C unavailable"); return; }
    if (cmd == "scan") {
      for (int i=8;i<120;i++) {
        Wire.beginTransmission(i);
        if (!Wire.endTransmission()) Serial.printf("ACK 0x%02x\n",i);
      }
    } else {
      Wire.beginTransmission(0x68); Wire.write(0x6b); Wire.write(0);
      if (Wire.endTransmission()) { Serial.println("No IMU"); return; }
      delay(100);
      Wire.beginTransmission(0x68); Wire.write(0x3b);
      if (Wire.endTransmission(false) || Wire.requestFrom(uint8_t(0x68),uint8_t(14))!=14) {
        Serial.println("Read failed"); return;
      }
      Serial.print("AX AY AZ TEMP GX GY GZ raw:");
      for(int i=0;i<7;i++){ int high=Wire.read(); Serial.printf(" %d",int16_t(high*256+Wire.read())); }
      Serial.println();
    }
#ifdef CLEARED_MOTOR_FIXTURE
  } else if (cmd.length()==16 && cmd.startsWith("PROPS OFF TEST ") && cmd[15]>='1' && cmd[15]<='4') {
    int pin=gates[cmd[15]-'1'];
    digitalWrite(pin,HIGH); delayMicroseconds(2000); digitalWrite(pin,LOW);
    Serial.println("Single gate pulse requested");
#endif
  } else Serial.println("id led scan imu | SD, ADC and camera unavailable. No flight control.");
}
