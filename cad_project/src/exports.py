"""Standing CAD deliverables exporter for Smart Cradle Concept 4."""

from pathlib import Path
from cad import model

from cradle_assembly import smart_cradle
from cut_profiles import plywood_cut_layout

ROOT = Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    cradle = smart_cradle()
    model.export(
        cradle,
        ROOT / "STEP/smart_cradle_c4.step",
        ROOT / "GLB/smart_cradle_c4.glb",
        ROOT / "3MF/smart_cradle_c4.3mf",
        ROOT / "STL/smart_cradle_c4.stl",
    )
    model.export(
        plywood_cut_layout(),
        ROOT / "DXF/smart_cradle_plywood_cut.dxf",
    )
