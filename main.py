from core.hydrostatics import calculate_displacement
from core.resistance import calculate_frictional_resistance, calculate_total_resistance
from core.power import calculate_effective_power, calculate_delivered_power
from core.wave import calculate_wave_resistance # pyright: ignore[reportAttributeAccessIssue]

if __name__ == "__main__":
    L = 120
    B = 20
    T = 8
    Cb = 0.65
    speed_knots = 15

    V = speed_knots * 0.51444

    disp_tonnes = calculate_displacement(L, B, T, Cb)
    displacement_volume = (disp_tonnes * 1000) / 1025

    Rf = calculate_frictional_resistance(L, B, T, Cb, V)
    Rw = calculate_wave_resistance(L, displacement_volume, V)
    Rt = calculate_total_resistance(Rf, Rw)

    Pe = calculate_effective_power(Rt, V)
    Pd = calculate_delivered_power(Pe)

    print(f"Displacement: {disp_tonnes:.2f} tonnes")
    print(f"Total Resistance: {Rt/1000:.2f} kN")
    print(f"Effective Power: {Pe/1e6:.2f} MW")
    print(f"Delivered Power: {Pd/1e6:.2f} MW")
    print(Rw)