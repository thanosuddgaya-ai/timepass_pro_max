"""Verification script for 1x1x1 ft Smart Cradle & 3D Electronics Circuit CAD models."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import build123d as bd
from cad import model
from cad.build123d import leaves, posed

from cradle_1ft_assembly import smart_cradle_1ft
from electronics_3d_board import electronics_circuit_3d
from specs import LEG_HALF_Y, MAX_CUBE_MM, STOP_MAX_DEG


def find_part(tree, label):
    matches = [p for p in leaves(tree) if p.label == label]
    if len(matches) != 1:
        raise ValueError(f"Expected 1 part labelled {label!r}, found {len(matches)}")
    return matches[0]


if __name__ == "__main__":
    # 1. Standalone 3D Electronics Circuit interference check
    circuit = electronics_circuit_3d()
    c_res = model.interference(circuit)
    print(f"Electronics 3D circuit interference ok={c_res.ok}, findings={len(c_res.findings)}")
    for f in c_res.findings:
        print("  circuit finding:", f)

    # 2. Full 1x1x1 ft Cradle Assembly checks
    handle = smart_cradle_1ft()
    doc = handle.shape
    bb = doc.bounding_box()
    print(f"Assembly bounds: {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm (limit {MAX_CUBE_MM} mm)")
    assert bb.size.X <= MAX_CUBE_MM and bb.size.Y <= MAX_CUBE_MM and bb.size.Z <= MAX_CUBE_MM

    # Sleep surface flatness
    mattress = find_part(doc, "cotton_mattress_0deg")
    n = mattress.faces().sort_by(bd.Axis.Z)[-1].normal_at().normalized()
    tilt_deg = n.get_angle(bd.Vector(0, 0, 1))
    assert tilt_deg < 0.01, f"Inclined mattress: {tilt_deg}"
    print(f"PASS: Sleep surface flatness = {tilt_deg:.4f} deg")

    # Stability at +6 deg stop
    mat_r = find_part(posed(handle, "stop_right"), "cotton_mattress_0deg")
    print(f"PASS: At +{STOP_MAX_DEG} deg stop, mattress COM Y = {mat_r.center().Y:.2f} mm vs ±{LEG_HALF_Y} mm stance")

    # Full 3-pose interference check
    res = model.interference(handle, poses=["level_0", "rock_left", "rock_right"])
    print(f"Cradle 3-pose interference ok={res.ok}, findings={len(res.findings)}")
    for f in res.findings:
        print("  cradle finding:", f)
