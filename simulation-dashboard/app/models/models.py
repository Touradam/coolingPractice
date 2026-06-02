from pydantic import BaseModel, ConfigDict, Field

class SolarConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    panel_power_w: float = Field(default=400.0, ge=50.0, le=1000.0)
    panel_vmp: float = Field(default=40.0, ge=10.0, le=100.0)
    panel_imp: float = Field(default=10.0, ge=1.0, le=50.0)
    num_panels_series: int = Field(default=2, ge=1, le=20)
    num_panels_parallel: int = Field(default=1, ge=1, le=10)
    
    @property
    def total_panels(self) -> int:
        return self.num_panels_series * self.num_panels_parallel
    
    @property
    def array_power_w(self) -> float:
        return self.panel_power_w * self.total_panels

class CompressorConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    rated_voltage_v: float = Field(default=48.0, ge=12.0, le=400.0)
    rated_power_w: float = Field(default=600.0, ge=50.0, le=5000.0)
    rated_cooling_capacity_w: float = Field(default=1800.0, ge=100.0, le=10000.0)

class IceTankConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    volume_m3: float = Field(default=0.5, ge=0.05, le=5.0)
    initial_water_temp_c: float = Field(default=25.0, ge=0.0, le=50.0)
    
    @property
    def water_mass_kg(self) -> float:
        return self.volume_m3 * 1000.0

class AirDeliveryConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    pump_flow_rate_l_per_s: float = Field(default=20.0, ge=1.0, le=200.0)
    target_outlet_temp_c: float = Field(default=18.0, ge=5.0, le=25.0)

class EnvironmentConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    ambient_temp_c: float = Field(default=30.0, ge=-10.0, le=50.0)
    daily_solar_kwh_per_m2: float = Field(default=6.5, ge=2.0, le=10.0)

class AssumptionSet(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    pv_derating: float = Field(default=0.85, ge=0.5, le=1.0)
    compressor_cop: float = Field(default=3.0, ge=1.5, le=6.0)
    hx_effectiveness: float = Field(default=0.7, ge=0.3, le=0.95)

class SystemConfig(BaseModel):
    model_config = ConfigDict(validate_assignment=True)
    solar: SolarConfig = SolarConfig()
    compressor: CompressorConfig = CompressorConfig()
    ice_tank: IceTankConfig = IceTankConfig()
    air_delivery: AirDeliveryConfig = AirDeliveryConfig()
    environment: EnvironmentConfig = EnvironmentConfig()
    assumptions: AssumptionSet = AssumptionSet()
