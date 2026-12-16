"""Root Articulated Assembly for Smart Cradle Concept 4 (18G CRCA MS + Plywood + ESP32).

Kinematics:
- RevoluteJoint 'rock_pivot' at Z = 680 mm along +X axis, bounded by hardware stops to [-6, +6] deg.
- Mechanism states: 'level_0' (0 deg safe sleep), 'rock_left' (-4.8 deg), 'rock_right' (+4.8 deg),
  'stop_left' (-6.0 deg hardware contact), 'stop_right' (+6.0 deg hardware contact).
- Configuration sequence: 'soothe_cycle' (gentle sinusoidal-like 4-second soothing cycle).
"""

import build123d as bd
from cad import model
from cad.build123d import configuration_sequence, mechanism_state

from basket import cradle_basket
from drive import cradle_drive
from electronics import cradle_electronics
from frame import cradle_frame
from specs import PIVOT_Z, STOP_MAX_DEG


@model
def smart_cradle():
    """Complete articulated 3D Smart Cradle Concept 4 CAD assembly."""
    frame_asm = cradle_frame().shape
    basket_asm = cradle_basket().shape
    drive_asm = cradle_drive().shape
    elec_asm = cradle_electronics().shape

    # Revolute pivot around X-axis at (0, 0, PIVOT_Z) between ground frame and swinging basket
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
        label="smart_cradle_concept4",
    )

    # Validate overall physical footprint envelope (mm)
    bb = assembly.bounding_box()
    assert bb.size.X < 960.0, f"Width X exceeded compact limit: {bb.size.X}"
    assert bb.size.Y < 650.0, f"Depth Y exceeded compact limit: {bb.size.Y}"
    assert bb.size.Z < 750.0, f"Height Z exceeded envelope: {bb.size.Z}"

    # Named mechanism poses and gentle soothing motion sequence
    mechanism_state(assembly, "level_0", rock_pivot=0.0)
    mechanism_state(assembly, "rock_left", rock_pivot=-4.8)
    mechanism_state(assembly, "rock_right", rock_pivot=4.8)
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
    smart_cradle()
