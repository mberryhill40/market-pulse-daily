# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2027-01-02T02:24:18Z`  
**Snapshot Date:** `2027-01-02`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-31 | 723.41 | -0.85% | -1.5% | 20.72% | 61.72 | 1.168 | 0.566 | 11.0% |
| `QQQ` | 2026-12-31 | 662.52 | -1.06% | -2.18% | 27.58% | 63.69 | 0.975 | 1.303 | 15.48% |
| `IWM` | 2026-12-31 | 259.94 | -0.96% | -2.56% | 18.32% | 44.82 | 1.26 | 0.962 | 12.18% |
| `DIA` | 2026-12-31 | 494.26 | -0.91% | -1.18% | 18.1% | 53.61 | — | — | — |
| `^VIX` | 2026-12-31 | 17.69 | 5.17% | 12.82% | 158.54% | 27.85 | — | — | — |
| `^TNX` | 2026-12-31 | 5.2 | 2.85% | 3.42% | 14.83% | 79.02 | — | — | — |
| `TLT` | 2026-12-31 | 77.79 | -1.74% | -2.63% | 10.41% | 16.99 | — | — | — |
| `GLD` | 2026-12-31 | 326.88 | 1.44% | -1.34% | 24.69% | 38.05 | — | — | — |
| `IBIT` | 2026-12-31 | 27.86 | 2.05% | 4.46% | 71.72% | 56.37 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-31 | 162.99 | -1.37% | -2.29% | 36.7% | 63.27 |
| `XLF` | 2026-12-31 | 54.9 | -0.96% | -1.12% | 17.29% | 53.38 |
| `XLE` | 2026-12-31 | 62.74 | 0.11% | 1.95% | 26.99% | 55.74 |
| `XLV` | 2026-12-31 | 179.66 | -0.58% | -0.06% | 13.61% | 52.95 |
| `XLI` | 2026-12-31 | 165.39 | -1.49% | -1.89% | 22.49% | 58.14 |
| `XLP` | 2026-12-31 | 87.88 | -0.25% | -0.55% | 12.78% | 42.93 |
| `XLU` | 2026-12-31 | 42.62 | -0.88% | -1.68% | 16.34% | 50.92 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
