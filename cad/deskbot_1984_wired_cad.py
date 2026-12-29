import os
import sys
from build123d import *

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deskbot_1984_cad as base

def make_wire(pts, radius, label, color):
    edge = Edge.make_spline([Vector(*p) for p in pts])
    wire_path = Wire([edge])
    plane = Plane(origin=edge.position_at(0), z_dir=edge.tangent_at(0))
    part = sweep(plane * Circle(radius), path=wire_path)
    part.label = label
    part.color = color
    return part

wires = [
    # --- BASE POWER HARNESS ---
    make_wire(
        [(23.5, -14.0, 15.0), (16.0, -3.0, 15.5), (8.0, -1.2, 14.5), (-3.5, 3.6, 13.6)],
        0.65, "WIRE_01_lipo_Bplus_RED", Color(0.92, 0.14, 0.14),
    ),
    make_wire(
        [(23.5, -18.0, 15.0), (14.0, -3.8, 13.5), (8.0, -1.2, 13.0), (-8.5, 3.6, 13.6)],
        0.65, "WIRE_02_lipo_Bminus_BLACK", Color(0.12, 0.13, 0.16),
    ),
    make_wire(
        [(-1.0, 4.2, 13.6), (8.0, 8.5, 14.5), (15.0, 8.5, 15.0), (16.0, 17.7, 26.0)],
        0.65, "WIRE_03_tp4056_to_switch_ORANGE", Color(0.98, 0.52, 0.08),
    ),
    make_wire(
        [(16.0, 17.7, 21.3), (15.0, 10.5, 16.5), (24.0, 8.5, 15.0), (30.5, 7.2, 13.8)],
        0.65, "WIRE_04_switch_to_pololu_YELLOW", Color(0.98, 0.84, 0.12),
    ),
    make_wire(
        [(-11.0, 4.2, 13.6), (6.0, 6.2, 13.0), (15.0, 6.5, 13.2), (25.0, 5.8, 13.2), (30.5, 5.0, 13.8)],
        0.65, "WIRE_05_tp4056_to_pololu_GND_BLACK", Color(0.15, 0.16, 0.20),
    ),

    # --- BASE-TO-HEAD TRUNK (ANTI-GEAR C-CHANNEL -> CHAMFERED Ø12mm NECK -> FLOOR SADDLE -> SHELF SLOT) ---
    make_wire(
        [(35.0, 3.2, 14.0), (24.5, 2.2, 16.0), (22.2, 2.0, 23.5), (22.2, 2.0, 31.5),
         (2.5, 1.0, 35.0), (2.5, 1.0, 46.0), (2.5, 1.0, 57.8),
         (26.5, 1.0, 60.0), (28.5, 2.5, 71.5), (28.5, 4.0, 82.0), (12.0, 17.5, 83.2)],
        0.70, "WIRE_06_neck_5V_RED", Color(0.96, 0.10, 0.10),
    ),
    make_wire(
        [(33.0, 4.2, 14.0), (24.5, 0.5, 16.0), (22.2, 0.5, 23.5), (22.2, 0.5, 31.5),
         (0.0, -1.5, 35.0), (0.0, -1.5, 46.0), (0.0, -1.5, 57.8),
         (26.5, -1.0, 60.0), (28.5, -0.5, 71.5), (28.5, 1.0, 82.0), (9.0, 17.5, 83.2)],
        0.70, "WIRE_07_neck_GND_BLACK", Color(0.10, 0.11, 0.14),
    ),
    make_wire(
        [(-25.3, -22.2, 16.0), (-25.3, -26.5, 14.5), (-16.0, -28.0, 15.0), (-14.5, -2.5, 23.0),
         (-2.5, -1.0, 35.0), (-2.5, -1.0, 46.0), (-2.5, -1.0, 57.8),
         (25.0, -2.5, 61.0), (26.5, -2.0, 71.5), (24.0, 8.0, 83.0), (6.0, 17.5, 83.2)],
        0.65, "WIRE_08_sg90_PWM_ORANGE", Color(0.98, 0.45, 0.05),
    ),

    # --- HEAD ELECTRONICS HARNESSES (LEFT & RIGHT C-CLIP RACEWAYS) ---
    make_wire(
        [(-2.0, -19.2, 109.5), (-18.0, -17.5, 106.5), (-34.8, -14.0, 103.5),
         (-34.8, 3.0, 103.5), (-22.0, 5.0, 95.0), (-12.0, -5.5, 83.2)],
        0.65, "WIRE_09A_oled_I2C_BLUE", Color(0.14, 0.52, 0.96),
    ),
    make_wire(
        [(2.0, -19.2, 109.5), (-16.0, -16.5, 104.0), (-34.8, -11.0, 100.5),
         (-34.8, 5.0, 100.5), (-20.0, 6.0, 92.0), (-17.5, -5.5, 83.2)],
        0.60, "WIRE_09B_oled_3V3_RED", Color(0.94, 0.20, 0.22),
    ),
    make_wire(
        [(-15.5, -22.2, 62.6), (-28.0, -20.0, 69.0), (-34.8, -18.0, 95.0),
         (-34.8, 4.0, 95.0), (-24.0, 11.0, 89.0), (-20.0, 17.5, 83.2)],
        0.70, "WIRE_10_mic_SPH0645_I2S_PURPLE", Color(0.68, 0.28, 0.94),
    ),
    make_wire(
        [(0.0, 11.5, 120.0), (-18.0, 11.5, 117.0), (-34.8, 10.0, 106.0),
         (-34.8, 11.0, 97.5), (-16.0, 13.0, 91.0), (-4.0, 17.5, 83.2)],
        0.65, "WIRE_11_touch_DFR0030_YELLOW", Color(0.96, 0.86, 0.14),
    ),
    make_wire(
        [(19.1, 10.0, 105.8), (13.0, 10.0, 107.0), (5.0, 8.0, 95.0), (-2.0, -5.5, 83.2)],
        0.70, "WIRE_12_amp_MAX98357_I2S_CYAN", Color(0.08, 0.85, 0.85),
    ),
    make_wire(
        [(28.5, 4.0, 82.0), (34.8, 7.0, 83.5), (34.8, 14.0, 84.0), (34.5, 14.0, 104.0), (33.9, 10.0, 105.8)],
        0.60, "WIRE_13_amp_5V_RED", Color(0.95, 0.14, 0.14),
    ),
    make_wire(
        [(24.8, -26.2, 67.0), (32.5, -23.0, 71.0), (34.8, -14.0, 81.5),
         (34.8, 6.0, 81.5), (34.8, 16.0, 92.0), (33.9, 14.5, 104.5)],
        0.65, "WIRE_14_speaker_SPK_GREEN", Color(0.18, 0.88, 0.36),
    ),
]

result = Compound(
    label="DeskBot_1984_v2_Wired_Assembly",
    children=list(base.result.children) + wires,
)
print(f"Built v2.0 WIRED assembly: {len(result.children)} solids (38 parts + {len(wires)} routed 3D wires!)")
