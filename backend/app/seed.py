import math
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import HarvestListing, MandiPrice



async def seed_initial_data(db: AsyncSession) -> None:
    existing = await db.execute(select(MandiPrice).limit(1))
    if existing.scalar_one_or_none() is not None:
        return

    crop_configs = [
        ("Tomato", "Kolar APMC", 2450.0, 18.0, 140.0),
        ("Onion", "Yeshwanthpur APMC", 3100.0, -12.0, 95.0),
        ("Ragi", "Tumakuru APMC", 3850.0, 6.0, 45.0),
        ("Paddy", "Mandya APMC", 2320.0, 8.0, 60.0),
        ("Coffee", "Chikkamagaluru", 18400.0, 45.0, 320.0),
    ]

    prices: list[MandiPrice] = []
    for crop, mandi, base, slope, amp in crop_configs:
        for offset in range(-21, 1):
            seasonal = amp * math.sin(2 * math.pi * offset / 7.0)
            modal = round(base + slope * (offset + 21) + seasonal, 2)
            prices.append(
                MandiPrice(
                    crop=crop,
                    mandi=mandi,
                    state="Karnataka",
                    day_offset=offset,
                    modal_price_inr=modal,
                    arrivals_tonnes=round(18.0 + abs(seasonal) * 0.08, 1),
                )
            )

    listings = [
        HarvestListing(
            farmer_name="Basavaraj Gowda",
            village="Mulbagal, Kolar",
            crop="Tomato",
            grade="Grade A",
            quantity_quintals=24.0,
            asking_price_inr=2750.0,
            highest_bid_inr=2680.0,
            status="OPEN",
            cold_storage_booked=False,
        ),
        HarvestListing(
            farmer_name="Lakshmi Devi",
            village="Gubbi, Tumakuru",
            crop="Ragi",
            grade="Organic",
            quantity_quintals=15.0,
            asking_price_inr=4100.0,
            highest_bid_inr=4050.0,
            status="OPEN",
            cold_storage_booked=True,

        ),
        HarvestListing(
            farmer_name="Mahesh Patil",
            village="Maddur, Mandya",
            crop="Paddy",
            grade="Grade A",
            quantity_quintals=40.0,
            asking_price_inr=2480.0,
            highest_bid_inr=None,
            status="OPEN",
            cold_storage_booked=False,
        ),
    ]
       

    db.add_all(prices)
    db.add_all(listings)
    await db.commit()
