"""1x1x1 ft Knock-Down CRCA Mild-Steel A-Frame, PVC Feet, Gussets & Hardware ±6° Stops."""

import build123d as bd
from bd_materials import metals, plastics
from cad import model
from cad.build123d import materials

from specs import (
    CROSS_TIE_Y,
    CROSS_TIE_Z,
    FOOT_CAP_H,
    FOOT_CAP_W,
    LEG_BOT_Z,
    LEG_HALF_X,
    LEG_HALF_Y,
    PIVOT_Z,
    STOP_LEG_Y,
    STOP_PAD_FACE_Y,
    STOP_Z,
    TUBE_OD,
    TUBE_WALL,
)


def _hollow_beam(p1, p2, od=TUBE_OD, wall=TUBE_WALL):
    """Hollow square CRCA mild-steel tube between p1 and p2."""
    v = bd.Vector(*p2) - bd.Vector(*p1)
    length = v.length
    z_dir = v.normalized()
    ref = bd.Vector(1, 0, 0) if abs(z_dir.X) < 0.9 else bd.Vector(0, 1, 0)
    x_dir = ref.cross(z_dir).normalized()
    plane = bd.Plane(origin=p1, x_dir=x_dir, z_dir=z_dir)
    with bd.BuildPart(plane) as p:
        with bd.BuildSketch():
            bd.Rectangle(od, od)
            bd.Rectangle(od - 2 * wall, od - 2 * wall, mode=bd.Mode.SUBTRACT)
        bd.extrude(amount=length)
    return p.part


def _a_frame_side(side_sign):
    """Build left (-1) or right (+1) A-frame triangle with clevis, PVC feet & +/-6 deg stops."""
    x = side_sign * LEG_HALF_X
    parts = []
    steel_coat = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())

    for y_sign in (1, -1):
        leg = _hollow_beam((x, y_sign * LEG_HALF_Y, LEG_BOT_Z), (x, y_sign * 10.0, PIVOT_Z - 6.0))
        leg.label = f"leg_{'front' if y_sign > 0 else 'rear'}"
        leg.material = steel_coat
        parts.append(leg)

        # Tapered matte-charcoal anti-slip elastomer foot with recessed leg socket (zero overlap)
        foot_outer = bd.Pos(x, y_sign * LEG_HALF_Y, FOOT_CAP_H / 2.0) * bd.Box(20.0, 20.0, FOOT_CAP_H)
        foot_outer = foot_outer.fillet(2.5, foot_outer.edges().filter_by(bd.Axis.Z))
        foot = foot_outer - leg
        foot.label = f"pvc_foot_{'front' if y_sign > 0 else 'rear'}"
        foot.material = plastics.rubber()
        foot.color = "#1e293b"
        parts.append(foot)

        # Compact low-profile ±6 deg travel limit bracket + elastomer snubber pad
        pad_outer_y = STOP_PAD_FACE_Y + 3.5
        leg_inner_y = STOP_LEG_Y - TUBE_OD / 2.0 - 1.5
        span_y = max(4.0, leg_inner_y - pad_outer_y)
        cy = y_sign * (pad_outer_y + span_y / 2.0)
        with bd.BuildPart() as sbp:
            bd.Box(11.0, span_y, 10.0)
            bd.Box(7.0, max(1.0, span_y - 2.5), 6.5, mode=bd.Mode.SUBTRACT)
        stop_brk = bd.Pos(x - side_sign * 14.0, cy, STOP_Z) * sbp.part
        stop_brk.label = f"stop_bracket_{'front' if y_sign > 0 else 'rear'}"
        stop_brk.material = steel_coat
        parts.append(stop_brk)

        pad = bd.Pos(x - side_sign * 14.0, y_sign * (STOP_PAD_FACE_Y + 1.75), STOP_Z) * bd.Box(10.0, 3.5, 9.0)
        pad = pad.fillet(0.8, pad.edges().filter_by(bd.Axis.X))
        pad.label = f"stop_rubber_{'front' if y_sign > 0 else 'rear'}"
        pad.material = plastics.rubber()
        pad.color = "#e11d48"
        parts.append(pad)

    # Top bearing clevis saddle (3mm steel) cradling 608ZZ flanged housing
    clevis_x = x - side_sign * (TUBE_OD / 2.0 + 1.5)
    with bd.BuildPart() as cp:
        with bd.BuildSketch(bd.Plane.YZ.offset(clevis_x)):
            with bd.Locations((0, PIVOT_Z)):
                bd.Circle(15.0)
            with bd.Locations((0, PIVOT_Z - 14.0)):
                bd.RectangleRounded(32.0, 18.0, 4.0)
        bd.extrude(amount=1.5, both=True)
        with bd.Locations(bd.Plane.YZ.offset(clevis_x) * bd.Location((0, PIVOT_Z))):
            bd.Hole(11.0)  # 22 mm OD 608ZZ bore
    clevis = cp.part
    clevis.label = "bearing_clevis"
    clevis.material = steel_coat
    parts.append(clevis)

    return bd.Compound(children=parts, label=f"a_frame_{'left' if side_sign < 0 else 'right'}")


@model
def cradle_frame_1ft():
    """Complete 1x1x1 ft knock-down CRCA mild-steel A-frame."""
    left_f = _a_frame_side(-1)
    right_f = _a_frame_side(1)
    steel_coat = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())
    zinc = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())

    ties = []
    # Two longitudinal knock-down cross-ties at Z = CROSS_TIE_Z
    for y_sign in (1, -1):
        y = y_sign * CROSS_TIE_Y
        beam = _hollow_beam(
            (-LEG_HALF_X + TUBE_OD / 2.0, y, CROSS_TIE_Z),
            (LEG_HALF_X - TUBE_OD / 2.0, y, CROSS_TIE_Z),
        )
        beam.label = f"long_tie_{'front' if y_sign > 0 else 'rear'}"
        beam.material = steel_coat
        ties.append(beam)

    # Four transverse deck cross-bars (motor, electronics, ends)
    t_inner_y = CROSS_TIE_Y - TUBE_OD / 2.0
    for idx, tx in enumerate((-124.0, -52.0, 46.0, 124.0)):
        tbar = _hollow_beam((tx, -t_inner_y, CROSS_TIE_Z), (tx, t_inner_y, CROSS_TIE_Z))
        tbar.label = f"trans_tie_{idx + 1}"
        tbar.material = steel_coat
        ties.append(tbar)

    # Knock-down bolted 2mm corner gussets
    for sx in (-1, 1):
        for sy in (-1, 1):
            gx = sx * (LEG_HALF_X - 22.0)
            gy = sy * (CROSS_TIE_Y + TUBE_OD / 2.0 + 1.0)
            g = bd.Pos(gx, gy, CROSS_TIE_Z) * bd.Box(18.0, 2.0, 20.0)
            g.label = f"gusset_{'l' if sx < 0 else 'r'}_{'f' if sy > 0 else 'b'}"
            g.material = zinc
            ties.append(g)

    return bd.Compound(children=[left_f, right_f, *ties], label="crca_frame_1ft")


if __name__ == "__main__":
    cradle_frame_1ft()
