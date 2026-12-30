# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2026-12-30T20:51:07Z`  
**Snapshot Date:** `2026-12-30`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-30 | 730.24 | -0.82% | 0.21% | 20.47% | 53.6 | 1.281 | 1.125 | 11.93% |
| `QQQ` | 2026-12-30 | 669.48 | -0.78% | 0.04% | 27.39% | 56.64 | 0.999 | 1.189 | 15.83% |
| `IWM` | 2026-12-30 | 262.4 | -1.57% | -1.2% | 18.38% | 37.57 | 1.738 | 1.415 | 14.38% |
| `DIA` | 2026-12-30 | 499.38 | -0.88% | 0.45% | 18.04% | 44.47 | — | — | — |
| `^VIX` | 2026-12-30 | 16.94 | 8.94% | -2.36% | 158.56% | 42.11 | — | — | — |
| `^TNX` | 2026-12-30 | 5.06 | -0.16% | 0.9% | 11.03% | 67.98 | — | — | — |
| `TLT` | 2026-12-30 | 79.24 | -0.26% | -0.8% | 8.35% | 32.22 | — | — | — |
| `GLD` | 2026-12-30 | 322.37 | -0.58% | -2.22% | 24.69% | 23.34 | — | — | — |
| `IBIT` | 2026-12-30 | 27.29 | 0.66% | 2.63% | 70.84% | 44.45 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-30 | 165.18 | -0.67% | 0.27% | 36.52% | 55.92 |
| `XLF` | 2026-12-30 | 55.52 | -0.8% | 0.5% | 17.18% | 46.93 |
| `XLE` | 2026-12-30 | 62.76 | -0.56% | 2.12% | 27.13% | 51.38 |
| `XLV` | 2026-12-30 | 180.9 | -0.45% | 1.32% | 14.79% | 42.97 |
| `XLI` | 2026-12-30 | 168.09 | -0.61% | 0.99% | 21.97% | 50.14 |
| `XLP` | 2026-12-30 | 88.3 | -1.06% | 0.38% | 13.5% | 37.95 |
| `XLU` | 2026-12-30 | 43.07 | -1.19% | -0.04% | 16.84% | 47.22 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
