"use client";

import { useEffect, useState } from "react";
import { Snowflake, Gavel, PlusCircle } from "lucide-react";
import {
  createListing,
  fetchListings,
  placeBid,
  toggleColdStorage,
  type HarvestListing,
} from "@/lib/api";

export function MarketplacePanel() {
  const [listings, setListings] = useState<HarvestListing[]>([]);
  const [bidValues, setBidValues] = useState<Record<number, string>>({});
  const [newCrop, setNewCrop] = useState({
    farmer_name: "",
    village: "",
    crop: "Tomato",
    quantity_quintals: 10,
    asking_price_inr: 2600,
  });
  const [error, setError] = useState<string | null>(null);

  async function load() {
    const data = await fetchListings();
    setListings(data);
  }

  useEffect(() => {
    load();
  }, []);

  async function handleCreate(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    await createListing({ ...newCrop, grade: "Grade A" });
    setNewCrop({ ...newCrop, farmer_name: "", village: "" });
    await load();
  }

  async function handleBid(id: number) {
    setError(null);
    const val = Number(bidValues[id]);
    if (!val) return;
    try {
      await placeBid(id, val);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Bid failed");
    }
  }

  async function handleColdStorage(id: number) {
    await toggleColdStorage(id);
    await load();
  }

  return (
    <section className="rounded-2xl border border-emerald-900/10 bg-white p-6 shadow-sm">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="text-lg font-semibold text-emerald-950">Direct Farm-to-Buyer Marketplace & Cold Chain</h2>
          <p className="text-sm text-slate-500">
            Zero-middleman harvest auctions with one-click cold storage booking.
          </p>
        </div>
      </div>

      {error && (
        <div className="mt-3 rounded-lg bg-rose-50 px-3 py-2 text-xs font-medium text-rose-800">{error}</div>
      )}

      <form onSubmit={handleCreate} className="mt-4 grid gap-2.5 rounded-xl bg-slate-50 p-4 sm:grid-cols-5">
        <input
          required
          placeholder="Farmer Name"
          value={newCrop.farmer_name}
          onChange={(e) => setNewCrop({ ...newCrop, farmer_name: e.target.value })}
          className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm"
        />
        <input
          required
          placeholder="Village / Taluk"
          value={newCrop.village}
          onChange={(e) => setNewCrop({ ...newCrop, village: e.target.value })}
          className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm"
        />
        <select
          value={newCrop.crop}
          onChange={(e) => setNewCrop({ ...newCrop, crop: e.target.value })}
          className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm"
        >
          {["Tomato", "Onion", "Ragi", "Paddy", "Coffee"].map((c) => (
            <option key={c}>{c}</option>
          ))}
        </select>
        <input
          type="number"
          min={1}
          placeholder="Ask ₹/qtl"
          value={newCrop.asking_price_inr}
          onChange={(e) => setNewCrop({ ...newCrop, asking_price_inr: Number(e.target.value) })}
          className="rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm"
        />
        <button
          type="submit"
          className="inline-flex items-center justify-center gap-1.5 rounded-lg bg-emerald-700 px-3 py-2 text-sm font-semibold text-white hover:bg-emerald-800"
        >
          <PlusCircle className="h-4 w-4" /> List Harvest
        </button>
      </form>

      <div className="mt-5 grid gap-3 md:grid-cols-3">
        {listings.map((item) => (
          <div key={item.id} className="flex flex-col justify-between rounded-xl border border-slate-200 p-4">
            <div>
              <div className="flex items-center justify-between">
                <span className="rounded-md bg-emerald-100 px-2 py-0.5 text-xs font-semibold text-emerald-900">
                  {item.crop} • {item.grade}
                </span>
                <span className="text-xs text-slate-500">{item.quantity_quintals} qtl</span>
              </div>
              <h3 className="mt-2 font-semibold text-slate-900">{item.farmer_name}</h3>
              <p className="text-xs text-slate-500">{item.village}</p>
              <div className="mt-3 flex items-baseline justify-between text-sm">
                <span className="text-slate-600">Ask: ₹{item.asking_price_inr.toLocaleString()}</span>
                <span className="font-semibold text-emerald-700">
                  Best Bid: {item.highest_bid_inr ? `₹${item.highest_bid_inr.toLocaleString()}` : "None yet"}
                </span>
              </div>
            </div>

            <div className="mt-4 space-y-2 border-t border-slate-100 pt-3">
              <div className="flex gap-2">
                <input
                  type="number"
                  placeholder="Bid ₹/qtl"
                  value={bidValues[item.id] ?? ""}
                  onChange={(e) => setBidValues({ ...bidValues, [item.id]: e.target.value })}
                  className="w-full rounded-lg border border-slate-300 px-2.5 py-1.5 text-xs"
                />
                <button
                  onClick={() => handleBid(item.id)}
                  className="inline-flex shrink-0 items-center gap-1 rounded-lg bg-slate-900 px-3 py-1.5 text-xs font-semibold text-white hover:bg-slate-800"
                >
                  <Gavel className="h-3.5 w-3.5" /> Bid
                </button>
              </div>
              <button
                onClick={() => handleColdStorage(item.id)}
                className={`flex w-full items-center justify-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-medium transition ${
                  item.cold_storage_booked
                    ? "bg-sky-100 text-sky-900"
                    : "bg-slate-100 text-slate-700 hover:bg-slate-200"
                }`}
              >
                <Snowflake className="h-3.5 w-3.5" />
                {item.cold_storage_booked ? "Cold Storage Reserved" : "Reserve Cold Storage"}
              </button>
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
