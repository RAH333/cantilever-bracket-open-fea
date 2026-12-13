"""
Generates a parametric Aluminum 6061-T6 mounting bracket (120 mm × 60 mm × 15 mm) with mounting bolt holes and exports bracket.step.
"""
import cadquery as cq

"""
import sys, os;
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from parameters import GEOMETRY, PATHS
# then replace hardcoded numbers with
GEOMETRY["length_x_mm"], GEOMETRY["width_y_mm"], GEOMETRY["thickness_z_mm"], and PATHS["step_file"].
"""

def generate_bracket_step(output_filename: str = "bracket.step"):
    length_x = 120.0
    width_y = 60.0
    thickness_z = 15.0
    hole_dia = 8.5
    
    """
    length_x = GEOMETRY["length_x_mm"]
    width_y = GEOMETRY["width_y_mm"]
    thickness_z = GEOMETRY["thickness_z_mm"]
    hole_dia = 8.5
    # = PATHS["step_file"]
    """

    part = (
        cq.Workplane("XY")
        .box(length_x, width_y, thickness_z, centered=(False, True, False))
        .edges("|Z")
        .fillet(6.0)
    )
    # print(f"part = {part}")
    bolt_locations = [(15.0, -18.0), (15.0, 18.0)]
    part = (
        part.faces(">Z")
        .workplane()
        .pushPoints(bolt_locations)
        .hole(hole_dia)
    )
    # print(f"part = {part}")
    part = (
        part.faces(">Z")
        .workplane()
        .center(105.0, 0.0)
        .hole(10.0)
    )
    # print(f"part = {part}")
    assert len(part.val().Solids()) == 1, "Geometry error: multiple disconnected solids!"
    cq.exporters.export(part, output_filename)
    print(f"[Step 1 Complete] Exported valid 3D CAD geometry -> {output_filename}")


if __name__ == "__main__":
    generate_bracket_step()
