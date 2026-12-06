from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.ml.soil_advisory import analyze_soil
from app.models import SoilReport
from app.schemas import SoilAdvisoryRequest, SoilAdvisoryResponse

router = APIRouter(prefix="/advisory", tags=["Soil & Crop AI"])


@router.post("/soil", response_model=SoilAdvisoryResponse)
async def run_soil_advisory(
    payload: SoilAdvisoryRequest,
    db: AsyncSession = Depends(get_db),
) -> SoilAdvisoryResponse:
    result = analyze_soil(
        crop=payload.crop,
        acres=payload.acres,
        nitrogen=payload.nitrogen_kg_ha,
        phosphorus=payload.phosphorus_kg_ha,
        potassium=payload.potassium_kg_ha,
        ph=payload.ph,
        moisture=payload.moisture_pct,
    )

    report = SoilReport(
        farmer_name=payload.farmer_name,
        crop=payload.crop,
        nitrogen_kg_ha=payload.nitrogen_kg_ha,
        phosphorus_kg_ha=payload.phosphorus_kg_ha,
        potassium_kg_ha=payload.potassium_kg_ha,
        ph=payload.ph,
        moisture_pct=payload.moisture_pct,
        recommendation_summary="; ".join(result["fertilizer_plan"]),
    )
    db.add(report)
    await db.commit()

    return SoilAdvisoryResponse(**result)
