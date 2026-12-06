"use client";

import { useEffect, useState } from "react";
import { Radio } from "lucide-react";
import { WS_BASE } from "@/lib/api";

interface AlertItem {
  type: string;
  region: string;
  message: string;
}

export function LiveAlertTicker() {
  const [alert, setAlert] = useState<AlertItem>({
    type: "LIVE",
    region: "Karnataka Grid",
    message: "Connecting to real-time mandi & weather telemetry...",
  });
  const [connected, setConnected] = useState(false);

  useEffect(() => {
    const ws = new WebSocket(`${WS_BASE}/ws/alerts`);
    ws.onopen = () => setConnected(true);
    ws.onmessage = (event) => {
      try {
        setAlert(JSON.parse(event.data));
      } catch {
        // ignore malformed frames
      }
    };
    ws.onclose = () => setConnected(false);
    return () => ws.close();
  }, []);

  return (
    <div className="flex items-center justify-between gap-3 rounded-xl border border-emerald-200 bg-emerald-950 px-4 py-2.5 text-sm text-emerald-50 shadow-sm">
      <div className="flex items-center gap-2.5 overflow-hidden">
        <span className="inline-flex shrink-0 items-center gap-1.5 rounded-full bg-emerald-800 px-2.5 py-0.5 text-xs font-semibold text-emerald-200">
          <Radio className={`h-3.5 w-3.5 ${connected ? "animate-pulse text-emerald-400" : "text-amber-300"}`} />
          {alert.region}
        </span>
        <p className="truncate font-medium">{alert.message}</p>
      </div>
      <span className="hidden shrink-0 text-xs text-emerald-300 sm:inline">
        {connected ? "WebSocket Live" : "Reconnecting..."}
      </span>
    </div>
  );
}
