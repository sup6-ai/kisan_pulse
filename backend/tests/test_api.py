import pytest
from httpx import ASGITransport, AsyncClient
from app.main import app


@pytest.mark.asyncio
async def test_health_and_forecast() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        health_res = await client.get("/api/v1/health")
        assert health_res.status_code == 200
        assert health_res.json()["status"] == "ok"

        forecast_res = await client.get("/api/v1/mandi/forecast?crop=Tomato")
        assert forecast_res.status_code == 200
        data = forecast_res.json()
        assert data["crop"] == "Tomato"
        assert len(data["series"]) == 14
        assert data["action_signal"] in {"HOLD_FOR_HIGHER_PRICE", "SELL_NOW", "GRADUAL_SELL"}


@pytest.mark.asyncio
async def test_soil_advisory_and_marketplace() -> None:
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        soil_res = await client.post(
            "/api/v1/advisory/soil",
            json={
                "farmer_name": "Ramesh Kumar",
                "crop": "Tomato",
                "acres": 2.5,
                "nitrogen_kg_ha": 70,
                "phosphorus_kg_ha": 40,
                "potassium_kg_ha": 95,
                "ph": 5.4,
                "moisture_pct": 45,
            },
        )
        assert soil_res.status_code == 200
        soil_data = soil_res.json()
        assert soil_data["health_score"] < 80
        assert len(soil_data["deficiencies"]) >= 3

        list_res = await client.post(
            "/api/v1/marketplace/listings",
            json={
                "farmer_name": "Suresh Reddy",
                "village": "Chikkaballapur",
                "crop": "Tomato",
                "grade": "Grade A",
                "quantity_quintals": 18,
                "asking_price_inr": 2800,
            },
        )
        assert list_res.status_code == 201
        listing_id = list_res.json()["id"]

        bid_res = await client.post(
            f"/api/v1/marketplace/listings/{listing_id}/bid",
            json={"bid_price_inr": 2850},
        )
        assert bid_res.status_code == 200
        assert bid_res.json()["highest_bid_inr"] == 2850
