from core.hydrostatics import calculate_displacement
from core.resistance import calculate_frictional_resistance, calculate_total_resistance
from core.wave import calculate_wave_resistance
from core.power import calculate_effective_power, calculate_delivered_power


class Ship:

    def __init__(self, L, B, T, Cb, rho=1025):
        self.L = L
        self.B = B
        self.T = T
        self.Cb = Cb
        self.rho = rho

    def displacement(self):
        return calculate_displacement(self.L, self.B, self.T, self.Cb, self.rho)

    def displacement_volume(self):
        # Convert tonnes back to m³
        disp_tonnes = self.displacement()
        return (disp_tonnes * 1000) / self.rho

    def total_resistance(self, speed_knots, form_factor=0.2):
        V = speed_knots * 0.51444

        Rf = calculate_frictional_resistance(self.L, self.B, self.T, self.Cb, V)
        Rw = calculate_wave_resistance(self.L, self.displacement_volume(), V)

        return calculate_total_resistance(Rf, Rw, form_factor)

    def power_required(self, speed_knots, efficiency=0.7):
        V = speed_knots * 0.51444
        Rt = self.total_resistance(speed_knots)

        Pe = calculate_effective_power(Rt, V)
        Pd = calculate_delivered_power(Pe, efficiency)

        return Pe, Pd