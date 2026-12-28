"""Daily market, sector, volatility, and options-chain snapshot collector."""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import yfinance as yf

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
LATEST_JSON = DATA_DIR / "latest.json"
HISTORY_CSV = DATA_DIR / "history.csv"
README_PATH = ROOT / "README.md"

BENCHMARKS = ["SPY", "QQQ", "IWM", "DIA", "^VIX", "^TNX", "TLT", "GLD", "IBIT"]
SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLI", "XLP", "XLU"]
OPTIONS_UNDERLYINGS = ["SPY", "QQQ", "IWM"]

HISTORY_FIELDS = [
    "run_date_utc",
    "ticker",
    "category",
    "close",
    "change_1d_pct",
    "change_5d_pct",
    "realized_vol_20d_pct",
    "rsi_14",
    "put_call_vol_ratio",
    "put_call_oi_ratio",
    "atm_iv_pct",
]


def _safe_float(val: Any) -> float | None:
    if val is None:
        return None
    try:
        f = float(val)
        return None if math.isnan(f) or math.isinf(f) else round(f, 4)
    except (TypeError, ValueError):
        return None


def compute_rsi(series: pd.Series, period: int = 14) -> float | None:
    """Compute Wilder-style simple RSI over the trailing period."""
    if len(series) < period + 1:
        return None
    delta = series.diff().dropna()
    gains = delta.clip(lower=0.0)
    losses = (-delta.clip(upper=0.0))
    avg_gain = gains.rolling(period).mean().iloc[-1]
    avg_loss = losses.rolling(period).mean().iloc[-1]
    if avg_loss == 0:
        return 100.0 if avg_gain > 0 else 50.0
    rs = avg_gain / avg_loss
    return round(float(100.0 - (100.0 / (1.0 + rs))), 2)


def fetch_options_metrics(ticker_obj: yf.Ticker, spot: float) -> dict[str, float | str | None]:
    """Pull nearest liquid expiration put/call ratios and ATM implied volatility."""
    result: dict[str, float | str | None] = {
        "nearest_expiration": None,
        "put_call_vol_ratio": None,
        "put_call_oi_ratio": None,
        "atm_iv_pct": None,
    }
    try:
        expirations = ticker_obj.options
        if not expirations:
            return result
        today = dt.date.today()
        chosen_exp = expirations[0]
        for exp in expirations:
            if dt.date.fromisoformat(exp) > today:
                chosen_exp = exp
                break
        chain = ticker_obj.option_chain(chosen_exp)
        calls = chain.calls
        puts = chain.puts
        result["nearest_expiration"] = chosen_exp

        call_vol = float(calls["volume"].fillna(0).sum()) if not calls.empty else 0.0
        put_vol = float(puts["volume"].fillna(0).sum()) if not puts.empty else 0.0
        call_oi = float(calls["openInterest"].fillna(0).sum()) if not calls.empty else 0.0
        put_oi = float(puts["openInterest"].fillna(0).sum()) if not puts.empty else 0.0

        if call_vol > 0:
            result["put_call_vol_ratio"] = round(put_vol / call_vol, 3)
        if call_oi > 0:
            result["put_call_oi_ratio"] = round(put_oi / call_oi, 3)

        ivs: list[float] = []
        for df in (calls, puts):
            if not df.empty and "strike" in df and "impliedVolatility" in df:
                idx = (df["strike"] - spot).abs().idxmin()
                iv = _safe_float(df.loc[idx, "impliedVolatility"])
                if iv is not None and iv > 0:
                    ivs.append(iv * 100.0)
        if ivs:
            result["atm_iv_pct"] = round(sum(ivs) / len(ivs), 2)
    except Exception:
        return result
    return result


def fetch_ticker_snapshot(symbol: str, category: str, include_options: bool) -> dict[str, Any]:
    """Fetch 45-day daily history and derived metrics for one symbol."""
    t = yf.Ticker(symbol)
    hist = t.history(period="3mo", interval="1d", auto_adjust=True)
    if hist.empty:
        return {
            "ticker": symbol,
            "category": category,
            "error": "No historical data returned",
        }

    closes = hist["Close"].dropna()
    last_close = _safe_float(closes.iloc[-1])
    prev_close = _safe_float(closes.iloc[-2]) if len(closes) >= 2 else None
    close_5d = _safe_float(closes.iloc[-6]) if len(closes) >= 6 else None

    chg_1d = (
        round(((last_close - prev_close) / prev_close) * 100.0, 2)
        if last_close is not None and prev_close
        else None
    )
    chg_5d = (
        round(((last_close - close_5d) / close_5d) * 100.0, 2)
        if last_close is not None and close_5d
        else None
    )

    log_ret = np.log(closes / closes.shift(1)).dropna()
    rv_20d = (
        round(float(log_ret.tail(20).std() * math.sqrt(252) * 100.0), 2)
        if len(log_ret) >= 5
        else None
    )
    rsi_14 = compute_rsi(closes)
    last_bar_date = str(closes.index[-1].date())

    opts = (
        fetch_options_metrics(t, last_close)
        if include_options and last_close is not None
        else {
            "nearest_expiration": None,
            "put_call_vol_ratio": None,
            "put_call_oi_ratio": None,
            "atm_iv_pct": None,
        }
    )

    return {
        "ticker": symbol,
        "category": category,
        "last_bar_date": last_bar_date,
        "close": round(last_close, 2) if last_close is not None else None,
        "change_1d_pct": chg_1d,
        "change_5d_pct": chg_5d,
        "realized_vol_20d_pct": rv_20d,
        "rsi_14": rsi_14,
        **opts,
    }


def upsert_history_csv(run_date_utc: str, rows: list[dict[str, Any]]) -> None:
    """Append or replace today's rows in data/history.csv without duplicating dates."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    existing: list[dict[str, str]] = []
    if HISTORY_CSV.exists():
        with HISTORY_CSV.open("r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            existing = [r for r in reader if r.get("run_date_utc") != run_date_utc]

    new_rows = []
    for item in rows:
        if "error" in item:
            continue
        new_rows.append(
            {
                "run_date_utc": run_date_utc,
                "ticker": item["ticker"],
                "category": item["category"],
                "close": "" if item["close"] is None else str(item["close"]),
                "change_1d_pct": "" if item["change_1d_pct"] is None else str(item["change_1d_pct"]),
                "change_5d_pct": "" if item["change_5d_pct"] is None else str(item["change_5d_pct"]),
                "realized_vol_20d_pct": "" if item["realized_vol_20d_pct"] is None else str(item["realized_vol_20d_pct"]),
                "rsi_14": "" if item["rsi_14"] is None else str(item["rsi_14"]),
                "put_call_vol_ratio": "" if item["put_call_vol_ratio"] is None else str(item["put_call_vol_ratio"]),
                "put_call_oi_ratio": "" if item["put_call_oi_ratio"] is None else str(item["put_call_oi_ratio"]),
                "atm_iv_pct": "" if item["atm_iv_pct"] is None else str(item["atm_iv_pct"]),
            }
        )

    combined = existing + new_rows
    with HISTORY_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=HISTORY_FIELDS)
        writer.writeheader()
        writer.writerows(combined)


def fmt(val: Any, suffix: str = "") -> str:
    if val is None:
        return "—"
    return f"{val}{suffix}"


def render_readme(snapshot: dict[str, Any]) -> str:
    lines = [
        "# Market Pulse Daily",
        "",
        "Automated daily market, sector breadth, volatility, and options-chain snapshot collector powered by `yfinance` and GitHub Actions.",
        "",
        f"**Last Updated (UTC):** `{snapshot['generated_at_utc']}`  ",
        f"**Snapshot Date:** `{snapshot['run_date_utc']}`",
        "",
        "## Broad Benchmarks & Volatility",
        "",
        "| Ticker | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 | P/C Vol | P/C OI | ATM IV |",
        "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    for row in snapshot["benchmarks"]:
        if "error" in row:
            lines.append(f"| `{row['ticker']}` | — | — | — | — | — | — | — | — | — |")
            continue
        lines.append(
            f"| `{row['ticker']}` | {row['last_bar_date']} | {fmt(row['close'])} | "
            f"{fmt(row['change_1d_pct'], '%')} | {fmt(row['change_5d_pct'], '%')} | "
            f"{fmt(row['realized_vol_20d_pct'], '%')} | {fmt(row['rsi_14'])} | "
            f"{fmt(row['put_call_vol_ratio'])} | {fmt(row['put_call_oi_ratio'])} | "
            f"{fmt(row['atm_iv_pct'], '%')} |"
        )

    lines.extend(
        [
            "",
            "## Sector ETFs",
            "",
            "| Sector ETF | Last Bar | Close | 1D % | 5D % | 20D Realized Vol | RSI-14 |",
            "| :--- | :--- | ---: | ---: | ---: | ---: | ---: |",
        ]
    )

    for row in snapshot["sectors"]:
        if "error" in row:
            lines.append(f"| `{row['ticker']}` | — | — | — | — | — | — |")
            continue
        lines.append(
            f"| `{row['ticker']}` | {row['last_bar_date']} | {fmt(row['close'])} | "
            f"{fmt(row['change_1d_pct'], '%')} | {fmt(row['change_5d_pct'], '%')} | "
            f"{fmt(row['realized_vol_20d_pct'], '%')} | {fmt(row['rsi_14'])} |"
        )

    lines.extend(
        [
            "",
            "## Structure",
            "",
            "- `scripts/collect.py` — Fetches price history, realized volatility, RSI-14, and nearest-expiry options chain metrics.",
            "- `data/latest.json` — Latest full JSON payload.",
            "- `data/history.csv` — Deduplicated daily historical record.",
            "- `.github/workflows/daily_market_pulse.yml` — Scheduled daily GitHub Actions runner.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    now_utc = dt.datetime.now(dt.timezone.utc)
    run_date_utc = now_utc.date().isoformat()

    benchmarks = [
        fetch_ticker_snapshot(sym, "benchmark", sym in OPTIONS_UNDERLYINGS)
        for sym in BENCHMARKS
    ]
    sectors = [
        fetch_ticker_snapshot(sym, "sector", False)
        for sym in SECTORS
    ]

    snapshot = {
        "run_date_utc": run_date_utc,
        "generated_at_utc": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "benchmarks": benchmarks,
        "sectors": sectors,
    }

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    LATEST_JSON.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    upsert_history_csv(run_date_utc, benchmarks + sectors)
    README_PATH.write_text(render_readme(snapshot), encoding="utf-8")
    print(f"Updated market-pulse-daily snapshot for {run_date_utc}")


if __name__ == "__main__":
    main()
