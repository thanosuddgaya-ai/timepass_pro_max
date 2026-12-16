"""Export 3D CAD deliverables (STEP, GLB, 3MF, STL, DXF) for Cradle & 3D Electronics."""

from pathlib import Path
from cad import model

from cradle_1ft_assembly import smart_cradle_1ft
from cut_acrylic import acrylic_cut_layout_1ft
from electronics_3d_board import electronics_circuit_3d

ROOT = Path(__file__).resolve().parent.parent

if __name__ == "__main__":
    cradle = smart_cradle_1ft()
    circuit = electronics_circuit_3d()
    model.export(
        cradle,
        ROOT / "STEP/smart_cradle_1ft.step",
        ROOT / "GLB/smart_cradle_1ft.glb",
        ROOT / "3MF/smart_cradle_1ft.3mf",
        ROOT / "STL/smart_cradle_1ft.stl",
    )
    model.export(
        circuit,
        ROOT / "STEP/esp32_circuit_3d.step",
        ROOT / "GLB/esp32_circuit_3d.glb",
        ROOT / "STL/esp32_circuit_3d.stl",
    )
    model.export(
        acrylic_cut_layout_1ft(),
        ROOT / "DXF/acrylic_cut_1ft.dxf",
    )
