def calculate_effective_power(Rt, V):
    return Rt * V  # Watts


def calculate_delivered_power(Pe, efficiency=0.7):
    return Pe / efficiency