import numpy as np

def calculate_pv_power(irradiance_w_m2: float, array_power_w: float, derating: float) -> float:
    G_STC = 1000.0
    return array_power_w * (irradiance_w_m2 / G_STC) * derating

def calculate_cooling_capacity(compressor_power_w: float, cop: float) -> float:
    return cop * compressor_power_w

def calculate_ice_production_rate(cooling_w: float) -> float:
    L_fusion = 334.0  # kJ/kg
    return (cooling_w / 1000.0) / L_fusion * 3600.0  # kg/h

def calculate_air_outlet_temp(ambient_c: float, effectiveness: float) -> float:
    ice_temp = 0.0
    delta_t_max = ambient_c - ice_temp
    delta_t_actual = effectiveness * delta_t_max
    return ambient_c - delta_t_actual

def generate_irradiance_profile(daily_kwh_m2: float, hours: int = 24) -> np.ndarray:
    profile = np.zeros(hours)
    for h in range(6, 18):
        profile[h] = 1000.0 * np.sin(np.pi * (h - 6) / 12.0)
    integral = np.sum(profile) / 1000.0
    if integral > 0:
        profile *= daily_kwh_m2 / integral
    return profile
