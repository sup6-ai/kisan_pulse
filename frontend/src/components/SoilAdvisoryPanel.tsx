"use client";

import { useState } from "react";
import { Sprout, Droplets, FlaskConical } from "lucide-react";
import { analyzeSoil, type SoilAdvisoryResponse } from "@/lib/api";

export function SoilAdvisoryPanel() {
  const [form, setForm] = useState({
    farmer_name: "Anand Gowda",
    crop: "Tomato",
    acres: 2.5,
    nitrogen_kg_ha: 75,
    phosphorus_kg_ha: 42,
    potassium_kg_ha: 90,
    ph: 5.6,
    moisture_pct: 48,
  });
  const [result, setResult] = useState<SoilAdvisoryResponse | null>(null);
  const [submitting, setSubmitting] = useState(false);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setSubmitting(true);
    try {
      const data = await analyzeSoil(form);
      setResult(data);
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <section className="rounded-2xl border border-emerald-900/10 bg-white p-6 shadow-sm">
      <div className="flex items-center gap-2">
        <FlaskConical className="h-5 w-5 text-emerald-700" />
        <h2 className="text-lg font-semibold text-emerald-950">AI Soil & Crop Health Diagnostic</h2>
      </div>
      <p className="mt-1 text-sm text-slate-500">
        Enter soil test card NPK, pH, and moisture readings for precision fertilizer & irrigation advice.
      </p>

      <form onSubmit={handleSubmit} className="mt-5 grid gap-3 sm:grid-cols-2">
        <label className="text-xs font-medium text-slate-700">
          Crop
          <select
            value={form.crop}
            onChange={(e) => setForm({ ...form, crop: e.target.value })}
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          >
            {["Tomato", "Onion", "Ragi", "Paddy", "Coffee"].map((c) => (
              <option key={c} value={c}>
                {c}
              </option>
            ))}
          </select>
        </label>

        <label className="text-xs font-medium text-slate-700">
          Farm Size (Acres)
          <input
            type="number"
            step="0.5"
            value={form.acres}
            onChange={(e) => setForm({ ...form, acres: Number(e.target.value) })}
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </label>

        <label className="text-xs font-medium text-slate-700">
          Nitrogen (kg/ha)
          <input
            type="number"
            value={form.nitrogen_kg_ha}
            onChange={(e) => setForm({ ...form, nitrogen_kg_ha: Number(e.target.value) })}
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </label>

        <label className="text-xs font-medium text-slate-700">
          Phosphorus (kg/ha)
          <input
            type="number"
            value={form.phosphorus_kg_ha}
            onChange={(e) => setForm({ ...form, phosphorus_kg_ha: Number(e.target.value) })}
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </label>

        <label className="text-xs font-medium text-slate-700">
          Potassium (kg/ha)
          <input
            type="number"
            value={form.potassium_kg_ha}
            onChange={(e) => setForm({ ...form, potassium_kg_ha: Number(e.target.value) })}
            className="mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm"
          />
        </label>

        <label className="text-xs font-medium text-slate-700">
          Soil pH / Moisture %
          <div className="mt-1 flex gap-2">
            <input
              type="number"
              step="0.1"
              value={form.ph}
              onChange={(e) => setForm({ ...form, ph: Number(e.target.value) })}
              className="w-1/2 rounded-lg border border-slate-300 px-3 py-2 text-sm"
              placeholder="pH"
            />
            <input
              type="number"
              value={form.moisture_pct}
              onChange={(e) => setForm({ ...form, moisture_pct: Number(e.target.value) })}
              className="w-1/2 rounded-lg border border-slate-300 px-3 py-2 text-sm"
              placeholder="%"
            />
          </div>
        </label>

        <button
          type="submit"
          disabled={submitting}
          className="sm:col-span-2 mt-1 rounded-xl bg-emerald-700 px-4 py-2.5 text-sm font-semibold text-white transition hover:bg-emerald-800 disabled:opacity-60"
        >
          {submitting ? "Analyzing Soil Profile..." : "Generate Agronomy Plan"}
        </button>
      </form>

      {result && (
        <div className="mt-5 space-y-3 rounded-xl border border-emerald-200 bg-emerald-50/50 p-4 text-sm">
          <div className="flex items-center justify-between">
            <span className="font-semibold text-emerald-950">Soil Health Score: {result.health_score}/100</span>
            <span className="rounded-full bg-emerald-200 px-2.5 py-0.5 text-xs font-semibold text-emerald-900">
              {result.status}
            </span>
          </div>
          {result.deficiencies.length > 0 && (
            <ul className="list-disc pl-5 text-xs text-rose-800">
              {result.deficiencies.map((d, i) => (
                <li key={i}>{d}</li>
              ))}
            </ul>
          )}
          <div className="space-y-1 text-xs text-slate-700">
            <p className="flex items-center gap-1.5 font-semibold text-emerald-900">
              <Sprout className="h-4 w-4" /> Fertilizer & Organic Plan
            </p>
            {result.fertilizer_plan.map((item, i) => (
              <p key={i}>• {item}</p>
            ))}
          </div>
          <p className="flex items-start gap-1.5 text-xs text-sky-900">
            <Droplets className="mt-0.5 h-4 w-4 shrink-0" />
            <span>
              <strong>Irrigation & pH:</strong> {result.irrigation_advice} {result.ph_correction}
            </span>
          </p>
        </div>
      )}
    </section>
  );
}
