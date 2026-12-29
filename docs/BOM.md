# Bill of Materials (BOM)

DeskBot 1984 is designed around off-the-shelf hobbyist modules with exact mechanical pockets in `cad/deskbot_1984_cad.py`. Every structural joint uses a single fastener size: `M3x6 mm`.

## Electronics, Hardware, and Filament

Prices below reflect verified in-stock Botland.com.pl listings (Poland/EU, checked December 2026) alongside standard global search terms for AliExpress, Amazon, or local distributors.

| # | Component | Exact Dimensions / Spec | Qty | Botland SKU | Est. Price (PLN) | Global Search Term |
| :-: | :--- | :--- | :-: | :--- | :---: | :--- |
| 1 | ESP32 DevKit 30-pin (ESP-WROOM-32) | `51.5 x 28.0 mm`, `microUSB`, 30-pin | 1 | `MOD-08893` | 49.90 | `ESP32 DevKit V1 30 pin microUSB` |
| 2 | Micro Servo SG-90 (180-degree) | `22.5 x 12.0 x 22.5 mm`, white cross/arm horn + screws | 1 | `DNG-13128` | 12.90 | `SG90 9g micro servo 180 degree` |
| 3 | Adafruit 3421 SPH0645LM4H I2S MEMS Mic | `16.7 x 12.7 mm`, **3.3V only**, I2S | 1 | `ADA-09715` | 39.80 | `SPH0645LM4H I2S MEMS microphone breakout` |
| 4 | DFRobot DFR0954 MAX98357 I2S Amplifier | `19.0 x 18.0 mm`, 3W Class-D, I2S | 1 | `DFR-21992` | 27.90 | `MAX98357A I2S class D amplifier breakout` |
| 5 | Miniature Speaker MG24-15 | `24.0 x 15.0 x 4.0 mm`, 8 Ohm, 0.5W | 1 | `EAK-03468` | 4.50 | `24x15mm 8 ohm 0.5W mini oval speaker` |
| 6 | DFRobot Gravity Capacitive Touch Sensor (`DFR0030`) | `30.0 x 22.0 mm`, includes 3-pin Gravity-to-Female cable | 1 | `DFR-11264` | 16.90 | `DFRobot DFR0030 capacitive touch sensor` |
| 7 | LiPo Battery 1S 3.7V 620 mAh (Akyga) | `40.0 x 20.0 x 8.5 mm`, JST-BEC plug + lead | 1 | `AKU-15606` | 20.90 | `3.7V 600mAh LiPo battery 802040` |
| 8 | HW-373 TP4056 USB-C Charger w/ Protection | `26.0 x 17.0 mm`, DW01A + 8205A | 1 | `DNG-16979` | 4.90 | `TP4056 USB-C 1A battery charger protection` |
| 9 | Pololu U1V10F5 5V 1.2A Step-Up Regulator | `11.5 x 8.9 x 3.0 mm`, fixed 5.0V output | 1 | `PLL-01891` | 23.90 | `Pololu U1V10F5 5V step-up voltage regulator` |
| 10 | MTS-102 Metal Toggle Switch (On-On) | `Ø6.0 mm` panel thread, 250V / 3A, SPDT | 1 (pack of 5) | `UCC-02478` | 11.90 | `MTS-102 3 pin SPDT mini toggle switch 6mm` |
| 11 | Dupont Jumper Wires Female-Female (10 cm) | 40-pin ribbon, 2.54 mm pitch | 1 | `JUS-19948` | 4.99 | `10cm female to female dupont jumper wires` |
| 12 | Dupont Jumper Wires Male-Female (10 cm) | 40-pin ribbon, 2.54 mm pitch | 1 | `JUS-19949` | 5.40 | `10cm male to female dupont jumper wires` |
| 13 | M3x6 mm Screws + Washers (pack of 10) | 12 screws used total; 8 spares | 2 packs (20 pcs) | `NSZ-07804` | 2.80 | `M3x6mm machine screw` |
| 14 | PLA+ Filament 1.75 mm (1 kg, Grey) | ~140 g used per robot | 1 spool | `SLU-24157` | 59.00 | `Sunlu PLA+ 1.75mm grey filament` |
| 15* | OLED 0.96" I2C Display (SSD1306, 128x64) | `27.3 x 27.8 mm` PCB, 4-pin (`VCC/GND/SCL/SDA`) | 1 | *(common bench part, add if needed)* | ~12.00 | `0.96 inch I2C OLED SSD1306 128x64 4 pin` |

- **Botland 14-item subtotal (excluding OLED):** `285.69 PLN` (`~226.69 PLN` without the 1 kg filament spool).
- **Touch sensor pocket compatibility:** the ceiling pocket inside `PRINT_05` (`30.8 x 22.8 mm`) fits both `DFRobot Gravity DFR0030` (`30 x 22 mm`) and the smaller `Seeed Grove TTP223-B` (`20 x 20 mm`) without modifying the CAD.
- **Speaker cable tip:** `EAK-03468` ships with bare tinned leads (or short leads); solder them directly to the `MAX98357` `+` / `-` output pads or screw terminal.

## Quick Botland.com.pl Cart Import

On Botland.com.pl, open **Cart -> Import list (`Dodaj z pliku / wklej listę`)** and paste:

```text
MOD-08893;1
DNG-13128;1
ADA-09715;1
DFR-21992;1
EAK-03468;1
DFR-11264;1
AKU-15606;1
DNG-16979;1
PLL-01891;1
UCC-02478;1
JUS-19948;1
JUS-19949;1
NSZ-07804;2
SLU-24157;1
```

## Required Tools and Consumables

- Soldering iron + leaded or lead-free solder (~15 solder joints total: power bus, switch, Pololu regulator, speaker pads, and header pins if breakout boards arrive unsoldered)
- Small Phillips screwdriver (for M3x6 screws and SG-90 servo horn screw)
- Wire strippers and flush cutters
- 1x small zip tie (`2.5 mm` wide, for the anti-gear-snag base wire tower)
- Double-sided foam tape or tiny drops of CA/hot glue for seating the LiPo battery, TP4056, Pololu boost board, touch sensor, and optional anti-slip rubber foot pads
- `microUSB` data cable (to flash the ESP32) and `USB-C` cable (to charge the LiPo via a 500 mA PC USB port)
