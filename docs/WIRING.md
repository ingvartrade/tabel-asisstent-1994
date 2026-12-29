# Wiring and Electrical Guide

DeskBot 1984 separates power electronics (inside the base plinth) from logic, audio, and display electronics (inside the CRT head). Only three conductors travel up through the hollow `Ø12 mm` neck shaft: `5V`, `GND`, and the `SG-90` pan servo `PWM` wire.

![X-Ray Wiring and Cable Management](../assets/cutaway_cables.png)

## Power Bus Architecture

All high-current paths stay on the base plate (`PRINT_01`). The `Pololu U1V10F5` boost converter outputs a regulated `5.0V` rail (up to `1.2A` peak) that supplies the `ESP32` `VIN` pin, the `SG-90` servo, and the `MAX98357` amplifier in parallel.

```text
  [Akyga 3.7V 620mAh LiPo]
        │ (B+ / B-)
        ▼
  [HW-373 TP4056 USB-C Charger + DW01A Protection]
        │
        ├── OUT- ─────────────────────────────────────► Common GND Star Point
        │                                                    │
        └── OUT+ ──► [MTS-102 Toggle Switch (Center Pin)]    │
                           │ (Side Pin, ON position)         │
                           ▼                                 │
                     [Pololu U1V10F5 5V Step-Up] ◄───────────┘ (GND)
                           │ (VOUT = 5.00V)
                           ├──► SG-90 Servo Red (5V)      [stays in base]
                           └──► Up through Ø12 mm neck:
                                 ├──► ESP32 DevKit VIN (5V)
                                 └──► DFRobot MAX98357 VIN (5V)
```

### Critical Power and Safety Rules

1. **Charge at 500 mA max:** the `HW-373 TP4056` defaults to a `1A` charge resistor (`1.2 kΩ` on `RPROG`). Plug the `USB-C` cable into a standard **500 mA computer USB port** rather than a 2A wall charger so the `620 mAh` LiPo stays safely under 1C charge rate (or swap the `RPROG` resistor to `2.4 kΩ` for permanent 500 mA limiting).
2. **Never feed 5V to the microphone or touch sensor:** the `Adafruit SPH0645LM4H` I2S MEMS microphone is strictly **3.3V only** (absolute max `3.6V`). Power the OLED, microphone, and `DFR0030` touch sensor exclusively from the ESP32 `3V3` pin.
3. **Never flash over microUSB while the power switch is ON:** always flip the rear `MTS-102` toggle switch **OFF** before plugging a `microUSB` cable into the ESP32 for firmware uploads.
4. **Cap digital audio gain at ~60%:** the `MAX98357` can drive up to `3.2W`, while the `MG24-15` miniature speaker is rated for `0.5W` at `8 Ω`. Keep PCM sample scaling at `<= 0.60` in firmware (as set in `deskbot_1984_test.ino`) to avoid clipping or coil overheating.

## Complete ESP32 30-Pin GPIO Map

Every GPIO assignment avoids ESP32 boot-strapping pins (`GPIO 0`, `2`, `12`, `15`) and flash pins (`GPIO 6-11`), leaving zero peripheral conflicts.

| Peripheral | Module Pin | ESP32 30-Pin Header | Wire Color (in 3D Viewer) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Power Rail (from Base)** | Pololu `VOUT` | `VIN` (5V) | Red | Joins 10 cm M-F + 10 cm F-F Dupont (= 20 cm, zero solder) |
| **Power Rail (from Base)** | Pololu `GND` | `GND` | Black | Joins 10 cm M-F + 10 cm F-F Dupont (= 20 cm, zero solder) |
| **SG-90 Pan Servo** | Orange (`PWM`) | `GPIO 13` | Orange | Native servo lead routed straight up through neck bore |
| **SG-90 Pan Servo** | Red (`VCC`) / Brown (`GND`) | Pololu `VOUT` / `GND` | Red / Black | Spliced directly at base power bus; do not power servo from ESP32 `3V3` |
| **OLED 0.96" I2C** | `VCC` | `3V3` | Red | Shared 3.3V bus |
| **OLED 0.96" I2C** | `GND` | `GND` | Black | Shared GND bus |
| **OLED 0.96" I2C** | `SDA` | `GPIO 21` | Cyan | Default ESP32 hardware I2C SDA |
| **OLED 0.96" I2C** | `SCL` | `GPIO 22` | Blue | Default ESP32 hardware I2C SCL |
| **SPH0645LM4H Mic (I2S0)** | `3V` | `3V3` | Red | **3.3V ONLY** |
| **SPH0645LM4H Mic (I2S0)** | `GND` | `GND` | Black | Shared GND |
| **SPH0645LM4H Mic (I2S0)** | `SEL` | `GND` | Black | Ties channel select low (Left channel mono) |
| **SPH0645LM4H Mic (I2S0)** | `BCLK` | `GPIO 32` | Purple | I2S0 bit clock |
| **SPH0645LM4H Mic (I2S0)** | `LRCL` | `GPIO 33` | Violet | I2S0 word select (LRCLK) |
| **SPH0645LM4H Mic (I2S0)** | `DOUT` | `GPIO 34` | Yellow | Input-only GPIO; ideal for mic data |
| **MAX98357 Amp (I2S1)** | `VIN` | `VIN` (5V) | Red | Powered from 5V rail for clean audio headroom |
| **MAX98357 Amp (I2S1)** | `GND` | `GND` | Black | Shared GND |
| **MAX98357 Amp (I2S1)** | `BCLK` | `GPIO 26` | Green | I2S1 bit clock |
| **MAX98357 Amp (I2S1)** | `LRC` | `GPIO 25` | Teal | I2S1 word select (LRCLK) |
| **MAX98357 Amp (I2S1)** | `DIN` | `GPIO 27` | Lime | I2S1 audio data out |
| **MAX98357 Amp -> Speaker** | `SPK+` / `SPK-` | `MG24-15` `+` / `-` | Red / Black | Solder speaker leads directly to amplifier output pads |
| **DFR0030 Touch Sensor** | `VCC` (Red) | `3V3` | Red | Included 3-pin Gravity-to-Female cable plugs directly onto ESP32 |
| **DFR0030 Touch Sensor** | `GND` (Black) | `GND` | Black | Included 3-pin Gravity cable |
| **DFR0030 Touch Sensor** | `SIG` (Green/Blue) | `GPIO 4` | Yellow | Outputs `HIGH` when finger taps top keycap `PRINT_07` |

## Practical Soldering Checklist (~15 Joints)

1. **Battery to TP4056 (2 joints):** strip the matching JST-BEC lead included with the `Akyga 620 mAh` battery (or solder the battery leads directly) to `B+` (red) and `B-` (black) on the `HW-373 TP4056`. Double-check polarity before connecting the plug.
2. **TP4056 to MTS-102 Switch (2 joints):** solder `OUT+` to the **center pin** of the `MTS-102` toggle switch; solder one outer pin of the switch to `VIN` on the `Pololu U1V10F5`. Leave the third switch pin unconnected.
3. **Common Ground and Pololu Boost (4 joints):** solder `OUT-` from `TP4056` to `GND` on the `Pololu U1V10F5`, and attach two black leads from that `GND` pad (one to the `SG-90` brown wire, one male-pin Dupont lead heading up to the ESP32).
4. **5V Distribution (3 joints):** solder two red leads to `VOUT` on the `Pololu U1V10F5` (one to the `SG-90` red wire, one male-pin Dupont lead heading up to the ESP32).
5. **Speaker to MAX98357 (2 joints):** solder the `MG24-15` leads directly to `+` and `-` on `DFR0954 MAX98357`.
6. **3.3V and GND Y-Splitters (2 joints or short header bridge):** because the ESP32 DevKit 30-pin exposes one `3V3` pin and two `GND` pins, join the `3V3` power feeds for OLED, SPH0645, and DFR0030 into a compact 3-way pigtail (or strip/solder 3 female Dupont tails onto 1 female header pin and insulate with heat-shrink or tape).
7. **20 cm Neck Extension (0 solder joints):** plug the `10 cm M-F` `5V` and `GND` wires coming off the Pololu into two `10 cm F-F` Dupont wires to reach `~20 cm` total length through the neck shaft with gentle service slack.
