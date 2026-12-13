"""Example 2: Uniaxial Tension Plate with Central Hole (Kt ≈ 3.0 Benchmark)."""
import cadquery as cq


def build_plate_with_hole(width_mm: float = 100.0, length_mm: float = 200.0, hole_dia_mm: float = 10.0, thickness_mm: float = 5.0):
    plate = (
        cq.Workplane("XY")
        .box(length_mm, width_mm, thickness_mm)
        .faces(">Z")
        .workplane()
        .hole(hole_dia_mm)
    )
    assert len(plate.val().Solids()) == 1
    cq.exporters.export(plate, "plate_with_hole.step")

    # Theoretical stress concentration factor for d/W = 0.1
    ratio = hole_dia_mm / width_mm
    kt = 3.0 - 3.13 * ratio + 3.66 * (ratio ** 2) - 1.53 * (ratio ** 3)
    print(f"[Example 2 - Plate With Hole] Exported plate_with_hole.step | Theoretical Kt: {kt:.3f}")


if __name__ == "__main__":
    build_plate_with_hole()
  
