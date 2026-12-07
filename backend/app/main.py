import asyncio
from contextlib import asynccontextmanager
import random
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import AsyncSessionLocal, Base, engine
from app.routers import advisory, health, mandi, marketplace
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(_: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    async with AsyncSessionLocal() as session:
        await seed_initial_data(session)
    yield


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="AI-Powered Precision Agriculture, Mandi Price Forecasting & Direct Marketplace API",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(mandi.router, prefix="/api/v1")
app.include_router(advisory.router, prefix="/api/v1")
app.include_router(marketplace.router, prefix="/api/v1")


LIVE_ALERTS = [
    {"type": "PRICE_SURGE", "region": "Kolar APMC", "message": "Tomato Grade-A arrivals down 14%; modal price +6.2%"},
    {"type": "WEATHER", "region": "Mandya Belt", "message": "Light evening showers expected in 18h — pause Paddy irrigation"},
    {"type": "COLD_CHAIN", "region": "Tumakuru Hub", "message": "42 MT cold-storage capacity available at INR 1.80/kg/week"},
    {"type": "DEMAND", "region": "Bengaluru Retail", "message": "Direct FPO procurement open for Organic Ragi at INR 4,150/qtl"},
]


@app.websocket("/ws/alerts")
async def websocket_alerts(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            alert = random.choice(LIVE_ALERTS)
            await websocket.send_json(alert)
            await asyncio.sleep(5)
    except WebSocketDisconnect:
        return
