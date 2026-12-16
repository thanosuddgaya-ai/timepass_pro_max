"""2D CNC / Laser Cut Profiles (DXF on z=0) derived from Smart Cradle Concept 4 dimensions."""

import build123d as bd
from cad import model

from specs import BASKET_H, BASKET_L, BASKET_W, PLY_BASE_T


@model
def plywood_cut_layout():
    """2D CNC router cut layout on z=0 for 12mm plywood base + 9mm ventilated side panel."""
    wall_h = BASKET_H - PLY_BASE_T

    # 12mm Base panel profile
    with bd.BuildSketch() as base_sk:
        bd.RectangleRounded(BASKET_L, BASKET_W, 4.0)
    base_cut = bd.Pos(0, 0, 0) * base_sk.sketch

    # 9mm Ventilated front/rear wall profile placed beside base (+Y offset)
    with bd.BuildSketch() as wall_sk:
        bd.Rectangle(BASKET_L, wall_h)
        for sx in range(-300, 301, 50):
            with bd.Locations((sx, wall_h * 0.06)):
                bd.RectangleRounded(12.0, 115.0, 5.0, mode=bd.Mode.SUBTRACT)
    wall_cut = bd.Pos(0, BASKET_W / 2.0 + wall_h / 2.0 + 40.0, 0) * wall_sk.sketch

    cut_layer = bd.Compound(children=[base_cut, wall_cut], label="CUT")

    # Engraving labels
    with bd.BuildSketch() as txt_sk:
        with bd.Locations((0, 0)):
            bd.Text("12MM PLYWOOD BASE (800x470) - 0 DEG FLAT", font_size=18.0)
        with bd.Locations((0, BASKET_W / 2.0 + wall_h / 2.0 + 40.0 - 95.0)):
            bd.Text("9MM VENTILATED WALL (800x268)", font_size=16.0)
    engrave_layer = txt_sk.sketch
    engrave_layer.label = "ENGRAVE"

    return bd.Compound(children=[cut_layer, engrave_layer], label="plywood_cut_layout")


if __name__ == "__main__":
    plywood_cut_layout()
