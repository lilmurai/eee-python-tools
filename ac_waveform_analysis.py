import math

def analyze_sine_wave(v_peak: float, frequency_hz: float, time_s: float) -> dict:
    omega = 2 * math.pi * frequency_hz
    v_rms = v_peak / math.sqrt(2)
    v_avg = (2 * v_peak) / math.pi
    v_inst = v_peak * math.sin(omega * time_s)
    return {
        "frequency_hz": frequency_hz,
        "angular_velocity_rad_s": round(omega, 4),
        "v_peak_to_peak_v": round(2 * v_peak, 4),
        "v_rms_v": round(v_rms, 4),
        "v_rectified_avg_v": round(v_avg, 4),
        "instantaneous_v_at_t": round(v_inst, 4),
    }

if __name__ == "__main__":
    # Standard 240V RMS Kenyan mains has ~339.4V peak at 50Hz
    metrics = analyze_sine_wave(v_peak=339.41, frequency_hz=50.0, time_s=0.0025)
    for k, v in metrics.items():
        print(f"{k}: {v}")
