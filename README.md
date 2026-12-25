# capital-stress-lab

Reproducible financial risk, bootstrap simulation, and capital-budgeting sensitivity lab built in Python, DuckDB/SQL, and Jupyter by a Business Analytics senior and incoming MBA Candidate (Finance, Fall 2027).

## Quickstart
![Simulated 1-Year Portfolio Return Distribution](docs/simulation_hist.png)
Run these commands from the repo root:

- `source .venv/bin/activate`
- `PYTHONPATH=. pytest -q`
- `PYTHONPATH=. python -m src.memo`

## What's Inside
- `src/ingest.py` & `sql/01_quality_checks.sql`: Market data pull (`yfinance`) and DuckDB quality checks.
- `src/validate.py`: Schema, positivity, and duplicate-key guards.
- `src/risk.py`: Daily returns, historical VaR/CVaR, and max drawdown.
- `src/simulate.py`: Seeded bootstrap return paths, equity shocks, and NPV sensitivity.
- `notebooks/01_walkthrough.ipynb`: End-to-end walkthrough and memo preview.
- `outputs/risk_memo.md`: Generated IC-style draft memo.

## Caveats
Historical bootstrap paths do not capture regime shifts or liquidity freezes, capex inputs are illustrative, and nothing here is investment advice.
