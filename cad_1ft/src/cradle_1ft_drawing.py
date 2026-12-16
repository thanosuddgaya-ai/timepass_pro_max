"""Dimensioned A3 Engineering Drawing PDF for the 1x1x1 ft Smart Cradle Prototype."""

from pathlib import Path
from cad.eng_drawing import Sheet, eng_drawing

from cradle_1ft_assembly import smart_cradle_1ft
from specs import BASKET_BOT_Z, BASKET_L, BASKET_W, LEG_HALF_X, LEG_HALF_Y, PIVOT_Z, STOP_Z

ROOT = Path(__file__).resolve().parent.parent


@eng_drawing(out=str(ROOT / "PDF/smart_cradle_1ft_drawing.pdf"))
def cradle_1ft_drawing():
    """Generate 1:2 A3 third-angle engineering drawing from the 1x1x1 ft 3D CAD assembly."""
    asm = smart_cradle_1ft().shape
    sheet = Sheet(
        "A3",
        scale=0.20,
        title="1x1x1 FT SMART CRADLE (CRCA + ACRYLIC + ESP32)",
        part_number="SC-1FT-ASM-01",
        material="12x12 CRCA MS + 4mm PMMA + COTTON",
        revision="C",
        general_tolerance="ISO 2768-m",
        notes=[
            "ENVELOPE STRICTLY <= 304.8 x 304.8 x 304.8 mm (1 FT3).",
            "SLEEP SURFACE LOCKED 0 DEG FLAT; NO LOOSE ITEMS.",
            "ROCKING LIMITED TO +/-6 DEG BY HARDWARE STOPS.",
            "TEST WITH WEIGHTED DUMMY & AUDIO ONLY.",
        ],
    )
    top, front, right, iso = sheet.three_views(asm, iso=True, gap=36.0)
    top.overall()
    front.dim((-146.0, 0.0, 0.0), (-146.0, 0.0, 292.0), offset=-16)
    right.overall()
    front.dim((-BASKET_L / 2.0, -BASKET_W / 2.0, BASKET_BOT_Z), (BASKET_L / 2.0, -BASKET_W / 2.0, BASKET_BOT_Z), offset=-36)
    right.dim((0.0, -BASKET_W / 2.0, BASKET_BOT_Z), (0.0, BASKET_W / 2.0, BASKET_BOT_Z), offset=-36)
    front.note("608ZZ PIVOT (Z=278)", (-LEG_HALF_X + 8.0, 0.0, PIVOT_Z), offset=(-18, 12))
    right.note("HARDWARE STOP (+/-6 DEG)", (0.0, 17.9, STOP_Z), offset=(24, 14))
    return sheet


if __name__ == "__main__":
    cradle_1ft_drawing()
