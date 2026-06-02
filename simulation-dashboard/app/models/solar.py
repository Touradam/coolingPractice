from pydantic import BaseModel, Field

class SolarConfig(BaseModel):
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
