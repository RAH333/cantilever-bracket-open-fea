"""
Reads the CAD volume from bracket.step and parses 03_analysis.dat to verify that mass,
peak Von Mises stress, and maximum vertical tip deflection pass all engineering thresholds.
"""
import os
import cadquery as cq

"""
from parameters Import MATERIALS, ACTIVE_MATERIAL, VERIFICATION_LIMITS, PATHS
# so changing ACTIVE_MATERIAL from "AL6061_T6" to "AISI_1045_STEEL" in parameters.py
# automatically updates the mass and safety factor calculations.
"""


def verify_fea_pipeline(
    step_file: str = "bracket.step",
    dat_file: str = "03_analysis.dat",
    density_tonne_mm3: float = 2.70e-9,
    yield_strength_mpa: float = 276.0,
    min_safety_factor: float = 1.5,
    max_mass_kg: float = 0.35,
    max_deflection_mm: float = 1.20,
):
    shape = cq.importers.importStep(step_file)
    volume_mm3 = shape.val().Volume()
    mass_kg = volume_mm3 * density_tonne_mm3 * 1000.0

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
        print(f"Note: {dat_file} not found yet. Run 'ccx 03_analysis' first.")
        return

    safety_factor = yield_strength_mpa / max_von_mises if max_von_mises > 0 else float("inf")

    checks = {
        "mass_limit_pass": mass_kg <= max_mass_kg,
        "safety_factor_pass": safety_factor >= min_safety_factor,
        "deflection_limit_pass": max_disp_z <= max_deflection_mm,
    }

    status = "PASS" if all(checks.values()) else "FAIL"
    print(f"=== AUTOMATED FEA VERIFICATION REPORT: {status} ===")
    print(f"Mass: {mass_kg:.3f} kg (Limit <= {max_mass_kg} kg)")
    print(f"Max Deflection |Uz|: {max_disp_z:.4f} mm (Limit <= {max_deflection_mm} mm)")
    print(f"Peak Von Mises Stress: {max_von_mises:.2f} MPa | Safety Factor: {safety_factor:.2f}")
    print("Checks:", checks)


if __name__ == "__main__":
    verify_fea_pipeline()
