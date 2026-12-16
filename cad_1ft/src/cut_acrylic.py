"""2D Laser-Cut Acrylic (4 mm PMMA) Basket Panels (DXF on z=0)."""

import build123d as bd
from cad import model

from specs import ACRYLIC_T, BASKET_H, BASKET_L, BASKET_W


@model
def acrylic_cut_layout_1ft():
    """Laser-cut 2D layout for 4 mm acrylic base + ventilated side panel."""
    wall_h = BASKET_H - ACRYLIC_T

    with bd.BuildSketch() as base_sk:
        bd.RectangleRounded(BASKET_L, BASKET_W, 10.0)
    base_cut = bd.Pos(0, 0, 0) * base_sk.sketch

    with bd.BuildSketch() as wall_sk:
        bd.Rectangle(BASKET_L, wall_h)
        with bd.Locations((0, wall_h / 2.0 + 10.0)):
            bd.RectangleRounded(124.0, 44.0, 18.0, mode=bd.Mode.SUBTRACT)
        for sx_c in (-1, 1):
            with bd.Locations((sx_c * (BASKET_L / 2.0 + 4.0), wall_h / 2.0 + 4.0)):
                bd.Circle(10.0, mode=bd.Mode.SUBTRACT)
        for sx in range(-77, 78, 22):
            with bd.Locations((sx, -wall_h * 0.06)):
                bd.RectangleRounded(8.0, 38.0, 3.5, mode=bd.Mode.SUBTRACT)
    wall_cut = bd.Pos(0, BASKET_W / 2.0 + wall_h / 2.0 + 18.0, 0) * wall_sk.sketch

    cut_layer = bd.Compound(children=[base_cut, wall_cut], label="CUT")

    with bd.BuildSketch() as txt_sk:
        with bd.Locations((0, 0)):
            bd.Text("4MM ACRYLIC BASE (232x148)", font_size=9.0)
        with bd.Locations((0, BASKET_W / 2.0 + wall_h / 2.0 + 18.0 - 38.0)):
            bd.Text("4MM VENTILATED SIDE (232x96)", font_size=8.5)
    engrave_layer = txt_sk.sketch
    engrave_layer.label = "ENGRAVE"

    return bd.Compound(children=[cut_layer, engrave_layer], label="acrylic_cut_layout_1ft")


if __name__ == "__main__":
    acrylic_cut_layout_1ft()
