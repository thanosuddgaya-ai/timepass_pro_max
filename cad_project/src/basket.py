"""12mm Plywood Base + 9mm Ventilated Basket, 0° Flat Firm Mattress & Stainless-Thread Wetness Grid."""

import build123d as bd
from bd_materials import metals, plastics, textile, wood
from cad import model
from cad.build123d import mass, materials

from specs import (
    BASKET_BOT_Z,
    BASKET_H,
    BASKET_L,
    BASKET_LUG_Z,
    BASKET_W,
    HANGER_HALF_Y,
    LEG_HALF_X,
    MATTRESS_T,
    PIVOT_Z,
    PLY_BASE_T,
    PLY_WALL_T,
    STOP_Z,
)


@model
def cradle_basket():
    """Swinging cradle basket sub-assembly in nominal 0° flat safe-sleep orientation."""
    z_floor_top = BASKET_BOT_Z + PLY_BASE_T
    wall_h = BASKET_H - PLY_BASE_T
    parts = []

    # 1. 12mm Commercial Poplar/Pine Plywood Base Board (~520 kg/m3)
    base = bd.Pos(0, 0, BASKET_BOT_Z + PLY_BASE_T / 2.0) * bd.Box(BASKET_L, BASKET_W, PLY_BASE_T)
    base = base.fillet(4.0, base.edges().filter_by(bd.Axis.Z))
    base.label = "plywood_base_12mm"
    base.material = wood.pine()
    base.color = "#c89b62"
    parts.append(base)

    # 2. Front & Rear 9mm Ventilated Plywood Walls (breathable slots <= 14 mm, safe spacing)
    for y_sign in (1, -1):
        wy = y_sign * (BASKET_W / 2.0 - PLY_WALL_T / 2.0)
        with bd.BuildPart() as wp2:
            with bd.BuildSketch(bd.Plane.XZ):
                with bd.Locations((0, wall_h / 2.0)):
                    bd.Rectangle(BASKET_L, wall_h)
                for sx in range(-300, 301, 50):
                    with bd.Locations((sx, wall_h * 0.56)):
                        bd.RectangleRounded(16.0, 130.0, 6.0, mode=bd.Mode.SUBTRACT)
            bd.extrude(amount=PLY_WALL_T / 2.0, both=True)
        wall = bd.Pos(0, wy, z_floor_top) * wp2.part
        wall.label = f"ply_wall_{'front' if y_sign > 0 else 'rear'}"
        wall.material = wood.pine()
        wall.color = "#d4a96a"
        parts.append(wall)

    # 3. Left & Right 9mm End Panels
    inner_w = BASKET_W - 2 * PLY_WALL_T
    for x_sign in (-1, 1):
        wx = x_sign * (BASKET_L / 2.0 - PLY_WALL_T / 2.0)
        ew = bd.Pos(wx, 0, z_floor_top + wall_h / 2.0) * bd.Box(PLY_WALL_T, inner_w, wall_h)
        ew.label = f"ply_end_{'left' if x_sign < 0 else 'right'}"
        ew.material = wood.pine()
        ew.color = "#d4a96a"
        parts.append(ew)

    # 4. Firm, Tautly-Fitted 0° Flat Cotton-Covered Foam Mattress Pad (650 g actual mass, no loose items)
    mat_l = BASKET_L - 2 * PLY_WALL_T - 8.0
    mat_w = BASKET_W - 2 * PLY_WALL_T - 8.0
    mattress = bd.Pos(0, 0, z_floor_top + 2.0 + MATTRESS_T / 2.0) * bd.Box(mat_l, mat_w, MATTRESS_T)
    mattress = mattress.fillet(6.0, mattress.edges().filter_by(bd.Axis.Z))
    mattress.label = "cotton_mattress_0deg"
    mattress.material = textile.woven()
    mattress.color = "#e2e8f0"
    mass(mattress, 650.0)  # polyurethane foam core + breathable cotton cover = 0.65 kg
    parts.append(mattress)

    # 5. Insulated Under-Sheet Stainless Conductive Thread Wetness Grid + DHT22 Pocket
    grid_pad = bd.Pos(0, 0, z_floor_top + 0.8) * bd.Box(620.0, 320.0, 1.5)
    grid_pad.label = "wetness_sensor_grid"
    grid_pad.material = plastics.pe()
    grid_pad.color = "#0284c7"
    parts.append(grid_pad)

    dht = bd.Pos(-BASKET_L / 2.0 - 4.0, 0.0, z_floor_top + 70.0) * bd.Box(8.0, 20.0, 15.0)
    dht.label = "dht22_pocket_sensor"
    dht.material = plastics.abs_()
    dht.color = "#f8fafc"
    parts.append(dht)

    # 6. Twin MS Hanger Arms + Hardware Stop Striker Bars + Bottom Crank Drive Lug
    hanger_x = LEG_HALF_X - 28.0  # clear of bearing clevis plate inside face
    for x_sign in (-1, 1):
        hx = x_sign * hanger_x
        arm_z_bot = BASKET_BOT_Z + 150.0
        arm_h = PIVOT_Z - arm_z_bot + 18.0
        with bd.BuildPart() as ha:
            with bd.BuildSketch(bd.Plane.YZ.offset(hx)):
                with bd.Locations((0, arm_z_bot + arm_h / 2.0)):
                    bd.Rectangle(24.0, arm_h)
                with bd.Locations((0, PIVOT_Z)):
                    bd.Circle(16.0)
            bd.extrude(amount=3.0, both=True)
            with bd.Locations(bd.Plane.YZ.offset(hx) * bd.Location((0, PIVOT_Z))):
                bd.Hole(4.0)  # 8 mm shaft bore into 608ZZ bearing
        arm = ha.part
        arm.label = f"hanger_arm_{'left' if x_sign < 0 else 'right'}"
        arm.material = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())
        parts.append(arm)

        # Horizontal 3mm bridge bracket spanning flush between ply_end (+/-400) and hanger_arm (+/-424)
        span_b = abs(hx) - 3.0 - BASKET_L / 2.0
        bridge_x = x_sign * (BASKET_L / 2.0 + span_b / 2.0)
        bridge = bd.Pos(bridge_x, 0, BASKET_BOT_Z + 170.0) * bd.Box(span_b, 32.0, 12.0)
        bridge.label = f"hanger_bridge_{'left' if x_sign < 0 else 'right'}"
        bridge.material = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())
        parts.append(bridge)

        # Striker collar slotted cleanly around hanger_arm (no solid overlap)
        striker = (bd.Pos(hx, 0, STOP_Z) * bd.Box(10.0, HANGER_HALF_Y * 2.0, 22.0)) - arm
        striker.label = f"stop_striker_{'left' if x_sign < 0 else 'right'}"
        striker.material = metals.mild_steel()
        striker.color = "#94a3b8"
        parts.append(striker)

    # Bottom Crank-Rocker Drive Lug (clears pinch guard, aligned at X = -46 mm)
    drive_lug = bd.Pos(-46.0, 0, BASKET_LUG_Z + 7.0) * bd.Box(24.0, 24.0, 14.0)
    drive_lug = drive_lug - bd.Pos(-46.0, 0, BASKET_LUG_Z + 4.0) * bd.Box(8.0, 26.0, 10.0)
    drive_lug.label = "basket_drive_lug"
    drive_lug.material = metals.mild_steel()
    drive_lug.color = "#64748b"
    parts.append(drive_lug)

    return bd.Compound(children=parts, label="cradle_basket")


if __name__ == "__main__":
    cradle_basket()
