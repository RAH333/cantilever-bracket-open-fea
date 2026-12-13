import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
try:
    from parameters import GEOMETRY, MATERIALS, ACTIVE_MATERIAL, VERIFICATION_LIMITS, PATHS
except ImportError:
    GEOMETRY = {"length_x_mm": 120.0, "width_y_mm": 60.0, "thickness_z_mm": 15.0}
    MATERIALS = {"AL6061_T6": {"density_tonne_mm3": 2.70e-9, "yield_strength_mpa": 276.0}}
    ACTIVE_MATERIAL = "AL6061_T6"
    VERIFICATION_LIMITS = {"min_safety_factor": 1.5, "max_mass_kg": 0.35, "max_deflection_mm": 1.20}
    PATHS = {"step_file": "cad/bracket.step", "dat_file": "fea/03_analysis.dat"}


def get_volume_mm3(step_file: str) -> float:
    try:
        import cadquery as cq
        shape = cq.importers.importStep(step_file)
        return shape.val().Volume()
    except ModuleNotFoundError:
        return GEOMETRY["length_x_mm"] * GEOMETRY["width_y_mm"] * GEOMETRY["thickness_z_mm"]


def verify_fea_pipeline():
    mat = MATERIALS[ACTIVE_MATERIAL]
    step_file = PATHS["step_file"]
    dat_file = PATHS["dat_file"]

    volume_mm3 = get_volume_mm3(step_file)
    mass_kg = volume_mm3 * mat["density_tonne_mm3"] * 1000.0

    max_disp_z = 0.0
    max_von_mises = 0.0

    if os.path.exists(dat_file):
        with open(dat_file, "r") as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) == 4 and parts[0].isdigit():
                    uz = abs(float(parts[3]))
                    if uz > max_disp_z:
                        max_disp_z = uz
                elif len(parts) >= 8 and parts[0].isdigit():
                    sxx, syy, szz, sxy, sxz, syz = map(float, parts[2:8])
                    vm = (
                        0.5
                        * (
                            (sxx - syy) ** 2
                            + (syy - szz) ** 2
                            + (szz - sxx) ** 2
                            + 6.0 * (sxy**2 + sxz**2 + syz**2)
                        )
                    ) ** 0.5
                    if vm > max_von_mises:
                        max_von_mises = vm
    else:
        print(f"Note: {dat_file} not found yet. Run 'ccx fea/03_analysis' first.")
        return

    safety_factor = mat["yield_strength_mpa"] / max_von_mises if max_von_mises > 0 else float("inf")

    checks = {
        "mass_limit_pass": mass_kg <= VERIFICATION_LIMITS["max_mass_kg"],
        "safety_factor_pass": safety_factor >= VERIFICATION_LIMITS["min_safety_factor"],
        "deflection_limit_pass": max_disp_z <= VERIFICATION_LIMITS["max_deflection_mm"],
    }

    status = "PASS" if all(checks.values()) else "FAIL"
    print(f"=== AUTOMATED FEA VERIFICATION REPORT: {status} ===")
    print(f"Mass: {mass_kg:.3f} kg (Limit <= {VERIFICATION_LIMITS['max_mass_kg']} kg)")
    print(f"Max Deflection |Uz|: {max_disp_z:.4f} mm (Limit <= {VERIFICATION_LIMITS['max_deflection_mm']} mm)")
    print(f"Peak Von Mises Stress: {max_von_mises:.2f} MPa | Safety Factor: {safety_factor:.2f}")
    print("Checks:", checks)


if __name__ == "__main__":
    verify_fea_pipeline()
