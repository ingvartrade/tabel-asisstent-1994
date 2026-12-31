import os
import glob
from build123d import *
from bd_warehouse.gear import SpurGear
from bd_warehouse.fastener import SocketHeadCapScrew

# ==============================================================================
# DESKBOT 1984 v2.1 — OPEN-SOURCE PRODUCTION CAD (Build123d)
# Retro 1984 Macintosh Voice Desk Companion (ESP32 + I2S Voice + 16T:24T Pan)
#
# Key v2.1 Upgrades:
#   - Anti-strip 3-lobe self-locking M3 bosses (Ø2.48 mm crush ribs + Ø3.06 mm
#     plastic-relief flutes + 45-deg lead-in chamfers, 4.0-4.2 mm engagement) on
#     ALL 12 M3x6 screw joints -> screws cut full-depth threads in PLA+ and stay
#     locked without brass inserts or extra nuts!
#   - Built-in Ø2.50 mm ESP32 locating pegs + tighter Ø1.56 mm SG-90 pilot holes
#   - Sculpted 1984 stepped retro keyboard bar (45-deg self-supporting keys)
#   - Self-centering rabbet alignment lip on removable CRT rear cover (PRINT_06)
#   - Recessed left-side microUSB bay + right-side decorative cooling louvers
#   - Dish-contoured vintage keycap (PRINT_07) with centering boss
#   - Universal ceiling touch pocket (30.8x22.8 mm: fits DFRobot DFR0030 & Grove TTP223)
#   - Pro internal cable management: anti-gear-snag C-channel baffle, 4-way power
#     organizer clip, SG90 loop clip, chamfered Ø12mm neck conduit, CRT floor
#     saddle, dedicated ESP32 shelf pass-through slot, and full-length left/right
#     support-free C-clip raceways!
#   - Single fastener standard across entire robot: 12x M3x6 (Botland NSZ-07804)
# ==============================================================================
import math

def make_m3_trilobe_cutter(depth, chamfer_at_top=False, chamfer_at_bottom=False):
    """3-lobe anti-strip self-locking M3 bore cutter (Ø2.48 mm crush core + 3x Ø3.06 mm relief flutes).
    Screw cuts full-depth M3x0.5 threads into 3 solid 120-deg PLA+ ribs while displaced plastic
    flows into the 3 flutes -> high torque retention, zero cracking, zero inserts/nuts needed!
    Extends 0.15 mm past Z = 0 to prevent coplanar boolean skin artifacts at the entry mouth.
    """
    with BuildPart() as pc:
        with BuildSketch(Plane.XY.offset(-0.15)):
            Circle(1.24)  # Ø2.48 mm inscribed crush diameter (= M3 minor root Ø2.46 mm)
            for deg in (0.0, 120.0, 240.0):
                rad = math.radians(deg)
                with Locations((0.88 * math.cos(rad), 0.88 * math.sin(rad))):
                    Circle(0.65)  # Outer relief flute reaches R = 1.53 mm (Ø3.06 mm)
        extrude(amount=depth + 0.15)
        if chamfer_at_bottom:
            with Locations((0, 0, 0.25)):
                Cone(bottom_radius=2.04, top_radius=1.24, height=0.80)
        if chamfer_at_top:
            with Locations((0, 0, depth - 0.25)):
                Cone(bottom_radius=1.24, top_radius=2.04, height=0.80)
    return pc.part

REPO_ROOT = r"c:\Users\Admin\Downloads\papa kniga\deskbot-1984"
STL_DIR = os.path.join(REPO_ROOT, "cad", "stl", "individual")
STEP_DIR = os.path.join(REPO_ROOT, "cad", "step")
PLATE_STL = os.path.join(REPO_ROOT, "cad", "stl", "DeskBot_1984_v2_Print_Plate_10_Parts.stl")
PLATE_STEP = os.path.join(STEP_DIR, "DeskBot_1984_v2_Print_Plate_10_Parts.step")

# --- Parametric Global Dimensions (mm) ---
FOOT_H = 8.0
PLATE_T = 3.0
BASE_Z0 = FOOT_H + PLATE_T       # 11.0
BASE_W = 92.0                    # X: -46..+46 (inner X: -43.2..+43.2)
BASE_D = 66.0                    # Y: -33..+33 (inner Y: -30.2..+30.2)
BASE_H = 34.5                    # Z: 11.0..45.5 (inner ceiling Z = 42.5)
BASE_Z1 = BASE_Z0 + BASE_H       # 45.5
WALL = 2.8

# Involute Pan Gear Train in Base (m = 1.25 mm, PA = 20 deg, 0.30 mm FDM backlash)
PAN_M = 1.25
PAN_Z1 = 16                      # Pinion on SG-90 (pitch dia 20.0 mm, OD 22.5 mm)
PAN_Z2 = 24                      # Bull gear on neck hub (pitch dia 30.0 mm, OD 32.5 mm)
PAN_CD = PAN_M * (PAN_Z1 + PAN_Z2) / 2.0 + 0.30  # 25.30 mm
PAN_GEAR_THK = 4.0
PAN_GEAR_Z0 = 37.4               # Sits cleanly on SG-90 spline (Z=37.2..40.7), below roof (42.5)

# Hollow 2-Piece Pan-Only Neck Turntable Hub (04A inserts from TOP, 04B locks from BOTTOM with 2x M3x6!)
NECK_BORE_R = 6.0                # 12 mm central wire conduit with smooth 45-deg bell-mouth chamfers
NECK_OD_R = 12.2                 # 24.4 mm shaft OD (drops smoothly through Ø25.1 mm base roof bore)
NECK_FLAT_X = 10.6               # Double-D anti-rotation flat key for positive torque transfer
NECK_GEAR_SCREW_Y = 9.1          # 2x M3x6 screws lock 24T gear from open bottom of base
NECK_FLANGE_Z0 = 51.0            # Flange Z = 51.0..54.0 (OD 42 mm)
NECK_SCREW_X = 16.5              # 2x M3x6 bolts attach neck shaft to CRT head on open table

# Upper 1984 CRT Head (Split into Front Shell + Self-Centering Rear Cover at Y = +27.0)
CRT_Z0 = 54.0
CRT_W = 80.0                     # X: -40..+40 (inner X: -37.2..+37.2)
CRT_D = 66.0                     # Y: -33..+33 (front shell Y: -33..+27, back cover Y: +27..+33)
CRT_H = 74.0                     # Z: 54.0..128.0 (inner Z: 56.8..125.2)
CRT_Z1 = CRT_Z0 + CRT_H          # 128.0
CRT_SPLIT_Y = 27.0
SCREEN_ZC = 98.0

# Internal Component Coordinates (Exact Botland.com.pl Cart Dimensions)
FASCIA_ZC = 67.0
MIC_X = -15.5                    # ADA-09715 Adafruit SPH0645LM4H I2S Mic (17.0 x 13.0 x 2.0 mm)
SPK_X = 12.5                     # EAK-03468 MG24-15 Speaker 0.5W 8Ohm (24.0 x 15.0 x 4.0 mm)
ESP32_X = -9.5                   # MOD-08893 ESP32 DevKit 30-pin (PINS UP, short-end microUSB at left wall)
ESP32_Y = 6.0
ESP32_SHELF_Z = 70.0             # Lowered shelf -> 34+ mm open sky above all 30 goldpins!
AMP_X = 26.5                     # DFR-21992 DFRobot MAX98357 I2S Amp (18.0 x 18.0 mm)
AMP_Y = 10.0                     # Near open rear door for effortless Dupont plug-in
AMP_SHELF_Z = 96.0               # 19.6+ mm overhead clearance

def make_sg90(label, color=Color(0.10, 0.44, 0.90)):
    with BuildPart() as p:
        with BuildSketch(Plane.XY):
            with Locations((0, -5.9)):
                Rectangle(12.2, 22.5)
        extrude(amount=22.5)
        with BuildSketch(Plane.XY.offset(15.9)):
            with Locations((0, -5.9)):
                Rectangle(12.2, 32.2)
            with Locations((0, -5.9 - 13.75), (0, -5.9 + 13.75)):
                Circle(1.1, mode=Mode.SUBTRACT)
        extrude(amount=2.5)
        with BuildSketch(Plane.XY.offset(22.5)):
            Circle(5.6)
        extrude(amount=3.5)
        with BuildSketch(Plane.XY.offset(26.0)):
            Circle(2.4)
        extrude(amount=3.5)
    part = p.part
    part.label = label
    part.color = color
    return part

# ==============================================================================
# 1. PRINTABLE PART 1: FLAT BASE BOTTOM PLATE + PRO CABLE CLIPS + 2x RETRO BOOTS
# ==============================================================================
BASE_SCREW_PTS = [(-40.0, -27.0), (40.0, -27.0), (-40.0, 27.0), (40.0, 27.0)]

def make_boot(x_pos, label):
    with BuildPart() as pb:
        with BuildSketch(Plane.XY):
            with Locations((x_pos, -2.0)):
                RectangleRounded(20.0, 42.0, 4.0)
        extrude(amount=FOOT_H)
        # Subtle 0.6 mm underside pad recess for optional rubber/felt anti-slip feet
        with BuildSketch(Plane.XY):
            with Locations((x_pos, -2.0)):
                RectangleRounded(14.0, 34.0, 2.5)
        extrude(amount=0.6, mode=Mode.SUBTRACT)
        # Top 1.0 mm locating tenon that drops snugly into PRINT_01 underside pocket
        with BuildSketch(Plane.XY.offset(FOOT_H)):
            with Locations((x_pos, -2.0)):
                RectangleRounded(16.0, 38.0, 3.0)
        extrude(amount=1.0)
    part = pb.part
    part.label = label
    part.color = Color(0.20, 0.21, 0.25)
    return part

boot_left = make_boot(-20.0, "PRINT_08L_boot_left")
boot_right = make_boot(20.0, "PRINT_08R_boot_right")

with BuildPart() as p_bot:
    with BuildSketch(Plane.XY.offset(FOOT_H)):
        RectangleRounded(BASE_W - 0.6, BASE_D - 0.6, 5.0)
    extrude(amount=PLATE_T)
    # 1.1 mm locating pockets on underside for snap/glue-in retro boots (0.2 mm FDM clearance)
    with BuildSketch(Plane.XY.offset(FOOT_H - 0.1)):
        with Locations((-20.0, -2.0), (20.0, -2.0)):
            RectangleRounded(16.4, 38.4, 3.2)
    extrude(amount=1.2, mode=Mode.SUBTRACT)
    # 4x M3 clearance holes + 1.2 mm underside counterbores (gives 4.2 mm = 8.4 full M3 turns in PRINT_02!)
    with BuildSketch(Plane.XY.offset(FOOT_H - 0.5)):
        with Locations(*BASE_SCREW_PTS):
            Circle(1.65)
    extrude(amount=PLATE_T + 1.0, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(FOOT_H - 0.5)):
        with Locations(*BASE_SCREW_PTS):
            Circle(3.4)
    extrude(amount=1.7, mode=Mode.SUBTRACT)

    # SG-90 Pan Servo Mounting Posts (Z = 11.0..27.1; tight Ø1.56 mm pilot + lead-in chamfer for SG-90 screws!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((-PAN_CD, -5.9 - 13.75), (-PAN_CD, -5.9 + 13.75)):
            Rectangle(12.2, 5.0)
            Circle(0.78, mode=Mode.SUBTRACT)
    extrude(amount=27.1 - BASE_Z0)
    for sy in (-5.9 - 13.75, -5.9 + 13.75):
        with Locations((-PAN_CD, sy, 27.1 - 0.35)):
            Cone(bottom_radius=0.78, top_radius=1.18, height=0.70, mode=Mode.SUBTRACT)

    # 1) LiPo 3.7V Battery Cradle (AKU-15606 Akyga 620mAh 40x20x8.5 mm -> inner 41.4 x 21.0 mm)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((6.5, -16.0)):
            Rectangle(44.0, 23.6)
            Rectangle(41.4, 21.0, mode=Mode.SUBTRACT)
    extrude(amount=4.5)
    with Locations((6.5, -4.5, BASE_Z0 + 2.5)):
        Box(12.0, 4.0, 5.0, mode=Mode.SUBTRACT)

    # 2) TP4056 Type-C Charger Cradle (17 mm wide x 26 mm deep, USB-C on short +Y rear edge!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((-6.0, 15.8)):
            Rectangle(20.4, 28.0)
            Rectangle(17.6, 26.6, mode=Mode.SUBTRACT)
    extrude(amount=3.0)
    with Locations((-6.0, 29.8, BASE_Z0 + 1.5)):
        Box(22.0, 2.0, 4.0, mode=Mode.SUBTRACT)
    with Locations((-6.0, 2.4, BASE_Z0 + 1.5)):
        Box(12.0, 4.0, 4.0, mode=Mode.SUBTRACT)

    # 3) Pololu U1V10F5 5V 1.2A Step-Up Cradle (PLL-01891 12x9x3 mm -> inner 12.6 x 9.6 mm)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((34.5, 6.0)):
            Rectangle(15.2, 12.2)
            Rectangle(12.6, 9.6, mode=Mode.SUBTRACT)
    extrude(amount=2.8)

    # --- PRO CABLE MANAGEMENT IN BASE (0% OVERHANG, PROTECTS 16T:24T GEARS!) ---
    # 4A) 4-Way Power Bus Organizer Clip between TP4056, MTS-102 switch, and Pololu
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((15.0, 8.5)):
            Rectangle(8.4, 8.4)
            Rectangle(9.0, 4.6, mode=Mode.SUBTRACT)
            Rectangle(4.6, 9.0, mode=Mode.SUBTRACT)
    extrude(amount=8.5)

    # 4B) Anti-Gear-Snag Vertical C-Channel Wire Tower + Zip-Tie Slot (keeps 5V/GND/SG90 away from 24T gear!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((21.0, 1.5)):
            Rectangle(6.0, 8.0)
        with Locations((22.2, 1.5)):
            Rectangle(4.4, 4.6, mode=Mode.SUBTRACT)
    extrude(amount=19.0)
    # Horizontal zip-tie slot through the back wall of the C-channel tower (Z = 22..25)
    with Locations((19.0, 1.5, 23.5)):
        Box(4.0, 3.6, 2.4, mode=Mode.SUBTRACT)

    # 4C) SG-90 Front Cable Loop Retainer Clip (prevents wire pinching against base housing wall!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((-25.3, -26.5)):
            Rectangle(8.4, 5.2)
        with Locations((-25.3, -26.5)):
            Rectangle(4.8, 6.0, mode=Mode.SUBTRACT)
    extrude(amount=8.0)

    # 4D) LiPo-to-TP4056 Floor Wire Guide Saddle (tucks B+/B- flat in center corridor below neck!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((8.0, -1.2)):
            Rectangle(4.6, 4.8)
        with Locations((8.0, -1.2)):
            Rectangle(5.2, 2.2, mode=Mode.SUBTRACT)
    extrude(amount=6.5)

assert len(p_bot.solids()) == 1
base_bottom_plate = p_bot.part
base_bottom_plate.label = "PRINT_01_base_bottom_plate"
base_bottom_plate.color = Color(0.24, 0.25, 0.29)

# ==============================================================================
# 2. PRINTABLE PART 2: BASE PLINTH HOUSING (Sculpted 1984 Keyboard + Rear Ports)
# ==============================================================================
with BuildPart() as p_base:
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        RectangleRounded(BASE_W, BASE_D, 5.5)
    extrude(amount=BASE_H)
    with BuildSketch(Plane.XY.offset(BASE_Z0 - 0.5)):
        RectangleRounded(BASE_W - 2 * WALL, BASE_D - 2 * WALL, 3.5)
    extrude(amount=(BASE_H - 3.0) + 0.5, mode=Mode.SUBTRACT)

    # 4x Reinforced Ø8.6 mm M3 Anti-Strip 3-Lobe Self-Locking Bosses (zero inserts/nuts needed!)
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations(*BASE_SCREW_PTS):
            Circle(4.3)
    extrude(amount=BASE_H - 3.0)
    m3_base_cutter = make_m3_trilobe_cutter(10.0, chamfer_at_bottom=True)
    for (sx, sy) in BASE_SCREW_PTS:
        add(m3_base_cutter.moved(Pos(sx, sy, BASE_Z0)), mode=Mode.SUBTRACT)

    # Top central circular bearing bore for neck turntable shaft (Ø25.1 mm)
    with BuildSketch(Plane.XY.offset(BASE_Z1 - 4.0)):
        Circle(NECK_OD_R + 0.35)
    extrude(amount=5.0, mode=Mode.SUBTRACT)

    # Rear Cutouts on +Y wall: TP4056 USB-C + 2x LED peepholes + MTS-102 3A Toggle Hole (Ø6.50 mm)
    with Locations((-6.0, BASE_D / 2.0, 15.8)):
        Box(11.4, 8.0, 6.0, mode=Mode.SUBTRACT)
    with Locations(Pos(-11.8, BASE_D / 2.0, 15.5) * Rot(90, 0, 0)):
        Cylinder(radius=1.0, height=8.0, mode=Mode.SUBTRACT)
    with Locations(Pos(-0.2, BASE_D / 2.0, 15.5) * Rot(90, 0, 0)):
        Cylinder(radius=1.0, height=8.0, mode=Mode.SUBTRACT)
    with Locations(Pos(16.0, BASE_D / 2.0, 26.0) * Rot(90, 0, 0)):
        Cylinder(radius=3.25, height=8.0, mode=Mode.SUBTRACT)

    # Sculpted 1984 Retro Stepped Keyboard Cluster on Front Face (-Y, subtle 2.0 mm relief -> 0 supports!)
    with BuildSketch(Plane.XZ.offset(BASE_D / 2.0)):
        with Locations((0, BASE_Z0 + 16.5)):
            RectangleRounded(64.0, 12.0, 2.0)
    extrude(amount=1.4)
    # Upper row: 6 tactile mini-keys + lower row: spacebar & 2 modifier keys (total protrusion 2.4 mm)
    for kx in (-23.0, -13.8, -4.6, 4.6, 13.8, 23.0):
        with BuildSketch(Plane.XZ.offset(BASE_D / 2.0 + 1.4)):
            with Locations((kx, BASE_Z0 + 19.2)):
                RectangleRounded(7.2, 3.6, 0.8)
        extrude(amount=1.0)
    with BuildSketch(Plane.XZ.offset(BASE_D / 2.0 + 1.4)):
        with Locations((-22.0, BASE_Z0 + 13.8), (22.0, BASE_Z0 + 13.8)):
            RectangleRounded(9.2, 3.6, 0.8)
        with Locations((0.0, BASE_Z0 + 13.8)):
            RectangleRounded(29.0, 3.6, 0.8)
    extrude(amount=1.0)

assert len(p_base.solids()) == 1
base_plinth_housing = p_base.part
base_plinth_housing.label = "PRINT_02_base_plinth_housing"
base_plinth_housing.color = Color(0.86, 0.82, 0.72)

# ==============================================================================
# 3. BASE ELECTRONICS (Exact Botland.com.pl Dimensions seated flush on Z = 11.0)
# ==============================================================================
with BuildPart() as p_lipo:
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((4.7, -16.0)):
            RectangleRounded(36.4, 20.0, 1.5)
    extrude(amount=8.5)
elec_battery_lipo = p_lipo.part
elec_battery_lipo.label = "ELEC_lipo_akyga_620mah_40x20"
elec_battery_lipo.color = Color(0.58, 0.66, 0.78)

with BuildPart() as p_kap:
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((24.7, -16.0)):
            Rectangle(3.6, 20.0)
    extrude(amount=8.5)
elec_battery_kapton = p_kap.part
elec_battery_kapton.label = "ELEC_lipo_kapton_tape"
elec_battery_kapton.color = Color(0.94, 0.68, 0.08)

with BuildPart() as p_tp:
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((-6.0, 16.5)):
            Rectangle(17.0, 26.0)
    extrude(amount=1.6)
    with BuildSketch(Plane.XY.offset(BASE_Z0 + 1.6)):
        with Locations((-6.0, 26.2)):
            RectangleRounded(9.0, 7.4, 1.0)
    extrude(amount=3.2)
    with BuildSketch(Plane.XY.offset(BASE_Z0 + 1.6)):
        with Locations((-6.0, 15.5)):
            Rectangle(5.0, 4.0)
    extrude(amount=1.5)
elec_tp4056 = p_tp.part
elec_tp4056.label = "ELEC_tp4056_usbc_charger"
elec_tp4056.color = Color(0.76, 0.12, 0.14)

with BuildPart() as p_pol:
    with BuildSketch(Plane.XY.offset(BASE_Z0)):
        with Locations((34.5, 6.0)):
            Rectangle(11.5, 8.9)
    extrude(amount=1.6)
    with BuildSketch(Plane.XY.offset(BASE_Z0 + 1.6)):
        with Locations((34.5, 6.0)):
            Rectangle(4.2, 4.2)
    extrude(amount=1.4)
elec_pololu_5v = p_pol.part
elec_pololu_5v.label = "ELEC_pololu_u1v10f5_5v_boost"
elec_pololu_5v.color = Color(0.10, 0.48, 0.24)

with BuildPart() as p_sw:
    with Locations((16.0, 25.85, 26.0)):
        Box(6.6, 8.7, 12.7)
    for pz in (21.3, 26.0, 30.7):
        with Locations((16.0, 19.65, pz)):
            Box(1.6, 3.7, 1.0)
    with Locations(Pos(16.0, 33.85, 26.0) * Rot(90, 0, 0)):
        Cylinder(radius=3.05, height=7.3)
    with Locations(Pos(16.0, 34.0, 26.0) * Rot(90, 0, 0)):
        Cylinder(radius=4.8, height=2.0)
    with Locations(Pos(16.0, 42.25, 26.0) * Rot(90, 0, 0)):
        Cylinder(radius=1.4, height=9.5)
elec_power_switch = p_sw.part
elec_power_switch.label = "ELEC_mts102_toggle_switch_3a"
elec_power_switch.color = Color(0.75, 0.78, 0.84)

elec_sg90_pan = make_sg90("ELEC_sg90_pan_servo").moved(Location((-PAN_CD, 0.0, 11.2)))

# ==============================================================================
# 4. REAL INVOLUTE PAN GEAR TRAIN — 2-PIECE ASSEMBLEABLE NECK (ALL M3x6!)
# ==============================================================================
with BuildPart() as p_pinion1:
    SpurGear(
        module=PAN_M,
        tooth_count=PAN_Z1,
        pressure_angle=20.0,
        thickness=PAN_GEAR_THK,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    with BuildSketch(Plane.XY):
        Circle(2.4)
    extrude(amount=PAN_GEAR_THK, mode=Mode.SUBTRACT)
assert len(p_pinion1.solids()) == 1
pan_pinion_16t = p_pinion1.part.moved(Location((-PAN_CD, 0.0, PAN_GEAR_Z0)))
pan_pinion_16t.label = "PRINT_03_pan_pinion_16t_gear"
pan_pinion_16t.color = Color(0.96, 0.44, 0.16)

with BuildPart() as p_neck_shaft:
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0)):
        Circle(NECK_OD_R)
    extrude(amount=CRT_Z0 - PAN_GEAR_Z0)
    with BuildSketch(Plane.XY.offset(BASE_Z1)):
        Circle(13.5)
    extrude(amount=2.2)
    with BuildSketch(Plane.XY.offset(NECK_FLANGE_Z0)):
        Circle(21.0)
    extrude(amount=CRT_Z0 - NECK_FLANGE_Z0)
    with Locations((-NECK_FLAT_X - 3.0, 0.0, 39.8), (NECK_FLAT_X + 3.0, 0.0, 39.8)):
        Box(6.0, 26.0, 5.0, mode=Mode.SUBTRACT)
    # Central Ø12 mm Wire Conduit Bore + Smooth 1.2 mm 45-deg Anti-Chafing Bell-Mouth Chamfers!
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0 - 0.5)):
        Circle(NECK_BORE_R)
    extrude(amount=(CRT_Z0 - PAN_GEAR_Z0) + 1.0, mode=Mode.SUBTRACT)
    with Locations((0, 0, CRT_Z0 - 0.6)):
        Cone(bottom_radius=NECK_BORE_R, top_radius=NECK_BORE_R + 1.2, height=1.2, mode=Mode.SUBTRACT)
    with Locations((0, 0, PAN_GEAR_Z0 + 0.6)):
        Cone(bottom_radius=NECK_BORE_R + 1.2, top_radius=NECK_BORE_R, height=1.2, mode=Mode.SUBTRACT)
    # 2x M3 Clearance Holes + 1.2 mm Counterbores in Upper Flange (4.2 mm = 8.4 full M3 turns in PRINT_05!)
    with BuildSketch(Plane.XY.offset(NECK_FLANGE_Z0 - 0.5)):
        with Locations((-NECK_SCREW_X, 0.0), (NECK_SCREW_X, 0.0)):
            Circle(1.65)
    extrude(amount=(CRT_Z0 - NECK_FLANGE_Z0) + 1.0, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(NECK_FLANGE_Z0 - 0.5)):
        with Locations((-NECK_SCREW_X, 0.0), (NECK_SCREW_X, 0.0)):
            Circle(3.3)
    extrude(amount=1.7, mode=Mode.SUBTRACT)
    # 2x M3 Anti-Strip 3-Lobe Self-Locking Bores in bottom of shaft (locks 24T gear rock-solid!)
    m3_gear_cutter = make_m3_trilobe_cutter(8.0, chamfer_at_bottom=True)
    for sy in (-NECK_GEAR_SCREW_Y, NECK_GEAR_SCREW_Y):
        add(m3_gear_cutter.moved(Pos(0.0, sy, PAN_GEAR_Z0)), mode=Mode.SUBTRACT)

assert len(p_neck_shaft.solids()) == 1
neck_flange_shaft = p_neck_shaft.part
neck_flange_shaft.label = "PRINT_04A_neck_flange_shaft"
neck_flange_shaft.color = Color(0.28, 0.31, 0.37)

with BuildPart() as p_neck_gear:
    with Locations(Pos(0, 0, PAN_GEAR_Z0) * Rot(0, 0, 180.0 / PAN_Z2)):
        SpurGear(
            module=PAN_M,
            tooth_count=PAN_Z2,
            pressure_angle=20.0,
            thickness=PAN_GEAR_THK + 0.8,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0 - 2.0)):
        Circle(NECK_OD_R)
    extrude(amount=2.0)
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0)):
        Circle(NECK_OD_R + 0.20)
        with Locations((-NECK_FLAT_X - 0.20 - 3.0, 0.0), (NECK_FLAT_X + 0.20 + 3.0, 0.0)):
            Rectangle(6.0, 26.0, mode=Mode.SUBTRACT)
    extrude(amount=5.5, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0 - 2.5)):
        Circle(NECK_BORE_R)
    extrude(amount=3.0, mode=Mode.SUBTRACT)
    with BuildSketch(Plane.XY.offset(PAN_GEAR_Z0 - 2.5)):
        with Locations((0.0, -NECK_GEAR_SCREW_Y), (0.0, NECK_GEAR_SCREW_Y)):
            Circle(1.7)
    extrude(amount=3.0, mode=Mode.SUBTRACT)

assert len(p_neck_gear.solids()) == 1
neck_gear_24t = p_neck_gear.part
neck_gear_24t.label = "PRINT_04B_neck_gear_24t"
neck_gear_24t.color = Color(0.88, 0.56, 0.14)

# ==============================================================================
# 5. PRINTABLE PART 5: CRT HEAD FRONT SHELL (v2.0 Industrial Details + Pro Cable Routing!)
# ==============================================================================
CRT_SCREW_PTS = [(-33.0, 60.5), (33.0, 60.5), (-33.0, 121.5), (33.0, 121.5)]

with BuildPart() as p_crt_front:
    # 5A. Outer retro 1984 CRT shell (Y = -33.0..+27.0, R=3.5 matching PRINT_06 -> uniform 2.8 mm wall!)
    with BuildSketch(Plane.XY.offset(CRT_Z0)):
        with Locations((0, -3.0)):
            RectangleRounded(CRT_W, 60.0, 3.5)
    extrude(amount=CRT_H)

    # 5B. Hollow interior cavity open cleanly at rear Y = +27.0
    with BuildSketch(Plane.XY.offset(CRT_Z0 + WALL)):
        with Locations((0, -1.1)):
            RectangleRounded(CRT_W - 2 * WALL, 58.2, 1.0)
    extrude(amount=CRT_H - 2 * WALL, mode=Mode.SUBTRACT)

    # 5C. ALL ADDITIVE INTERNAL MOUNTS & CABLE RACEWAYS FIRST
    # 1) 4x Rear Cover M3 Corner Gusset Blocks (Y = +18.0..+27.0)
    for (sx, sz) in CRT_SCREW_PTS:
        bx = 33.2 if sx > 0 else -33.2
        bz = 121.3 if sz > 90 else 60.7
        with Locations((bx, 22.5, bz)):
            Box(8.6, 9.0, 8.6)

    # 2) 2x Reinforced Ø8.6 mm Internal M3 Neck-Mounting Bosses rising from CRT floor (Z = 56.8..64.0)
    with BuildSketch(Plane.XY.offset(CRT_Z0 + WALL - 0.2)):
        with Locations((-NECK_SCREW_X, 0.0), (NECK_SCREW_X, 0.0)):
            Circle(4.3)
    extrude(amount=7.4)

    # 3) OLED 0.96" 4x Standoff Bosses + Built-In Ø1.80 mm Self-Aligning Pegs (ZERO M2 screws needed!)
    for ox in (-11.75, 11.75):
        for oz in (SCREEN_ZC - 12.0, SCREEN_ZC + 12.0):
            with Locations(Pos(ox, -28.6, oz) * Rot(90, 0, 0)):
                Cylinder(radius=2.4, height=4.0)
            with Locations(Pos(ox, -25.5, oz) * Rot(90, 0, 0)):
                Cylinder(radius=0.90, height=2.2)

    # 4A) Adafruit SPH0645LM4H I2S Mic Rectangular Cradle (17.6 x 13.6 mm)
    with Locations((MIC_X, -28.6, FASCIA_ZC)):
        Box(20.6, 3.8, 16.6)

    # 4B) Speaker MG24-15 Rectangular Cradle behind Front Acoustic Grille (24.6 x 15.6 mm)
    with Locations((SPK_X, -27.75, FASCIA_ZC)):
        Box(27.2, 5.5, 18.2)

    # 5) Universal ESP32 DevKit Shelf — PINS UP! (microUSB on short LEFT end!)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z)):
        with Locations((0, ESP32_Y)):
            Rectangle(CRT_W - 2 * WALL + 1.0, 31.0)
        with Locations((ESP32_X - 2.0, ESP32_Y)):
            Rectangle(52.0, 20.0, mode=Mode.SUBTRACT)
    extrude(amount=2.5)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 2.5)):
        with Locations((ESP32_X + 1.2, ESP32_Y)):
            Rectangle(56.0, 31.0)
        with Locations((ESP32_X, ESP32_Y)):
            Rectangle(55.6, 28.6, mode=Mode.SUBTRACT)
    extrude(amount=2.4)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 2.5)):
        with Locations((ESP32_X - 24.5, ESP32_Y - 11.5), (ESP32_X + 24.5, ESP32_Y - 11.5),
                       (ESP32_X - 24.5, ESP32_Y + 11.5), (ESP32_X + 24.5, ESP32_Y + 11.5)):
            Circle(2.4)
    extrude(amount=2.5)
    # Built-in Ø2.50 mm ESP32 Self-Aligning Locating Pegs (ZERO extra M2.5 screws needed!)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 5.0)):
        with Locations((ESP32_X - 24.5, ESP32_Y - 11.5), (ESP32_X + 24.5, ESP32_Y - 11.5),
                       (ESP32_X - 24.5, ESP32_Y + 11.5), (ESP32_X + 24.5, ESP32_Y + 11.5)):
            Circle(1.25)
    extrude(amount=2.2)

    # 5B) DFRobot MAX98357 I2S Amp Rear-Right Accessible Deck (Z = 96.0, Y = +10.0)
    with Locations((26.65, AMP_Y, AMP_SHELF_Z + 1.25)):
        Box(21.7, 21.4, 2.5)
    with Locations((26.6, AMP_Y, AMP_SHELF_Z + 3.75)):
        Box(21.4, 21.4, 2.5)
    for ry in (AMP_Y - 9.0, AMP_Y + 9.0):
        with BuildSketch(Plane.XZ.offset(-ry)):
            with BuildLine():
                l1 = Line((30.5, AMP_SHELF_Z + 0.2), (37.5, AMP_SHELF_Z + 0.2))
                l2 = Line((37.5, AMP_SHELF_Z + 0.2), (37.5, AMP_SHELF_Z - 6.8))
                l3 = Line((37.5, AMP_SHELF_Z - 6.8), (30.5, AMP_SHELF_Z + 0.2))
            make_face()
        extrude(amount=1.0, both=True)

    # 6) Universal Top Ceiling Touch Pocket (30.8 x 22.8 mm -> fits DFRobot DFR0030 30x22 AND Grove TTP223 20x20!)
    with BuildSketch(Plane.XY.offset(CRT_Z1 - WALL - 3.4)):
        with Locations((0, 0)):
            Rectangle(34.0, 26.0)
            Rectangle(30.8, 22.8, mode=Mode.SUBTRACT)
    extrude(amount=3.8)

    # --- PRO CABLE MANAGEMENT INSIDE CRT HEAD (100% SUPPORT-FREE WHEN PRINTED FACE-DOWN!) ---
    # 7A) Left-Wall Full-Length C-Clip Wire Raceway (OLED + SPH0645 Mic + Touch DFR0030!)
    for cz in (91.0, 109.0):
        with Locations((-34.4, -7.6, cz)):
            Box(5.8, 45.2, 2.0)
    with Locations((-32.4, -7.6, 93.0)):
        Box(1.8, 45.2, 2.4)
    with Locations((-32.4, -7.6, 107.0)):
        Box(1.8, 45.2, 2.4)

    # 7B) Right-Wall Full-Length C-Clip Wire Raceway below MAX98357 (Speaker + Neck 5V/GND!)
    for cz in (77.0, 87.0):
        with Locations((34.4, -6.1, cz)):
            Box(5.8, 48.2, 2.0)
    with Locations((32.4, -6.1, 79.0)):
        Box(1.8, 48.2, 2.4)
    with Locations((32.4, -6.1, 85.0)):
        Box(1.8, 48.2, 2.4)

    # 7C) CRT Floor Cable Routing Saddle (guides 5V/GND/SG90 from neck bore cleanly to right shelf slot!)
    with BuildSketch(Plane.XY.offset(CRT_Z0 + WALL - 0.2)):
        with Locations((26.5, 0.0)):
            Rectangle(8.4, 6.0)
            Rectangle(4.8, 7.0, mode=Mode.SUBTRACT)
    extrude(amount=6.0)

    # 5D. ALL SUBTRACTIVE CUTOUTS & SCREW PILOT HOLES LAST!
    # Central Ø13.0 mm Wire Pass-Through Bore matching neck conduit
    with BuildSketch(Plane.XY.offset(CRT_Z0 - 1.0)):
        Circle(NECK_BORE_R + 0.5)
    extrude(amount=WALL + 2.0, mode=Mode.SUBTRACT)

    # 2x M3 Anti-Strip 3-Lobe Self-Locking Bores for neck bolts (8.4 full M3 turns!)
    m3_neck_cutter = make_m3_trilobe_cutter(9.5, chamfer_at_bottom=True)
    for sx in (-NECK_SCREW_X, NECK_SCREW_X):
        add(m3_neck_cutter.moved(Pos(sx, 0.0, CRT_Z0)), mode=Mode.SUBTRACT)

    # Front CRT Bezel Recess (-Y face) + subtle retro badge recess in bottom-left corner
    with Locations((0, -32.4, SCREEN_ZC)):
        Box(56.0, 3.2, 38.0, mode=Mode.SUBTRACT)
    with Locations((-29.5, -33.0, 62.5)):
        Box(7.0, 1.2, 7.0, mode=Mode.SUBTRACT)

    # Active OLED 0.96" Viewing Window Cutout
    with Locations((0, -31.5, SCREEN_ZC - 1.0)):
        Box(25.6, 6.0, 15.6, mode=Mode.SUBTRACT)

    # 4-Slot Retro Acoustic Speaker Grille matched to MG24-15 (24x15 mm)
    for gz in (62.5, 65.5, 68.5, 71.5):
        with Locations((SPK_X, -31.5, gz)):
            Box(19.0, 8.0, 1.6, mode=Mode.SUBTRACT)

    # SPH0645LM4H Front Acoustic Pinhole (Ø3.0 mm through-hole + subtle Ø5.2 mm front chamfer)
    with Locations(Pos(MIC_X, -31.5, FASCIA_ZC) * Rot(90, 0, 0)):
        Cylinder(radius=1.5, height=8.0, mode=Mode.SUBTRACT)
    with Locations(Pos(MIC_X, -33.0, FASCIA_ZC) * Rot(90, 0, 0)):
        Cylinder(radius=2.6, height=1.6, mode=Mode.SUBTRACT)

    # Shallow 0.6 mm centering recess on top roof for PRINT_07 keycap alignment!
    with BuildSketch(Plane.XY.offset(CRT_Z1 - 0.6)):
        RectangleRounded(16.4, 10.4, 2.0)
    extrude(amount=1.0, mode=Mode.SUBTRACT)

    # 4x Rear Cover M3 Anti-Strip 3-Lobe Self-Locking Bores (8.4 full M3 turns in PLA+!)
    m3_back_cutter = make_m3_trilobe_cutter(9.2, chamfer_at_bottom=True)
    for (sx, sz) in CRT_SCREW_PTS:
        # Cutter local +Z points along -Y (into gusset block), mouth at Y = CRT_SPLIT_Y (+27.0)
        add(m3_back_cutter.moved(Pos(sx, CRT_SPLIT_Y, sz) * Rot(90, 0, 0)), mode=Mode.SUBTRACT)

    # SPH0645LM4H Inner Rectangular Pocket (17.6 x 13.6 mm)
    with Locations((MIC_X, -28.1, FASCIA_ZC)):
        Box(17.6, 4.2, 13.6, mode=Mode.SUBTRACT)

    # MG24-15 Speaker Inner Retaining Pocket (24.6 x 15.6 mm) + right wire exit notch
    with Locations((SPK_X, -27.4, FASCIA_ZC)):
        Box(24.6, 5.6, 15.6, mode=Mode.SUBTRACT)
    with Locations((SPK_X + 13.0, -26.2, FASCIA_ZC)):
        Box(4.0, 4.5, 5.5, mode=Mode.SUBTRACT)

    # DFRobot MAX98357 Inner Square Pocket (18.6 x 18.6 mm) + left header notch
    with Locations((AMP_X, AMP_Y, AMP_SHELF_Z + 4.5)):
        Box(18.6, 18.6, 4.0, mode=Mode.SUBTRACT)
    with Locations((AMP_X - 10.0, AMP_Y, AMP_SHELF_Z + 4.5)):
        Box(4.0, 14.0, 4.0, mode=Mode.SUBTRACT)

    # Touch Sensor Rear Cable Exit Slot on +Y side of top ceiling pocket
    with Locations((0, 12.2, CRT_Z1 - WALL - 1.8)):
        Box(13.0, 4.5, 4.5, mode=Mode.SUBTRACT)

    # Retro Macintosh Side microUSB Port Window + 1.0 mm Outer Plug Relief Bay on LEFT wall (X=-40.0)
    with Locations((-CRT_W / 2.0, ESP32_Y, ESP32_SHELF_Z + 3.5)):
        Box(8.0, 14.0, 9.0, mode=Mode.SUBTRACT)
    with Locations((-CRT_W / 2.0, ESP32_Y, ESP32_SHELF_Z + 3.5)):
        Box(1.8, 17.0, 12.0, mode=Mode.SUBTRACT)

    # Decorative Retro Cooling Louver Grooves on RIGHT outer wall (X=+40.0, 0.8 mm shallow relief -> 0 supports!)
    for lz in (108.0, 112.5, 117.0):
        with Locations((CRT_W / 2.0, -4.0, lz)):
            Box(1.6, 28.0, 2.0, mode=Mode.SUBTRACT)

    # Dedicated Right-Side Cable Pass-Through Window in ESP32 Shelf (X=+23..+34, Y=-3..+15)
    with Locations((28.5, 6.0, ESP32_SHELF_Z + 1.25)):
        Box(11.0, 18.0, 5.0, mode=Mode.SUBTRACT)

assert len(p_crt_front.solids()) == 1, f"crt_head_front split into {len(p_crt_front.solids())}"
crt_head_front = p_crt_front.part
crt_head_front.label = "PRINT_05_crt_head_front_shell"
crt_head_front.color = Color(0.88, 0.84, 0.74)

# ==============================================================================
# 6. PRINTABLE PART 6: SELF-CENTERING CRT REAR COVER (4x Flush M3x6 + Vents + Rabbet Lip!)
# ==============================================================================
with BuildPart() as p_crt_back:
    with BuildSketch(Plane.XY.offset(CRT_Z0)):
        with Locations((0, CRT_SPLIT_Y + 3.0)):
            RectangleRounded(CRT_W, 6.0, 2.5)
    extrude(amount=CRT_H)
    # Weight-saving interior pocket
    with BuildSketch(Plane.XY.offset(CRT_Z0 + 11.0)):
        with Locations((0, CRT_SPLIT_Y + 1.5)):
            Rectangle(CRT_W - 22.0, 3.4)
    extrude(amount=CRT_H - 22.0, mode=Mode.SUBTRACT)
    # Self-centering 1.4 mm horizontal top & bottom alignment bars (slide snugly inside PRINT_05 opening!)
    with Locations((0.0, CRT_SPLIT_Y - 0.7, CRT_Z0 + WALL + 1.4)):
        Box(46.0, 1.4, 2.0)
    with Locations((0.0, CRT_SPLIT_Y - 0.7, CRT_Z1 - WALL - 1.4)):
        Box(46.0, 1.4, 2.0)
    # 4x M3 Clearance Holes + 4.2 mm Counterbores (gives 4.2 mm = 8.4 full M3 turns in PRINT_05!)
    for (sx, sz) in CRT_SCREW_PTS:
        with Locations(Pos(sx, CRT_SPLIT_Y + 3.0, sz) * Rot(90, 0, 0)):
            Cylinder(radius=1.65, height=10.0, mode=Mode.SUBTRACT)
        with Locations(Pos(sx, CRT_SPLIT_Y + 4.0, sz) * Rot(90, 0, 0)):
            Cylinder(radius=3.4, height=4.4, mode=Mode.SUBTRACT)
    # Upper & lower passive convection vent slots
    for vz in (108.0, 112.5, 117.0):
        with Locations((0, CRT_SPLIT_Y + 3.0, vz)):
            Box(44.0, 10.0, 2.0, mode=Mode.SUBTRACT)
    for vz in (74.0, 78.5):
        with Locations((0, CRT_SPLIT_Y + 3.0, vz)):
            Box(34.0, 10.0, 2.0, mode=Mode.SUBTRACT)

assert len(p_crt_back.solids()) == 1
crt_head_back = p_crt_back.part
crt_head_back.label = "PRINT_06_crt_head_back_cover"
crt_head_back.color = Color(0.83, 0.79, 0.69)

# ==============================================================================
# 7. PRINTABLE PART 7: SCULPTED RETRO KEYCAP TOUCH COVER (With Centering Boss!)
# ==============================================================================
with BuildPart() as p_key:
    with BuildSketch(Plane.XY.offset(CRT_Z1)):
        RectangleRounded(24.0, 16.0, 2.5)
    extrude(amount=3.4)
    fillet(p_key.edges().group_by(Axis.Z)[-1], 1.1)
    # Subtle 0.5 mm concave finger dish on top surface
    with BuildSketch(Plane.XY.offset(CRT_Z1 + 2.9)):
        RectangleRounded(16.0, 9.5, 2.0)
    extrude(amount=1.0, mode=Mode.SUBTRACT)
    # Underside 0.5 mm alignment boss dropping into PRINT_05 top centering recess
    with BuildSketch(Plane.XY.offset(CRT_Z1 - 0.5)):
        RectangleRounded(15.8, 9.8, 1.8)
    extrude(amount=0.5)
assert len(p_key.solids()) == 1
touch_keycap = p_key.part
touch_keycap.label = "PRINT_07_touch_keycap"
touch_keycap.color = Color(0.94, 0.36, 0.24)

# ==============================================================================
# 8. CRT HEAD INTERNAL ELECTRONICS (Exact Botland Sizes — ESP32 PINS UP!)
# ==============================================================================
with BuildPart() as p_esp:
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 5.0)):
        with Locations((ESP32_X, ESP32_Y)):
            Rectangle(54.5, 28.0)
        with Locations((ESP32_X - 24.5, ESP32_Y - 11.5), (ESP32_X + 24.5, ESP32_Y - 11.5),
                       (ESP32_X - 24.5, ESP32_Y + 11.5), (ESP32_X + 24.5, ESP32_Y + 11.5)):
            Circle(1.5, mode=Mode.SUBTRACT)
    extrude(amount=1.6)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 1.8)):
        with Locations((ESP32_X + 8.0, ESP32_Y)):
            Rectangle(18.0, 16.0)
    extrude(amount=3.2)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 2.0)):
        with Locations((ESP32_X - 24.2, ESP32_Y)):
            Rectangle(6.0, 8.0)
    extrude(amount=3.0)
    with BuildSketch(Plane.XY.offset(ESP32_SHELF_Z + 6.6)):
        with Locations((ESP32_X, ESP32_Y - 11.5), (ESP32_X, ESP32_Y + 11.5)):
            Rectangle(38.1, 2.5)
    extrude(amount=6.0)
elec_esp32 = p_esp.part
elec_esp32.label = "ELEC_esp32_devkit_30pin_botland"
elec_esp32.color = Color(0.08, 0.48, 0.25)

with BuildPart() as p_oled:
    with BuildSketch(Plane.XZ.offset(26.6)):
        with Locations((0, SCREEN_ZC)):
            Rectangle(27.3, 27.8)
        for ox in (-11.75, 11.75):
            for oz in (SCREEN_ZC - 12.0, SCREEN_ZC + 12.0):
                with Locations((ox, oz)):
                    Circle(1.0, mode=Mode.SUBTRACT)
    extrude(amount=-1.6)
    with BuildSketch(Plane.XZ.offset(25.0)):
        with Locations((0, SCREEN_ZC + 11.5)):
            Rectangle(10.2, 2.5)
    extrude(amount=-5.5)
elec_oled_pcb = p_oled.part
elec_oled_pcb.label = "ELEC_oled_096_i2c_pcb"
elec_oled_pcb.color = Color(0.08, 0.32, 0.74)

with BuildPart() as p_glass:
    with BuildSketch(Plane.XZ.offset(30.8)):
        with Locations((0, SCREEN_ZC)):
            RectangleRounded(55.4, 37.4, 2.5)
    extrude(amount=2.0)
crt_glass = p_glass.part
crt_glass.label = "CRT_smoked_visor_glass"
crt_glass.color = Color(0.04, 0.07, 0.05)

def make_crt_glow(x, z, w, h, lbl):
    with BuildPart() as pg:
        with BuildSketch(Plane.XZ.offset(32.8)):
            with Locations((x, z)):
                Rectangle(w, h)
        extrude(amount=0.5)
    part = pg.part
    part.label = lbl
    part.color = Color(0.15, 0.98, 0.42)
    return part

crt_eye_l = make_crt_glow(-9.0, SCREEN_ZC + 1.5, 7.5, 9.0, "OLED_left_eye_active")
crt_eye_r = make_crt_glow(9.0, SCREEN_ZC + 1.5, 7.5, 9.0, "OLED_right_eye_active")
crt_smile = make_crt_glow(0.0, SCREEN_ZC - 6.0, 11.0, 2.2, "OLED_smile_active")

with BuildPart() as p_spk:
    with Locations((SPK_X, -28.2, FASCIA_ZC)):
        Box(24.0, 4.0, 15.0)
    with Locations((SPK_X, -30.0, FASCIA_ZC)):
        Box(19.0, 0.6, 11.0, mode=Mode.SUBTRACT)
elec_speaker = p_spk.part
elec_speaker.label = "ELEC_speaker_mg24_15_botland"
elec_speaker.color = Color(0.11, 0.12, 0.15)

with BuildPart() as p_mic:
    with Locations((MIC_X, -29.2, FASCIA_ZC)):
        Box(17.0, 2.0, 13.0)
    with Locations((MIC_X, -27.6, FASCIA_ZC)):
        Box(4.2, 1.2, 3.2)
    with Locations((MIC_X, -25.4, FASCIA_ZC - 4.4)):
        Box(15.2, 5.6, 2.2)
elec_sph0645 = p_mic.part
elec_sph0645.label = "ELEC_sph0645_i2s_mic_botland"
elec_sph0645.color = Color(0.10, 0.34, 0.78)

with BuildPart() as p_amp:
    with BuildSketch(Plane.XY.offset(AMP_SHELF_Z + 2.5)):
        with Locations((AMP_X, AMP_Y)):
            Rectangle(18.0, 18.0)
    extrude(amount=1.6)
    with BuildSketch(Plane.XY.offset(AMP_SHELF_Z + 4.1)):
        with Locations((AMP_X - 7.4, AMP_Y), (AMP_X + 7.4, AMP_Y)):
            Rectangle(2.5, 15.2)
    extrude(amount=5.5)
elec_max98357a = p_amp.part
elec_max98357a.label = "ELEC_max98357_dfrobot_botland"
elec_max98357a.color = Color(0.10, 0.12, 0.16)

with BuildPart() as p_ttp:
    with BuildSketch(Plane.XY.offset(CRT_Z1 - WALL - 1.6)):
        Rectangle(30.0, 22.0)
    extrude(amount=1.6)
    with BuildSketch(Plane.XY.offset(CRT_Z1 - WALL - 7.6)):
        with Locations((0, 7.2)):
            Rectangle(9.0, 6.0)
    extrude(amount=6.0)
elec_ttp223 = p_ttp.part
elec_ttp223.label = "ELEC_touch_dfr0030_botland"
elec_ttp223.color = Color(0.12, 0.56, 0.86)

# ==============================================================================
# 9. REAL M3x6 SCREWS (ALL 12 IDENTICAL — BOTLAND NSZ-07804!)
# ==============================================================================
fasteners = []
for i, (sx, sy) in enumerate(BASE_SCREW_PTS, start=1):
    sc = SocketHeadCapScrew(size="M3-0.5", length=6.0, fastener_type="iso4762", simple=True)
    sc = sc.moved(Pos(sx, sy, FOOT_H + 1.2) * Rot(180, 0, 0))
    sc.label = f"FASTENER_M3x6_base_{i}"
    sc.color = Color(0.76, 0.80, 0.85)
    fasteners.append(sc)

for i, sx in enumerate((-NECK_SCREW_X, NECK_SCREW_X), start=1):
    sc = SocketHeadCapScrew(size="M3-0.5", length=6.0, fastener_type="iso4762", simple=True)
    sc = sc.moved(Pos(sx, 0.0, NECK_FLANGE_Z0 + 1.2) * Rot(180, 0, 0))
    sc.label = f"FASTENER_M3x6_neck_{i}"
    sc.color = Color(0.76, 0.80, 0.85)
    fasteners.append(sc)

for i, sy in enumerate((-NECK_GEAR_SCREW_Y, NECK_GEAR_SCREW_Y), start=1):
    sc = SocketHeadCapScrew(size="M3-0.5", length=6.0, fastener_type="iso4762", simple=True)
    sc = sc.moved(Pos(0.0, sy, PAN_GEAR_Z0 - 2.0) * Rot(180, 0, 0))
    sc.label = f"FASTENER_M3x6_gear_{i}"
    sc.color = Color(0.86, 0.78, 0.35)
    fasteners.append(sc)

for i, (sx, sz) in enumerate(CRT_SCREW_PTS, start=1):
    sc = SocketHeadCapScrew(size="M3-0.5", length=6.0, fastener_type="iso4762", simple=True)
    sc = sc.moved(Pos(sx, CRT_SPLIT_Y + 1.8, sz) * Rot(-90, 0, 0))
    sc.label = f"FASTENER_M3x6_crt_back_{i}"
    sc.color = Color(0.76, 0.80, 0.85)
    fasteners.append(sc)

# ==============================================================================
# 10. EXPORT ALL 10 READY-TO-PRINT .STL FILES + SINGLE OPTIMIZED PRINT PLATE!
# ==============================================================================
os.makedirs(STL_DIR, exist_ok=True)
os.makedirs(STEP_DIR, exist_ok=True)
for old_stl in glob.glob(os.path.join(STL_DIR, "PRINT_*.stl")):
    os.remove(old_stl)

printable_parts = [
    base_bottom_plate,
    boot_left,
    boot_right,
    base_plinth_housing,
    pan_pinion_16t,
    neck_flange_shaft,
    neck_gear_24t,
    crt_head_front,
    crt_head_back,
    touch_keycap,
]
for pp in printable_parts:
    export_stl(pp, os.path.join(STL_DIR, f"{pp.label}.stl"))
    print(f"Exported v2.0 {pp.label}.stl | vol={pp.volume:.1f} mm^3")

def seat_on_plate(part, rx=0, ry=0, rz=0, tx=0, ty=0):
    p = part.moved(Rot(rx, ry, rz))
    bb = p.bounding_box()
    cx = (bb.min.X + bb.max.X) / 2.0
    cy = (bb.min.Y + bb.max.Y) / 2.0
    return p.moved(Pos(tx - cx, ty - cy, -bb.min.Z))

plate_parts = [
    seat_on_plate(crt_head_front,      rx=90,  tx=40.0,  ty=37.0),
    seat_on_plate(base_plinth_housing, rx=180, tx=136.0, ty=35.0),
    seat_on_plate(crt_head_back,       rx=-90, tx=40.0,  ty=121.0),
    seat_on_plate(base_bottom_plate,   rx=0,   tx=136.0, ty=117.0),
    seat_on_plate(neck_flange_shaft,   rx=180, tx=25.0,  ty=186.0),
    seat_on_plate(neck_gear_24t,       rx=180, tx=70.0,  ty=186.0),
    seat_on_plate(pan_pinion_16t,      rx=0,   tx=106.0, ty=186.0),
    seat_on_plate(touch_keycap,        rx=0,   tx=106.0, ty=162.0),
    seat_on_plate(boot_left,           rx=0,   tx=140.0, ty=180.0),
    seat_on_plate(boot_right,          rx=0,   tx=168.0, ty=180.0),
]
print_plate = Compound(label="DeskBot_1984_v2_Print_Plate_10_Parts", children=plate_parts)
export_stl(print_plate, PLATE_STL)
export_step(print_plate, PLATE_STEP)
pbb = print_plate.bounding_box()
print(f"Exported v2.0 PRINT PLATE: {PLATE_STL} | bbox={pbb.size.X:.1f}x{pbb.size.Y:.1f}x{pbb.size.Z:.1f} mm")

result = Compound(
    label="DeskBot_1984_v2_Assembly",
    children=[
        base_bottom_plate,
        boot_left,
        boot_right,
        base_plinth_housing,
        elec_battery_lipo,
        elec_battery_kapton,
        elec_tp4056,
        elec_pololu_5v,
        elec_power_switch,
        elec_sg90_pan,
        pan_pinion_16t,
        neck_flange_shaft,
        neck_gear_24t,
        crt_head_front,
        crt_head_back,
        touch_keycap,
        elec_esp32,
        elec_oled_pcb,
        crt_glass,
        crt_eye_l,
        crt_eye_r,
        crt_smile,
        elec_speaker,
        elec_sph0645,
        elec_max98357a,
        elec_ttp223,
    ] + fasteners,
)
export_step(result, os.path.join(STEP_DIR, "DeskBot_1984_v2_Assembly.step"))
