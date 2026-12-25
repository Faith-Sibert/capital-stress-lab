# Capital & Risk Memo (Draft)

- **Tickers:** AAPL, MSFT, SPY (equal-weight baseline)
- **Window:** 2022-01-01 to 2026-12-01
- **Confidence Level:** 95% | **Seed:** 42

## Ticker Risk Summary
| Ticker | Max Drawdown | Hist. VaR | Hist. CVaR |
|---|---:|---:|---:|
| AAPL | -33.36% | -2.71% | -3.97% |
| MSFT | -35.58% | -2.70% | -3.83% |
| SPY | -24.50% | -1.68% | -2.55% |

## 1-Year Simulated Portfolio Return (1,000 Bootstrap Paths)
- **Median:** 12.84%
- **5th Percentile:** -21.31%
- **95th Percentile:** 54.49%

## Sample Equity Shock Table
| ticker   | date       |   adj_close |   shock_pct |   stressed_price |
|:---------|:-----------|------------:|------------:|-----------------:|
| AAPL     | 2026-11-30 |     354     |       -0.15 |          300.9   |
| MSFT     | 2026-11-30 |     487.2   |       -0.15 |          414.12  |
| SPY      | 2026-11-30 |     730.538 |       -0.1  |          657.484 |

## Sample Capex NPV Sensitivity (Illustrative Inputs)
|   wacc_pct |   cf_haircut_pct |       npv |
|-----------:|-----------------:|----------:|
|        8   |                0 |  264942   |
|        8   |              -10 |  118448   |
|        8   |              -25 | -101293   |
|        9   |                0 |  224755   |
|        9   |              -10 |   82279.6 |
|        9   |              -25 | -131434   |
|       10.5 |                0 |  167601   |
|       10.5 |              -10 |   30840.5 |
|       10.5 |              -25 | -174300   |

## Key Caveats
- Historical bootstrap paths do not predict regime shifts, liquidity freezes, or tail correlations.
- Placeholder capex/cash-flow inputs are illustrative; replace with company-specific pro formas before citing.
- Not investment advice.