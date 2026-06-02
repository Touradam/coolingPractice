# Solar Direct Drive WorkStation (SDDW)

## Engineering Digital Twin & Prototype Validation Platform

A professional engineering simulation platform for designing, validating, and sizing a Solar Direct Drive Ice Cooling System before physical prototyping.

## Installation & Usage

```bash
cd simulation-dashboard
pip install -r requirements.txt
streamlit run app/main.py
```

Open http://localhost:8501 in your browser.

## Key Features

### Engineering Transparency Framework

Every calculation is fully traceable and reproducible:
- **Inputs**: All input parameters clearly displayed
- **Assumptions**: Every simplifying assumption documented with confidence levels
- **Formulas**: LaTeX equations showing physics-based models
- **Substitution**: Actual values substituted into equations
- **Results**: Final calculated values with units
- **Interpretation**: Engineering context and meaning

### Engineering Mode Toggle

Toggle between two display modes:

**Basic Mode**: Final results, graphs, and recommendations for quick insights

**Engineering Mode**: Complete calculation transparency including:
- Detailed equation derivations
- Intermediate calculation steps
- Unit conversions
- Assumption documentation
- Engineering notes and interpretations

### 10 Interactive Pages

1. **System Definition**
   - Solar PV array configuration (panels, power, voltage, series/parallel)
   - DC compressor specifications (power, voltage, cooling capacity, COP)
   - Ice thermal storage (tank volume, initial temperature)
   - Air cooling delivery (flow rate, target temperature, HX effectiveness)
   - Environmental conditions (ambient temperature, solar irradiance)

2. **Solar Model**
   - Daily irradiance profile generation
   - PV power output calculations with derating
   - Compressor operating window analysis
   - Runtime hours and daily energy production
   - Power matching validation

3. **Refrigeration & Ice Production**
   - Cooling capacity from compressor power and COP
   - Ice production rate (kg/hour)
   - Daily ice production estimates
   - Freeze fraction analysis
   - Thermal storage sizing

4. **Ice Thermal Battery**
   - Latent heat storage calculations (334 kJ/kg)
   - Sensible cooling contributions
   - Total thermal energy storage (kWh)
   - State of charge (SOC) visualization
   - Discharge curves and cooling duration

5. **Air Cooling Delivery**
   - Heat exchanger effectiveness modeling
   - Air outlet temperature calculation
   - Temperature drop analysis
   - Delivered cooling power (W)
   - Personal cooling comfort assessment

6. **Daily Simulation**
   - Minute-by-minute dynamic simulation (1440 time steps)
   - Solar power and compressor operation
   - Ice mass buildup and melting
   - Cooling power delivery tracking
   - Air outlet temperature profiles
   - Interactive multi-plot visualization

7. **Component Sizing Assistant**
   - Preliminary Bill of Materials (BOM)
   - Component specifications and recommendations
   - Sizing rationale for solar, compressor, tank, pump, heat exchanger
   - Trade-off analysis
   - PDF export capability (planned)

8. **Validation Dashboard**
   - Four critical validation checks:
     - ⚡ Solar Compatibility (runtime hours)
     - 🧊 Ice Production (daily capacity)
     - 🔋 Thermal Storage (energy capacity)
     - 💨 Cooling Delivery (temperature reduction)
   - Overall feasibility rating:
     - READY FOR PROTOTYPE
     - PROMISING
     - POSSIBLE
     - NOT FEASIBLE
   - Detailed engineering reasoning for each check

9. **Engineering Notebook**
   - Calculation audit trail
   - Complete equations library
   - Design notes and observations
   - Timestamped calculation log
   - Full documentation of all analysis runs

10. **Assumptions Center**
    - Complete catalog of all model assumptions
    - Parameter values with sources
    - Confidence levels (High/Medium/Low)
    - Prototype validation checklist
    - Transparency for engineering reviews

## Engineering Models & Equations

### Solar PV Power
```
P_PV = P_array × (G / G_STC) × η_derate
```
Where G_STC = 1000 W/m², η_derate accounts for soiling, wiring, temperature effects

### Refrigeration Cooling Capacity
```
Q_cool = P_comp × COP
```
Coefficient of Performance (COP) typically 1.5-3.0 for ice-making applications

### Ice Production Rate
```
ṁ_ice = Q_cool / L_f
```
Latent heat of fusion L_f = 334 kJ/kg (water)

### Thermal Energy Storage
```
E_storage = m_ice × L_f
```
Plus sensible cooling contributions from temperature change

### Air Heat Exchanger
```
T_out = T_amb - ε × (T_amb - T_ice)
```
Effectiveness-based model, ε typically 0.5-0.8 for this application

### Delivered Cooling Power
```
Q_delivered = ṁ_air × c_p × ΔT
```
Air specific heat c_p = 1.005 kJ/kg°C

## Configuration Ranges

All parameters are fully adjustable:
- **Solar**: 50-1000W panels, 1-20 series, 1-10 parallel
- **Compressor**: 50-5000W, 12-400V DC, COP 1.5-6.0
- **Storage**: 0.05-5.0 m³ tank capacity
- **Air Delivery**: 1-200 L/s flow rate
- **Environment**: -10 to 50°C ambient, 2-10 kWh/m²/day solar

## Software Architecture

```
simulation-dashboard/
├── app/
│   ├── models/
│   │   └── models.py          # Pydantic models: SystemConfig, SolarConfig, etc.
│   ├── calculators/
│   │   └── physics.py         # First-principles engineering calculations
│   └── main.py                # Streamlit application (10 pages)
├── pyproject.toml             # Project metadata and dependencies
├── requirements.txt           # Pinned runtime dependencies
└── README.md                  # This file
```

### Code Quality Standards
- **Clean Architecture**: Separation of concerns (UI, models, calculations)
- **SOLID Principles**: Single responsibility, modularity
- **Type Hints**: Full type annotations throughout
- **Pydantic Models**: Data validation and settings management
- **Modular Design**: Reusable, testable calculation functions
- **Documentation**: Every equation documented with sources

## Workflow

1. **Define System** → Configure solar, compressor, storage, air delivery
2. **Analyze Solar** → Validate power availability and runtime
3. **Size Refrigeration** → Calculate ice production capacity
4. **Model Thermal Battery** → Assess energy storage
5. **Evaluate Cooling Delivery** → Check user comfort
6. **Run Daily Simulation** → See complete 24-hour behavior
7. **Size Components** → Generate preliminary BOM
8. **Validate Design** → Pass/fail checks and feasibility rating
9. **Review Notebook** → Audit all calculations
10. **Check Assumptions** → Document confidence and validation needs

## Use Cases

- **Product Development**: Validate concept before prototype investment
- **Design Optimization**: Explore trade-offs in component sizing
- **Engineering Reviews**: Transparent calculations for peer review
- **Grant Applications**: Demonstrate technical feasibility with data
- **Investor Presentations**: Show engineering rigor and validation
- **Prototype Planning**: Generate component specifications and BOM
- **Educational Tool**: Learn solar-direct refrigeration principles

## Engineering Standards

This software follows commercial engineering standards:
- All calculations traceable and reproducible
- Every assumption documented with confidence level
- Physics-based first-principles models
- Clear separation of UI and engineering logic
- Suitable for technical reviews and validation

## Next Steps After Validation

Once the simulation shows **READY FOR PROTOTYPE**:
1. Procure components from BOM
2. Build prototype system
3. Instrument for data collection
4. Validate assumptions (COP, HX effectiveness, derating factors)
5. Iterate design based on field measurements
6. Update simulation with validated parameters

## Mission

Enable the SEPT team to design, simulate, and validate a low-cost Solar Direct Drive Ice Cooling System for off-grid and energy-constrained environments.

The system provides meaningful personal cooling without batteries or inverters, using solar energy to produce ice during the day and delivering cooling through the night.

## Contact

SEPT Team - Solar Energy & Prototype Technologies  
Repository: https://github.com/Touradam/SolarDirectDriveWorkStation.git
