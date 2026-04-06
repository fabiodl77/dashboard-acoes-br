import os
import pandas as pd
import yfinance as yf
from datetime import date

TICKERS = {
    "PETR4": "PETR4.SA",
    "ITUB4": "ITUB4.SA",
    "VALE3": "VALE3.SA",
}

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"

CACHE_DIR = os.path.join(os.path.dirname(__file__), "cache")


def _cache_path(ticker: str) -> str:
    return os.path.join(CACHE_DIR, f"{ticker}.csv")


def _cache_is_valid(ticker: str) -> bool:
    path = _cache_path(ticker)
    if not os.path.exists(path):
        return False
    mtime = date.fromtimestamp(os.path.getmtime(path))
    return mtime >= date.today()


def fetch_ticker(name: str) -> pd.DataFrame:
    ticker_code = TICKERS[name]
    path = _cache_path(name)

    if _cache_is_valid(name):
        df = pd.read_csv(path, index_col=0, parse_dates=True)
        return df

    df = yf.download(
        ticker_code,
        start=START_DATE,
        end=END_DATE,
        auto_adjust=True,
        progress=False,
        multi_level_index=False,
    )

    if df.empty:
        raise ValueError(f"Nenhum dado retornado para {ticker_code}")

    df.index.name = "Date"
    df.to_csv(path)
    return df


def fetch_all() -> dict[str, pd.DataFrame]:
    return {name: fetch_ticker(name) for name in TICKERS}
