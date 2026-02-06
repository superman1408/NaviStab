# Module 1 : Hydrostatics

# Inputs Required:
#     > Length (L)
#     > Beam (B)
#     > Draft (T)
#     > Block Coefficient (Cb)
    
# Core Formula:
#             Displacement = L  * B * T * Cb * ρ

# where ρ = 1025 kg/m³ (sea water)


def calculate_displacement(L, B, T, Cb, rho = 1025):
    volume = L * B * T * Cb
    displacement = volume * rho
    return displacement/1000

