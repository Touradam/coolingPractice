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

if 'config' not in st.session_state:
    st.session_state.config = SystemConfig()

config = st.session_state.config

st.sidebar.title("☀️ Solar Direct Drive")
page = st.sidebar.radio("Navigate", [
    "System Definition",
    "Solar Analysis", 
    "Ice Production",
    "Daily Simulation",
    "Validation"
])

if page == "System Definition":
    st.title("System Definition")
    st.markdown("### Define your solar direct drive cooling system")
    
    with st.expander("⚡ Solar Array", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            config.solar.panel_power_w = st.number_input("Panel Power (W)", 50.0, 1000.0, float(config.solar.panel_power_w), 10.0)
            config.solar.num_panels_series = st.number_input("Panels in Series", 1, 20, config.solar.num_panels_series)
        with col2:
            config.solar.panel_vmp = st.number_input("Voltage at Max Power (V)", 10.0, 100.0, float(config.solar.panel_vmp))
            config.solar.num_panels_parallel = st.number_input("Parallel Strings", 1, 10, config.solar.num_panels_parallel)
        st.info(f"Array: {config.solar.total_panels} panels × {config.solar.panel_power_w:.0f}W = {config.solar.array_power_w:.0f}W")
    
    with st.expander("🔧 Compressor"):
        col1, col2 = st.columns(2)
        with col1:
            config.compressor.rated_power_w = st.number_input("Rated Power (W)", 50.0, 5000.0, float(config.compressor.rated_power_w), 50.0)
        with col2:
            config.compressor.rated_voltage_v = st.number_input("Rated Voltage (V DC)", 12.0, 400.0, float(config.compressor.rated_voltage_v), 12.0)
    
    with st.expander("🧊 Ice Storage"):
        config.ice_tank.volume_m3 = st.number_input("Tank Volume (m³)", 0.05, 5.0, float(config.ice_tank.volume_m3), 0.1)
        st.info(f"Water capacity: {config.ice_tank.water_mass_kg:.0f} kg")
    
    with st.expander("🌍 Environment"):
        col1, col2 = st.columns(2)
        with col1:
            config.environment.ambient_temp_c = st.number_input("Ambient Temp (°C)", -10.0, 50.0, float(config.environment.ambient_temp_c))
        with col2:
            config.environment.daily_solar_kwh_per_m2 = st.number_input("Daily Solar (kWh/m²/day)", 2.0, 10.0, float(config.environment.daily_solar_kwh_per_m2), 0.5)
    
    st.session_state.config = config

elif page == "Solar Analysis":
    st.title("Solar Analysis")
    st.markdown("### Can solar power the compressor?")
    
    irradiance = generate_irradiance_profile(config.environment.daily_solar_kwh_per_m2)
    hours = np.arange(24)
    pv_power = np.array([calculate_pv_power(G, config.solar.array_power_w, config.assumptions.pv_derating) for G in irradiance])
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Peak PV Power", f"{pv_power.max():.0f} W")
    col2.metric("Daily Energy", f"{np.sum(pv_power)/1000:.1f} kWh")
    runtime = np.sum(pv_power >= config.compressor.rated_power_w * 0.7)
    col3.metric("Compressor Runtime", f"{runtime:.0f} hours")
    
    fig = make_subplots(rows=2, cols=1, subplot_titles=("Solar Irradiance", "PV Power Output"))
    fig.add_trace(go.Scatter(x=hours, y=irradiance, fill='tozeroy', name="Irradiance", line=dict(color='gold')), row=1, col=1)
    fig.add_trace(go.Scatter(x=hours, y=pv_power, name="PV Power", line=dict(color='blue')), row=2, col=1)
    fig.add_hline(y=config.compressor.rated_power_w, line_dash="dash", line_color="red", annotation_text="Compressor", row=2, col=1)
    fig.update_xaxes(title_text="Hour", row=2, col=1)
    fig.update_yaxes(title_text="W/m²", row=1, col=1)
    fig.update_yaxes(title_text="W", row=2, col=1)
    fig.update_layout(height=600, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    if runtime >= 4:
        st.success(f"✅ Compressor can run {runtime:.0f} hours - sufficient for ice production")
    else:
        st.warning(f"⚠️ Only {runtime:.0f} hours runtime - may need more PV capacity")

elif page == "Ice Production":
    st.title("Ice Production")
    st.markdown("### How much ice can be produced?")
    
    cooling_w = calculate_cooling_capacity(config.compressor.rated_power_w, config.assumptions.compressor_cop)
    ice_rate = calculate_ice_production_rate(cooling_w)
    runtime = 8
    daily_ice = ice_rate * runtime
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Cooling Capacity", f"{cooling_w:.0f} W")
    col2.metric("Ice Production Rate", f"{ice_rate:.1f} kg/h")
    col3.metric("Daily Ice (@8h)", f"{daily_ice:.1f} kg")
    
    fraction = daily_ice / config.ice_tank.water_mass_kg if config.ice_tank.water_mass_kg > 0 else 0
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=fraction * 100,
        title={'text': "Daily Freeze Fraction (%)"},
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "lightblue"},
               'steps': [
                   {'range': [0, 50], 'color': "lightgray"},
                   {'range': [50, 80], 'color': "lightyellow"},
                   {'range': [80, 100], 'color': "lightgreen"}],
               'threshold': {'line': {'color': "red", 'width': 4}, 'value': 80}}))
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    storage_kwh = config.ice_tank.water_mass_kg * 334.0 / 3600.0
    st.info(f"Thermal storage capacity: {storage_kwh:.1f} kWh when fully frozen")

elif page == "Daily Simulation":
    st.title("Daily Simulation")
    st.markdown("### 24-hour system behavior")
    
    if st.button("▶️ Run Simulation", type="primary"):
        with st.spinner("Running simulation..."):
            hours = np.arange(24)
            irradiance = generate_irradiance_profile(config.environment.daily_solar_kwh_per_m2)
            pv_power = np.array([calculate_pv_power(G, config.solar.array_power_w, config.assumptions.pv_derating) for G in irradiance])
            comp_running = pv_power >= config.compressor.rated_power_w * 0.7
            
            ice_mass = np.zeros(24)
            for h in range(1, 24):
                if comp_running[h]:
                    cooling_w = calculate_cooling_capacity(config.compressor.rated_power_w, config.assumptions.compressor_cop)
                    ice_rate = calculate_ice_production_rate(cooling_w)
                    ice_mass[h] = min(ice_mass[h-1] + ice_rate, config.ice_tank.water_mass_kg)
                else:
                    ice_mass[h] = ice_mass[h-1]
            
            outlet_temp = calculate_air_outlet_temp(config.environment.ambient_temp_c, config.assumptions.hx_effectiveness)
            
            fig = make_subplots(rows=3, cols=1, subplot_titles=("PV & Compressor Power", "Ice Mass", "Performance"))
            fig.add_trace(go.Scatter(x=hours, y=pv_power, name="PV Power", line=dict(color='blue')), row=1, col=1)
            fig.add_trace(go.Scatter(x=hours, y=comp_running * config.compressor.rated_power_w, name="Compressor", fill='tozeroy', line=dict(color='red')), row=1, col=1)
            fig.add_trace(go.Scatter(x=hours, y=ice_mass, name="Ice Mass", fill='tozeroy', line=dict(color='lightblue')), row=2, col=1)
            fig.add_trace(go.Scatter(x=hours, y=[outlet_temp]*24, name="Outlet Temp", line=dict(color='cyan')), row=3, col=1)
            fig.update_xaxes(title_text="Hour", row=3, col=1)
            fig.update_yaxes(title_text="W", row=1, col=1)
            fig.update_yaxes(title_text="kg", row=2, col=1)
            fig.update_yaxes(title_text="°C", row=3, col=1)
            fig.update_layout(height=900, showlegend=True)
            st.plotly_chart(fig, use_container_width=True)
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Max Ice", f"{ice_mass.max():.1f} kg")
            col2.metric("Runtime", f"{comp_running.sum():.0f} h")
            col3.metric("Outlet Temp", f"{outlet_temp:.1f} °C")

elif page == "Validation":
    st.title("Validation Dashboard")
    st.markdown("### Is the design ready for prototyping?")
    
    irradiance = generate_irradiance_profile(config.environment.daily_solar_kwh_per_m2)
    pv_power = np.array([calculate_pv_power(G, config.solar.array_power_w, config.assumptions.pv_derating) for G in irradiance])
    runtime = np.sum(pv_power >= config.compressor.rated_power_w * 0.7)
    
    cooling_w = calculate_cooling_capacity(config.compressor.rated_power_w, config.assumptions.compressor_cop)
    ice_rate = calculate_ice_production_rate(cooling_w)
    daily_ice = ice_rate * runtime
    fraction = daily_ice / config.ice_tank.water_mass_kg if config.ice_tank.water_mass_kg > 0 else 0
    
    outlet_temp = calculate_air_outlet_temp(config.environment.ambient_temp_c, config.assumptions.hx_effectiveness)
    
    checks = [
        ("Solar System", runtime >= 4, f"{runtime:.1f} h", "4 h"),
        ("Ice Production", fraction >= 0.7, f"{fraction*100:.0f}%", "70%"),
        ("Cooling Power", cooling_w >= 500, f"{cooling_w:.0f} W", "500 W"),
        ("Air Temperature", outlet_temp <= config.air_delivery.target_outlet_temp_c, f"{outlet_temp:.1f}°C", f"{config.air_delivery.target_outlet_temp_c:.0f}°C")
    ]
    
    passed = sum(1 for _, p, _, _ in checks if p)
    
    if passed == 4:
        st.success("## ✅ READY FOR PROTOTYPE")
        st.markdown("All validation checks passed. System design meets requirements.")
    elif passed >= 3:
        st.info("## 🟢 PROMISING")
        st.markdown(f"{passed}/4 checks passed. Minor adjustments recommended.")
    elif passed >= 2:
        st.warning("## 🟡 POSSIBLE")
        st.markdown(f"{passed}/4 checks passed. Significant improvements needed.")
    else:
        st.error("## ❌ NOT FEASIBLE")
        st.markdown(f"Only {passed}/4 checks passed. Major redesign required.")
    
    st.markdown("---")
    st.markdown("### Detailed Checks")
    
    for name, passed_check, actual, threshold in checks:
        col1, col2, col3 = st.columns([2, 1, 2])
        with col1:
            if passed_check:
                st.success(f"✅ {name}")
            else:
                st.error(f"❌ {name}")
        with col2:
            st.metric("Actual", actual)
        with col3:
            st.write(f"Threshold: {threshold}")

st.sidebar.markdown("---")
st.sidebar.markdown("**SEPT** | v0.1.0")
