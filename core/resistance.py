# Total Resistance ( R_T ) ≈ Frictional Resistance ( R_F )
# resistance prediction using the ITTC 1957 friction formula

# For Phase 1 we implement:

# C_F = {0.075}\{(log_{10}* Re - 2)**2} "Frictional Coefficient"

# R_F = (1\2) * rho *V**2 * S * C_F

# Where:

# * Re = (V * L) \ nu
# * nu = 1.19 * 10**-6 m²/s (kinematic viscosity seawater)
# * S = Wetted surface area
# * rho = 1025 kg/m³
# * V = ship speed (m/s)

# ---


import math


def calculate_total_resistance(Rf, Rw, form_factor=0.2):
    return (1 + form_factor) * Rf + Rw

def calculate_reynolds_number(V, L, nu=1.19e-6):
    return (V * L) / nu


def calculate_friction_coefficient(Re):
    return 0.075 / ((math.log10(Re) - 2) ** 2)


def estimate_wetted_surface(L, B, T, Cb):
    """
    Simple empirical wetted surface estimation
    """
    return L * (2 * T + B) * (0.453 + 0.442 * Cb)


def calculate_frictional_resistance(L, B, T, Cb, V, rho=1025):
    S = estimate_wetted_surface(L, B, T, Cb)
    Re = calculate_reynolds_number(V, L)
    Cf = calculate_friction_coefficient(Re)

    Rf = 0.5 * rho * V**2 * S * Cf
    return Rf  # Newtons