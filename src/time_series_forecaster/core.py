"""Analytics engine for Time Series Forecaster.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    series = [float(v) for v in data["series"]]
    horizon = int(data.get("horizon", 3))
    alpha = float(data.get("alpha", 0.4))
    level = series[0]
    for value in series[1:]:
        level = alpha * value + (1 - alpha) * level
    trend = (series[-1] - series[0]) / max(len(series) - 1, 1)
    forecast = [round(level + trend * step, 4) for step in range(1, horizon + 1)]
    errors = [abs(series[i] - series[i - 1]) for i in range(1, len(series))]
    return {"forecast": forecast, "smoothed_level": round(level, 4),
            "estimated_trend": round(trend, 4), "mean_abs_change": round(statistics.fmean(errors), 4) if errors else 0.0}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    direction = "rising" if result["estimated_trend"] > 0 else "falling"
    return f"AI analyst: a {direction} series; next values are {result['forecast']}."
