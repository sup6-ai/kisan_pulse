from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.ml.price_forecaster import forecast_mandi_prices
from app.models import MandiPrice
from app.schemas import MandiForecastResponse

router = APIRouter(prefix="/mandi", tags=["Mandi Intelligence"])


@router.get("/crops")
async def list_supported_crops(db: AsyncSession = Depends(get_db)) -> list[dict[str, str]]:
    result = await db.execute(select(MandiPrice.crop, MandiPrice.mandi).distinct())
    return [{"crop": row[0], "mandi": row[1]} for row in result.all()]


@router.get("/forecast", response_model=MandiForecastResponse)
async def get_crop_forecast(
    crop: str = Query(default="Tomato"),
    db: AsyncSession = Depends(get_db),
) -> MandiForecastResponse:
    stmt = (
        select(MandiPrice)
        .where(MandiPrice.crop.ilike(crop))
        .order_by(MandiPrice.day_offset.asc())
    )
    rows = (await db.execute(stmt)).scalars().all()
    if not rows:
        raise HTTPException(status_code=404, detail=f"No mandi history found for crop '{crop}'")

    offsets = [r.day_offset for r in rows]
    prices = [r.modal_price_inr for r in rows]
    forecast = forecast_mandi_prices(offsets, prices, horizon_days=7)

    return MandiForecastResponse(
        crop=rows[0].crop,
        mandi=rows[0].mandi,
        **forecast,
    )
