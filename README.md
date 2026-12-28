# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2026-12-28T13:56:59Z`  
**Snapshot Date:** `2026-12-28`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-24 | 740.23 | 0.79% | 3.27% | 21.19% | 56.62 | 1.351 | 0.753 | 14.61% |
| `QQQ` | 2026-12-24 | 680.84 | 0.53% | 2.19% | 29.2% | 60.15 | 1.333 | 1.579 | 25.01% |
| `IWM` | 2026-12-24 | 268.07 | 0.49% | 1.19% | 19.13% | 41.18 | 0.325 | 0.74 | 15.79% |
| `DIA` | 2026-12-24 | 504.53 | 0.87% | 3.16% | 18.41% | 48.57 | — | — | — |
| `^VIX` | 2026-12-28 | 17.02 | 14.84% | -2.13% | 170.29% | 38.29 | — | — | — |
| `^TNX` | 2026-12-28 | 5.02 | -0.18% | 0.8% | 14.42% | 52.07 | — | — | — |
| `TLT` | 2026-12-24 | 79.67 | -0.28% | -0.73% | 10.9% | 44.7 | — | — | — |
| `GLD` | 2026-12-24 | 332.44 | 0.34% | -1.99% | 25.15% | 37.36 | — | — | — |
| `IBIT` | 2026-12-24 | 28.1 | 5.36% | 7.87% | 72.91% | 52.55 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-24 | 167.56 | 0.45% | 1.41% | 38.32% | 58.08 |
| `XLF` | 2026-12-24 | 56.1 | 1.04% | 3.81% | 17.59% | 49.11 |
| `XLE` | 2026-12-24 | 62.08 | 0.88% | 6.48% | 27.58% | 48.29 |
| `XLV` | 2026-12-24 | 181.48 | 0.96% | 2.48% | 15.64% | 39.98 |
| `XLI` | 2026-12-24 | 169.66 | 0.65% | 4.02% | 23.47% | 49.25 |
| `XLP` | 2026-12-24 | 89.01 | 0.72% | 2.15% | 14.37% | 35.08 |
| `XLU` | 2026-12-24 | 43.69 | 0.78% | 3.11% | 16.58% | 46.63 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
