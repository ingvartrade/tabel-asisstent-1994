# Mechanical Assembly and Cable Routing Guide

Follow this exact sequence so every gear, wire harness, and screw boss remains reachable without forcing parts. The entire robot uses **12 identical `M3x6 mm` screws** plus the screws included in the `SG-90` servo bag.

![Exploded Mechanical Assembly](../assets/exploded_view.png)

## Pre-Assembly Preparation

1. **Pre-tap all 12 anti-strip 3-lobe M3 bosses by hand:** turn one `M3x6` screw slowly into each trilobular boss (`4` in `PRINT_02` base corners, `2` in `PRINT_04A` bottom neck shaft, `2` in `PRINT_05` floor bosses, `4` in `PRINT_05` rear cover corners) and back it out. The 3 internal crush ribs (`Ø2.48 mm` core) let the steel screw cut full-depth `4.0-4.2 mm` (8+ turns) of locking threads directly into PLA+ with zero inserts or nuts. Tighten by hand only; avoid electric screwdrivers.
2. **Center the SG-90 servo before mounting:** flash `firmware/esp32_deskbot/deskbot_1984_test.ino` (or command `90°` on a servo tester) so the servo shaft sits at exact dead-center (`90°`).
3. **Install the 16T pinion gear (`PRINT_03`):** trim one side of the included single-arm white `SG-90` horn if needed so it nests inside the underside pocket of `PRINT_03`, fasten the horn onto the centered servo shaft with the small central screw included with the `SG-90`, and press `PRINT_03` firmly over the horn.

## Phase 1: Base Plinth and Power Electronics (`PRINT_01`, `PRINT_02`, `PRINT_08L/R`)

1. **Attach the two boots (`PRINT_08L` and `PRINT_08R`):** align the two locating tenons on each boot with the matching sockets on the bottom of `PRINT_01_base_bottom_plate`. Snap them in and secure with two drops of CA glue if the fit is loose. Optionally stick thin anti-slip rubber pads into the `0.6 mm` underside sole recesses.
2. **Mount the `SG-90` servo onto `PRINT_01`:** drop the servo body into the printed servo cradle on `PRINT_01` (output shaft facing toward the center neck hole, wire exiting toward the front). Fasten the two servo ears using the two mounting screws included with the `SG-90`.
3. **Seat the power modules in the `PRINT_01` organizer bays:**
   - Place the `Akyga 620 mAh` LiPo flat in the front-left battery bay (`40 x 20 mm`) with double-sided foam tape. Route its power leads through the printed floor wire-guide saddle toward the rear-left bay.
   - Seat the `HW-373 TP4056` USB-C board in the rear-left pocket (`26 x 17 mm`) with the USB-C receptacle flush against the back edge.
   - Seat the `Pololu U1V10F5` boost converter in the rear-center bay next to the 4-way organizer wall.
4. **Mount the `MTS-102` toggle switch into `PRINT_02`:** unscrew the hex nut and lock washer from the `MTS-102`, insert the threaded bushing from inside `PRINT_02_base_plinth_housing` through the `Ø6.3 mm` rear panel hole, and tighten the hex nut on the outside.
5. **Route base wiring through the anti-gear-snag C-channel:**
   - Tuck the `SG-90` front cable loop under the printed front retainer clip so it cannot rub against the `16T` gear.
   - Bundle the three vertical neck wires (`5V` red, `GND` black, `SG-90 PWM` orange) neatly inside the vertical **C-channel tower** on `PRINT_01` and cinch them with one `2.5 mm` zip tie through the horizontal tower slot. Leave `~10 cm` of free length extending upward above the tower.

## Phase 2: Split Two-Piece Neck Assembly (`PRINT_04A` + `PRINT_04B`)

Do **not** glue `PRINT_04A` and `PRINT_04B` before placing `PRINT_04A` through the `PRINT_02` roof.

1. **Insert `PRINT_04A` from the top:** drop the hollow shaft of `PRINT_04A_neck_flange_shaft` downward through the center circular opening on the roof of `PRINT_02_base_plinth_housing`. Its wide mounting flange rests above the base roof.
2. **Lock the 24T gear (`PRINT_04B`) from underneath:** flip `PRINT_02` upside down and slide `PRINT_04B_neck_gear_24t` onto the 4-flat keyed lower tip of `PRINT_04A` inside the base roof cavity. The four flats transfer torque positively without slipping. Apply one tiny drop of CA glue strictly on the outer rim of the keyed joint if you want permanent axial retention (keep glue away from the `PRINT_02` roof bearing surface so the neck spins freely).
3. **Verify free rotation:** spin `PRINT_04A` by hand inside `PRINT_02`. It should rotate smoothly a full 360 degrees with no binding.
4. **Close the base plinth (`PRINT_01` + `PRINT_02`):**
   - Feed the three vertical neck wires (`5V`, `GND`, `PWM`) straight up through the chamfered `Ø12 mm` bore of `PRINT_04A`.
   - Align the `24T` neck gear (`PRINT_04B`) so it meshes cleanly with the `16T` servo pinion (`PRINT_03`) while lowering `PRINT_02` onto `PRINT_01`. Verify the rear USB-C port aligns with the `PRINT_02` cutout.
   - Fasten the base bottom plate (`PRINT_01`) into `PRINT_02` from underneath using **4x `M3x6` screws**.

## Phase 3: CRT Head Electronics and Raceway Routing (`PRINT_05`, `PRINT_06`, `PRINT_07`)

1. **Bolt the CRT head (`PRINT_05`) to the neck flange (`PRINT_04A`):**
   - Thread the three neck wires through the center floor hole of `PRINT_05_crt_head_front_shell`.
   - Align the four counterbored floor mounting holes of `PRINT_05` with the four flange bosses of `PRINT_04A` (face pointing straight forward, aligned with the front stepped keyboard on `PRINT_02`).
   - Fasten with **4x `M3x6` screws** from inside the CRT head floor.
   - Snap the three neck wires into the **CRT floor cable saddle** so they lie flat and clear of the ESP32 shelf.
2. **Press-fit the 0.96" OLED display:** slide the `0.96"` I2C OLED screen face-forward onto the four built-in `Ø1.80 mm` printed alignment pegs behind the front bezel opening (4-pin header pointing upward or downward depending on your PCB variant; leave a tiny dot of hot glue on two corner pegs if needed).
3. **Mount audio modules and touch sensor inside `PRINT_05`:**
   - Seat the `Adafruit SPH0645LM4H` I2S mic behind the lower-left circular acoustic port (`Ø3.6 mm`) with the bottom-port acoustic hole aligned to the front aperture.
   - Seat the `MG24-15` oval speaker inside the lower-right acoustic pocket behind the four horizontal grille louvers (`24 x 15 mm`).
   - Seat the `DFRobot MAX98357` amplifier into its side bracket next to the speaker.
   - Seat the `DFRobot Gravity DFR0030` capacitive touch sensor face-up inside the ceiling pocket (`30.8 x 22.8 mm`) with double-sided tape, connector facing the rear.
4. **Install the `ESP32 DevKit 30-pin` PINS UP:**
   - Drop the ESP32 onto the four built-in `Ø2.50 mm` self-aligning locating pegs on the horizontal shelf (`Z = 70 mm`) with **header pins facing UP** and the **`microUSB` port facing LEFT** into the recessed left-wall service bay (zero extra M2.5 screws needed). The open U-cutout in the shelf clears the metal WROOM RF shield and underside solder joints.
   - Check through the left-side recessed cutout that a `microUSB` plug inserts smoothly without rubbing.
5. **Plug in all harnesses and clip into wall raceways:**
   - Bring the `5V`, `GND`, and `PWM` wires up through the `11 x 18 mm` right-side pass-through window in the ESP32 shelf and plug them onto `VIN`, `GND`, and `GPIO 13`.
   - Route the OLED I2C harness (`3V3`, `GND`, `GPIO 21`, `GPIO 22`) and mic I2S0 harness (`GPIO 32`, `33`, `34`) along the **left-wall support-free C-clip raceway**.
   - Route the MAX98357 I2S1 harness (`GPIO 25`, `26`, `27`) and ceiling `DFR0030` 3-pin Gravity cable (`GPIO 4`) along the **right-wall C-clip raceway**.
6. **Bench-test before closing:** flip the rear `MTS-102` switch **ON** (or flash `deskbot_1984_test.ino` with switch **OFF** first). Confirm the OLED draws animated eyes, tapping the top roof triggers the touch sensor, and the head pans smoothly left and right without pulling any cable taut.
7. **Close the rear cover (`PRINT_06`) and snap on the keycap (`PRINT_07`):**
   - Align the four self-centering rabbet bars on `PRINT_06_crt_head_back_cover` with the inner rim of `PRINT_05`. Press flush so zero wires are pinched.
   - Fasten the rear cover with the final **4x `M3x6` screws** into the flush counterbored corner seats.
   - Center `PRINT_07_touch_keycap` over the top roof recess using its underside alignment boss and secure with thin double-sided tape or two drops of CA glue (the capacitive touch sensor reads right through the `2.2 mm` roof + keycap stack).

![Rear Ports and Flush Screw Seats](../assets/rear_ports_detail.png)

## Fastener Summary (12 Screws Total)

| Joint | Screw Spec | Quantity |
| :--- | :--- | :-: |
| Base bottom plate (`PRINT_01`) -> Base plinth (`PRINT_02`) | `M3x6 mm` (`4.2 mm` trilobe grip) | 4 |
| 24T neck gear (`PRINT_04B`) -> Neck shaft (`PRINT_04A`) | `M3x6 mm` (`4.0 mm` trilobe grip) | 2 |
| Neck top flange (`PRINT_04A`) -> CRT head floor (`PRINT_05`) | `M3x6 mm` (`4.2 mm` trilobe grip) | 2 |
| CRT rear cover (`PRINT_06`) -> CRT head shell (`PRINT_05`) | `M3x6 mm` (`4.2 mm` trilobe grip) | 4 |
| SG-90 servo ears + pinion horn | Included in SG-90 bag | 3 |
| **Total structural screws** | **`M3x6 mm` only (zero inserts/nuts)** | **12** |
