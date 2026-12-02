def voltage_divider(v_in: float, r1: float, r2: float) -> dict:
    if r1 <= 0 or r2 <= 0:
        raise ValueError("Resistor values must be positive.")
    total_r = r1 + r2
    current = v_in / total_r
    v_out = v_in * (r2 / total_r)
    power_r1 = (current ** 2) * r1
    power_r2 = (current ** 2) * r2
    return {
        "total_resistance_ohms": round(total_r, 4),
        "circuit_current_amps": round(current, 6),
        "v_out_volts": round(v_out, 4),
        "power_r1_watts": round(power_r1, 4),
        "power_r2_watts": round(power_r2, 4),
    }

if __name__ == "__main__":
    result = voltage_divider(v_in=12.0, r1=1000.0, r2=2200.0)
    for key, value in result.items():
        print(f"{key}: {value}")
  
