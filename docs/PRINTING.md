# 3D Printing Guide

DeskBot 1984 consists of 10 FDM-printable parts designed around a standard `0.4 mm` nozzle and `PLA` or `PLA+` filament. All 12 screw bosses use an anti-strip 3-lobe self-locking profile (`Ø2.48 mm` inscribed crush ribs + 3x `Ø3.06 mm` plastic-relief flutes + 45-degree lead-in chamfer inside `Ø8.6 mm` reinforced walls) so steel `M3x6` screws cut full-depth threads directly into PLA+ and stay locked without brass heat-set inserts or nuts.

![10-Part Print Plate](../assets/print_plate_layout.png)

## Recommended Slicer Settings

| Setting | Body and Structural Parts (`PRINT_01`, `02`, `05`, `06`, `07`, `08L/R`) | Precision Gears and Neck (`PRINT_03`, `04A`, `04B`) |
| :--- | :--- | :--- |
| Material | PLA+ (e.g. Sunlu PLA+ Grey) | PLA+ or PETG |
| Nozzle diameter | `0.4 mm` | `0.4 mm` |
| Layer height | `0.20 mm` | `0.16 mm` (or `0.12 mm` for quieter teeth) |
| Wall loops (perimeters) | `3` (`1.2 mm` wall skin) | `4` (solid teeth and D-shaft hub) |
| Infill | `20% Gyroid` | `30% Gyroid` |
| Top / bottom shell layers | `4 / 4` | `5 / 5` |
| Seam position | Rear / Aligned | Random (gears) / Rear (`PRINT_04A`) |
| Brim | None (optional `4 mm` outer brim on `PRINT_07`) | `3 mm` outer brim on `PRINT_03` only |
| Elephant-foot compensation | `0.15 mm` | `0.20 mm` (keeps gear teeth crisp) |

## Part-by-Part Table

Total CAD solid volume across all 10 parts is `188.5 cm³`. With 3 walls and 20% gyroid infill, actual filament consumption is roughly `130-150 g` (including purge lines and minimal tree supports).

| STL File | Qty | CAD Volume (`cm³`) | Print Orientation | Supports | Notes |
| :--- | :---: | :---: | :--- | :--- | :--- |
| `PRINT_01_base_bottom_plate.stl` | 1 | `20.1` | Flat on bottom face | None | Printed power organizer, anti-snag C-channel tower, and SG-90 wire retainer clip face up |
| `PRINT_02_base_plinth_housing.stl` | 1 | `48.8` | Upside down (top roof on bed) | Build plate only | Tree supports for the rear USB-C and MTS-102 cutouts; front stepped keyboard prints cleanly vertically |
| `PRINT_03_pan_pinion_16t_gear.stl` | 1 | `1.1` | Teeth flat on bed, hub up | None | Print at `0.16 mm` for smooth mesh with `PRINT_04B`; press-fits onto SG-90 white horn |
| `PRINT_04A_neck_flange_shaft.stl` | 1 | `8.5` | Wide top flange flat on bed, shaft up | Build plate only | `Ø12 mm` bore has `1.2 mm` 45-degree chamfers on both ends |
| `PRINT_04B_neck_gear_24t.stl` | 1 | `1.8` | Flat on bed | None | Four-flat key locks onto `PRINT_04A`; print at `0.16 mm` |
| `PRINT_05_crt_head_front_shell.stl` | 1 | `69.2` | Face-down (front bezel on bed) | Build plate only | Internal wall C-clips and ESP32 shelf have built-in 45-degree lead-ins; support only the side microUSB cutout and roof pocket |
| `PRINT_06_crt_head_back_cover.stl` | 1 | `23.9` | Outer back face flat on bed | None | Self-centering rabbet bars and counterbored M3 seats print support-free |
| `PRINT_07_touch_keycap.stl` | 1 | `1.3` | Flat underside on bed, dished top up | None | Print in a contrasting color (terracotta, burnt orange, or charcoal) if desired |
| `PRINT_08L_boot_left.stl` | 1 | `6.9` | Flat sole on bed, tenons up | None | Underside `0.6 mm` recess accepts adhesive rubber/foam pads |
| `PRINT_08R_boot_right.stl` | 1 | `6.9` | Flat sole on bed, tenons up | None | Mirror of left boot; snaps/glues cleanly into `PRINT_01` sockets |

## Single Print Plate vs. Individual STLs

- **One-shot print (`cad/stl/DeskBot_1984_v2_Print_Plate_10_Parts.stl`):** all 10 parts pre-oriented and spaced inside a `182.0 x 207.0 x 60.0 mm` footprint (`0` overlaps). Use `0.20 mm` layer height across the plate, or use slicer **Split to Objects** + per-object `0.16 mm` layer height on `PRINT_03` and `PRINT_04B`.
- **Two-plate print (recommended for cleanest gears):** print the 8 housing parts (`PRINT_01`, `02`, `05`, `06`, `07`, `08L`, `08R`, `04A`) at `0.20 mm`, then print the two involute gears (`PRINT_03`, `PRINT_04B`) together at `0.16 mm` with `4` walls and `0.20 mm` elephant-foot compensation.

## Tolerance Check Before Assembly

1. **Neck gear key fit (`PRINT_04A` + `PRINT_04B`):** `PRINT_04B` should slide onto the 4-flat keyed tip of `PRINT_04A` with light finger pressure. If your printer over-extrudes, run a few passes of 400-grit sandpaper on the four flats.
2. **Gear mesh (`PRINT_03` + `PRINT_04B`):** center distance is `25.0 mm` (`(16 + 24) * 1.25 / 2`) with `0.15 mm` radial clearance. Spin both gears together by hand before mounting the servo to knock off any first-layer burrs.
3. **Anti-strip 3-lobe M3 bosses:** pre-tap each of the 12 trilobular bosses slowly by hand (`4` in `PRINT_02`, `2` in `PRINT_04A`, `2` in `PRINT_05` floor, `4` in `PRINT_05` rear corners) with one `M3x6` screw before final assembly. Turn half a turn in, quarter turn back so the steel threads cut crisp grooves into the 3 PLA+ crush ribs while displaced plastic collects in the 3 relief flutes. Do not use a power drill.

![Anti-Strip 3-Lobe M3 Self-Locking Boss](../assets/trilobe_m3_boss_detail.png)
