# Engineering Equations Documentation

## Solar Direct Drive WorkStation - Mathematical Foundation

This document provides complete mathematical documentation for all engineering calculations in the SDDW platform.

---

## 1. Solar Photovoltaic Power

### Instantaneous PV Power Output

**Equation:**
```
P_PV = P_array × (G / G_STC) × η_derate
```

**Variables:**
- `P_PV`: Instantaneous PV power output [W]
- `P_array`: Array nameplate power at STC [W]
- `G`: Solar irradiance [W/m²]
- `G_STC`: Standard Test Conditions irradiance = 1000 [W/m²]
- `η_derate`: System derating factor [dimensionless, 0-1]

**Assumptions:**
- Linear power response to irradiance (valid for most crystalline Si panels)
- Cell temperature effects neglected (simplified model)
- No shading or soiling beyond derating factor
- MPPT efficiency included in derating

**Typical Values:**
- `η_derate`: 0.85-0.90 (accounts for soiling, wiring, temperature, MPPT losses)

**Source:** NREL PVWatts methodology

---

### Daily Irradiance Profile

**Equation (Simplified Clear-Sky Model):**
```
G(t) = G_max × sin(π × t / t_day)  for sunrise ≤ t ≤ sunset
G(t) = 0                           otherwise
```

**Variables:**
- `G(t)`: Irradiance at time t [W/m²]
- `G_max`: Peak irradiance at solar noon [W/m²]
- `t`: Time of day [hours]
- `t_day`: Day length [hours]

**Peak Irradiance from Daily Total:**
```
G_max = (2 × H_daily × 1000) / (t_day × π / 2)
```
Where `H_daily` is daily irradiance [kWh/m²/day]

**Assumptions:**
- Clear sky conditions (no clouds)
- Sinusoidal profile (simplified)
- No atmospheric effects beyond scaling

**Source:** Simplified clear-sky model

---

## 2. Refrigeration & Cooling

### Cooling Capacity

**Equation:**
```
Q_cool = P_comp × COP
```

**Variables:**
- `Q_cool`: Cooling capacity [W]
- `P_comp`: Compressor electrical power [W]
- `COP`: Coefficient of Performance [dimensionless]

**Assumptions:**
- COP constant (independent of evaporator/condenser temperatures)
- Steady-state operation
- No part-load derating

**Typical Values:**
- `COP`: 1.5-2.5 for ice-making applications (evaporator at -5 to -10°C)
- `COP`: 3.0-4.0 for air conditioning (evaporator at 5-10°C)

**Source:** ASHRAE Handbook - Refrigeration

---

### COP from Rated Values

**Equation:**
```
COP = Q_rated / P_rated
```

**Variables:**
- `COP`: Coefficient of Performance
- `Q_rated`: Rated cooling capacity [W]
- `P_rated`: Rated electrical power [W]

---

## 3. Ice Production & Thermal Storage

### Ice Production Rate

**Equation:**
```
ṁ_ice = Q_cool / L_f
```

**Variables:**
- `ṁ_ice`: Ice production rate [kg/s]
- `Q_cool`: Cooling power [kW]
- `L_f`: Latent heat of fusion = 334 [kJ/kg]

**Unit Conversions:**
```
ṁ_ice [kg/h] = (Q_cool [W] / 1000) / 334 × 3600
```

**Assumptions:**
- Water already at 0°C (sensible cooling to 0°C occurs separately)
- No heat leak from ambient during freezing
- Complete phase change (no partial freezing)

**Source:** ASHRAE Handbook - Fundamentals

---

### Sensible Cooling to 0°C

**Equation:**
```
Q_sensible = m_water × c_p × (T_initial - T_freeze)
```

**Variables:**
- `Q_sensible`: Energy to cool water to freezing [kJ]
- `m_water`: Water mass [kg]
- `c_p`: Specific heat of water = 4.186 [kJ/kg°C]
- `T_initial`: Initial water temperature [°C]
- `T_freeze`: Freezing temperature = 0 [°C]

---

### Latent Thermal Energy Storage

**Equation:**
```
E_latent = m_ice × L_f
```

**Variables:**
- `E_latent`: Latent thermal energy stored [kJ]
- `m_ice`: Ice mass [kg]
- `L_f`: Latent heat of fusion = 334 [kJ/kg]

**Conversion to kWh:**
```
E_latent [kWh] = (m_ice × 334) / 3600
```

---

### Sensible Cooling from Ice

**Equation (if ice subcooled below 0°C):**
```
Q_sensible_ice = m_ice × c_p_ice × ΔT
```

**Variables:**
- `c_p_ice`: Specific heat of ice = 2.05 [kJ/kg°C]
- `ΔT`: Temperature rise of ice [°C]

---

## 4. Air Cooling Delivery

### Air Outlet Temperature (Effectiveness Method)

**Equation:**
```
T_out = T_amb - ε × (T_amb - T_ice)
```

**Variables:**
- `T_out`: Air outlet temperature [°C]
- `T_amb`: Ambient air temperature [°C]
- `T_ice`: Ice/water surface temperature ≈ 0 [°C]
- `ε`: Heat exchanger effectiveness [dimensionless, 0-1]

**Assumptions:**
- Balanced flow heat exchanger (C_min/C_max approaches 0 for air-water)
- Ice surface remains at 0°C (adequate ice mass)
- No duct heat gain between HX and outlet
- Uniform air distribution

**Typical Values:**
- `ε`: 0.5-0.8 for immersed coil heat exchangers

**Source:** Heat exchanger effectiveness-NTU method

---

### Delivered Cooling Power

**Equation:**
```
Q_delivered = ṁ_air × c_p_air × (T_amb - T_out)
```

**Variables:**
- `Q_delivered`: Cooling power delivered to space [W]
- `ṁ_air`: Air mass flow rate [kg/s]
- `c_p_air`: Specific heat of air = 1.005 [kJ/kg°C]
- `T_amb`: Ambient temperature [°C]
- `T_out`: Outlet temperature [°C]

**Mass Flow Rate from Volumetric Flow:**
```
ṁ_air = Q_vol × ρ_air
```
Where:
- `Q_vol`: Volumetric flow rate [m³/s]
- `ρ_air`: Air density = 1.2 [kg/m³] at standard conditions

**Unit Conversions:**
```
If Q_vol in [L/s]: ṁ_air = (Q_vol / 1000) × 1.2 [kg/s]
```

---

### Personal Cooling Requirement

**Typical Values:**
- Seated person, light activity: 50-100 W sensible cooling
- Moderate activity: 100-150 W
- High activity: 150-250 W

**Source:** ASHRAE Standard 55 - Thermal Comfort

---

## 5. Heat Exchanger Effectiveness

### Definition

**Equation:**
```
ε = (T_amb - T_out) / (T_amb - T_ice)
```

**Interpretation:**
- `ε = 0`: No heat transfer (outlet = ambient)
- `ε = 1`: Perfect heat transfer (outlet = ice temp)

---

### Factors Affecting Effectiveness

- Tube surface area
- Flow rate (higher flow → lower ε)
- Tube geometry (diameter, length, coil pitch)
- Ice-tube contact quality
- Flow pattern (counter-flow best)

---

## 6. System Energy Balance

### Daily Energy Production

**Equation:**
```
E_daily = ∫[0 to 24] P_PV(t) dt
```

**Discrete Sum (1-minute timesteps):**
```
E_daily [kWh] = Σ P_PV(i) [W] × (1 min / 60) / 1000
```

---

### Daily Ice Production

**Equation:**
```
m_ice_daily = (Q_cool × t_runtime) / L_f
```

**Variables:**
- `m_ice_daily`: Daily ice production [kg]
- `Q_cool`: Cooling power [kW]
- `t_runtime`: Compressor runtime [hours]
- `L_f`: Latent heat of fusion [kJ/kg]

---

### Freeze Fraction

**Equation:**
```
f_freeze = m_ice_daily / m_water_total
```

**Variables:**
- `f_freeze`: Fraction of tank frozen per day
- `m_ice_daily`: Ice produced [kg]
- `m_water_total`: Total water capacity [kg]

---

## 7. Material Properties

### Water & Ice

| Property | Symbol | Value | Units |
|----------|--------|-------|-------|
| Density (water) | ρ_water | 1000 | kg/m³ |
| Density (ice) | ρ_ice | 917 | kg/m³ |
| Specific Heat (water) | c_p,water | 4.186 | kJ/kg°C |
| Specific Heat (ice) | c_p,ice | 2.05 | kJ/kg°C |
| Latent Heat of Fusion | L_f | 334 | kJ/kg |
| Freezing Point | T_freeze | 0 | °C |

**Source:** ASHRAE Handbook - Fundamentals, Table 1 (Thermophysical Properties)

---

### Air (at 20°C, 1 atm)

| Property | Symbol | Value | Units |
|----------|--------|-------|-------|
| Density | ρ_air | 1.2 | kg/m³ |
| Specific Heat | c_p,air | 1.005 | kJ/kg°C |
| Thermal Conductivity | k_air | 0.026 | W/m·K |
| Kinematic Viscosity | ν | 1.5×10⁻⁵ | m²/s |

**Source:** Engineering Toolbox, ASHRAE Handbook

---

## 8. Validation Criteria

### Minimum Performance Thresholds

| Check | Criterion | Rationale |
|-------|-----------|-----------|
| Solar Compatibility | Runtime ≥ 4 hours/day | Minimum for meaningful ice production |
| Ice Production | ≥ 10 kg/day | Provides ~1 kWh thermal storage |
| Thermal Storage | ≥ 1.0 kWh | Sufficient for several hours cooling |
| Cooling Delivery | ΔT ≥ 5°C | Noticeable personal cooling |

---

## 9. Uncertainty & Confidence Levels

### High Confidence
- Water/ice thermophysical properties
- Solar irradiance models (clear sky)
- Energy balance calculations

### Medium Confidence
- PV derating factors (vary with installation)
- Heat exchanger effectiveness (design-dependent)
- Compressor COP (varies with operating conditions)

### Low Confidence
- Part-load performance factors
- Heat leak rates (insulation-dependent)
- Ice formation patterns in tank

**Recommendation:** Validate Medium and Low confidence parameters with prototype testing.

---

## 10. References

1. **ASHRAE Handbook - Refrigeration**, 2018
2. **ASHRAE Handbook - Fundamentals**, 2017
3. **NREL PVWatts Calculator**, https://pvwatts.nrel.gov/
4. **Engineering Toolbox**, https://www.engineeringtoolbox.com/
5. **CoolProp Thermophysical Properties**, http://www.coolprop.org/
6. **F.P. Incropera, D.P. DeWitt**, "Fundamentals of Heat and Mass Transfer", 6th Ed.
7. **ASHRAE Standard 55-2017**, Thermal Environmental Conditions for Human Occupancy

---

## Document Control

**Version:** 1.0  
**Date:** 2026-06-01  
**Author:** SEPT Engineering Team  
**Status:** Released  

This documentation forms the mathematical foundation for the Solar Direct Drive WorkStation simulation platform.
