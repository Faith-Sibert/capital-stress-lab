import numpy as np
import pandas as pd


def compute_daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    out = prices.copy()
    out["return"] = out.groupby("ticker")["adj_close"].pct_change()
    return out.dropna(subset=["return"]).reset_index(drop=True)


def historical_var_cvar(returns: pd.Series, confidence: float = 0.95) -> tuple[float, float]:
    if returns.empty:
        raise ValueError("Returns series is empty.")
    alpha = 1.0 - confidence
    var = float(np.quantile(returns, alpha))
    tail = returns[returns <= var]
    cvar = float(tail.mean()) if not tail.empty else var
    return var, cvar


def max_drawdown(prices: pd.Series) -> float:
    if prices.empty:
        raise ValueError("Price series is empty.")
    peak = prices.cummax()
    drawdown = (prices - peak) / peak
    return float(drawdown.min())
