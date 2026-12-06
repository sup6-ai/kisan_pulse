"use client";

import { useEffect, useState } from "react";
import { TrendingUp, TrendingDown, Minus } from "lucide-react";
import {
  Area,
  ComposedChart,
  Line,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
  CartesianGrid,
} from "recharts";
import { fetchForecast, type MandiForecast } from "@/lib/api";

const CROPS = ["Tomato", "Onion", "Ragi", "Paddy", "Coffee"];

export function MandiForecastChart() {
  const [crop, setCrop] = useState("Tomato");
  const [data, setData] = useState<MandiForecast | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    setLoading(true);
    fetchForecast(crop)
      .then((res) => {
        if (active) setData(res);
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [crop]);

  return (
    <section className="rounded-2xl border border-emerald-900/10 bg-white p-6 shadow-sm">
      <div className="flex flex-wrap items-center justify-between gap-4">
        <div>
          <h2 className="text-lg font-semibold text-emerald-950">Mandi Price Intelligence (7-Day ML Forecast)</h2>
          <p className="text-sm text-slate-500">
            Ridge regression + seasonal harmonic forecasting in INR per quintal (100 kg)
          </p>
        </div>
        <div className="flex flex-wrap gap-1.5">
          {CROPS.map((item) => (
            <button
              key={item}
              onClick={() => setCrop(item)}
              className={`rounded-lg px-3 py-1.5 text-sm font-medium transition ${
                crop === item
                  ? "bg-emerald-700 text-white shadow-sm"
                  : "bg-emerald-50 text-emerald-900 hover:bg-emerald-100"
              }`}
            >
              {item}
            </button>
          ))}
        </div>
      </div>

      {loading || !data ? (
        <div className="mt-6 flex h-72 items-center justify-center rounded-xl bg-slate-50 text-sm text-slate-500">
          Running ML price forecast...
        </div>
      ) : (
        <>
          <div className="mt-5 grid gap-4 sm:grid-cols-3">
            <div className="rounded-xl bg-emerald-50/70 p-4">
              <p className="text-xs font-medium uppercase tracking-wide text-emerald-800">Current Modal ({data.mandi})</p>
              <p className="mt-1 text-2xl font-bold text-emerald-950">₹{data.current_price_inr.toLocaleString()}</p>
            </div>
            <div className="rounded-xl bg-emerald-50/70 p-4">
              <p className="text-xs font-medium uppercase tracking-wide text-emerald-800">7-Day Avg Forecast</p>
              <p className="mt-1 flex items-center gap-2 text-2xl font-bold text-emerald-950">
                ₹{data.seven_day_avg_forecast_inr.toLocaleString()}
                <span
                  className={`inline-flex items-center gap-0.5 rounded-full px-2 py-0.5 text-xs font-semibold ${
                    data.expected_change_pct >= 0
                      ? "bg-emerald-200 text-emerald-900"
                      : "bg-rose-100 text-rose-800"
                  }`}
                >
                  {data.expected_change_pct > 0 ? (
                    <TrendingUp className="h-3.5 w-3.5" />
                  ) : data.expected_change_pct < 0 ? (
                    <TrendingDown className="h-3.5 w-3.5" />
                  ) : (
                    <Minus className="h-3.5 w-3.5" />
                  )}
                  {data.expected_change_pct > 0 ? "+" : ""}
                  {data.expected_change_pct}%
                </span>
              </p>
            </div>
            <div className="rounded-xl border border-amber-200 bg-amber-50/70 p-4">
              <p className="text-xs font-semibold uppercase tracking-wide text-amber-900">
                Signal: {data.action_signal.replaceAll("_", " ")}
              </p>
              <p className="mt-1 text-xs leading-relaxed text-amber-950">{data.rationale}</p>
            </div>
          </div>

          <div className="mt-6 h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <ComposedChart data={data.series}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
                <XAxis dataKey="day_label" tick={{ fontSize: 12 }} />
                <YAxis tick={{ fontSize: 12 }} domain={["auto", "auto"]} />
                <Tooltip />
                <Area
                  type="monotone"
                  dataKey="upper_bound_inr"
                  stroke="none"
                  fill="#bbf7d0"
                  fillOpacity={0.45}
                  name="Upper Bound (₹)"
                />
                <Line
                  type="monotone"
                  dataKey="predicted_price_inr"
                  stroke="#047857"
                  strokeWidth={3}
                  dot={{ r: 3 }}
                  name="Modal / Forecast (₹)"
                />
              </ComposedChart>
            </ResponsiveContainer>
          </div>
        </>
      )}
    </section>
  );
}
