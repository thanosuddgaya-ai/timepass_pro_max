import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import build123d as bd
from frame import cradle_frame
from basket import cradle_basket
from drive import cradle_drive
from electronics import cradle_electronics

f = cradle_frame().shape
b = cradle_basket().shape
d = cradle_drive().shape
e = cradle_electronics().shape
print("frame bb:", f.bounding_box())
print("basket bb:", b.bounding_box())
print("drive bb:", d.bounding_box())
print("elec bb:", e.bounding_box())
j = bd.RevoluteJoint("rock_pivot", f, axis=bd.Axis((0.0, 0.0, 680.0), (1.0, 0.0, 0.0)), angular_range=(-6, 6))
bd.RigidJoint("rock_pivot", b, j.location)
print("j.location:", j.location)
print("b.joints.location:", b.joints["rock_pivot"].location)
j.connect_to(b.joints["rock_pivot"], angle=0.0)
print("basket bb after connect:", b.bounding_box())
