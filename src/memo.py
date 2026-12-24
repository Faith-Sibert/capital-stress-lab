from pathlib import Path
import numpy as np
import pandas as pd

from src.ingest import fetch_prices, load_config
from src.risk import compute_daily_returns, historical_var_cvar, max_drawdown
from src.simulate import npv_sensitivity, run_scenario_shocks, simulate_portfolio_paths


def generate_memo(output_path: str = "outputs/risk_memo.md") -> Path:
    cfg = load_config()
    prices = fetch_prices(cfg["tickers"], cfg["start_date"], cfg["end_date"])
    returns_df = compute_daily_returns(prices)

    conf = float(cfg.get("confidence_level", 0.95))
    seed = int(cfg.get("seed", 42))

    # Equal-weight baseline across configured tickers
    n = len(cfg["tickers"])
    weights = {t: 1.0 / n for t in cfg["tickers"]}
    sim_paths = simulate_portfolio_paths(returns_df, weights=weights, days=252, n_sims=1000, seed=seed)

    lines = [
        "# Capital & Risk Memo (Draft)",
        "",
        f"- **Tickers:** {', '.join(cfg['tickers'])} (equal-weight baseline)",
        f"- **Window:** {cfg['start_date']} to {cfg['end_date']}",
        f"- **Confidence Level:** {conf:.0%} | **Seed:** {seed}",
        "",
        "## Ticker Risk Summary",
        "| Ticker | Max Drawdown | Hist. VaR | Hist. CVaR |",
        "|---|---:|---:|---:|",
    ]

    for ticker in cfg["tickers"]:
        t_prices = prices[prices["ticker"] == ticker]["adj_close"]
        t_rets = returns_df[returns_df["ticker"] == ticker]["return"]
        mdd = max_drawdown(t_prices)
        var, cvar = historical_var_cvar(t_rets, confidence=conf)
        lines.append(f"| {ticker} | {mdd:.2%} | {var:.2%} | {cvar:.2%} |")

    lines.extend([
        "",
        "## 1-Year Simulated Portfolio Return (1,000 Bootstrap Paths)",
        f"- **Median:** {np.median(sim_paths):.2%}",
        f"- **5th Percentile:** {np.percentile(sim_paths, 5):.2%}",
        f"- **95th Percentile:** {np.percentile(sim_paths, 95):.2%}",
        "",
        "## Sample Equity Shock Table",
        run_scenario_shocks(prices).to_markdown(index=False),
        "",
        "## Sample Capex NPV Sensitivity (Illustrative Inputs)",
        npv_sensitivity(
            base_cash_flows=[300_000, 340_000, 380_000, 410_000, 430_000],
            initial_capex=1_200_000,
        ).to_markdown(index=False),
        "",
        "## Key Caveats",
        "- Historical bootstrap paths do not predict regime shifts, liquidity freezes, or tail correlations.",
        "- Placeholder capex/cash-flow inputs are illustrative; replace with company-specific pro formas before citing.",
        "- Not investment advice.",
    ])

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out


if __name__ == "__main__":
    path = generate_memo()
    print(f"Wrote {path}")
