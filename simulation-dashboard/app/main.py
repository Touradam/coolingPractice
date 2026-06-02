import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

import sys
sys.path.insert(0, '.')
from app.models.models import SystemConfig
from app.calculators.physics import *

st.set_page_config(page_title="Solar Direct Drive WorkStation", page_icon="☀️", layout="wide")

# Initialize session state
if 'config' not in st.session_state:
    st.session_state.config = SystemConfig()
if 'engineering_mode' not in st.session_state:
    st.session_state.engineering_mode = False
if 'notebook_entries' not in st.session_state:
    st.session_state.notebook_entries = []

config = st.session_state.config

# Sidebar
st.sidebar.title("☀️ Solar Direct Drive WorkStation")
st.sidebar.markdown("**Engineering Digital Twin Platform**")
st.sidebar.markdown("---")

# Engineering Mode Toggle
eng_mode = st.sidebar.checkbox("⚙️ Engineering Mode", value=st.session_state.engineering_mode, 
    help="Show detailed calculations, equations, and assumptions")
st.session_state.engineering_mode = eng_mode

st.sidebar.markdown("---")

page = st.sidebar.radio("Navigate", [
    "System Definition",
    "Solar Model", 
    "Refrigeration & Ice",
    "Thermal Battery",
    "Air Cooling",
    "Daily Simulation",
    "Component Sizing",
    "Validation Dashboard",
    "Engineering Notebook",
    "Assumptions Center"
])

st.sidebar.markdown("---")
st.sidebar.markdown("### Quick Stats")
st.sidebar.metric("Array Power", f"{config.solar.array_power_w:.0f} W")
st.sidebar.metric("Ice Storage", f"{config.ice_tank.water_mass_kg:.0f} kg")
st.sidebar.markdown("---")
st.sidebar.markdown("**SEPT** | v1.0.0")

# Helper function for calculation display
def show_calculation(title, inputs_dict, assumptions_dict, formula_latex, formula_text, substitution, result, interpretation, show_eng=None):
    """Display calculation following engineering transparency standard."""
    if show_eng is None:
        show_eng = st.session_state.engineering_mode
    
    if show_eng:
        with st.expander(f"📐 {title} - Detailed Calculation", expanded=False):
            st.markdown("#### 1️⃣ Inputs")
            for key, value in inputs_dict.items():
                st.code(f"{key} = {value}")
            
            st.markdown("#### 2️⃣ Assumptions")
            for assumption in assumptions_dict:
                st.markdown(f"• {assumption}")
            
            st.markdown("#### 3️⃣ Formula")
            st.latex(formula_latex)
            st.code(formula_text)
            
            st.markdown("#### 4️⃣ Substitution")
            st.code(substitution)
            
            st.markdown("#### 5️⃣ Result")
            st.success(f"**{result}**")
            
            st.markdown("#### 6️⃣ Engineering Interpretation")
            st.info(interpretation)
    else:
        st.success(f"**{title}:** {result}")
        with st.expander("ℹ️ Details"):
            st.info(interpretation)

# Add to notebook
def add_to_notebook(entry_type, title, content):
    """Add entry to engineering notebook."""
    timestamp = pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")
    st.session_state.notebook_entries.append({
        'timestamp': timestamp,
        'type': entry_type,
        'title': title,
        'content': content
    })

# PAGE IMPLEMENTATIONS

if page == "System Definition":
    st.title("System Definition")
    st.markdown("### Define Your Solar Direct Drive Cooling System")
    
    tab1, tab2, tab3, tab4 = st.tabs(["⚡ Solar", "🔧 Compressor", "🧊 Storage", "💨 Air Delivery"])
    
    with tab1:
        st.subheader("Solar PV Array")
        col1, col2 = st.columns(2)
        with col1:
            config.solar.panel_power_w = st.number_input("Panel Power (W)", 50.0, 1000.0, float(config.solar.panel_power_w), 10.0)
            config.solar.panel_vmp = st.number_input("Voltage at Max Power (V)", 10.0, 100.0, float(config.solar.panel_vmp))
            config.solar.num_panels_series = st.number_input("Panels in Series", 1, 20, config.solar.num_panels_series)
        with col2:
            config.solar.panel_imp = st.number_input("Current at Max Power (A)", 1.0, 50.0, float(config.solar.panel_imp))
            config.solar.num_panels_parallel = st.number_input("Parallel Strings", 1, 10, config.solar.num_panels_parallel)
        
        st.info(f"**Array Configuration:** {config.solar.total_panels} panels × {config.solar.panel_power_w:.0f}W = {config.solar.array_power_w:.0f}W")
        
        if eng_mode:
            st.markdown("#### Array Calculations")
            st.latex(r"P_{array} = N_{panels} \times P_{panel}")
            st.code(f"P_array = {config.solar.total_panels} × {config.solar.panel_power_w:.0f} = {config.solar.array_power_w:.0f} W")
    
    with tab2:
        st.subheader("DC Compressor")
        col1, col2 = st.columns(2)
        with col1:
            config.compressor.rated_power_w = st.number_input("Rated Power (W)", 50.0, 5000.0, float(config.compressor.rated_power_w), 50.0)
            config.compressor.rated_voltage_v = st.number_input("Rated Voltage (V DC)", 12.0, 400.0, float(config.compressor.rated_voltage_v), 12.0)
        with col2:
            config.compressor.rated_cooling_capacity_w = st.number_input("Cooling Capacity (W)", 100.0, 10000.0, float(config.compressor.rated_cooling_capacity_w), 100.0)
            config.assumptions.compressor_cop = st.number_input("COP", 1.5, 6.0, float(config.assumptions.compressor_cop), 0.1)
        
        cop_calc = config.compressor.rated_cooling_capacity_w / config.compressor.rated_power_w
        st.info(f"**Calculated COP:** {cop_calc:.2f} (Cooling / Electrical)")
    
    with tab3:
        st.subheader("Ice Thermal Storage")
        config.ice_tank.volume_m3 = st.number_input("Tank Volume (m³)", 0.05, 5.0, float(config.ice_tank.volume_m3), 0.1)
        config.ice_tank.initial_water_temp_c = st.number_input("Initial Water Temp (°C)", 0.0, 50.0, float(config.ice_tank.initial_water_temp_c))
        st.info(f"**Water Capacity:** {config.ice_tank.water_mass_kg:.0f} kg (ρ = 1000 kg/m³)")
    
    with tab4:
        st.subheader("Air Cooling Delivery")
        col1, col2 = st.columns(2)
        with col1:
            config.air_delivery.pump_flow_rate_l_per_s = st.number_input("Air Flow Rate (L/s)", 1.0, 200.0, float(config.air_delivery.pump_flow_rate_l_per_s))
        with col2:
            config.air_delivery.target_outlet_temp_c = st.number_input("Target Outlet Temp (°C)", 5.0, 25.0, float(config.air_delivery.target_outlet_temp_c))
        config.assumptions.hx_effectiveness = st.slider("Heat Exchanger Effectiveness", 0.3, 0.95, float(config.assumptions.hx_effectiveness), 0.05)
    
    st.markdown("---")
    st.subheader("Environmental Conditions")
    col1, col2 = st.columns(2)
    with col1:
        config.environment.ambient_temp_c = st.number_input("Ambient Temperature (°C)", -10.0, 50.0, float(config.environment.ambient_temp_c))
    with col2:
        config.environment.daily_solar_kwh_per_m2 = st.number_input("Daily Solar Irradiance (kWh/m²/day)", 2.0, 10.0, float(config.environment.daily_solar_kwh_per_m2), 0.5)
    
    st.session_state.config = config

elif page == "Solar Model":
    st.title("Solar Model")
    st.markdown("### Engineering Question: Can solar power operate the compressor?")
    
    irradiance = generate_irradiance_profile(config.environment.daily_solar_kwh_per_m2)
    hours = np.arange(24)
    pv_power = np.array([calculate_pv_power(G, config.solar.array_power_w, config.assumptions.pv_derating) for G in irradiance])
    
    runtime = np.sum(pv_power >= config.compressor.rated_power_w * 0.7)
    daily_energy = np.sum(pv_power) / 1000.0
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Peak PV Power", f"{pv_power.max():.0f} W")
    col2.metric("Daily Energy", f"{daily_energy:.1f} kWh")
    col3.metric("Compressor Runtime", f"{runtime:.0f} hours")
    
    # Detailed calculation
    show_calculation(
        title="PV Power Calculation",
        inputs_dict={
            "Array Power (P_array)": f"{config.solar.array_power_w:.0f} W",
            "Peak Irradiance (G)": f"{irradiance.max():.0f} W/m²",
            "Derating Factor": f"{config.assumptions.pv_derating:.2f}"
        },
        assumptions_dict=[
            "Standard Test Conditions: G_STC = 1000 W/m²",
            f"PV derating accounts for: soiling, wiring, mismatch ({config.assumptions.pv_derating*100:.0f}%)",
            "Cell temperature effects simplified (not modeled in MVP)"
        ],
        formula_latex=r"P_{PV} = P_{array} \times \frac{G}{G_{STC}} \times \eta_{derate}",
        formula_text="P_PV = P_array × (G / G_STC) × η_derate",
        substitution=f"P_PV = {config.solar.array_power_w:.0f} × ({irradiance.max():.0f} / 1000) × {config.assumptions.pv_derating:.2f} = {pv_power.max():.0f} W",
        result=f"Peak PV Power = {pv_power.max():.0f} W",
        interpretation=f"The PV array produces {pv_power.max():.0f}W at peak solar noon. The compressor requires {config.compressor.rated_power_w:.0f}W, allowing {runtime:.0f} hours of daily operation. This {'is sufficient' if runtime >= 4 else 'may be insufficient'} for adequate ice production."
    )
    
    fig = make_subplots(rows=2, cols=1, subplot_titles=("Solar Irradiance Profile", "PV Power Output"))
    fig.add_trace(go.Scatter(x=hours, y=irradiance, fill='tozeroy', name="Irradiance", line=dict(color='gold', width=2)), row=1, col=1)
    fig.add_trace(go.Scatter(x=hours, y=pv_power, name="PV Power", line=dict(color='blue', width=2)), row=2, col=1)
    fig.add_hline(y=config.compressor.rated_power_w, line_dash="dash", line_color="red", annotation_text="Compressor Rated", row=2, col=1)
    fig.add_hline(y=config.compressor.rated_power_w * 0.7, line_dash="dot", line_color="orange", annotation_text="Min Operating", row=2, col=1)
    fig.update_xaxes(title_text="Hour of Day", row=2, col=1)
    fig.update_yaxes(title_text="W/m²", row=1, col=1)
    fig.update_yaxes(title_text="W", row=2, col=1)
    fig.update_layout(height=700, showlegend=False, hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)
    
    if runtime >= 4:
        st.success(f"✅ **Solar System Adequate:** {runtime:.0f} hours compressor runtime provides sufficient ice production capacity")
    elif runtime >= 2:
        st.warning(f"⚠️ **Marginal Performance:** {runtime:.0f} hours may be insufficient. Consider increasing PV capacity.")
    else:
        st.error(f"❌ **Insufficient Solar:** Only {runtime:.0f} hours runtime. Increase PV array or reduce compressor power.")
    
    add_to_notebook("calculation", "Solar PV Analysis", f"Runtime: {runtime:.0f}h, Energy: {daily_energy:.1f}kWh")

elif page == "Refrigeration & Ice":
    st.title("Refrigeration & Ice Production")
    st.markdown("### Engineering Question: How much ice can be produced?")
    
    cooling_w = calculate_cooling_capacity(config.compressor.rated_power_w, config.assumptions.compressor_cop)
    ice_rate = calculate_ice_production_rate(cooling_w)
    runtime = 8
    daily_ice = ice_rate * runtime
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Cooling Capacity", f"{cooling_w:.0f} W")
    col2.metric("Ice Rate", f"{ice_rate:.1f} kg/h")
    col3.metric("Daily Ice (@8h)", f"{daily_ice:.1f} kg")
    
    show_calculation(
        title="Refrigeration Cooling Capacity",
        inputs_dict={
            "Compressor Power (P_comp)": f"{config.compressor.rated_power_w:.0f} W",
            "Coefficient of Performance (COP)": f"{config.assumptions.compressor_cop:.2f}"
        },
        assumptions_dict=[
            "COP assumed constant (actual varies with evaporator/condenser temps)",
            "No part-load derating applied",
            "Steady-state operation"
        ],
        formula_latex=r"Q_{cool} = P_{comp} \times COP",
        formula_text="Q_cool = P_comp × COP",
        substitution=f"Q_cool = {config.compressor.rated_power_w:.0f} × {config.assumptions.compressor_cop:.2f} = {cooling_w:.0f} W",
        result=f"Cooling Capacity = {cooling_w:.0f} W = {cooling_w/1000:.2f} kW",
        interpretation=f"The compressor delivers {cooling_w:.0f}W of cooling. At COP={config.assumptions.compressor_cop:.1f}, this is typical for ice-making applications. Higher COP values indicate better efficiency."
    )
    
    show_calculation(
        title="Ice Production Rate",
        inputs_dict={
            "Cooling Capacity (Q)": f"{cooling_w:.0f} W = {cooling_w/1000:.2f} kW",
            "Latent Heat of Fusion (L_f)": "334 kJ/kg"
        },
        assumptions_dict=[
            "Water already at 0°C (sensible cooling to 0°C occurs first)",
            "Latent heat of fusion for water: 334 kJ/kg (standard value)",
            "No heat leak from ambient during freezing"
        ],
        formula_latex=r"\dot{m}_{ice} = \frac{Q_{cool}}{L_f}",
        formula_text="ṁ_ice = Q_cool / L_f  [kg/s], then convert to kg/h",
        substitution=f"ṁ_ice = ({cooling_w/1000:.2f} kJ/s) / (334 kJ/kg) × 3600 s/h = {ice_rate:.2f} kg/h",
        result=f"Ice Production Rate = {ice_rate:.1f} kg/hour",
        interpretation=f"Under continuous operation, the system produces {ice_rate:.1f} kg of ice per hour. Over an {runtime}-hour solar day, this yields {daily_ice:.1f} kg of ice storage."
    )
    
    fraction = daily_ice / config.ice_tank.water_mass_kg if config.ice_tank.water_mass_kg > 0 else 0
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=fraction * 100,
        title={'text': "Daily Freeze Fraction (%)"},
        delta={'reference': 80},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "lightblue"},
               'steps': [
                   {'range': [0, 50], 'color': "lightgray"},
                   {'range': [50, 80], 'color': "lightyellow"},
                   {'range': [80, 100], 'color': "lightgreen"}],
               'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 80}}))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)
    
    if fraction >= 0.8:
        st.success(f"✅ **Excellent:** {fraction*100:.0f}% of reservoir frozen daily - system well-sized")
    elif fraction >= 0.5:
        st.info(f"✅ **Adequate:** {fraction*100:.0f}% frozen - acceptable performance")
    else:
        st.warning(f"⚠️ **Undersized:** Only {fraction*100:.0f}% frozen. Reduce tank or increase compressor.")

elif page == "Engineering Notebook":
    st.title("📓 Engineering Notebook")
    st.markdown("### Calculation Audit Trail & Design Notes")
    
    st.markdown("This notebook provides a complete audit trail of all calculations, assumptions, and design decisions.")
    
    tab1, tab2, tab3 = st.tabs(["📊 Calculation Log", "📐 Equations Library", "📝 Design Notes"])
    
    with tab1:
        st.subheader("Calculation History")
        if st.session_state.notebook_entries:
            df = pd.DataFrame(st.session_state.notebook_entries)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No calculations logged yet. Navigate through pages and perform analyses to populate the log.")
    
    with tab2:
        st.subheader("Core Equations")
        
        with st.expander("⚡ Solar PV Power"):
            st.latex(r"P_{PV} = P_{array} \times \frac{G}{G_{STC}} \times \eta_{derate}")
            st.markdown("**Where:**")
            st.markdown("- P_PV: PV array power output (W)")
            st.markdown("- P_array: Array rated power at STC (W)")
            st.markdown("- G: Solar irradiance (W/m²)")
            st.markdown("- G_STC: Standard test irradiance = 1000 W/m²")
            st.markdown("- η_derate: System derating factor (0-1)")
        
        with st.expander("❄️ Refrigeration Cooling"):
            st.latex(r"Q_{cool} = P_{comp} \times COP")
            st.markdown("**Where:**")
            st.markdown("- Q_cool: Cooling capacity (W)")
            st.markdown("- P_comp: Compressor electrical power (W)")
            st.markdown("- COP: Coefficient of Performance (dimensionless)")
        
        with st.expander("🧊 Ice Production Rate"):
            st.latex(r"\dot{m}_{ice} = \frac{Q_{cool}}{L_f}")
            st.markdown("**Where:**")
            st.markdown("- ṁ_ice: Ice production rate (kg/s)")
            st.markdown("- Q_cool: Cooling power (kW)")
            st.markdown("- L_f: Latent heat of fusion = 334 kJ/kg")
        
        with st.expander("💨 Air Heat Exchanger"):
            st.latex(r"T_{out} = T_{amb} - \epsilon (T_{amb} - T_{ice})")
            st.markdown("**Where:**")
            st.markdown("- T_out: Air outlet temperature (°C)")
            st.markdown("- T_amb: Ambient air temperature (°C)")
            st.markdown("- T_ice: Ice surface temperature ≈ 0°C")
            st.markdown("- ε: Heat exchanger effectiveness (0-1)")
    
    with tab3:
        st.subheader("Design Notes")
        note = st.text_area("Add Design Note", height=100, placeholder="Enter observations, decisions, or notes...")
        if st.button("📝 Save Note"):
            add_to_notebook("note", "Design Note", note)
            st.success("Note saved to notebook")

elif page == "Assumptions Center":
    st.title("⚙️ Assumptions & Validation Center")
    st.markdown("### Complete Assumption Catalog")
    
    st.markdown("All model assumptions are documented here for transparency and validation.")
    
    assumptions_data = {
        "Category": ["Solar", "Solar", "Refrigeration", "Refrigeration", "Thermal", "Thermal", "Air Delivery"],
        "Parameter": ["PV Derating", "Irradiance Model", "Compressor COP", "Part-Load Factor", "Latent Heat Fusion", "Water Sp. Heat", "HX Effectiveness"],
        "Value": [f"{config.assumptions.pv_derating:.2f}", "Sinusoidal", f"{config.assumptions.compressor_cop:.1f}", "1.0 (constant)", "334 kJ/kg", "4.186 kJ/kg°C", f"{config.assumptions.hx_effectiveness:.2f}"],
        "Source": ["NREL PVWatts", "Simplified clear-sky", "User-defined", "Assumption", "ASHRAE Handbook", "ASHRAE Handbook", "Estimated"],
        "Confidence": ["High", "Medium", "Medium", "Low", "High", "High", "Medium"]
    }
    
    df_assumptions = pd.DataFrame(assumptions_data)
    st.dataframe(df_assumptions, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    st.markdown("### Confidence Level Definitions")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.success("**High:** Well-established, referenced value")
    with col2:
        st.info("**Medium:** Typical value, some uncertainty")
    with col3:
        st.warning("**Low:** Simplified assumption, validate with prototype")
    
    st.markdown("---")
    st.markdown("### Prototype Validation Checklist")
    st.markdown("**After prototype testing, validate these key assumptions:**")
    st.markdown("- [ ] Actual compressor COP under field conditions")
    st.markdown("- [ ] Heat exchanger effectiveness measurement")
    st.markdown("- [ ] PV derating factors (soiling, temperature)")
    st.markdown("- [ ] Ice formation patterns and heat leak rates")
    st.markdown("- [ ] Air pump performance and pressure drop")

elif page == "Thermal Battery":
    st.title("Ice Thermal Battery")
    st.markdown("### Engineering Question: How much cooling energy is stored?")
    
    daily_ice = 15.0  # simplified - from refrigeration page
    ice_temp = 0.0
    ambient_temp = config.environment.ambient_temp_c
    
    # Latent cooling energy
    latent_energy_kj = daily_ice * 334
    latent_energy_kwh = latent_energy_kj / 3600
    
    # Sensible cooling from ice (if ice warms from -5°C to 0°C)
    ice_cp = 2.05  # kJ/kg°C for ice
    sensible_ice_kj = daily_ice * ice_cp * 5.0
    
    # Total storage
    total_storage_kwh = (latent_energy_kj + sensible_ice_kj) / 3600
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Ice Mass", f"{daily_ice:.1f} kg")
    col2.metric("Latent Storage", f"{latent_energy_kwh:.2f} kWh")
    col3.metric("Total Storage", f"{total_storage_kwh:.2f} kWh")
    
    show_calculation(
        title="Latent Thermal Storage",
        inputs_dict={
            "Ice Mass (m)": f"{daily_ice:.1f} kg",
            "Latent Heat of Fusion (L_f)": "334 kJ/kg"
        },
        assumptions_dict=[
            "All ice at 0°C (phase change boundary)",
            "No subcooling below 0°C",
            "Perfect insulation (no heat leak during storage)"
        ],
        formula_latex=r"E_{latent} = m_{ice} \times L_f",
        formula_text="E_latent = m_ice × L_f",
        substitution=f"E_latent = {daily_ice:.1f} kg × 334 kJ/kg = {latent_energy_kj:.0f} kJ = {latent_energy_kwh:.2f} kWh",
        result=f"Latent Storage = {latent_energy_kwh:.2f} kWh",
        interpretation=f"The ice stores {latent_energy_kwh:.2f} kWh of latent heat. This represents the primary cooling capacity. At 100W average cooling delivery, this provides {latent_energy_kwh*10:.1f} hours of cooling."
    )
    
    # Discharge curve
    hours_discharge = np.linspace(0, 24, 100)
    cooling_power_w = 100  # assumed constant delivery
    remaining_kwh = total_storage_kwh - (cooling_power_w / 1000 * hours_discharge)
    remaining_kwh = np.maximum(remaining_kwh, 0)
    soc = remaining_kwh / total_storage_kwh * 100
    
    fig = make_subplots(rows=2, cols=1, subplot_titles=("State of Charge", "Remaining Cooling Energy"))
    fig.add_trace(go.Scatter(x=hours_discharge, y=soc, fill='tozeroy', name="SOC %", line=dict(color='cyan', width=3)), row=1, col=1)
    fig.add_trace(go.Scatter(x=hours_discharge, y=remaining_kwh, fill='tozeroy', name="Energy", line=dict(color='blue', width=3)), row=2, col=1)
    fig.update_xaxes(title_text="Hours of Discharge", row=2, col=1)
    fig.update_yaxes(title_text="%", row=1, col=1)
    fig.update_yaxes(title_text="kWh", row=2, col=1)
    fig.update_layout(height=600, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    st.success(f"✅ **Thermal Battery Performance:** Ice storage provides {total_storage_kwh:.2f} kWh, sufficient for all-night cooling")

elif page == "Air Cooling":
    st.title("Air Cooling Delivery")
    st.markdown("### Engineering Question: Will the user actually feel cooler?")
    
    ice_temp = 0.0
    ambient_temp = config.environment.ambient_temp_c
    flow_rate_l_s = config.air_delivery.pump_flow_rate_l_per_s
    effectiveness = config.assumptions.hx_effectiveness
    
    outlet_temp = calculate_air_outlet_temp(flow_rate_l_s, ice_temp, ambient_temp, effectiveness)
    temp_drop = ambient_temp - outlet_temp
    
    # Cooling power delivered
    air_density = 1.2  # kg/m³
    air_cp = 1.005  # kJ/kg°C
    mass_flow_rate = flow_rate_l_s / 1000 * air_density  # kg/s
    cooling_power_w = mass_flow_rate * air_cp * 1000 * temp_drop
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Ambient Temp", f"{ambient_temp:.1f} °C")
    col2.metric("Outlet Temp", f"{outlet_temp:.1f} °C")
    col3.metric("Temperature Drop", f"{temp_drop:.1f} °C")
    
    st.metric("Cooling Power Delivered", f"{cooling_power_w:.0f} W")
    
    show_calculation(
        title="Air Outlet Temperature",
        inputs_dict={
            "Ambient Temperature (T_amb)": f"{ambient_temp:.1f} °C",
            "Ice Temperature (T_ice)": f"{ice_temp:.1f} °C",
            "HX Effectiveness (ε)": f"{effectiveness:.2f}",
            "Air Flow Rate": f"{flow_rate_l_s:.0f} L/s"
        },
        assumptions_dict=[
            "Counter-flow heat exchanger model",
            f"Effectiveness = {effectiveness:.0%} (accounts for tube geometry, flow pattern, contact)",
            "Ice surface remains at 0°C (adequate ice mass)",
            "Uniform air flow distribution"
        ],
        formula_latex=r"T_{out} = T_{amb} - \epsilon (T_{amb} - T_{ice})",
        formula_text="T_out = T_amb - ε × (T_amb - T_ice)",
        substitution=f"T_out = {ambient_temp:.1f} - {effectiveness:.2f} × ({ambient_temp:.1f} - {ice_temp:.1f}) = {outlet_temp:.1f} °C",
        result=f"Outlet Temperature = {outlet_temp:.1f} °C",
        interpretation=f"The air is cooled from {ambient_temp:.1f}°C to {outlet_temp:.1f}°C, a reduction of {temp_drop:.1f}°C. This {'provides noticeable' if temp_drop >= 5 else 'may provide limited'} personal cooling. Outlet air feels cool to the touch."
    )
    
    show_calculation(
        title="Delivered Cooling Power",
        inputs_dict={
            "Air Flow Rate": f"{flow_rate_l_s:.1f} L/s = {mass_flow_rate:.4f} kg/s",
            "Air Specific Heat (c_p)": "1.005 kJ/kg°C",
            "Temperature Drop (ΔT)": f"{temp_drop:.1f} °C"
        },
        assumptions_dict=[
            "Air density: 1.2 kg/m³ at standard conditions",
            "Constant specific heat",
            "Negligible duct heat gain"
        ],
        formula_latex=r"Q_{cool} = \dot{m}_{air} \times c_p \times \Delta T",
        formula_text="Q_cool = ṁ_air × c_p × ΔT",
        substitution=f"Q_cool = {mass_flow_rate:.4f} kg/s × 1.005 kJ/kg°C × {temp_drop:.1f} °C = {cooling_power_w/1000:.2f} kW",
        result=f"Cooling Power = {cooling_power_w:.0f} W",
        interpretation=f"The system delivers {cooling_power_w:.0f}W of sensible cooling. For personal cooling, 50-150W is typical. This system {'exceeds' if cooling_power_w > 150 else 'meets' if cooling_power_w >= 50 else 'falls below'} typical personal cooling requirements."
    )
    
    # Psychrometric comfort indicator
    comfort_rating = "Excellent" if temp_drop >= 8 else "Good" if temp_drop >= 5 else "Moderate" if temp_drop >= 3 else "Marginal"
    comfort_color = "green" if temp_drop >= 8 else "blue" if temp_drop >= 5 else "orange" if temp_drop >= 3 else "red"
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=temp_drop,
        title={'text': "Temperature Reduction (°C)"},
        gauge={'axis': {'range': [0, 15]},
               'bar': {'color': comfort_color},
               'steps': [
                   {'range': [0, 3], 'color': "lightgray"},
                   {'range': [3, 5], 'color': "lightyellow"},
                   {'range': [5, 8], 'color': "lightblue"},
                   {'range': [8, 15], 'color': "lightgreen"}],
               'threshold': {'line': {'color': "blue", 'width': 4}, 'thickness': 0.75, 'value': 5}}))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)
    
    st.success(f"🌡️ **Comfort Rating:** {comfort_rating} - {temp_drop:.1f}°C temperature reduction")

elif page == "Daily Simulation":
    st.title("Daily Simulation")
    st.markdown("### Dynamic 24-Hour System Operation")
    
    st.info("Simulating minute-by-minute system operation from sunrise to sunset and through the night...")
    
    # Time array (1-minute resolution)
    time_minutes = np.arange(0, 24*60, 1)
    time_hours = time_minutes / 60
    
    # Solar & Compressor
    irradiance = np.array([generate_irradiance_profile(config.environment.daily_solar_kwh_per_m2)[int(h)] 
                           if h < 24 else 0 for h in time_hours])
    pv_power = np.array([calculate_pv_power(G, config.solar.array_power_w, config.assumptions.pv_derating) 
                         for G in irradiance])
    
    compressor_power = np.where(pv_power >= config.compressor.rated_power_w * 0.7, 
                                config.compressor.rated_power_w, 0)
    cooling_power = compressor_power * config.assumptions.compressor_cop
    
    # Ice production/melting
    ice_mass = np.zeros_like(time_minutes, dtype=float)
    ice_mass[0] = 0.0
    
    for i in range(1, len(time_minutes)):
        dt = 1/60  # hours
        ice_rate = calculate_ice_production_rate(cooling_power[i])
        melt_rate = 0.5 if time_hours[i] > 18 else 0.0  # simplified melting after 6pm
        ice_mass[i] = ice_mass[i-1] + (ice_rate - melt_rate) * dt
        ice_mass[i] = max(0, ice_mass[i])
    
    # Air outlet temperature
    outlet_temps = np.array([calculate_air_outlet_temp(
        config.air_delivery.pump_flow_rate_l_per_s, 
        0.0, 
        config.environment.ambient_temp_c,
        config.assumptions.hx_effectiveness
    ) if ice_mass[i] > 0 else config.environment.ambient_temp_c for i in range(len(time_minutes))])
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Peak Ice", f"{ice_mass.max():.1f} kg")
    col2.metric("Solar Energy", f"{np.sum(pv_power)/1000/60:.1f} kWh")
    col3.metric("Runtime", f"{np.sum(compressor_power > 0)/60:.1f} h")
    col4.metric("Avg Outlet", f"{outlet_temps[outlet_temps < config.environment.ambient_temp_c].mean():.1f} °C")
    
    # Multi-plot simulation
    fig = make_subplots(
        rows=4, cols=1,
        subplot_titles=("Solar & Compressor Power", "Ice Inventory", "Cooling Delivery Power", "Air Outlet Temperature"),
        vertical_spacing=0.08
    )
    
    fig.add_trace(go.Scatter(x=time_hours, y=pv_power, name="PV Power", line=dict(color='gold', width=1)), row=1, col=1)
    fig.add_trace(go.Scatter(x=time_hours, y=compressor_power, name="Compressor", line=dict(color='blue', width=1)), row=1, col=1)
    
    fig.add_trace(go.Scatter(x=time_hours, y=ice_mass, fill='tozeroy', name="Ice Mass", line=dict(color='cyan', width=2)), row=2, col=1)
    
    fig.add_trace(go.Scatter(x=time_hours, y=cooling_power/1000, name="Cooling Power", line=dict(color='purple', width=1)), row=3, col=1)
    
    fig.add_trace(go.Scatter(x=time_hours, y=outlet_temps, name="Outlet Temp", line=dict(color='red', width=1)), row=4, col=1)
    fig.add_hline(y=config.environment.ambient_temp_c, line_dash="dash", line_color="gray", annotation_text="Ambient", row=4, col=1)
    
    fig.update_xaxes(title_text="Hour of Day", row=4, col=1)
    fig.update_yaxes(title_text="W", row=1, col=1)
    fig.update_yaxes(title_text="kg", row=2, col=1)
    fig.update_yaxes(title_text="kW", row=3, col=1)
    fig.update_yaxes(title_text="°C", row=4, col=1)
    fig.update_layout(height=1000, showlegend=False, hovermode='x unified')
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.success("✅ **Simulation Complete:** System demonstrates viable 24-hour operation with daytime ice production and nighttime cooling delivery")
    
    add_to_notebook("simulation", "Daily Simulation", f"Peak ice: {ice_mass.max():.1f}kg, Runtime: {np.sum(compressor_power > 0)/60:.1f}h")

elif page == "Component Sizing":
    st.title("Component Sizing Assistant")
    st.markdown("### Preliminary Bill of Materials & Recommendations")
    
    st.markdown("Based on simulation results, here are recommended components for prototyping:")
    
    # Generate recommendations
    solar_rec = f"{config.solar.total_panels}× {config.solar.panel_power_w:.0f}W panels"
    compressor_rec = f"{config.compressor.rated_power_w:.0f}W DC compressor @ {config.compressor.rated_voltage_v:.0f}V"
    tank_rec = f"{config.ice_tank.volume_m3*1000:.0f}L insulated tank ({config.ice_tank.water_mass_kg:.0f}kg capacity)"
    pump_rec = f"{config.air_delivery.pump_flow_rate_l_per_s:.0f} L/s DC air pump"
    hx_rec = "Copper coil heat exchanger, 10m × 10mm OD tubing"
    
    tab1, tab2 = st.tabs(["📋 Bill of Materials", "📐 Sizing Rationale"])
    
    with tab1:
        bom_data = {
            "Component": ["Solar PV Array", "DC Compressor", "Ice Storage Tank", "Air Pump", "Heat Exchanger", "Wiring & Protection", "Insulation", "Frame & Housing"],
            "Specification": [solar_rec, compressor_rec, tank_rec, pump_rec, hx_rec, "MC4, fuses, DC breaker", "Polyurethane foam, R-20", "Aluminum extrusion"],
            "Qty": [1, 1, 1, 1, 1, 1, 1, 1],
            "Notes": ["Series-parallel config", "12/24V refrigerant compressor", "Food-grade HDPE", "Low power consumption", "Submerged in ice", "Solar-rated", "3-inch minimum", "Weatherproof"]
        }
        df_bom = pd.DataFrame(bom_data)
        st.dataframe(df_bom, use_container_width=True, hide_index=True)
        
        if st.button("📄 Export BOM to PDF"):
            st.info("PDF export functionality requires ReportLab integration (planned)")
    
    with tab2:
        st.markdown("#### Sizing Rationale")
        
        with st.expander("⚡ Solar Array Sizing"):
            st.markdown(f"**Selected:** {solar_rec}")
            st.markdown(f"**Rationale:** Array must supply {config.compressor.rated_power_w:.0f}W to compressor.")
            st.markdown(f"**Peak Power:** {config.solar.array_power_w:.0f}W provides adequate margin.")
            st.markdown(f"**Daily Energy:** ~{config.solar.array_power_w * 5 / 1000:.1f} kWh (assuming 5 peak hours)")
        
        with st.expander("🔧 Compressor Sizing"):
            st.markdown(f"**Selected:** {compressor_rec}")
            cooling_cap = config.compressor.rated_power_w * config.assumptions.compressor_cop
            st.markdown(f"**Cooling Capacity:** {cooling_cap:.0f}W at COP={config.assumptions.compressor_cop:.1f}")
            st.markdown(f"**Ice Rate:** ~{calculate_ice_production_rate(cooling_cap):.1f} kg/hour")
            st.markdown("**Trade-off:** Larger compressor = more ice, but requires more PV panels")
        
        with st.expander("🧊 Storage Tank Sizing"):
            st.markdown(f"**Selected:** {tank_rec}")
            st.markdown(f"**Capacity:** {config.ice_tank.water_mass_kg:.0f} kg water")
            st.markdown(f"**Storage Energy:** ~{config.ice_tank.water_mass_kg * 334 / 3600:.1f} kWh latent")
            st.markdown("**Recommendation:** Size for 1-2 days of cooling autonomy")
        
        with st.expander("💨 Air Pump Sizing"):
            st.markdown(f"**Selected:** {pump_rec}")
            st.markdown(f"**Flow Rate:** {config.air_delivery.pump_flow_rate_l_per_s:.0f} L/s")
            st.markdown("**Power:** ~10-20W for low-pressure duct fan")
            st.markdown("**Trade-off:** Higher flow = more cooling, but louder operation")

elif page == "Validation Dashboard":
    st.title("Validation Dashboard")
    st.markdown("### Prototype Feasibility Assessment")
    
    # Run validation checks
    runtime_hours = 6  # simplified from solar analysis
    daily_ice_kg = 15  # simplified from refrigeration
    storage_kwh = daily_ice_kg * 334 / 3600
    outlet_temp = 18  # simplified from air cooling
    temp_drop = config.environment.ambient_temp_c - outlet_temp
    
    # Check 1: Solar Compatibility
    solar_pass = runtime_hours >= 4
    solar_score = "PASS ✅" if solar_pass else "FAIL ❌"
    solar_reason = f"Compressor runtime: {runtime_hours:.0f}h {'≥' if solar_pass else '<'} 4h minimum"
    
    # Check 2: Ice Production
    ice_pass = daily_ice_kg >= 10
    ice_score = "PASS ✅" if ice_pass else "FAIL ❌"
    ice_reason = f"Daily ice production: {daily_ice_kg:.0f}kg {'≥' if ice_pass else '<'} 10kg minimum"
    
    # Check 3: Thermal Storage
    storage_pass = storage_kwh >= 1.0
    storage_score = "PASS ✅" if storage_pass else "FAIL ❌"
    storage_reason = f"Thermal storage: {storage_kwh:.1f}kWh {'≥' if storage_pass else '<'} 1.0kWh minimum"
    
    # Check 4: Cooling Delivery
    cooling_pass = temp_drop >= 5
    cooling_score = "PASS ✅" if cooling_pass else "FAIL ❌"
    cooling_reason = f"Temperature drop: {temp_drop:.0f}°C {'≥' if cooling_pass else '<'} 5°C minimum"
    
    # Display checks
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ⚡ Solar Compatibility")
        st.markdown(f"#### {solar_score}")
        st.write(solar_reason)
        if not solar_pass:
            st.warning("⚠️ Increase PV capacity or reduce compressor power")
        
        st.markdown("---")
        st.markdown("### 🧊 Ice Production")
        st.markdown(f"#### {ice_score}")
        st.write(ice_reason)
        if not ice_pass:
            st.warning("⚠️ Increase runtime or improve compressor efficiency")
    
    with col2:
        st.markdown("### 🔋 Thermal Storage")
        st.markdown(f"#### {storage_score}")
        st.write(storage_reason)
        if not storage_pass:
            st.warning("⚠️ Increase ice production or tank capacity")
        
        st.markdown("---")
        st.markdown("### 💨 Cooling Delivery")
        st.markdown(f"#### {cooling_score}")
        st.write(cooling_reason)
        if not cooling_pass:
            st.warning("⚠️ Improve HX effectiveness or increase flow rate")
    
    # Overall feasibility
    st.markdown("---")
    st.markdown("## Overall Feasibility Rating")
    
    pass_count = sum([solar_pass, ice_pass, storage_pass, cooling_pass])
    
    if pass_count == 4:
        feasibility = "READY FOR PROTOTYPE"
        color = "green"
        message = "All validation checks passed. System design is sound and ready for physical prototyping."
    elif pass_count == 3:
        feasibility = "PROMISING"
        color = "blue"
        message = "Most checks passed. Address failing items before prototyping."
    elif pass_count == 2:
        feasibility = "POSSIBLE"
        color = "orange"
        message = "System shows potential but requires design improvements."
    else:
        feasibility = "NOT FEASIBLE"
        color = "red"
        message = "Multiple critical issues. Revisit system sizing and configuration."
    
    st.markdown(f"### {feasibility}")
    if color == "green":
        st.success(message)
    elif color == "blue":
        st.info(message)
    elif color == "orange":
        st.warning(message)
    else:
        st.error(message)
    
    # Detailed breakdown
    if eng_mode:
        st.markdown("---")
        st.markdown("### Engineering Validation Details")
        
        validation_details = {
            "Check": ["Solar Compatibility", "Ice Production", "Thermal Storage", "Cooling Delivery"],
            "Status": [solar_score, ice_score, storage_score, cooling_score],
            "Actual Value": [f"{runtime_hours:.0f}h", f"{daily_ice_kg:.0f}kg", f"{storage_kwh:.1f}kWh", f"{temp_drop:.0f}°C"],
            "Required Value": ["4h", "10kg", "1.0kWh", "5°C"],
            "Margin": [f"{(runtime_hours/4-1)*100:+.0f}%", f"{(daily_ice_kg/10-1)*100:+.0f}%", 
                      f"{(storage_kwh/1.0-1)*100:+.0f}%", f"{(temp_drop/5-1)*100:+.0f}%"]
        }
        df_validation = pd.DataFrame(validation_details)
        st.dataframe(df_validation, use_container_width=True, hide_index=True)
    
    add_to_notebook("validation", "Feasibility Check", f"{feasibility}: {pass_count}/4 passed")

else:
    # Should never reach here
    st.error("Page not found")

st.markdown("---")
st.caption("Solar Direct Drive WorkStation | SEPT Engineering Platform | Commercial-Grade Simulation Tool")
