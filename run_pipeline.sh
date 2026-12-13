pip3 install cadquery
pip3 install -r requirements.txt
#!/usr/bin/env bash
set -e

echo "=== Step 1: Generating Parametric STEP Geometry (CadQuery) ==="
python3 cad/01_build_cad_for_android.py
python3 cad/01_build_cad.py

echo "=== Step 2: Generating Quadratic C3D10 Mesh (Gmsh) ==="
gmsh mesh/02_mesh_part.geo -3 -order 2 -o mesh/bracket.msh
gmsh mesh/02_mesh_part.geo -3 -order 2 -format inp -o mesh/mesh.inp

echo "=== Step 3: Running Static Structural FEA (CalculiX) ==="
ccx fea/03_analysis

echo "=== Step 4: Running Automated Engineering Verification Rubric ==="
python3 verification/04_verify_results_android.py
python3 verification/04_verify_results.py
