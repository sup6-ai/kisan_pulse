import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "KisanPulse — AI Precision Agriculture & Direct Marketplace",
  description: "Mandi price forecasting, soil NPK diagnostics, and direct farm-to-buyer trading.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen antialiased">{children}</body>
    </html>
  );
}
