# KisanPulse — AI Precision Agriculture & Direct-to-Market Platform

![Next.js 15](https://img.shields.io/badge/Next.js-15-black?logo=next.js)
![TypeScript](https://img.shields.io/badge/TypeScript-5-blue?logo=typescript)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql)
![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker)

**KisanPulse** is a full-stack AgriTech platform designed to help small and mid-scale farmers maximize crop revenue, prevent distress selling, and optimize soil health using machine learning, real-time market telemetry, and direct buyer-to-farm logistics.

## Core Capabilities

1. **Mandi Price Intelligence & 7-Day ML Forecasting**
   - Uses a `scikit-learn` Ridge Regression + seasonal harmonic feature pipeline to forecast 7-day mandi (wholesale market) prices with upper/lower confidence bounds and a clear **Sell Now vs. Hold** recommendation.
2. **AI Soil & Crop Health Advisory**
   - Evaluates N-P-K levels, soil pH, moisture, and crop stage to diagnose nutrient deficiencies, compute exact fertilizer/organic amendment dosages (kg/acre), and generate irrigation schedules.
3. **Direct Farm-to-Buyer Marketplace & Cold-Storage Booking**
   - Farmers list harvest lots directly for institutional/retail buyers, accept competitive bids, and reserve nearby cold-storage capacity when price forecasts indicate an upward trend.
4. **Real-Time WebSocket Market & Weather Ticker**
   - Streams live mandi price ticks and localized weather/pest alerts over FastAPI WebSockets (`/ws/alerts`).

## Architecture

```mermaid
flowchart LR
    U[Farmer / Buyer Browser] -->|HTTP & WebSocket| FE[Next.js 15 + TypeScript + Tailwind v4]
    FE -->|REST /api/v1 & WS| API[FastAPI Async Backend]
    API --> ML[scikit-learn Price Forecaster & Agronomy Engine]
    API -->|Async SQLAlchemy 2.0| PG[(PostgreSQL 16)]
    API -->|Price Cache & Pub/Sub| RD[(Redis 7)]
```

## Quick Start (Docker Compose)

```bash
cp .env.example .env
docker compose up --build
```

- **Frontend Dashboard**: `http://localhost:3000`
- **FastAPI Interactive Docs (Swagger)**: `http://localhost:8000/docs`

## Local Development (Without Docker)

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
*(By default, if `DATABASE_URL` is not set to Postgres, the backend falls back cleanly to local async SQLite `kisanpulse.db` for zero-friction local development.)*

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Run Tests
```bash
cd backend
pytest -v
```

## Resume Highlights

- Architected a containerized full-stack AgriTech platform with **Next.js 15 (App Router, TypeScript)**, **FastAPI (Async SQLAlchemy 2.0, Pydantic v2)**, **PostgreSQL 16**, and **Redis 7**.
- Built a **scikit-learn** time-series mandi price forecasting engine with seasonal harmonic features and confidence intervals to guide farmer sell/hold decisions.
- Implemented real-time **WebSocket** market/weather alert streaming and automated **GitHub Actions CI/CD** (`ruff`, `pytest`, `tsc --noEmit`, `next build`).
