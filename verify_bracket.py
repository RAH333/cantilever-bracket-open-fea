import cadquery as cq


def build_and_verify_bracket(
    length_x: float = 150.0,
    width_y: float = 120.0,
    height_z: float = 150.0,
    thickness: float = 8.0,
    fillet_r: float = 4.0,
    hole_dia: float = 10.5,
    bore_dia: float = 40.0,
    density_tonne_mm3: float = 7.85e-9,  # Steel (7850 kg/m^3)
    max_mass_kg: float = 1.60,
):
    """Builds a parametric L-bracket in CadQuery, exports part.step, and runs geometry checks."""

    # 1. Create vertical wall flange on XY-plane (z = 0) and horizontal shelf
    base = (
        cq.Workplane("XY")
        .box(length_x, width_y, thickness, centered=(True, True, False))
    )
    upright = (
        cq.Workplane("XY")
        .workplane(offset=thickness)
        .center(0, (width_y - thickness) / 2.0)
        .box(length_x, thickness, height_z - thickness, centered=(True, True, False))
    )

    bracket = base.union(upright)

    # 2. Add interior fillet radius along the inner corner
    bracket = bracket.edges("|X").edges(cq.selectors.NearestToPointSelector((0, (width_y / 2.0) - thickness, thickness))).fillet(fillet_r)

    # 3. Drill four mounting holes on the XY flange
    hole_points = [(-55.0, -35.0), (55.0, -35.0), (-55.0, 25.0), (55.0, 25.0)]
    bracket = (
        bracket.faces("<Z")
        .workplane()
        .pushPoints(hole_points)
        .hole(hole_dia)
    )

    # 4. Drill central motor pilot bore on the horizontal shelf
    bracket = (
        bracket.faces(">Z")
        .workplane()
        .center(0, (width_y - thickness) / 2.0)
        .hole(bore_dia)
    )

    # 5. Export CAD file as part.step
    cq.exporters.export(bracket, "part.step")

    # 6. Run automated engineering assertions
    solids = bracket.val().Solids()
    assert len(solids) == 1, f"Expected 1 solid body, found {len(solids)}"

    volume_mm3 = bracket.val().Volume()
    mass_kg = volume_mm3 * density_tonne_mm3 * 1000.0
    assert mass_kg <= max_mass_kg, f"Mass {mass_kg:.3f} kg exceeds limit {max_mass_kg} kg"

    print(f"PASS -> Valid Single Solid | Volume: {volume_mm3:.1f} mm^3 | Mass: {mass_kg:.3f} kg")
    print("Exported: part.step (Ready for Gmsh C3D10 meshing & CalculiX FEA)")


if __name__ == "__main__":
    build_and_verify_bracket()
  
