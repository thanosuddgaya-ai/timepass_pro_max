"""608ZZ Bearings, Compact 12V Worm-Gear Drive, Crank-Rocker, Acrylic Pinch Guard & M6 Lock Pin."""

import build123d as bd
from bd_materials import metals, plastics
from cad import model

from specs import (
    BASKET_LUG_Z,
    BEARING_ID,
    BEARING_OD,
    BEARING_W,
    CROSS_TIE_Z,
    CRANK_R,
    DECK_TOP_Z,
    LEG_HALF_X,
    MOTOR_X,
    MOTOR_Y,
    MOTOR_Z,
    PIVOT_Z,
    TUBE_OD,
)


@model
def cradle_drive_1ft():
    """Compact drive train, 608ZZ bearings, crank linkage, clear guard & 0° lock rod."""
    parts = []

    # 1. Twin 608ZZ Skate Bearings & 8mm Stainless Pivot Shafts
    for x_sign in (-1, 1):
        bx = x_sign * (LEG_HALF_X - 11.5)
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

        pin_x = x_sign * (LEG_HALF_X - 13.5)
        pin = bd.Pos(pin_x, 0, PIVOT_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(BEARING_ID / 2.0 - 0.05, 19.0)
        pin.label = f"pivot_pin_{'left' if x_sign < 0 else 'right'}"
        pin.material = metals.stainless()
        pin.color = "#e2e8f0"
        parts.append(pin)

    # 2. Rubber Vibration Mount + Compact 12V Worm-Gear DC Motor (30 RPM)
    damper = bd.Pos(MOTOR_X + 4.0, MOTOR_Y, DECK_TOP_Z + 1.5) * bd.Box(48.0, 44.0, 3.0)
    damper.label = "motor_rubber_damper"
    damper.material = plastics.rubber()
    damper.color = "#1f2937"
    parts.append(damper)

    gearbox = bd.Pos(MOTOR_X + 18.0, MOTOR_Y, DECK_TOP_Z + 3.0 + 18.0) * bd.Box(22.0, 32.0, 36.0)
    gearbox = gearbox.fillet(2.0, gearbox.edges().filter_by(bd.Axis.X))
    gearbox.label = "worm_gearbox"
    gearbox.material = metals.aluminum()
    gearbox.color = "#94a3b8"
    parts.append(gearbox)

    motor_cyl = bd.Pos(MOTOR_X - 10.0, MOTOR_Y, MOTOR_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(12.5, 34.0)
    motor_cyl.label = "dc_motor_12v"
    motor_cyl.material = metals.mild_steel()
    motor_cyl.color = "#334155"
    parts.append(motor_cyl)

    # Output shaft cleanly bridging gearbox (+X = -43) to crank disc (-34)
    shaft = bd.Pos(-38.5, MOTOR_Y, MOTOR_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(2.5, 9.0)
    shaft.label = "motor_output_shaft"
    shaft.material = metals.stainless()
    parts.append(shaft)

    # 3. Machined Crank Disc (X = -32 mm) + Connecting Rod + Bronze Scotch-Yoke Roller Pin
    crank_disc = bd.Pos(-32.0, MOTOR_Y, MOTOR_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(CRANK_R + 4.0, 4.0)
    crank_disc.label = "eccentric_crank_disc"
    crank_disc.material = metals.brass()
    parts.append(crank_disc)

    p_pin = bd.Vector(-27.5, MOTOR_Y + CRANK_R, MOTOR_Z)
    p_lug = bd.Vector(-27.5, 0.0, BASKET_LUG_Z - 0.5)
    v_rod = p_lug - p_pin
    plane_rod = bd.Plane(origin=p_pin, x_dir=bd.Vector(1, 0, 0), z_dir=v_rod.normalized())
    with bd.BuildPart(plane_rod) as rp:
        with bd.BuildSketch():
            bd.Rectangle(3.0, 5.0)
        bd.extrude(amount=v_rod.length)
    roller_cyl = bd.Pos(-27.5, 0.0, BASKET_LUG_Z - 0.5) * bd.Rot(0, 90, 0) * bd.Cylinder(2.0, 7.0)
    rod = rp.part + roller_cyl
    rod.label = "crank_connecting_rod"
    rod.material = metals.stainless()
    parts.append(rod)

    # 4. Contoured Smoked-PMMA Pinch-Point Guard around Crank & Rod (clears Scotch-yoke >= 7 mm)
    pmma_guard = plastics.pmma()
    pmma_guard.pbr = pmma_guard.pbr.override(transmission=0.72, opacity=0.28, roughness=0.08)
    guard_outer = bd.Pos(-31.0, -33.0, DECK_TOP_Z + 24.5) * bd.Box(20.0, 78.0, 49.0)
    guard_outer = guard_outer.fillet(4.0, guard_outer.edges().filter_by(bd.Axis.X))
    guard_inner = bd.Pos(-31.0, -33.0, DECK_TOP_Z + 24.5) * bd.Box(16.0, 74.0, 45.0)
    guard_slot = bd.Pos(-28.0, -14.0, DECK_TOP_Z + 48.0) * bd.Box(8.0, 40.0, 6.0)
    guard_shaft = bd.Pos(-40.0, MOTOR_Y, MOTOR_Z) * bd.Rot(0, 90, 0) * bd.Cylinder(4.5, 6.0)
    guard = guard_outer - guard_inner - guard_slot - guard_shaft
    guard.label = "pinch_point_guard"
    guard.material = pmma_guard
    guard.color = "#64748b"
    parts.append(guard)

    # 5. M6 Threaded Leveling / 0° Flat Lock Rod + Thumb Knob
    rod_z_bot = DECK_TOP_Z
    m6_rod = bd.Pos(0.0, 0.0, rod_z_bot + 30.0) * bd.Cylinder(3.0, 60.0)
    m6_rod.label = "m6_lock_rod"
    m6_rod.material = metals.stainless()
    parts.append(m6_rod)

    knob = bd.Pos(0.0, 0.0, CROSS_TIE_Z - TUBE_OD / 2.0 - 6.0) * bd.Cylinder(10.0, 10.0)
    knob = knob.fillet(1.0, knob.edges().filter_by(bd.GeomType.CIRCLE))
    knob.label = "m6_hand_knob"
    knob.material = plastics.abs_()
    knob.color = "#1e293b"
    parts.append(knob)

    return bd.Compound(children=parts, label="cradle_drive_1ft")


if __name__ == "__main__":
    cradle_drive_1ft()
