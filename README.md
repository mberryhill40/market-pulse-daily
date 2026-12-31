# Market Pulse Daily

Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.

**Last Updated (UTC):** `2026-12-31T20:59:31Z`  
**Snapshot Date:** `2026-12-31`

## Broad Benchmarks & Volatility

| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `SPY` | 2026-12-31 | 722.98 | -0.91% | -1.56% | 20.75% | 61.44 | 1.21 | 0.566 | 8.95% |
| `QQQ` | 2026-12-31 | 662.35 | -1.09% | -2.2% | 27.59% | 63.6 | 0.977 | 1.303 | 12.05% |
| `IWM` | 2026-12-31 | 260.0 | -0.93% | -2.54% | 18.31% | 44.91 | 1.213 | 0.962 | 9.89% |
| `DIA` | 2026-12-31 | 494.03 | -0.96% | -1.23% | 18.13% | 53.38 | — | — | — |
| `^VIX` | 2026-12-31 | 17.92 | 6.54% | 14.29% | 159.17% | 28.7 | — | — | — |
| `^TNX` | 2026-12-31 | 5.2 | 2.85% | 3.42% | 14.83% | 79.02 | — | — | — |
| `TLT` | 2026-12-31 | 77.84 | -1.68% | -2.57% | 10.28% | 17.16 | — | — | — |
| `GLD` | 2026-12-31 | 326.82 | 1.42% | -1.36% | 24.68% | 37.97 | — | — | — |
| `IBIT` | 2026-12-31 | 27.84 | 2.0% | 4.41% | 71.69% | 56.29 | — | — | — |

## Sector ETFs

| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `XLK` | 2026-12-31 | 162.89 | -1.43% | -2.35% | 36.73% | 63.09 |
| `XLF` | 2026-12-31 | 54.89 | -0.97% | -1.13% | 17.3% | 53.33 |
| `XLE` | 2026-12-31 | 62.73 | 0.09% | 1.93% | 26.99% | 55.69 |
| `XLV` | 2026-12-31 | 179.53 | -0.65% | -0.13% | 13.65% | 52.38 |
| `XLI` | 2026-12-31 | 165.27 | -1.56% | -1.96% | 22.55% | 57.81 |
| `XLP` | 2026-12-31 | 87.79 | -0.35% | -0.66% | 12.8% | 42.45 |
| `XLU` | 2026-12-31 | 42.57 | -0.99% | -1.79% | 16.41% | 50.42 |

## Structure

- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.
- `data/latest.json` — Latest full JSON payload.
- `data/history.csv` — Deduplicated daily historical record.
- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.
