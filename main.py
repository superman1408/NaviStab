from models.ship import Ship


if __name__ == "__main__":

    # Create ship object
    ship = Ship(L=120, B=20, T=8, Cb=0.65)

    speed = 15  # knots

    displacement = ship.displacement()
    total_resistance = ship.total_resistance(speed)
    Pe, Pd = ship.power_required(speed)

    print(f"Displacement: {displacement:.2f} tonnes")
    print(f"Total Resistance: {total_resistance/1000:.2f} kN")
    print(f"Effective Power: {Pe/1e6:.2f} MW")
    print(f"Delivered Power: {Pd/1e6:.2f} MW")