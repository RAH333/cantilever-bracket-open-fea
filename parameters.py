"""
anyone can customize dimensions, material constants, and pass/fail thresholds in one place:
"""
# parameters.py — Centralized Engineering & Verification Configuration

GEOMETRY = {
    "length_x_mm": 120.0,
    "width_y_mm": 60.0,
    "thickness_z_mm": 15.0,
    "fillet_radius_mm": 6.0,
    "mounting_hole_dia_mm": 8.5,
    "load_pin_dia_mm": 10.0,
}

# Consistent FEA Units: N, mm, MPa, tonne/mm^3
MATERIALS = {
    "AL6061_T6": {
        "elastic_modulus_mpa": 69000.0,
        "poisson_ratio": 0.33,
        "density_tonne_mm3": 2.70e-9,
        "yield_strength_mpa": 276.0,
    },
    "AISI_1045_STEEL": {
        "elastic_modulus_mpa": 205000.0,
        "poisson_ratio": 0.29,
        "density_tonne_mm3": 7.85e-9,
        "yield_strength_mpa": 530.0,
    },
}

ACTIVE_MATERIAL = "AL6061_T6"

VERIFICATION_LIMITS = {
    "min_safety_factor": 1.5,
    "max_mass_kg": 0.35,
    "max_deflection_mm": 1.20,
}

PATHS = {
    "step_file": "cad/bracket.step",
    "msh_file": "mesh/bracket.msh",
    "mesh_inp": "mesh/mesh.inp",
    "dat_file": "fea/03_analysis.dat",
}
