import { Sprout } from "lucide-react";
import { LiveAlertTicker } from "@/components/LiveAlertTicker";
import { MandiForecastChart } from "@/components/MandiForecastChart";
import { SoilAdvisoryPanel } from "@/components/SoilAdvisoryPanel";
import { MarketplacePanel } from "@/components/MarketplacePanel";

export default function HomePage() {
  return (
    <main className="mx-auto max-w-7xl space-y-6 px-4 py-8 sm:px-6 lg:px-8">
      <header className="flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-700 text-white shadow-sm">
            <Sprout className="h-6 w-6" />
          </div>
          <div>
            <h1 className="text-2xl font-bold tracking-tight text-emerald-950">KisanPulse</h1>
            <p className="text-sm text-slate-600">
              AI Precision Agriculture, Mandi Price Forecasting & Direct Marketplace
            </p>
          </div>
        </div>
        <div className="flex items-center gap-2 text-xs font-medium text-emerald-900">
          <span className="rounded-full bg-emerald-100 px-3 py-1">Next.js 15 + TS</span>
          <span className="rounded-full bg-emerald-100 px-3 py-1">FastAPI + scikit-learn</span>
          <span className="rounded-full bg-emerald-100 px-3 py-1">PostgreSQL + Redis</span>
        </div>
      </header>

      <LiveAlertTicker />

      <div className="grid gap-6 lg:grid-cols-12">
        <div className="lg:col-span-7">
          <MandiForecastChart />
        </div>
        <div className="lg:col-span-5">
          <SoilAdvisoryPanel />
        </div>
      </div>

      <MarketplacePanel />
    </main>
  );
}
