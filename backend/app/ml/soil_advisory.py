CROP_TARGETS = {
    "Tomato": {"N": (110, 150), "P": (55, 80), "K": (110, 150), "ph": (6.0, 7.0), "moisture": (55, 75)},
    "Onion": {"N": (90, 120), "P": (45, 65), "K": (80, 110), "ph": (6.0, 7.2), "moisture": (50, 70)},
    "Ragi": {"N": (50, 75), "P": (30, 45), "K": (35, 55), "ph": (5.5, 7.5), "moisture": (40, 60)},
    "Paddy": {"N": (100, 130), "P": (45, 65), "K": (50, 75), "ph": (5.5, 6.8), "moisture": (70, 90)},
    "Coffee": {"N": (120, 160), "P": (40, 60), "K": (120, 160), "ph": (5.5, 6.5), "moisture": (55, 75)},
}


def analyze_soil(
    crop: str,
    acres: float,
    nitrogen: float,
    phosphorus: float,
    potassium: float,
    ph: float,
    moisture: float,
) -> dict:
    targets = CROP_TARGETS.get(
        crop, {"N": (90, 120), "P": (45, 65), "K": (80, 110), "ph": (6.0, 7.2), "moisture": (50, 70)}
    )

    score = 100
    deficiencies: list[str] = []
    fertilizer_plan: list[str] = []
    ha = acres * 0.4047

    n_min, n_max = targets["N"]
    if nitrogen < n_min:
        gap = n_min - nitrogen
        urea_kg = round((gap / 0.46) * ha, 1)
        score -= 18
        deficiencies.append(f"Nitrogen low ({nitrogen:.0f} vs {n_min} kg/ha target)")
        fertilizer_plan.append(
            f"Apply {urea_kg} kg Urea (split into 2 doses) or {round(urea_kg * 3.2, 1)} kg Vermicompost for {acres} acres."
        )
    elif nitrogen > n_max:
        score -= 8
        deficiencies.append(f"Nitrogen excess ({nitrogen:.0f} kg/ha) — risk of vegetative overgrowth")

    p_min, _ = targets["P"]
    if phosphorus < p_min:
        gap = p_min - phosphorus
        dap_kg = round((gap / 0.46) * ha, 1)
        score -= 15
        deficiencies.append(f"Phosphorus low ({phosphorus:.0f} vs {p_min} kg/ha target)")
        fertilizer_plan.append(f"Basal dose: {dap_kg} kg DAP (or Rock Phosphate + PSB bio-fertilizer) for {acres} acres.")

    k_min, _ = targets["K"]
    if potassium < k_min:
        gap = k_min - potassium
        mop_kg = round((gap / 0.60) * ha, 1)
        score -= 15
        deficiencies.append(f"Potassium low ({potassium:.0f} vs {k_min} kg/ha target)")
        fertilizer_plan.append(f"Apply {mop_kg} kg Muriate of Potash (MOP) to improve fruit/grain quality.")

    ph_min, ph_max = targets["ph"]
    if ph < ph_min:
        score -= 15
        deficiencies.append(f"Acidic soil (pH {ph:.1f} < {ph_min})")
        ph_correction = f"Apply ~{round(250 * acres, 0):.0f} kg Agricultural Lime before next irrigation."
    elif ph > ph_max:
        score -= 15
        deficiencies.append(f"Alkaline soil (pH {ph:.1f} > {ph_max})")
        ph_correction = f"Apply ~{round(200 * acres, 0):.0f} kg Gypsum + green manure to buffer pH."
    else:
        ph_correction = f"Soil pH ({ph:.1f}) is optimal for {crop}."

    m_min, m_max = targets["moisture"]
    if moisture < m_min:
        score -= 12
        irrigation_advice = (
            f"Moisture ({moisture:.0f}%) is below {m_min}%. Run drip irrigation for 45 mins early morning; apply mulch."
        )
    elif moisture > m_max:
        score -= 10
        irrigation_advice = (
            f"Moisture ({moisture:.0f}%) is high (> {m_max}%). Pause irrigation for 48h and clear field drainage channels."
        )
    else:
        irrigation_advice = f"Soil moisture ({moisture:.0f}%) is in the optimal {m_min}-{m_max}% band."

    if not fertilizer_plan:
        fertilizer_plan.append("NPK levels are balanced. Maintain with foliar micronutrient spray (Zn + Boron) at flowering.")

    score = max(15, min(100, score))
    status = "Optimal" if score >= 80 else "Moderate Attention" if score >= 55 else "Critical Action Needed"

    return {
        "crop": crop,
        "health_score": score,
        "status": status,
        "deficiencies": deficiencies,
        "fertilizer_plan": fertilizer_plan,
        "irrigation_advice": irrigation_advice,
        "ph_correction": ph_correction,
    }
