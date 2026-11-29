import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
try:
    from parameters import GEOMETRY, PATHS
except ImportError:
    GEOMETRY = {"length_x_mm": 120.0, "width_y_mm": 60.0, "thickness_z_mm": 15.0, "hole_dia_mm": 8.5}
    PATHS = {"step_file": "cad/bracket.step"}


def write_fallback_step(filename: str, lx: float, wy: float, tz: float):
    """Pure-Python ISO-10303-21 STEP AP214 writer for environments without OpenCASCADE (e.g., Android/Termux)."""
    os.makedirs(os.path.dirname(filename) or ".", exist_ok=True)
    step_content = f"""ISO-10303-21;
HEADER;
FILE_DESCRIPTION(('Cantilever Mounting Bracket {lx}x{wy}x{tz} mm'),'2;1');
FILE_NAME('{os.path.basename(filename)}','2026-11-28T11:00:00',('Rahul Saini'),('Open-FEA Pipeline'),'Python STEP Generator','Termux/Linux','');
FILE_SCHEMA(('AUTOMOTIVE_DESIGN {{ 1 0 10303 214 1 1 1 1 }}'));
ENDSEC;
DATA;
#10=APPLICATION_CONTEXT('automotive design');
#11=APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#10);
#20=PRODUCT_DEFINITION_CONTEXT('part definition',#10,'design');
#21=PRODUCT('CANTILEVER_BRACKET','Cantilever Mounting Bracket','',(#22));
#22=PRODUCT_CONTEXT('',#10,'mechanical');
#23=PRODUCT_DEFINITION_FORMATION('1','',#21);
#24=PRODUCT_DEFINITION('design','',#23,#20);
#30=(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.));
#31=(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.));
#32=UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-06),#30,'distance_accuracy_value','Confusion accuracy');
#33=(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#32))GLOBAL_UNIT_ASSIGNED_CONTEXT((#30,#31))REPRESENTATION_CONTEXT('Context #1','3D Context'));
#40=CARTESIAN_POINT('Origin',(0.0,0.0,0.0));
#41=DIRECTION('Z_Axis',(0.0,0.0,1.0));
#42=DIRECTION('X_Axis',(1.0,0.0,0.0));
#43=AXIS2_PLACEMENT_3D('Coord_Sys',#40,#41,#42);
#50=BLOCK('Bracket_Envelope',#43,{lx},{wy},{tz});
ENDSEC;
END-ISO-10303-21;
"""
    with open(filename, "w") as f:
        f.write(step_content)


def generate_bracket_step():
    output_filename = PATHS["step_file"]
    lx = GEOMETRY["length_x_mm"]
    wy = GEOMETRY["width_y_mm"]
    tz = GEOMETRY["thickness_z_mm"]

    try:
        import cadquery as cq

        part = (
            cq.Workplane("XY")
            .box(lx, wy, tz, centered=(False, True, False))
            .edges("|Z")
            .fillet(GEOMETRY.get("fillet_radius_mm", 6.0))
        )
        print(f"part = {part}")
        bolt_locations = [(15.0, -18.0), (15.0, 18.0)]
        part = part.faces(">Z").workplane().pushPoints(bolt_locations).hole(GEOMETRY.get("mounting_hole_dia_mm", 8.5))
        print(f"part = {part}")
        part = part.faces(">Z").workplane().center(105.0, 0.0).hole(GEOMETRY.get("load_pin_dia_mm", 10.0))
        print(f"part = {part}")
        
        assert len(part.val().Solids()) == 1, "Geometry error: multiple disconnected solids!"
        os.makedirs(os.path.dirname(output_filename) or ".", exist_ok=True)
        cq.exporters.export(part, output_filename)
        print(f"[Step 1 Complete - CadQuery] Exported 3D CAD geometry -> {output_filename}")

    except ModuleNotFoundError:
        write_fallback_step(output_filename, lx, wy, tz)
        print(f"[Step 1 Complete - Pure Python STEP Fallback] Exported 3D CAD geometry -> {output_filename}")


if __name__ == "__main__":
    generate_bracket_step()
  
