import pandas as pd
import pytest
from src.risk import compute_daily_returns, historical_var_cvar, max_drawdown
from src.validate import validate_prices


def test_validate_catches_duplicates():
    df = pd.DataFrame({
        "date": ["2026-01-01", "2026-01-01"],
        "ticker": ["SPY", "SPY"],
        "adj_close": [500.0, 501.0],
    })
    with pytest.raises(ValueError, match="duplicate"):
        validate_prices(df)


def test_cvar_at_least_as_extreme_as_var():
    s = pd.Series([-0.05, -0.02, -0.01, 0.0, 0.01, 0.02, 0.03, -0.08, 0.01, 0.02])
    var, cvar = historical_var_cvar(s, confidence=0.90)
    assert cvar <= var


def test_returns_and_drawdown():
    df = pd.DataFrame({
        "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
        "ticker": ["SPY", "SPY", "SPY"],
        "adj_close": [100.0, 120.0, 90.0],
    })
    rets = compute_daily_returns(df)
    assert len(rets) == 2
    assert max_drawdown(df["adj_close"]) == pytest.approx(-0.25)
