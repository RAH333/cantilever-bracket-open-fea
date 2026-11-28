"""Example 1: Cantilever Bracket Bending & Analytical Sanity Check."""
from parameters import GEOMETRY, MATERIALS, ACTIVE_MATERIAL


def analytical_cantilever_check(load_n: float = 1200.0):
    mat = MATERIALS[ACTIVE_MATERIAL]
    L = GEOMETRY["length_x_mm"]
    b = GEOMETRY["width_y_mm"]
    h = GEOMETRY["thickness_z_mm"]

    moment_of_inertia = (b * (h ** 3)) / 12.0
    tip_deflection_mm = (load_n * (L ** 3)) / (3.0 * mat["elastic_modulus_mpa"] * moment_of_inertia)
    root_bending_stress_mpa = (6.0 * load_n * L) / (b * (h ** 2))

    print(f"[Example 1 - Cantilever Check] Analytical Tip Deflection: {tip_deflection_mm:.4f} mm")
    print(f"[Example 1 - Cantilever Check] Nominal Root Stress: {root_bending_stress_mpa:.2f} MPa")


if __name__ == "__main__":
    analytical_cantilever_check()
  
