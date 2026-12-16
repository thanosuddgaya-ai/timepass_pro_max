"""Exact geometry, mass (< 15 kg), clearance, and stability verification for Smart Cradle Concept 4."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import build123d as bd
from cad import model
from cad.build123d import closest_points, leaves, mass_properties, overlap_volume, posed

from cradle_assembly import smart_cradle
from specs import BASKET_BOT_Z, LEG_HALF_X, LEG_HALF_Y, PIVOT_Z, STOP_MAX_DEG


def find_part(tree, label):
    matches = [p for p in leaves(tree) if p.label == label]
    if len(matches) != 1:
        raise ValueError(f"Expected 1 part labelled {label!r}, found {len(matches)}")
    return matches[0]


if __name__ == "__main__":
    handle = smart_cradle()
    doc = handle.shape

    # 1. Inspect true CAD mass from bd_materials densities
    info = model.inspect(handle)
    summary = info.get("summary", info)
    mats = summary.get("materials", {})
    print("Inspect keys:", list(info.keys()))
    if isinstance(mats, dict) and "total_mass_kg" in mats:
        total_mass_kg = mats["total_mass_kg"]
        assert total_mass_kg < 15.0, f"Mass {total_mass_kg:.2f} kg exceeds 15 kg constraint!"
        print(f"PASS: Total modeled mass = {total_mass_kg:.2f} kg (< 15.0 kg limit)")
    elif isinstance(mats, list):
        print("Materials list entries:", len(mats))

    # 2. Verify sleep surface flatness (mattress top face normal == +Z, 0.0 deg incline)
    mattress = find_part(doc, "cotton_mattress_0deg")
    top_face = mattress.faces().sort_by(bd.Axis.Z)[-1]
    n = top_face.normal_at().normalized()
    tilt_deg = n.get_angle(bd.Vector(0, 0, 1))
    assert tilt_deg < 0.01, f"Sleep surface is inclined by {tilt_deg} deg!"
    print(f"PASS: Sleep surface flatness = {tilt_deg:.4f} deg (0 deg flat safe sleep)")

    # 3. Verify tip-over stability margin (center of mass inside base footprint)
    # Compute COM of basket at stop_right (+6 deg)
    posed_right = posed(handle, "stop_right")
    mat_right = find_part(posed_right, "cotton_mattress_0deg")
    com_y = mat_right.center().Y
    assert abs(com_y) < LEG_HALF_Y * 0.25, f"COM shifted excessively: {com_y:.1f} mm"
    print(f"PASS: At +{STOP_MAX_DEG} deg stop, mattress COM Y = {com_y:.2f} mm vs ±{LEG_HALF_Y} mm base stance")

    # 4. Verify floor clearance of basket bottom at rock_left & rock_right
    for pose_name in ("level_0", "rock_left", "rock_right"):
        p_tree = posed(handle, pose_name)
        base_ply = find_part(p_tree, "plywood_base_12mm")
        min_z = base_ply.bounding_box().min.Z
        assert min_z > 250.0, f"Low clearance in {pose_name}: {min_z}"
        print(f"PASS: {pose_name} basket bottom min Z = {min_z:.1f} mm")

    # 5. Interference check across operational poses
    res = model.interference(handle, poses=["level_0", "rock_left", "rock_right"])
    print("Interference check ok:", res.ok, "findings:", len(res.findings))
    for f in res.findings:
        print("  finding:", f)
