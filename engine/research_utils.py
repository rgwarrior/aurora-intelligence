"""Small, transparent utilities for educational market research."""
from __future__ import annotations
import math
import random
import statistics
from typing import Iterable, Sequence

def validate_prices(prices: Sequence[float]) -> list[float]:
    if len(prices) < 2:
        raise ValueError("At least two observations are required.")
    out = [float(x) for x in prices]
    if any(not math.isfinite(x) or x <= 0 for x in out):
        raise ValueError("Prices must be finite positive numbers.")
    return out

def simple_returns(prices: Sequence[float]) -> list[float]:
    p = validate_prices(prices)
    return [(p[i] / p[i-1]) - 1.0 for i in range(1, len(p))]

def max_drawdown(prices: Sequence[float]) -> float:
    p = validate_prices(prices)
    peak = p[0]
    worst = 0.0
    for value in p:
        peak = max(peak, value)
        worst = min(worst, value / peak - 1.0)
    return worst

def monte_carlo_terminal_values(
    start_value: float,
    historical_returns: Sequence[float],
    simulations: int = 20_000,
    periods: int = 252,
    seed: int = 7,
) -> list[float]:
    """Bootstrap historical returns; hypothetical experiment, not a forecast."""
    if start_value <= 0 or not math.isfinite(start_value):
        raise ValueError("start_value must be finite and positive.")
    if not historical_returns:
        raise ValueError("historical_returns cannot be empty.")
    if simulations <= 0 or periods <= 0:
        raise ValueError("simulations and periods must be positive.")
    rs = [float(r) for r in historical_returns]
    if any(not math.isfinite(r) or r <= -1 for r in rs):
        raise ValueError("Returns must be finite and greater than -100%.")
    rng = random.Random(seed)
    results = []
    for _ in range(simulations):
        value = start_value
        for _ in range(periods):
            value *= 1.0 + rng.choice(rs)
        results.append(value)
    return results

def percentile(values: Sequence[float], q: float) -> float:
    if not values or not 0 <= q <= 1:
        raise ValueError("Provide values and q between 0 and 1.")
    s = sorted(float(x) for x in values)
    pos = (len(s) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return s[lo]
    return s[lo] * (hi-pos) + s[hi] * (pos-lo)

def simulation_summary(values: Sequence[float]) -> dict[str, float]:
    if not values:
        raise ValueError("values cannot be empty.")
    return {
        "p05": percentile(values, .05),
        "p25": percentile(values, .25),
        "median": percentile(values, .50),
        "p75": percentile(values, .75),
        "p95": percentile(values, .95),
        "mean": statistics.fmean(values),
    }
