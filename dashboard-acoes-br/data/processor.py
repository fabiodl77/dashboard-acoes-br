import pandas as pd


def process(df: pd.DataFrame) -> pd.DataFrame:
    close = df["Close"]
    open_ = df["Open"]
    volume = df["Volume"]
    return df.assign(
        pct_change=close.pct_change() * 100,
        cumulative_return=(close / close.iloc[0] - 1) * 100,
        normalized=(close / close.iloc[0]) * 100,
        ma20=close.rolling(window=20).mean(),
        ma50=close.rolling(window=50).mean(),
        ma20_volume=volume.rolling(window=20).mean(),
        direction=close >= open_,
    )


def filter_period(df: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    mask = (df.index >= start) & (df.index <= end)
    filtered = df.loc[mask].copy()
    if filtered.empty:
        return filtered
    close = filtered["Close"]
    filtered = filtered.assign(
        cumulative_return=(close / close.iloc[0] - 1) * 100,
        normalized=(close / close.iloc[0]) * 100,
    )
    return filtered
