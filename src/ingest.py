from pathlib import Path
import duckdb
import pandas as pd
import yaml
import yfinance as yf

from src.validate import validate_prices


def load_config(path: str = "config/base_case.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def fetch_prices(tickers: list[str], start_date: str, end_date: str) -> pd.DataFrame:
    raw = yf.download(tickers, start=start_date, end=end_date, auto_adjust=True, progress=False)
    if raw.empty:
        raise RuntimeError("No price data returned from yfinance.")

    close = raw["Close"] if "Close" in raw else raw
    if isinstance(close, pd.Series):
        df = close.rename("adj_close").reset_index()
        df["ticker"] = tickers[0]
    else:
        df = close.reset_index().melt(id_vars=["Date"], var_name="ticker", value_name="adj_close")

    df = df.rename(columns={"Date": "date"})
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    df = df.dropna(subset=["adj_close"])[["date", "ticker", "adj_close"]]
    return validate_prices(df)


def run_quality_check(prices: pd.DataFrame, sql_path: str = "sql/01_quality_checks.sql") -> pd.DataFrame:
    query = Path(sql_path).read_text(encoding="utf-8")
    con = duckdb.connect()
    con.register("prices", prices)
    return con.execute(query).df()


if __name__ == "__main__":
    cfg = load_config()
    prices_df = fetch_prices(cfg["tickers"], cfg["start_date"], cfg["end_date"])
    summary = run_quality_check(prices_df)
    print(summary.to_string(index=False))
