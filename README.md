# DeskBot 1984

![DeskBot 1984 Hero Cover](assets/hero_cover.png)

[![CAD](https://img.shields.io/badge/CAD-Build123d%20%2F%20OpenCASCADE-22c55e)](#cad-files-and-parametric-source)
[![Hardware](https://img.shields.io/badge/MCU-ESP32%2030--pin-3b82f6)](docs/WIRING.md)
[![Print](https://img.shields.io/badge/FDM%20Print-10%20Parts%20%7C%20182x207x60%20mm-f97316)](docs/PRINTING.md)
[![Fasteners](https://img.shields.io/badge/Screws-12x%20M3x6%20Only-eab308)](docs/BOM.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-94a3b8)](LICENSE)

DeskBot 1984 is a compact, 3D-printable desktop voice companion modeled after a 1984 Macintosh CRT workstation. An ESP32 inside the head streams microphone audio over Wi-Fi to a PC for speech recognition and LLM replies, plays back spoken responses through an I2S amplifier and internal speaker, shows expressive animated eyes on a 0.96" OLED, reacts to a capacitive touch keycap on top, and pans left and right on a 3D-printed 16T:24T involute gear drive.

Every structural dimension is driven from a single parametric Build123d Python model (`cad/deskbot_1984_cad.py`). All 38 mechanical and electronic solids pass OpenCASCADE B-Rep validation with 0 colliding pairs and verified linear assembly insertion paths.

## Interactive 3D Exploded and X-Ray Viewer

Open the live online viewer at [ingvartrade.github.io/tabel-asisstent-1994/viewer/](https://ingvartrade.github.io/tabel-asisstent-1994/viewer/) (after enabling GitHub Pages on `main` -> `/docs`) or open [`docs/viewer/index.html`](docs/viewer/index.html) directly in any desktop browser. The standalone WebGL viewer includes all 53 CAD bodies (38 mechanical/electronic parts plus 15 color-coded 3D wires), an explode slider, an X-Ray shell transparency toggle, and individual part isolation.

## Design Highlights

| Parameter | Specification |
| :--- | :--- |
| Overall footprint | `92.0 x 82.4 x 131.4 mm` (`W x D x H`, including boots and top touch keycap) |
| Printable parts | 10 FDM parts (`188.5 cm³` total CAD volume, ~130-150 g PLA+ with 3 walls / 20% gyroid) |
| Single build-plate layout | `182.0 x 207.0 x 60.0 mm` (fits standard `220 x 220 mm` beds such as Ender-3 / Prusa / Bambu A1) |
| Fastener standardization | One screw size for the entire robot: `12x M3x6 mm` into anti-strip 3-lobe self-locking PLA+ bosses (no brass inserts or nuts needed) |
| Head motion | Left-right pan driven by an `SG-90` 180-degree micro servo via `16T:24T` involute gears (`m = 1.25`) |
| Audio hardware | `Adafruit SPH0645LM4H` I2S MEMS mic (I2S0, 3.3V) + `DFRobot MAX98357` I2S amp (I2S1, 5V) + `MG24-15` 0.5W speaker |
| Display and input | `0.96"` I2C SSD1306 OLED (press-fit on 4 printed pegs) + `DFRobot Gravity DFR0030` capacitive touch sensor |
| Power architecture | `3.7V 620 mAh` LiPo -> `TP4056` USB-C charger -> `MTS-102` 3A toggle switch -> `Pololu U1V10F5` 5V step-up |
| Estimated build cost | `~286 PLN` (`~$72 USD`) including a full 1 kg spool of PLA+ filament (`~227 PLN` for electronics and hardware only) |

## Gallery

### Exploded Mechanical Assembly

A split two-piece neck (`PRINT_04A` top flange + `PRINT_04B` 24T involute gear with a 4-flat anti-rotation key) lets the gear assemble around the `PRINT_02` base roof without gluing permanent parts together. The rear CRT cover (`PRINT_06`) registers onto four self-centering rabbet alignment bars and fastens with four flush counterbored `M3x6` screws.

![Exploded Mechanical Assembly](assets/exploded_view.png)

### Internal Cable Management and 15 Routed 3D Wires

Wiring inside compact desktop robots usually jams against the pan gear or pinches when closing the shell. DeskBot 1984 prints dedicated cable channels directly into the housing:

- **Base power organizer:** four-way partition wall separating the LiPo bay, `TP4056` USB-C board, `Pololu U1V10F5` boost converter, and `MTS-102` toggle switch terminals.
- **Anti-gear-snag C-channel tower:** vertical routing chimney with a zip-tie slot that guides the `5V`, `GND`, and `SG-90 PWM` leads straight up into the hollow `Ø12 mm` neck shaft, clear of the `16T:24T` gear mesh.
- **Chamfered hollow neck bore:** `1.2 mm` 45-degree bell-mouth chamfers at both ends of the `PRINT_04A` shaft protect wire insulation during pan rotation.
- **Head wall raceways and ESP32 pass-through:** support-free left and right C-clip channels, a CRT floor saddle, and an `11 x 18 mm` rear shelf cutout route all I2C, I2S0, I2S1, and touch cables to the pins-up `ESP32 DevKit` headers.

![X-Ray Internal Cable Management](assets/cutaway_cables.png)

### Rear Service Ports and External Details

All service interfaces remain accessible without opening the case: rear USB-C charging port and metal `MTS-102` power switch on the plinth, recessed left-side `microUSB` flashing bay for the `ESP32`, front stepped 1984 keyboard relief, acoustic grille louvers, and upper/lower rear ventilation slots.

![Rear Ports and Mechanical Detail](assets/rear_ports_detail.png)

### Single-Plate 10-Part Print Layout

All 10 parts are pre-oriented for FDM printing in `cad/stl/DeskBot_1984_v2_Print_Plate_10_Parts.stl` (`182 x 207 x 60 mm`). Seven parts print with zero supports; the remaining three (`PRINT_02`, `PRINT_05`, and `PRINT_04A`) need only minimal touch-buildplate supports.

![10-Part Print Plate Layout](assets/print_plate_layout.png)

## Repository Structure

```text
deskbot-1984/
├── assets/                          # PyVista/OpenCASCADE PBR studio renders
├── cad/
│   ├── deskbot_1984_cad.py          # Parametric Build123d v2.0 CAD generator
│   ├── deskbot_1984_wired_cad.py    # 53-part wired assembly with 15 spline harnesses
│   ├── step/
│   │   ├── DeskBot_1984_v2_Assembly.step
│   │   ├── DeskBot_1984_v2_Wired_Assembly.step
│   │   └── DeskBot_1984_v2_Print_Plate_10_Parts.step
│   └── stl/
│       ├── DeskBot_1984_v2_Print_Plate_10_Parts.stl
│       └── individual/              # PRINT_01 through PRINT_08R ready to slice
├── docs/
│   ├── ASSEMBLY.md                  # Step-by-step mechanical build and cable routing
│   ├── BOM.md                       # Verified bill of materials (Botland PL + global)
│   ├── PRINTING.md                  # Slicer profiles, orientation, and tolerances
│   ├── WIRING.md                    # Pinout table, power architecture, and safety notes
│   └── viewer/
│       └── index.html               # Standalone interactive WebGL 3D viewer
└── firmware/
    ├── esp32_deskbot/
    │   └── deskbot_1984_test.ino    # Hardware bring-up test sketch (OLED, servo, touch, I2S)
    └── pc_server/
        └── README.md                # Wi-Fi voice bridge architecture (ESP32 <-> PC)
```

## Build Workflow

1. **Order components:** check [docs/BOM.md](docs/BOM.md) for exact dimensions, Botland SKUs, and global equivalents.
2. **Slice and print:** follow [docs/PRINTING.md](docs/PRINTING.md) using either the pre-arranged single plate (`DeskBot_1984_v2_Print_Plate_10_Parts.stl`) or the 10 individual STLs.
3. **Wire and bench-test:** solder the power bus and plug in the Dupont harnesses per [docs/WIRING.md](docs/WIRING.md), then flash `firmware/esp32_deskbot/deskbot_1984_test.ino` before closing the shell.
4. **Assemble and route cables:** follow the numbered build sequence in [docs/ASSEMBLY.md](docs/ASSEMBLY.md) to lock the neck gear, clip all harnesses into the internal raceways, and close the rear cover with 4 `M3x6` screws.

## CAD Files and Parametric Source

To regenerate every STL and STEP file after modifying wall thicknesses, tolerances, or component pockets, install `build123d` in a Python 3.11+ environment and run:

```bash
pip install build123d
python cad/deskbot_1984_cad.py
python cad/deskbot_1984_wired_cad.py
```

Key design constants sit at the top of `cad/deskbot_1984_cad.py` (`BASE_W`, `BASE_D`, `BASE_H`, `CRT_W`, `CRT_D`, `CRT_H`, gear module `PAN_M = 1.25`, and `make_m3_trilobe_cutter` for the 12 anti-strip 3-lobe M3 bosses: `Ø2.48 mm` crush ribs + `Ø3.06 mm` plastic-relief flutes + 45-degree lead-in chamfers).

## License

Released under the [MIT License](LICENSE). You can print, remix, modify, and build upon the CAD files, documentation, and firmware freely.
