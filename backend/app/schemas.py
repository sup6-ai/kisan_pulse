from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class ForecastPoint(BaseModel):
    day_label: str
    predicted_price_inr: float
    lower_bound_inr: float
    upper_bound_inr: float
    is_forecast: bool


class MandiForecastResponse(BaseModel):
    crop: str
    mandi: str
    current_price_inr: float
    seven_day_avg_forecast_inr: float
    expected_change_pct: float
    action_signal: str
    rationale: str
    series: list[ForecastPoint]


class SoilAdvisoryRequest(BaseModel):
    farmer_name: str = Field(..., min_length=2, max_length=120)
    crop: str = Field(..., min_length=2, max_length=80)
    acres: float = Field(..., gt=0, le=500)
    nitrogen_kg_ha: float = Field(..., ge=0, le=600)
    phosphorus_kg_ha: float = Field(..., ge=0, le=300)
    potassium_kg_ha: float = Field(..., ge=0, le=600)
    ph: float = Field(..., ge=3.0, le=10.0)
    moisture_pct: float = Field(..., ge=0.0, le=100.0)


class SoilAdvisoryResponse(BaseModel):
    crop: str
    health_score: int
    status: str
    deficiencies: list[str]
    fertilizer_plan: list[str]
    irrigation_advice: str
    ph_correction: str


class HarvestListingCreate(BaseModel):
    farmer_name: str = Field(..., min_length=2, max_length=120)
    village: str = Field(..., min_length=2, max_length=120)
    crop: str = Field(..., min_length=2, max_length=80)
    grade: str = Field(default="Grade A")
    quantity_quintals: float = Field(..., gt=0)
    asking_price_inr: float = Field(..., gt=0)


class BidCreate(BaseModel):
    bid_price_inr: float = Field(..., gt=0)


class HarvestListingOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    farmer_name: str
    village: str
    crop: str
    grade: str
    quantity_quintals: float
    asking_price_inr: float
    highest_bid_inr: float | None
    status: str
    cold_storage_booked: bool
    created_at: datetime
