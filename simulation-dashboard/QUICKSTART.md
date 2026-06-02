# Solar Direct Drive WorkStation - Quick Start Guide

## Installation

```bash
cd simulation-dashboard
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app/main.py
```

Browser will open automatically to http://localhost:8501

---

## Engineering Mode Toggle

**Located in sidebar**

- **Basic Mode**: Quick results, graphs, recommendations
- **Engineering Mode**: Full calculation transparency with equations, assumptions, substitutions

**Pro Tip:** Start in Basic Mode to understand the system, then switch to Engineering Mode to audit calculations and understand the physics.

---

## Workflow: 10-Page Journey

### 1️⃣ System Definition
**Define your complete system**
- Solar PV array (panel wattage, series/parallel configuration)
- DC compressor (power, voltage, cooling capacity, COP)
- Ice storage tank (volume)
- Air delivery system (flow rate, target temperature)
- Environmental conditions (ambient temperature, solar irradiance)

**What to Set:**
- Start with default values
- Adjust panel quantity to match compressor power needs
- Set ambient temperature for your location
- Choose solar irradiance (5-7 kWh/m²/day typical)

---

### 2️⃣ Solar Model
**Validate solar power availability**
- View 24-hour irradiance profile
- Check PV power output curve
- Verify compressor can run 4+ hours

**Key Metric:** Compressor Runtime  
✅ 4-8 hours = excellent  
⚠️ 2-4 hours = marginal  
❌ <2 hours = undersized PV

---

### 3️⃣ Refrigeration & Ice Production
**Calculate ice-making capacity**
- Cooling capacity from compressor + COP
- Ice production rate (kg/hour)
- Daily ice production estimate
- Freeze fraction gauge

**Key Metric:** Daily Ice Production  
✅ 15+ kg = excellent storage  
⚠️ 10-15 kg = adequate  
❌ <10 kg = increase compressor or PV

---

### 4️⃣ Ice Thermal Battery
**Assess energy storage**
- Latent heat storage (334 kJ/kg × ice mass)
- Total thermal energy (kWh)
- State of charge visualization
- Discharge duration estimate

**Key Metric:** Thermal Storage  
✅ 1.5+ kWh = all-night cooling  
⚠️ 1.0-1.5 kWh = evening cooling  
❌ <1.0 kWh = limited duration

---

### 5️⃣ Air Cooling Delivery
**Evaluate user experience**
- Air outlet temperature calculation
- Temperature drop analysis
- Delivered cooling power
- Comfort rating

**Key Metric:** Temperature Drop  
✅ 8+ °C = excellent comfort  
🌡️ 5-8 °C = good cooling  
⚠️ 3-5 °C = moderate  
❌ <3 °C = marginal

---

### 6️⃣ Daily Simulation
**See complete 24-hour operation**
- Minute-by-minute dynamic simulation (1440 steps)
- 4 interactive charts:
  - Solar & compressor power
  - Ice inventory buildup
  - Cooling power delivery
  - Air outlet temperature

**What to Look For:**
- Ice builds during day (6am-6pm)
- Peak ice mass in late afternoon
- Cooling delivery after sunset
- System behavior through the night

---

### 7️⃣ Component Sizing
**Generate prototype BOM**
- Preliminary Bill of Materials
- Component specifications
- Sizing rationale for each component
- Trade-off analysis

**Use This For:**
- Component procurement
- Budget estimation
- Supplier discussions
- Design documentation

---

### 8️⃣ Validation Dashboard
**Go/No-Go decision**

Four critical checks:
- ⚡ **Solar Compatibility**: Adequate runtime?
- 🧊 **Ice Production**: Sufficient daily capacity?
- 🔋 **Thermal Storage**: Enough stored energy?
- 💨 **Cooling Delivery**: Acceptable temperature drop?

**Overall Rating:**
- ✅ **READY FOR PROTOTYPE**: All checks passed
- 🌟 **PROMISING**: 3/4 checks passed
- ⚠️ **POSSIBLE**: 2/4 checks passed
- ❌ **NOT FEASIBLE**: Multiple failures

---

### 9️⃣ Engineering Notebook
**Audit trail & documentation**
- Calculation history log
- Complete equations library
- Design notes and observations
- Timestamped entries

**Use This For:**
- Engineering reviews
- Design audits
- Team collaboration
- Documentation for grants/investors

---

### 🔟 Assumptions Center
**Transparency & validation planning**
- Complete assumption catalog
- Parameter values with sources
- Confidence levels (High/Medium/Low)
- Prototype validation checklist

**Before Prototyping:**
- Review all Low confidence assumptions
- Plan measurements to validate them
- Prepare instrumentation list

---

## Quick Example Scenario

### Scenario: Small Personal Cooler

**System Definition:**
- Solar: 2× 400W panels (800W array)
- Compressor: 600W, 48V DC, COP=2.0
- Tank: 100L (100 kg water)
- Air: 20 L/s flow rate
- Environment: 35°C ambient, 6 kWh/m²/day

**Expected Results:**
- Runtime: ~6 hours
- Ice: ~15 kg/day
- Storage: ~1.4 kWh
- Outlet: ~20°C (15°C drop)
- Rating: **PROMISING** to **READY FOR PROTOTYPE**

---

## Tips for Success

### Getting Started
1. Use default values first
2. Run through all pages once
3. Check Validation Dashboard
4. Iterate design based on failed checks

### Optimization Strategy
- **Insufficient runtime?** → Add more PV panels
- **Low ice production?** → Increase compressor power or COP
- **Small temperature drop?** → Increase HX effectiveness or reduce flow
- **High cost?** → Balance panel size vs cooling needs

### Engineering Mode Usage
- Enable for detailed design reviews
- Use to explain calculations to team/investors
- Reference for grant applications
- Learn the underlying physics

---

## Key Performance Targets

| Metric | Minimum | Good | Excellent |
|--------|---------|------|-----------|
| Compressor Runtime | 4 h | 6 h | 8 h |
| Daily Ice | 10 kg | 15 kg | 20 kg |
| Thermal Storage | 1.0 kWh | 1.5 kWh | 2.0 kWh |
| Temperature Drop | 5°C | 8°C | 12°C |

---

## Next Steps After "READY FOR PROTOTYPE"

1. **Export BOM** from Component Sizing page
2. **Document assumptions** to validate during testing
3. **Procure components** per specifications
4. **Build instrumented prototype** (temperature sensors, power meters)
5. **Collect field data** for 1-2 weeks
6. **Validate model** against measured performance
7. **Update parameters** in simulation with validated values
8. **Iterate design** if needed

---

## Getting Help

**Documentation:**
- `README.md` - Complete feature overview
- `EQUATIONS.md` - Full mathematical documentation
- Engineering Notebook page - Equations library

**Support:**
- SEPT Team: contact@sept.energy
- Repository: https://github.com/Touradam/SolarDirectDriveWorkStation

---

## Troubleshooting

**App won't start:**
```bash
# Verify Python 3.12+
python --version

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

**Calculations seem wrong:**
- Check input units (W not kW, L not m³)
- Verify COP is reasonable (1.5-3.0 for ice making)
- Enable Engineering Mode to see detailed calculations

**Performance too low:**
- Increase PV array size
- Use higher efficiency compressor (higher COP)
- Reduce ambient temperature assumption
- Increase solar irradiance if location allows

---

**Pro Tip:** Save screenshots of your Validation Dashboard and Daily Simulation graphs for design reviews and presentations!

---

Contact: SEPT Team - contact@sept.energy
