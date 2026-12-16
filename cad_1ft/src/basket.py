"""4mm Clear Acrylic (PMMA) Ventilated Basket, 0° Flat Cotton Mattress & Wetness Grid."""

import build123d as bd
from bd_materials import metals, plastics, textile
from cad import model
from cad.build123d import mass, materials

from specs import (
    ACRYLIC_T,
    BASKET_BOT_Z,
    BASKET_H,
    BASKET_L,
    BASKET_LUG_Z,
    BASKET_W,
    HANGER_HALF_Y,
    LEG_HALF_X,
    MATTRESS_T,
    PIVOT_Z,
    STOP_Z,
)


@model
def cradle_basket_1ft():
    """1x1x1 ft clear acrylic & breathable cotton cradle basket at 0° flat safe sleep."""
    z_floor_top = BASKET_BOT_Z + ACRYLIC_T
    wall_h = BASKET_H - ACRYLIC_T
    parts = []

    pmma = plastics.pmma()
    pmma.pbr = pmma.pbr.override(transmission=0.76, opacity=0.44, roughness=0.10)

    # 1. 4mm Frosted-Edge Clear Acrylic Base Panel (smooth R10 outer corners)
    base = bd.Pos(0, 0, BASKET_BOT_Z + ACRYLIC_T / 2.0) * bd.Box(BASKET_L, BASKET_W, ACRYLIC_T)
    base = base.fillet(10.0, base.edges().filter_by(bd.Axis.Z))
    base.label = "acrylic_base_4mm"
    base.material = pmma
    base.color = "#dbeafe"
    parts.append(base)

    # 2. Front & Rear Scalloped Ergonomic 4mm Acrylic Walls (flush ends + top dip + safe slots)
    for y_sign in (1, -1):
        wy = y_sign * (BASKET_W / 2.0 - ACRYLIC_T / 2.0)
        with bd.BuildPart() as wp:
            with bd.BuildSketch(bd.Plane.XZ):
                with bd.Locations((0, wall_h / 2.0)):
                    bd.Rectangle(BASKET_L, wall_h)
                # Gentle nursery reach-in arch scallop across top center (depth 14 mm)
                with bd.Locations((0, wall_h + 10.0)):
                    bd.RectangleRounded(124.0, 44.0, 18.0, mode=bd.Mode.SUBTRACT)
                # Trim top outer corners with clean R10 arcs
                for sx_c in (-1, 1):
                    with bd.Locations((sx_c * (BASKET_L / 2.0 + 4.0), wall_h + 4.0)):
                        bd.Circle(10.0, mode=bd.Mode.SUBTRACT)
                # Breathable safe lower capsule slots (8 mm width < finger entrapment gap)
                for sx in range(-77, 78, 22):
                    with bd.Locations((sx, wall_h * 0.44)):
                        bd.RectangleRounded(8.0, 38.0, 3.5, mode=bd.Mode.SUBTRACT)
            bd.extrude(amount=ACRYLIC_T / 2.0, both=True)
        wall = bd.Pos(0, wy, z_floor_top) * wp.part
        wall.label = f"acrylic_wall_{'front' if y_sign > 0 else 'rear'}"
        wall.material = pmma
        wall.color = "#dbeafe"
        parts.append(wall)

    # 3. Left & Right Arched 4mm Acrylic End Panels (symmetric vents around center hanger bridge)
    inner_w = BASKET_W - 2 * ACRYLIC_T
    for x_sign in (-1, 1):
        wx = x_sign * (BASKET_L / 2.0 - ACRYLIC_T / 2.0)
        with bd.BuildPart() as ep:
            with bd.BuildSketch(bd.Plane.YZ):
                with bd.Locations((0, wall_h / 2.0)):
                    bd.Rectangle(inner_w, wall_h)
                for sy in (-42.0, -24.0, 24.0, 42.0):
                    with bd.Locations((sy, wall_h * 0.44)):
                        bd.RectangleRounded(8.0, 36.0, 3.5, mode=bd.Mode.SUBTRACT)
            bd.extrude(amount=ACRYLIC_T / 2.0, both=True)
        ew = bd.Pos(wx, 0, z_floor_top) * ep.part
        ew.label = f"acrylic_end_{'left' if x_sign < 0 else 'right'}"
        ew.material = pmma
        ew.color = "#dbeafe"
        parts.append(ew)

    # 4. Contoured Warm Linen/Cotton Mattress Pad (R10 corners + quilted top crown, 0.0000° flat)
    mat_l = BASKET_L - 2 * ACRYLIC_T - 4.0
    mat_w = BASKET_W - 2 * ACRYLIC_T - 4.0
    mattress = bd.Pos(0, 0, z_floor_top + 1.5 + MATTRESS_T / 2.0) * bd.Box(mat_l, mat_w, MATTRESS_T)
    mattress = mattress.fillet(9.0, mattress.edges().filter_by(bd.Axis.Z))
    mattress = mattress.fillet(3.0, mattress.faces().sort_by(bd.Axis.Z)[-1].edges())
    mattress.label = "cotton_mattress_0deg"
    mattress.material = textile.woven()
    mattress.color = "#f5f0e6"
    mass(mattress, 120.0)
    parts.append(mattress)

    # 5. Insulated Stainless Conductive-Thread Wetness Grid + Exterior DHT22 Pocket
    grid_pad = bd.Pos(0, 0, z_floor_top + 0.6) * bd.Box(180.0, 100.0, 1.0)
    grid_pad.label = "wetness_sensor_grid"
    grid_pad.material = plastics.pe()
    grid_pad.color = "#0284c7"
    parts.append(grid_pad)

    dht = bd.Pos(-BASKET_L / 2.0 - 3.5, 58.0, z_floor_top + 38.0) * bd.Box(7.0, 14.0, 18.0)
    dht.label = "dht22_pocket_sensor"
    dht.material = plastics.abs_()
    dht.color = "#f8fafc"
    parts.append(dht)

    # 6. Twin Hanger Arms, Bridge Brackets & Slotted ±6° Stop Strikers
    hanger_x = LEG_HALF_X - 18.0  # 119.0 mm
    for x_sign in (-1, 1):
        hx = x_sign * hanger_x
        arm_z_bot = BASKET_BOT_Z + 50.0
        arm_h = PIVOT_Z - arm_z_bot + 10.0
        with bd.BuildPart() as ha:
            with bd.BuildSketch(bd.Plane.YZ.offset(hx)):
                with bd.Locations((0, arm_z_bot + arm_h / 2.0)):
                    bd.Rectangle(14.0, arm_h)
                with bd.Locations((0, PIVOT_Z)):
                    bd.Circle(10.0)
            bd.extrude(amount=1.5, both=True)
            with bd.Locations(bd.Plane.YZ.offset(hx) * bd.Location((0, PIVOT_Z))):
                bd.Hole(4.0)  # 8 mm shaft bore into 608ZZ
        arm = ha.part
        arm.label = f"hanger_arm_{'left' if x_sign < 0 else 'right'}"
        arm.material = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())
        parts.append(arm)

        span_b = abs(hx) - 1.5 - BASKET_L / 2.0
        bridge_x = x_sign * (BASKET_L / 2.0 + span_b / 2.0)
        bridge = bd.Pos(bridge_x, 0, BASKET_BOT_Z + 62.0) * bd.Box(span_b, 18.0, 8.0)
        bridge.label = f"hanger_bridge_{'left' if x_sign < 0 else 'right'}"
        bridge.material = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())
        parts.append(bridge)

        striker = (bd.Pos(hx, 0, STOP_Z) * bd.Box(6.0, HANGER_HALF_Y * 2.0, 12.0)) - arm
        striker.label = f"stop_striker_{'left' if x_sign < 0 else 'right'}"
        striker.material = metals.mild_steel()
        striker.color = "#94a3b8"
        parts.append(striker)

    # Scotch-Yoke Drive Channel Yoke (X = -27.5 mm, clears crank connecting rod smoothly across +/-6 deg stops)
    yoke_top = bd.Pos(-27.5, 0.0, BASKET_BOT_Z - 2.0) * bd.Box(12.0, 54.0, 4.0)
    yoke_f = bd.Pos(-27.5, -25.5, BASKET_BOT_Z - 9.0) * bd.Box(12.0, 3.0, 10.0)
    yoke_r = bd.Pos(-27.5, 25.5, BASKET_BOT_Z - 9.0) * bd.Box(12.0, 3.0, 10.0)
    drive_lug = yoke_top + yoke_f + yoke_r
    drive_lug.label = "basket_drive_lug"
    drive_lug.material = metals.mild_steel()
    drive_lug.color = "#64748b"
    parts.append(drive_lug)

    return bd.Compound(children=parts, label="cradle_basket_1ft")


if __name__ == "__main__":
    cradle_basket_1ft()
