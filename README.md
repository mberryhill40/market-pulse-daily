# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2026-12-29T04:06:35Z`  
**Snapshot Date:** `2026-12-29`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-28 | 738.58 | -0.22% | 1.54% | 20.54% | 59.48 | 0.701 | 0.867 | 11.23% |
| `QQQ` | 2026-12-28 | 678.67 | -0.32% | 0.29% | 27.99% | 63.95 | 1.219 | 1.307 | 16.47% |
| `IWM` | 2026-12-28 | 267.21 | -0.32% | 0.15% | 17.92% | 45.4 | 0.728 | 0.993 | 14.16% |
| `DIA` | 2026-12-28 | 504.08 | -0.09% | 1.76% | 17.85% | 50.67 | — | — | — |
| `^VIX` | 2026-12-28 | 15.43 | 4.12% | -11.27% | 161.78% | 34.37 | — | — | — |
| `^TNX` | 2026-12-28 | 5.04 | 0.16% | 1.14% | 14.39% | 54.42 | — | — | — |
| `TLT` | 2026-12-28 | 79.67 | 0.0% | -0.83% | 10.15% | 43.3 | — | — | — |
| `GLD` | 2026-12-28 | 329.02 | -1.03% | -1.49% | 24.25% | 35.56 | — | — | — |
| `IBIT` | 2026-12-28 | 27.52 | -2.06% | 6.58% | 73.01% | 52.6 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-28 | 167.34 | -0.13% | -0.4% | 37.29% | 62.96 |
| `XLF` | 2026-12-28 | 55.98 | -0.21% | 2.35% | 17.05% | 49.64 |
| `XLE` | 2026-12-28 | 62.3 | 0.35% | 4.44% | 27.28% | 50.94 |
| `XLV` | 2026-12-28 | 181.35 | -0.07% | 2.27% | 15.59% | 39.75 |
| `XLI` | 2026-12-28 | 169.66 | 0.0% | 2.55% | 22.91% | 56.58 |
| `XLP` | 2026-12-28 | 89.29 | 0.31% | 1.18% | 14.33% | 37.72 |
| `XLU` | 2026-12-28 | 43.63 | -0.14% | 2.37% | 16.57% | 48.34 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
