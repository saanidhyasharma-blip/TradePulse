from __future__ import annotations

from pathlib import Path

import pandas as pd


RAW_DATA_DIR = Path("data/raw")
PROCESSED_DATA_DIR = Path("data/processed")
TRADER_FILE = RAW_DATA_DIR / "historical_trader_data.csv"
SENTIMENT_FILE = RAW_DATA_DIR / "fear_greed_index.csv"
MERGED_FILE = PROCESSED_DATA_DIR / "merged_trader_sentiment.csv"


def normalize_column_name(column: str) -> str:
    return (
        str(column)
        .strip()
        .lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("/", "_")
        .replace("(", "")
        .replace(")", "")
    )


def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned.columns = [normalize_column_name(column) for column in cleaned.columns]
    return cleaned


def find_column(df: pd.DataFrame, candidates: list[str]) -> str:
    normalized_candidates = [normalize_column_name(candidate) for candidate in candidates]
    for candidate in normalized_candidates:
        if candidate in df.columns:
            return candidate
    raise KeyError(f"Could not find any of these columns: {candidates}")


def load_csv(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Add the dataset CSV to data/raw and run again."
        )
    return pd.read_csv(path)


def clean_sentiment_data(path: Path = SENTIMENT_FILE) -> pd.DataFrame:
    sentiment = normalize_columns(load_csv(path))

    date_col = find_column(sentiment, ["date"])
    class_col = find_column(sentiment, ["classification", "value_classification"])

    sentiment = sentiment.rename(
        columns={
            date_col: "date",
            class_col: "sentiment",
        }
    )
    sentiment["date"] = pd.to_datetime(sentiment["date"], errors="coerce").dt.date
    sentiment["sentiment"] = sentiment["sentiment"].astype(str).str.strip()

    sentiment = sentiment.dropna(subset=["date", "sentiment"])
    return sentiment[["date", "sentiment"]].drop_duplicates(subset=["date"])


def clean_trader_data(path: Path = TRADER_FILE) -> pd.DataFrame:
    trades = normalize_columns(load_csv(path))

    time_col = find_column(trades, ["time", "timestamp", "datetime"])
    pnl_col = find_column(trades, ["closedpnl", "closed_pnl", "closed_pnl_usd"])

    rename_map = {
        time_col: "time",
        pnl_col: "closed_pnl",
    }

    optional_columns = {
        "account": ["account", "user", "wallet", "address"],
        "symbol": ["symbol", "coin", "asset"],
        "execution_price": ["execution_price", "price", "px"],
        "size": ["size", "sz", "quantity", "qty"],
        "side": ["side", "direction"],
        "start_position": ["start_position", "startposition"],
        "event": ["event", "trade_event"],
        "leverage": ["leverage", "lev"],
    }

    for canonical, candidates in optional_columns.items():
        try:
            rename_map[find_column(trades, candidates)] = canonical
        except KeyError:
            continue

    trades = trades.rename(columns=rename_map)
    trades["time"] = pd.to_datetime(trades["time"], errors="coerce", utc=True)
    trades["date"] = trades["time"].dt.date

    numeric_columns = ["closed_pnl", "execution_price", "size", "leverage", "start_position"]
    for column in numeric_columns:
        if column in trades.columns:
            trades[column] = pd.to_numeric(trades[column], errors="coerce")

    if "side" in trades.columns:
        trades["side"] = trades["side"].astype(str).str.strip().str.title()

    trades = trades.dropna(subset=["date", "closed_pnl"])
    return trades


def merge_trader_sentiment(
    trades: pd.DataFrame,
    sentiment: pd.DataFrame,
    output_path: Path = MERGED_FILE,
) -> pd.DataFrame:
    merged = trades.merge(sentiment, on="date", how="left")
    merged["sentiment"] = merged["sentiment"].fillna("Unknown")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    merged.to_csv(output_path, index=False)
    return merged


def build_merged_dataset() -> pd.DataFrame:
    sentiment = clean_sentiment_data()
    trades = clean_trader_data()
    return merge_trader_sentiment(trades, sentiment)
