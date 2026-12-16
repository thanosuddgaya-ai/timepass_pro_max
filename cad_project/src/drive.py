"""608ZZ Bearings, 12V Worm-Gear Motor, Crank-Rocker Drive, Pinch Guard & M8 Leveling Rod."""

import build123d as bd
from bd_materials import metals, plastics
from cad import model
from cad.build123d import materials

from specs import (
    BASKET_LUG_Z,
    BEARING_ID,
    BEARING_OD,
    BEARING_W,
    CROSS_TIE_Z,
    CRANK_R,
    LEG_HALF_X,
    MOTOR_X,
    MOTOR_Y,
    MOTOR_Z,
    PIVOT_Z,
    TUBE_OD,
)


@model
def cradle_drive():
    """Drive train, 608ZZ bearings, crank linkage, pinch guard and M8 0-deg lock rod."""
    deck_top_z = CROSS_TIE_Z + TUBE_OD / 2.0
    parts = []

    # 1. Twin 608ZZ Skate Bearings & 8mm Stainless Pivot Shafts
    for x_sign in (-1, 1):
        bx = x_sign * (LEG_HALF_X - 13.0)
        with bd.BuildPart() as bp:
            with bd.BuildSketch(bd.Plane.YZ.offset(bx)):
                with bd.Locations((0, PIVOT_Z)):
                    bd.Circle(BEARING_OD / 2.0)
                    bd.Circle(BEARING_ID / 2.0, mode=bd.Mode.SUBTRACT)
            bd.extrude(amount=BEARING_W / 2.0, both=True)
        brg = bp.part
        brg.label = f"bearing_608zz_{'left' if x_sign < 0 else 'right'}"
        brg.material = metals.stainless()
        brg.color = "#0d9488"
        parts.append(brg)

        pin_x = x_sign * (LEG_HALF_X - 20.0)
        pin = bd.Pos(pin_x, 0, PIVOT_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(
            BEARING_ID / 2.0 - 0.05, 34.0
        )
        pin.label = f"pivot_pin_{'left' if x_sign < 0 else 'right'}"
        pin.material = metals.stainless()
        pin.color = "#e2e8f0"
        parts.append(pin)

    # 2. Rubber Vibration Damper + Steel Motor Bracket + 12V Worm-Gear Motor (30 RPM)
    damper = bd.Pos(MOTOR_X, MOTOR_Y, deck_top_z + 2.0) * bd.Box(72.0, 92.0, 4.0)
    damper.label = "motor_rubber_damper"
    damper.material = plastics.rubber()
    damper.color = "#1f2937"
    parts.append(damper)

    # Gearbox housing + cylindrical DC motor body
    gearbox = bd.Pos(MOTOR_X + 22.0, MOTOR_Y, deck_top_z + 4.0 + 30.0) * bd.Box(38.0, 58.0, 60.0)
    gearbox.label = "worm_gearbox"
    gearbox.material = metals.aluminum()
    gearbox.color = "#94a3b8"
    parts.append(gearbox)

    motor_cyl = (
        bd.Pos(MOTOR_X - 25.0, MOTOR_Y, MOTOR_Z)
        * bd.Rot(0, 90, 0)
        * bd.Cylinder(18.5, 56.0)
    )
    motor_cyl.label = "dc_motor_12v"
    motor_cyl.material = metals.mild_steel()
    motor_cyl.color = "#065f46"
    parts.append(motor_cyl)

    # Output shaft extending cleanly from gearbox face (X=-109) to crank disc face (X=-58)
    shaft = (
        bd.Pos(-83.5, MOTOR_Y, MOTOR_Z)
        * bd.Rot(0, 90, 0)
        * bd.Cylinder(4.0, 51.0)
    )
    shaft.label = "motor_output_shaft"
    shaft.material = metals.stainless()
    parts.append(shaft)

    # 3. Eccentric Crank Arm + Connecting Rod (X = -55 mm)
    crank_disc = (
        bd.Pos(-55.0, MOTOR_Y, MOTOR_Z)
        * bd.Rot(0, 90, 0)
        * bd.Cylinder(CRANK_R + 6.0, 6.0)
    )
    crank_disc.label = "eccentric_crank_disc"
    crank_disc.material = metals.mild_steel()
    crank_disc.color = "#10b981"
    parts.append(crank_disc)

    # Connecting rod from crank pin (Y = MOTOR_Y + CRANK_R, Z = MOTOR_Z) to clevis slot in drive lug
    p_pin = bd.Vector(-46.0, MOTOR_Y + CRANK_R, MOTOR_Z)
    p_lug = bd.Vector(-46.0, 0.0, BASKET_LUG_Z + 4.0)
    v_rod = p_lug - p_pin
    rod_len = v_rod.length
    z_dir = v_rod.normalized()
    plane_rod = bd.Plane(origin=p_pin, x_dir=bd.Vector(1, 0, 0), z_dir=z_dir)
    with bd.BuildPart(plane_rod) as rp:
        with bd.BuildSketch():
            bd.Rectangle(6.0, 10.0)
        bd.extrude(amount=rod_len - 2.0)  # 2 mm clearance inside clevis slot
    rod = rp.part
    rod.label = "crank_connecting_rod"
    rod.material = metals.mild_steel()
    rod.color = "#34d399"
    parts.append(rod)

    # 4. Perforated Safety Pinch-Point Guard around Crank & Linkage (X = -76..-32, Y = -145..+5)
    guard_outer = bd.Pos(-54.0, MOTOR_Y + 25.0, deck_top_z + 55.0) * bd.Box(44.0, 150.0, 110.0)
    guard_inner = bd.Pos(-54.0, MOTOR_Y + 25.0, deck_top_z + 55.0) * bd.Box(38.0, 144.0, 104.0)
    guard_top_slot = bd.Pos(-46.0, MOTOR_Y + 62.0, deck_top_z + 108.0) * bd.Box(16.0, 80.0, 12.0)
    guard_shaft_hole = bd.Pos(-76.0, MOTOR_Y, MOTOR_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(7.0, 10.0)
    guard = guard_outer - guard_inner - guard_top_slot - guard_shaft_hole
    guard.label = "pinch_point_guard"
    guard.material = plastics.abs_()
    guard.color = "#33415555"
    parts.append(guard)

    # 5. M8 Threaded Steel Rod + Hand Crank Knob (Floor-leveling / 0° Transport Lock)
    m8_rod = bd.Pos(0.0, 0.0, deck_top_z + 64.0) * bd.Cylinder(4.0, 128.0)
    m8_rod.label = "m8_lock_rod"
    m8_rod.material = metals.stainless()
    parts.append(m8_rod)

    knob = bd.Pos(0.0, 0.0, CROSS_TIE_Z - TUBE_OD / 2.0 - 12.0) * bd.Cylinder(18.0, 20.0)
    knob = knob.fillet(2.0, knob.edges().filter_by(bd.GeomType.CIRCLE))
    knob.label = "m8_hand_knob"
    knob.material = plastics.abs_()
    knob.color = "#1e293b"
    parts.append(knob)

    return bd.Compound(children=parts, label="cradle_drive")


if __name__ == "__main__":
    cradle_drive()
