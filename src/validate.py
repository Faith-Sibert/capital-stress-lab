import pandas as pd


def validate_prices(df: pd.DataFrame) -> pd.DataFrame:
    required = {"date", "ticker", "adj_close"}
    missing_cols = required - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {sorted(missing_cols)}")

    if df.empty:
        raise ValueError("Price DataFrame is empty.")

    if df["adj_close"].isna().any() or (df["adj_close"] <= 0).any():
        raise ValueError("adj_close must be positive with no missing values.")

    dupes = df.duplicated(subset=["ticker", "date"]).sum()
    if dupes > 0:
        raise ValueError(f"Found {dupes} duplicate (ticker, date) rows.")

    return df.sort_values(["ticker", "date"]).reset_index(drop=True)
