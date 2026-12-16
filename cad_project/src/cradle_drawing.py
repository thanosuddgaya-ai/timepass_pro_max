"""Dimensioned A3 Engineering Drawing PDF for Smart Cradle Concept 4 via cad.eng_drawing."""

from pathlib import Path
from cad.eng_drawing import Sheet, eng_drawing

from basket import cradle_basket
from cradle_assembly import smart_cradle
from specs import (
    BASKET_BOT_Z,
    BASKET_H,
    BASKET_L,
    BASKET_W,
    FRAME_X_SPAN,
    LEG_HALF_X,
    LEG_HALF_Y,
    PIVOT_Z,
    STOP_Z,
)

ROOT = Path(__file__).resolve().parent.parent


@eng_drawing(out=str(ROOT / "PDF/smart_cradle_concept4_drawing.pdf"))
def cradle_drawing():
    """Generate dimensioned A3 third-angle engineering drawing from the 3D CAD assembly."""
    asm = smart_cradle().shape
    sheet = Sheet(
        "A3",
        scale=0.1,
        title="SMART CRADLE CONCEPT 4 (MS + PLYWOOD + ESP32)",
        part_number="SC-C4-ASM-01",
        material="18G CRCA MS + PLYWOOD + ABS",
        revision="B",
        general_tolerance="ISO 2768-c",
        notes=[
            "SLEEP SURFACE LOCKED FLAT (0 DEG); NO LOOSE ITEMS.",
            "ROCKING LIMITED TO +/-6 DEG BY HARDWARE STOPS.",
            "ALL MOVING CRANK PARTS ENCLOSED BY PINCH GUARD.",
            "12V DC LOW VOLTAGE (<25W); 3S 18650 BMS (4-6H).",
            "STANDARDS REF: CPSC 16 CFR 1218 / ASTM F2194.",
        ],
    )
    top, front, right, iso = sheet.three_views(asm, iso=True, gap=40.0)
    top.overall()
    front.overall()
    right.overall()

    # Key engineering dimensions on Front & Right views (clear of geometry, overall(), and titles)
    front.dim((-BASKET_L / 2.0, -BASKET_W / 2.0, BASKET_BOT_Z), (BASKET_L / 2.0, -BASKET_W / 2.0, BASKET_BOT_Z), offset=-36)
    front.dim((-LEG_HALF_X, 0.0, 0.0), (-LEG_HALF_X, 0.0, PIVOT_Z), offset=-12)
    right.dim((0.0, -BASKET_W / 2.0, BASKET_BOT_Z), (0.0, BASKET_W / 2.0, BASKET_BOT_Z), offset=-38)
    right.dim((0.0, -LEG_HALF_Y, 0.0), (0.0, LEG_HALF_Y, 0.0), offset=-12)

    front.note("608ZZ BEARING PIVOT (x2)", (-LEG_HALF_X + 13.0, 0.0, PIVOT_Z), offset=(-18, 12))
    right.note("HARDWARE STOP (+/-6 DEG)", (0.0, 34.7, STOP_Z), offset=(16, 14))
    return sheet


if __name__ == "__main__":
    cradle_drawing()
