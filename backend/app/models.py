from datetime import datetime, timezone
from sqlalchemy import DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class MandiPrice(Base):
    __tablename__ = "mandi_prices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    crop: Mapped[str] = mapped_column(String(80), index=True)
    mandi: Mapped[str] = mapped_column(String(120), index=True)
    state: Mapped[str] = mapped_column(String(80), default="Karnataka")
    day_offset: Mapped[int] = mapped_column(Integer)
    modal_price_inr: Mapped[float] = mapped_column(Float)
    arrivals_tonnes: Mapped[float] = mapped_column(Float, default=12.0)


class HarvestListing(Base):
    __tablename__ = "harvest_listings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    farmer_name: Mapped[str] = mapped_column(String(120))
    village: Mapped[str] = mapped_column(String(120))
    crop: Mapped[str] = mapped_column(String(80), index=True)
    grade: Mapped[str] = mapped_column(String(20), default="Grade A")
    quantity_quintals: Mapped[float] = mapped_column(Float)
    asking_price_inr: Mapped[float] = mapped_column(Float)
    highest_bid_inr: Mapped[float | None] = mapped_column(Float, nullable=True)
    status: Mapped[str] = mapped_column(String(30), default="OPEN")
    cold_storage_booked: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )


class SoilReport(Base):
    __tablename__ = "soil_reports"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    farmer_name: Mapped[str] = mapped_column(String(120))
    crop: Mapped[str] = mapped_column(String(80))
    nitrogen_kg_ha: Mapped[float] = mapped_column(Float)
    phosphorus_kg_ha: Mapped[float] = mapped_column(Float)
    potassium_kg_ha: Mapped[float] = mapped_column(Float)
    ph: Mapped[float] = mapped_column(Float)
    moisture_pct: Mapped[float] = mapped_column(Float)
    recommendation_summary: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
