"""EUR/USD reference rate (European Central Bank, via the free Frankfurter API, no key) for showing prices in euros.

The model itself still works on BTC/USD closes: the long Bitstamp history, the forecast ledger and the comparison with
Polymarket are all in dollars. Only what the reader sees is converted: history day by day at that day's ECB rate,
forecasts at the latest rate. Saved to data/eurusd.csv (USD per 1 EUR, ECB working days)."""
import pandas as pd
import requests

import config as C

FX_CSV = C.DATA_DIR / "eurusd.csv"
URL = "https://api.frankfurter.dev/v1/{start}..?from=EUR&to=USD"
FIRST = "2010-07-01"                                   # before the first Bitstamp close


def _fetch(start):
    j = requests.get(URL.format(start=start), timeout=30).json()
    return pd.Series({pd.Timestamp(d): float(v["USD"]) for d, v in j.get("rates", {}).items()}, dtype=float)


def update():
    """Download missing days and return the full series (USD per 1 EUR). On a network error returns what is saved."""
    old = pd.read_csv(FX_CSV, index_col=0, parse_dates=True)["eurusd"] if FX_CSV.exists() else pd.Series(dtype=float)
    start = (old.index.max() - pd.Timedelta(days=7)).strftime("%Y-%m-%d") if len(old) else FIRST
    try:
        new = _fetch(start)
        s = pd.concat([old, new])
        s = s[~s.index.duplicated(keep="last")].sort_index()
        if len(s) > len(old) or not FX_CSV.exists():
            C.DATA_DIR.mkdir(exist_ok=True)
            s.rename("eurusd").rename_axis("date").round(5).to_csv(FX_CSV)
        return s
    except Exception as e:
        print("  [warning] EUR/USD rate:", str(e)[:120])
        return old if len(old) else None


def to_eur(index, s=None):
    """USD per 1 EUR for every day of the index (weekends and holidays take the last known rate)."""
    s = update() if s is None else s
    if s is None or not len(s):
        return None
    return s.reindex(s.index.union(index)).sort_index().ffill().bfill().reindex(index)
