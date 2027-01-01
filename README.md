# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2027-01-01T02:22:35Z`  
**Snapshot Date:** `2027-01-01`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-30 | 729.61 | -0.9% | 0.12% | 20.52% | 53.29 | 1.168 | 0.566 | 10.06% |
| `QQQ` | 2026-12-30 | 669.63 | -0.75% | 0.07% | 27.38% | 56.71 | 0.975 | 1.303 | 12.83% |
| `IWM` | 2026-12-30 | 262.45 | -1.55% | -1.18% | 18.36% | 37.62 | 1.26 | 0.962 | 11.61% |
| `DIA` | 2026-12-30 | 498.8 | -0.99% | 0.34% | 18.12% | 44.07 | — | — | — |
| `^VIX` | 2026-12-31 | 17.69 | 5.17% | 12.82% | 158.54% | 27.85 | — | — | — |
| `^TNX` | 2026-12-31 | 5.2 | 2.85% | 3.42% | 14.83% | 79.02 | — | — | — |
| `TLT` | 2026-12-30 | 79.17 | -0.35% | -0.89% | 8.39% | 31.69 | — | — | — |
| `GLD` | 2026-12-30 | 322.23 | -0.62% | -2.26% | 24.7% | 23.28 | — | — | — |
| `IBIT` | 2026-12-30 | 27.3 | 0.7% | 2.67% | 70.86% | 44.5 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-30 | 165.25 | -0.63% | 0.31% | 36.51% | 56.02 |
| `XLF` | 2026-12-30 | 55.43 | -0.96% | 0.33% | 17.28% | 46.34 |
| `XLE` | 2026-12-30 | 62.67 | -0.7% | 1.99% | 27.18% | 51.04 |
| `XLV` | 2026-12-30 | 180.7 | -0.56% | 1.21% | 14.84% | 42.44 |
| `XLI` | 2026-12-30 | 167.89 | -0.73% | 0.87% | 22.01% | 49.73 |
| `XLP` | 2026-12-30 | 88.1 | -1.28% | 0.16% | 13.74% | 37.15 |
| `XLU` | 2026-12-30 | 43.0 | -1.35% | -0.21% | 17.0% | 46.58 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
