from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import HarvestListing
from app.schemas import BidCreate, HarvestListingCreate, HarvestListingOut

router = APIRouter(prefix="/marketplace", tags=["Direct Marketplace"])


@router.get("/listings", response_model=list[HarvestListingOut])
async def list_harvests(db: AsyncSession = Depends(get_db)) -> list[HarvestListing]:
    result = await db.execute(select(HarvestListing).order_by(HarvestListing.id.desc()))
    return list(result.scalars().all())


@router.post("/listings", response_model=HarvestListingOut, status_code=201)
async def create_harvest_listing(
    payload: HarvestListingCreate,
    db: AsyncSession = Depends(get_db),
) -> HarvestListing:
    listing = HarvestListing(**payload.model_dump())
    db.add(listing)
    await db.commit()
    await db.refresh(listing)
    return listing


@router.post("/listings/{listing_id}/bid", response_model=HarvestListingOut)
async def place_bid(
    listing_id: int,
    payload: BidCreate,
    db: AsyncSession = Depends(get_db),
) -> HarvestListing:
    listing = await db.get(HarvestListing, listing_id)
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    if listing.status != "OPEN":
        raise HTTPException(status_code=400, detail="Listing is no longer open for bids")
    if listing.highest_bid_inr is not None and payload.bid_price_inr <= listing.highest_bid_inr:
        raise HTTPException(
            status_code=400,
            detail=f"Bid must exceed current highest bid of INR {listing.highest_bid_inr}",
        )
    listing.highest_bid_inr = payload.bid_price_inr
    await db.commit()
    await db.refresh(listing)
    return listing


@router.post("/listings/{listing_id}/cold-storage", response_model=HarvestListingOut)
async def toggle_cold_storage(
    listing_id: int,
    db: AsyncSession = Depends(get_db),
) -> HarvestListing:
    listing = await db.get(HarvestListing, listing_id)
    if not listing:
        raise HTTPException(status_code=404, detail="Listing not found")
    listing.cold_storage_booked = not listing.cold_storage_booked
    await db.commit()
    await db.refresh(listing)
    return listing
