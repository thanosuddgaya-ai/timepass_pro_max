"""Shared engineering dimensions and safety parameters for Smart Cradle Concept 4.

All lengths are in millimetres (mm), angles in degrees, Z-up, floor at Z = 0.
"""

# --- A-Frame (18G CRCA Mild Steel 20x20x1.2 mm square tube, knock-down bolted) ---
TUBE_OD = 20.0
TUBE_WALL = 1.2
FOOT_CAP_W = 30.0
FOOT_CAP_H = 14.0
LEG_BOT_Z = 5.0          # sole of PVC foot cap rests at Z=0

FRAME_X_SPAN = 910.0     # centerline X of left/right A-frames (+/- 455 mm)
LEG_HALF_X = FRAME_X_SPAN / 2.0
LEG_HALF_Y = 292.0       # centerline Y of leg bases (outer cap span ~ 614 mm)
PIVOT_Z = 680.0          # 608ZZ bearing axis height
CROWN_Z = 715.0          # A-frame leg apex height

CROSS_TIE_Z = 160.0      # lower knock-down deck height
# Exact Y coordinate where A-frame leg centerline intersects Z = CROSS_TIE_Z
CROSS_TIE_Y = LEG_HALF_Y * (1.0 - (CROSS_TIE_Z - LEG_BOT_Z) / (PIVOT_Z - LEG_BOT_Z))

# --- Hardware Angle Limit Stops (+/- 6.0 deg physical arrest) ---
STOP_Z = 520.0
STOP_MAX_DEG = 6.0
HANGER_HALF_Y = 18.0
STOP_LEG_Y = LEG_HALF_Y * (1.0 - (STOP_Z - LEG_BOT_Z) / (PIVOT_Z - LEG_BOT_Z))
# Rubber stop face positioned so striker at +/-18 mm meets it at exact +/-6.0 deg
STOP_STRIKER_SWING_Y = (PIVOT_Z - STOP_Z) * 0.1045285  # sin(6 deg) = 0.1045285
STOP_PAD_FACE_Y = HANGER_HALF_Y + STOP_STRIKER_SWING_Y

# --- 12mm Plywood Base + 9mm Slotted Side Basket (0 deg flat safe sleep) ---
BASKET_L = 800.0         # outer length along X
BASKET_W = 470.0         # outer width along Y
BASKET_H = 280.0         # outer wall height along Z
BASKET_BOT_Z = 310.0     # basket bottom Z at 0 deg
PLY_BASE_T = 12.0        # 12mm commercial plywood floor
PLY_WALL_T = 9.0         # 9mm weight-optimized ventilated side walls
MATTRESS_T = 50.0        # firm flat cotton-covered foam mattress

# --- 608ZZ Bearings & Four-Bar Crank-Rocker Drive ---
BEARING_OD = 22.0
BEARING_ID = 8.0
BEARING_W = 7.0

MOTOR_X = -150.0
MOTOR_Y = -95.0
MOTOR_Z = CROSS_TIE_Z + TUBE_OD / 2.0 + 4.0 + 38.0  # rubber damper + taller bracket -> clears guard floor
CRANK_R = 30.0           # gives ~ +/- 4.5 deg nominal stroke inside +/- 6 deg stops
BASKET_LUG_Z = BASKET_BOT_Z - 14.0
