"""Shared parametric dimensions for the 1x1x1 ft (<= 304.8 mm cube) Smart Cradle prototype.

All dimensions in millimetres (mm), Z-up, floor datum Z = 0.
Target envelope: <= 304.8 x 304.8 x 304.8 mm (1 x 1 x 1 ft).
Materials: 12x12x1.0 mm CRCA Mild-Steel A-Frame, 4 mm Acrylic (PMMA) Basket,
Breathable Cotton Pad, ABS Electronics Enclosure, 3S 18650 Battery Bay.
"""

MAX_CUBE_MM = 304.8      # 1 ft = 304.8 mm hard volume constraint

# --- A-Frame (12x12x1.0 mm Powder-Coated CRCA Mild-Steel Knock-Down Frame) ---
TUBE_OD = 12.0
TUBE_WALL = 1.0
FOOT_CAP_W = 18.0
FOOT_CAP_H = 8.0
LEG_BOT_Z = 3.0          # PVC anti-slip sole rests at Z=0

FRAME_X_SPAN = 274.0     # left/right A-frame planes at X = +/-137.0 mm (caps +/-146 -> 292 mm < 304.8)
LEG_HALF_X = FRAME_X_SPAN / 2.0
LEG_HALF_Y = 128.0       # front/rear foot centers +/-128.0 mm (caps +/-137 -> 274 mm < 304.8)
PIVOT_Z = 278.0          # 608ZZ bearing axis height (clevis top ~292 mm < 304.8)

CROSS_TIE_Z = 48.0       # lower knock-down deck beam center Z
DECK_TOP_Z = CROSS_TIE_Z + TUBE_OD / 2.0  # 54.0 mm
# Exact Y where A-frame leg centerline (Y=128 at Z=3 -> Y=10 at Z=272) meets CROSS_TIE_Z
CROSS_TIE_Y = LEG_HALF_Y + (10.0 - LEG_HALF_Y) * ((CROSS_TIE_Z - LEG_BOT_Z) / (272.0 - LEG_BOT_Z))

# --- Hardware Angle Limit Stops (+/- 6.0 deg physical arrest) ---
STOP_Z = 212.0
STOP_MAX_DEG = 6.0
HANGER_HALF_Y = 11.0
STOP_LEG_Y = LEG_HALF_Y + (10.0 - LEG_HALF_Y) * ((STOP_Z - LEG_BOT_Z) / (272.0 - LEG_BOT_Z))
STOP_STRIKER_SWING_Y = (PIVOT_Z - STOP_Z) * 0.1045285  # sin(6 deg) * 66 mm = 6.90 mm
STOP_PAD_FACE_Y = HANGER_HALF_Y + STOP_STRIKER_SWING_Y  # 17.90 mm

# --- 4 mm Laser-Cut Acrylic (PMMA) Basket & 0 deg Flat Cotton Mattress ---
BASKET_L = 232.0
BASKET_W = 148.0
BASKET_H = 100.0
BASKET_BOT_Z = 124.0     # Z = 124..224 mm (34 mm clear above electronics tray)
ACRYLIC_T = 4.0
MATTRESS_T = 20.0

# --- 608ZZ Bearings & Compact Low-Noise Crank-Rocker Drive ---
BEARING_OD = 22.0
BEARING_ID = 8.0
BEARING_W = 7.0

MOTOR_X = -72.0
MOTOR_Y = -48.0
MOTOR_Z = DECK_TOP_Z + 3.0 + 18.0  # 75.0 mm (rubber damper + bracket -> clears deck)
CRANK_R = 13.0                     # nominal +/- 4.6 deg smooth swing inside +/- 6 deg stops
BASKET_LUG_Z = BASKET_BOT_Z - 10.0 # 114.0 mm
