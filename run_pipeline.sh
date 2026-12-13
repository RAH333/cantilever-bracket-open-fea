pip3 install cadquery
pip3 install -r requirements.txt
#!/usr/bin/env bash
set -e

echo "=== Step 1: Generating Parametric STEP Geometry (CadQuery) ==="
python3 cad/build_cad_for_android.py
python3 cad/build_cad.py

echo "=== Step 2: Generating Quadratic C3D10 Mesh (Gmsh) ==="
gmsh mesh/mesh_part.geo -3 -order 2 -o mesh/bracket.msh
gmsh mesh/mesh_part.geo -3 -order 2 -format inp -o mesh/mesh.inp

echo "=== Step 3: Running Static Structural FEA (CalculiX) ==="
ccx fea/analysis

echo "=== Step 4: Running Automated Engineering Verification Rubric ==="
python3 verification/verify_results_android.py
python3 verification/verify_results.py
