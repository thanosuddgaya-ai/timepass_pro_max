"""18G CRCA Mild-Steel Knock-Down A-Frame, PVC Anti-Slip Feet & Hardware ±6° Stops."""

import math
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


def _hollow_beam_between(p1, p2, od=TUBE_OD, wall=TUBE_WALL):
    """Create a hollow square CRCA mild-steel tube spanning p1 -> p2."""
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
    """Build one side A-frame triangle (2 hollow legs, top bearing clevis, 2 PVC feet, 2 ±6° stops)."""
    x = side_sign * LEG_HALF_X
    parts = []

    # Front (+Y) and rear (-Y) angled CRCA legs converging on pivot clevis at Z=PIVOT_Z
    for idx, y_sign in enumerate((1, -1)):
        leg = _hollow_beam_between((x, y_sign * LEG_HALF_Y, LEG_BOT_Z), (x, y_sign * 14.0, PIVOT_Z - 12.0))
        leg.label = f"leg_{'front' if y_sign > 0 else 'rear'}"
        leg.material = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())
        parts.append(leg)

        # PVC anti-slip foot cap at Z=0 with recessed socket for 20x20 leg tip
        foot_outer = bd.Pos(x, y_sign * LEG_HALF_Y, FOOT_CAP_H / 2.0) * bd.Box(FOOT_CAP_W, FOOT_CAP_W, FOOT_CAP_H)
        foot_outer = foot_outer.fillet(2.0, foot_outer.edges().filter_by(bd.Axis.Z))
        foot = foot_outer - leg
        foot.label = f"pvc_foot_{'front' if y_sign > 0 else 'rear'}"
        foot.material = plastics.rubber()
        foot.color = "#d97706"
        parts.append(foot)

        # Hardware +/-6 deg physical angle stop bracket (3 mm bent MS channel) + Shore-60A rubber bumper pad
        pad_outer_y = STOP_PAD_FACE_Y + 6.0
        leg_inner_y = STOP_LEG_Y - TUBE_OD / 2.0
        steel_span_y = max(8.0, leg_inner_y - pad_outer_y)
        steel_cy = y_sign * (pad_outer_y + steel_span_y / 2.0)
        with bd.BuildPart() as sbp:
            bd.Box(24.0, steel_span_y, 24.0)
            bd.Box(18.0, max(2.0, steel_span_y - 6.0), 18.0, mode=bd.Mode.SUBTRACT)
        stop_steel = bd.Pos(x - side_sign * 22.0, steel_cy, STOP_Z) * sbp.part
        stop_steel.label = f"stop_bracket_{'front' if y_sign > 0 else 'rear'}"
        stop_steel.material = materials.powder_coat("RAL3020", finish="satin", substrate=metals.mild_steel())
        parts.append(stop_steel)

        pad = bd.Pos(x - side_sign * 21.0, y_sign * (STOP_PAD_FACE_Y + 3.0), STOP_Z) * bd.Box(18.0, 6.0, 22.0)
        pad.label = f"stop_rubber_{'front' if y_sign > 0 else 'rear'}"
        pad.material = plastics.rubber()
        pad.color = "#be123c"
        parts.append(pad)

    # Top bearing clevis plate (3 mm laser-cut MS) joining both legs at Z = PIVOT_Z
    clevis_x = x - side_sign * (TUBE_OD / 2.0 + 2.0)
    with bd.BuildPart() as cp:
        with bd.BuildSketch(bd.Plane.YZ.offset(clevis_x)):
            with bd.Locations((0, PIVOT_Z)):
                bd.Circle(18.0)
            with bd.Locations((0, PIVOT_Z - 24.0)):
                bd.Rectangle(54.0, 28.0)
        bd.extrude(amount=2.0, both=True)
        with bd.Locations(bd.Plane.YZ.offset(clevis_x) * bd.Location((0, PIVOT_Z))):
            bd.Hole(11.0)  # 22 mm OD 608ZZ bearing housing bore
    clevis = cp.part
    clevis.label = "bearing_clevis"
    clevis.material = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())
    parts.append(clevis)

    return bd.Compound(children=parts, label=f"a_frame_{'left' if side_sign < 0 else 'right'}")


@model
def cradle_frame():
    """Complete knock-down 18G CRCA mild-steel A-frame assembly with cross-ties and stops."""
    left_frame = _a_frame_side(-1)
    right_frame = _a_frame_side(1)

    ties = []
    # Two longitudinal cross-tie beams joining left & right A-frames at Z = CROSS_TIE_Z
    for y_sign in (1, -1):
        y = y_sign * CROSS_TIE_Y
        beam = _hollow_beam_between(
            (-LEG_HALF_X + TUBE_OD / 2.0, y, CROSS_TIE_Z),
            (LEG_HALF_X - TUBE_OD / 2.0, y, CROSS_TIE_Z),
        )
        beam.label = f"long_tie_{'front' if y_sign > 0 else 'rear'}"
        beam.material = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())
        ties.append(beam)

    # Four transverse deck cross-bars for electronics, motor & knock-down rigidity
    for idx, tx in enumerate((-430.0, -150.0, 150.0, 430.0)):
        tbar = _hollow_beam_between(
            (tx, -CROSS_TIE_Y + TUBE_OD / 2.0, CROSS_TIE_Z),
            (tx, CROSS_TIE_Y - TUBE_OD / 2.0, CROSS_TIE_Z),
        )
        tbar.label = f"trans_tie_{idx + 1}"
        tbar.material = materials.powder_coat("RAL7016", finish="satin", substrate=metals.mild_steel())
        ties.append(tbar)

    # Knock-down bolted 3mm corner gusset plates at longitudinal tie ends
    for sx in (-1, 1):
        for sy in (-1, 1):
            gx = sx * (LEG_HALF_X - 36.0)
            gy = sy * (CROSS_TIE_Y + TUBE_OD / 2.0 + 1.5)
            gusset = bd.Pos(gx, gy, CROSS_TIE_Z) * bd.Box(30.0, 3.0, 32.0)
            gusset.label = f"gusset_{'l' if sx < 0 else 'r'}_{'f' if sy > 0 else 'b'}"
            gusset.material = materials.zinc_plated(passivation="clear", substrate=metals.mild_steel())
            ties.append(gusset)

    asm = bd.Compound(children=[left_frame, right_frame, *ties], label="crca_frame")
    return asm


if __name__ == "__main__":
    cradle_frame()
