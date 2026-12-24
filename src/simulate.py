import numpy as np
import pandas as pd


def run_scenario_shocks(
    prices: pd.DataFrame,
    shocks: dict[str, float] | None = None,
) -> pd.DataFrame:
    """Apply percentage price shocks per ticker to the latest observed price."""
    if shocks is None:
        shocks = {"AAPL": -0.15, "MSFT": -0.15, "SPY": -0.10}

    latest = (
        prices.sort_values("date")
        .groupby("ticker", as_index=False)
        .last()[["ticker", "date", "adj_close"]]
    )
    latest["shock_pct"] = latest["ticker"].map(shocks).fillna(-0.10)
    latest["stressed_price"] = latest["adj_close"] * (1.0 + latest["shock_pct"])
    return latest


def simulate_portfolio_paths(
    returns_df: pd.DataFrame,
    weights: dict[str, float],
    days: int = 252,
    n_sims: int = 1000,
    seed: int = 42,
) -> np.ndarray:
    """Simulate cumulative portfolio return paths using a seeded normal/bootstrap draw."""
    pivoted = returns_df.pivot(index="date", columns="ticker", values="return").dropna()
    tickers = [t for t in weights if t in pivoted.columns]
    if not tickers:
        raise ValueError("No overlapping tickers between weights and returns.")

    w = np.array([weights[t] for t in tickers], dtype=float)
    w = w / w.sum()

    hist = pivoted[tickers].to_numpy()
    rng = np.random.default_rng(seed)

    # Sample historical return rows with replacement to preserve cross-asset correlation
    idx = rng.integers(0, len(hist), size=(n_sims, days))
    sampled = hist[idx]  # shape: (n_sims, days, n_assets)
    port_daily = sampled @ w
    cum_paths = np.prod(1.0 + port_daily, axis=1) - 1.0
    return cum_paths


def npv_sensitivity(
    base_cash_flows: list[float],
    initial_capex: float,
    base_wacc: float = 0.09,
    wacc_bumps: list[float] | None = None,
    cash_flow_haircuts: list[float] | None = None,
) -> pd.DataFrame:
    """Compute a small MBA-style NPV sensitivity grid for capital budgeting."""
    if wacc_bumps is None:
        wacc_bumps = [-0.01, 0.0, 0.015]
    if cash_flow_haircuts is None:
        cash_flow_haircuts = [0.0, -0.10, -0.25]

    rows = []
    for bump in wacc_bumps:
        r = max(base_wacc + bump, 0.005)
        for haircut in cash_flow_haircuts:
            cf = [c * (1.0 + haircut) for c in base_cash_flows]
            pv = sum(c / ((1.0 + r) ** (t + 1)) for t, c in enumerate(cf))
            npv = pv - initial_capex
            rows.append({
                "wacc_pct": round(r * 100, 2),
                "cf_haircut_pct": round(haircut * 100, 1),
                "npv": round(npv, 2),
            })
    return pd.DataFrame(rows)
