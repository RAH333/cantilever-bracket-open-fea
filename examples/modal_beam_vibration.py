"""Example 3: Generates a CalculiX *FREQUENCY Modal Analysis Deck."""


def generate_modal_inp(filename: str = "modal_analysis.inp", num_modes: int = 5):
    deck = f"""** CalculiX Modal Frequency Analysis Deck
*INCLUDE, INPUT=../mesh/mesh.inp

*MATERIAL, NAME=AL6061_T6
*ELASTIC
69000.0, 0.33
*DENSITY
2.70e-9

*SOLID SECTION, ELSET=BRACKET_BODY, MATERIAL=AL6061_T6

*STEP
*FREQUENCY
{num_modes}
*BOUNDARY
FIXED_WALL, 1, 3, 0.0
*NODE FILE
U
*END STEP
"""
    with open(filename, "w") as f:
        f.write(deck)
    print(f"[Example 3 - Modal Frequency] Generated CalculiX deck -> {filename}")


if __name__ == "__main__":
    generate_modal_inp()
  
