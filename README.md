# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2026-12-31T02:07:07Z`  
**Snapshot Date:** `2026-12-31`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-29 | 736.27 | -0.31% | 0.65% | 20.48% | 56.9 | 0.84 | 0.651 | 8.68% |
| `QQQ` | 2026-12-29 | 674.72 | -0.58% | -0.48% | 27.92% | 60.36 | 0.963 | 1.33 | 14.03% |
| `IWM` | 2026-12-29 | 266.58 | -0.24% | -0.38% | 17.93% | 45.82 | 1.06 | 0.997 | 11.87% |
| `DIA` | 2026-12-29 | 503.8 | -0.06% | 1.29% | 17.85% | 47.86 | — | — | — |
| `^VIX` | 2026-12-30 | 16.82 | 8.17% | -3.05% | 158.04% | 41.82 | — | — | — |
| `^TNX` | 2026-12-30 | 5.06 | -0.16% | 0.9% | 11.03% | 67.98 | — | — | — |
| `TLT` | 2026-12-29 | 79.45 | -0.28% | -0.66% | 10.08% | 43.57 | — | — | — |
| `GLD` | 2026-12-29 | 324.24 | -1.45% | -2.13% | 24.66% | 33.87 | — | — | — |
| `IBIT` | 2026-12-29 | 27.11 | -1.49% | 7.28% | 72.73% | 51.18 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-29 | 166.3 | -0.62% | -1.36% | 37.27% | 59.04 |
| `XLF` | 2026-12-29 | 55.97 | -0.02% | 1.86% | 16.98% | 48.74 |
| `XLE` | 2026-12-29 | 63.11 | 1.3% | 4.23% | 27.47% | 53.46 |
| `XLV` | 2026-12-29 | 181.71 | 0.2% | 2.05% | 15.53% | 41.7 |
| `XLI` | 2026-12-29 | 169.13 | -0.31% | 1.43% | 22.81% | 55.71 |
| `XLP` | 2026-12-29 | 89.24 | -0.06% | 2.27% | 13.25% | 39.53 |
| `XLU` | 2026-12-29 | 43.59 | -0.09% | 1.75% | 16.51% | 52.39 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
