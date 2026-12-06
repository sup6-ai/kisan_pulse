from datetime import date, timedelta
import numpy as np
from sklearn.linear_model import Ridge


def build_features(days: np.ndarray) -> np.ndarray:
    """Create trend + weekly harmonic features for short-horizon mandi forecasting."""
    return np.column_stack(
        [
            days,
            np.sin(2 * np.pi * days / 7.0),
            np.cos(2 * np.pi * days / 7.0),
            np.sin(2 * np.pi * days / 14.0),
        ]
    )


def forecast_mandi_prices(
    historical_offsets: list[int],
    historical_prices: list[float],
    horizon_days: int = 7,
) -> dict:
    """Fit a regularized Ridge model on historical mandi prices and forecast 7 days ahead."""
    x_hist = np.array(historical_offsets, dtype=float)
    y_hist = np.array(historical_prices, dtype=float)

    order = np.argsort(x_hist)
    x_hist = x_hist[order]
    y_hist = y_hist[order]

    X_train = build_features(x_hist)
    model = Ridge(alpha=2.5)
    model.fit(X_train, y_hist)

    train_preds = model.predict(X_train)
    residuals = y_hist - train_preds
    sigma = float(np.std(residuals)) if len(residuals) > 2 else float(y_hist[-1] * 0.03)
    sigma = max(sigma, float(y_hist[-1] * 0.015))

    today = date.today()
    series: list[dict] = []

    for offset, actual in zip(x_hist[-7:], y_hist[-7:], strict=True):
        d = today + timedelta(days=int(offset))
        series.append(
            {
                "day_label": d.strftime("%b %d"),
                "predicted_price_inr": round(float(actual), 2),
                "lower_bound_inr": round(float(actual), 2),
                "upper_bound_inr": round(float(actual), 2),
                "is_forecast": False,
            }
        )

    future_offsets = np.arange(1, horizon_days + 1, dtype=float)
    X_future = build_features(future_offsets)
    future_preds = model.predict(X_future)

    for idx, (offset, pred) in enumerate(zip(future_offsets, future_preds, strict=True), start=1):
        d = today + timedelta(days=int(offset))
        spread = 1.28 * sigma * np.sqrt(1 + idx * 0.12)
        pred_val = max(float(pred), 200.0)
        series.append(
            {
                "day_label": d.strftime("%b %d"),
                "predicted_price_inr": round(pred_val, 2),
                "lower_bound_inr": round(max(pred_val - spread, 150.0), 2),
                "upper_bound_inr": round(pred_val + spread, 2),
                "is_forecast": True,
            }
        )

    current_price = float(y_hist[-1])
    avg_forecast = float(np.mean([p["predicted_price_inr"] for p in series if p["is_forecast"]]))
    change_pct = ((avg_forecast - current_price) / current_price) * 100.0

    if change_pct >= 3.0:
        signal = "HOLD_FOR_HIGHER_PRICE"
        rationale = (
            f"Model projects +{change_pct:.1f}% upward momentum over 7 days. "
            "Consider booking cold storage to avoid distress selling today."
        )
    elif change_pct <= -3.0:
        signal = "SELL_NOW"
        rationale = (
            f"Model projects {change_pct:.1f}% softening over 7 days due to supply arrivals. "
            "Lock in current mandi rates or accept active buyer bids."
        )
    else:
        signal = "GRADUAL_SELL"
        rationale = (
            f"Prices are stable ({change_pct:+.1f}%). "
            "Sell 50% at current modal price and monitor arrivals mid-week."
        )

    return {
        "current_price_inr": round(current_price, 2),
        "seven_day_avg_forecast_inr": round(avg_forecast, 2),
        "expected_change_pct": round(change_pct, 2),
        "action_signal": signal,
        "rationale": rationale,
        "series": series,
    }
