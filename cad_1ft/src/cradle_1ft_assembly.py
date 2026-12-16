"""Root 1x1x1 ft (<= 304.8 mm cube) Smart Cradle Assembly with Joint Kinematics & Animations.

Composes:
- cradle_frame_1ft (12x12x1 mm CRCA MS knock-down A-frame + +/-6 deg stops)
- cradle_basket_1ft (4 mm clear acrylic basket + 0 deg flat cotton mattress + wetness grid)
- cradle_drive_1ft (608ZZ bearings + compact 12V worm-gear crank + clear guard + M6 lock)
- cradle_electronics_1ft (detailed 3D ESP32 PCB + 3S 18650 BMS + speaker + HC-SR04)
"""

import build123d as bd
from cad import model
from cad.build123d import configuration_sequence, mechanism_state

from basket import cradle_basket_1ft
from drive import cradle_drive_1ft
from electronics_3d_board import cradle_electronics_1ft
from frame import cradle_frame_1ft
from specs import MAX_CUBE_MM, PIVOT_Z, STOP_MAX_DEG


@model
def smart_cradle_1ft():
    """Complete articulated 1x1x1 ft Smart Cradle Concept 4 3D CAD assembly."""
    frame_asm = cradle_frame_1ft().shape
    basket_asm = cradle_basket_1ft().shape
    drive_asm = cradle_drive_1ft().shape
    elec_asm = cradle_electronics_1ft().shape

    rock_joint = bd.RevoluteJoint(
        "rock_pivot",
        frame_asm,
        axis=bd.Axis((0.0, 0.0, PIVOT_Z), (1.0, 0.0, 0.0)),
        angular_range=(-STOP_MAX_DEG, STOP_MAX_DEG),
    )
    bd.RigidJoint("rock_pivot", basket_asm, rock_joint.location)
    rock_joint.connect_to(basket_asm.joints["rock_pivot"], angle=0.0)

    assembly = bd.Compound(
        children=[frame_asm, basket_asm, drive_asm, elec_asm],
        label="smart_cradle_1ft",
    )

    # Hard volume constraint enforcement: MUST fit strictly inside 1 x 1 x 1 ft (304.8 mm cube)
    bb = assembly.bounding_box()
    assert bb.size.X <= MAX_CUBE_MM, f"X={bb.size.X:.2f} mm exceeds 1 ft ({MAX_CUBE_MM} mm)!"
    assert bb.size.Y <= MAX_CUBE_MM, f"Y={bb.size.Y:.2f} mm exceeds 1 ft ({MAX_CUBE_MM} mm)!"
    assert bb.size.Z <= MAX_CUBE_MM, f"Z={bb.size.Z:.2f} mm exceeds 1 ft ({MAX_CUBE_MM} mm)!"

    mechanism_state(assembly, "level_0", rock_pivot=0.0)
    mechanism_state(assembly, "rock_left", rock_pivot=-4.6)
    mechanism_state(assembly, "rock_right", rock_pivot=4.6)
    mechanism_state(assembly, "stop_left", rock_pivot=-STOP_MAX_DEG)
    mechanism_state(assembly, "stop_right", rock_pivot=STOP_MAX_DEG)

    configuration_sequence(
        assembly,
        "soothe_cycle",
        [
            (0.0, "level_0"),
            (1.0, "rock_right"),
            (2.0, "level_0"),
            (3.0, "rock_left"),
            (4.0, "level_0"),
        ],
    )
    return assembly


if __name__ == "__main__":
    smart_cradle_1ft()
