import math

def calculate_froude_number(V, L):
    g = 9.81
    return V / math.sqrt(g * L)


def calculate_wave_resistance(L, displacement_volume, V, rho=1025):
    g = 9.81
    Fn = calculate_froude_number(V, L)

    Cw = 0.004 * math.exp(20 * (Fn - 0.25))

    Rw = Cw * rho * g * displacement_volume
    return Rw  # Newtons