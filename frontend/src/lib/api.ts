export const API_BASE =
  process.env.NEXT_PUBLIC_API_URL?.replace(/\/$/, "") || "http://localhost:8000";

export const WS_BASE =
  process.env.NEXT_PUBLIC_WS_URL?.replace(/\/$/, "") || "ws://localhost:8000";

export interface ForecastPoint {
  day_label: string;
  predicted_price_inr: number;
  lower_bound_inr: number;
  upper_bound_inr: number;
  is_forecast: boolean;
}

export interface MandiForecast {
  crop: string;
  mandi: string;
  current_price_inr: number;
  seven_day_avg_forecast_inr: number;
  expected_change_pct: number;
  action_signal: "HOLD_FOR_HIGHER_PRICE" | "SELL_NOW" | "GRADUAL_SELL";
  rationale: string;
  series: ForecastPoint[];
}

export interface SoilAdvisoryResponse {
  crop: string;
  health_score: number;
  status: string;
  deficiencies: string[];
  fertilizer_plan: string[];
  irrigation_advice: string;
  ph_correction: string;
}

export interface HarvestListing {
  id: number;
  farmer_name: string;
  village: string;
  crop: string;
  grade: string;
  quantity_quintals: number;
  asking_price_inr: number;
  highest_bid_inr: number | null;
  status: string;
  cold_storage_booked: boolean;
  created_at: string;
}

export async function fetchForecast(crop: string): Promise<MandiForecast> {
  const res = await fetch(`${API_BASE}/api/v1/mandi/forecast?crop=${encodeURIComponent(crop)}`, {
    cache: "no-store",
  });
  if (!res.ok) throw new Error("Failed to fetch mandi forecast");
  return res.json();
}

export async function analyzeSoil(payload: {
  farmer_name: string;
  crop: string;
  acres: number;
  nitrogen_kg_ha: number;
  phosphorus_kg_ha: number;
  potassium_kg_ha: number;
  ph: number;
  moisture_pct: number;
}): Promise<SoilAdvisoryResponse> {
  const res = await fetch(`${API_BASE}/api/v1/advisory/soil`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to analyze soil");
  return res.json();
}

export async function fetchListings(): Promise<HarvestListing[]> {
  const res = await fetch(`${API_BASE}/api/v1/marketplace/listings`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to load listings");
  return res.json();
}

export async function createListing(payload: {
  farmer_name: string;
  village: string;
  crop: string;
  grade: string;
  quantity_quintals: number;
  asking_price_inr: number;
}): Promise<HarvestListing> {
  const res = await fetch(`${API_BASE}/api/v1/marketplace/listings`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error("Failed to create listing");
  return res.json();
}

export async function placeBid(listingId: number, bidPriceInr: number): Promise<HarvestListing> {
  const res = await fetch(`${API_BASE}/api/v1/marketplace/listings/${listingId}/bid`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ bid_price_inr: bidPriceInr }),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Failed to place bid");
  }
  return res.json();
}

export async function toggleColdStorage(listingId: number): Promise<HarvestListing> {
  const res = await fetch(`${API_BASE}/api/v1/marketplace/listings/${listingId}/cold-storage`, {
    method: "POST",
  });
  if (!res.ok) throw new Error("Failed to update cold storage");
  return res.json();
}
