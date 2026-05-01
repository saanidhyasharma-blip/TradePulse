from __future__ import annotations

import pandas as pd


def win_rate(series: pd.Series) -> float:
    if series.empty:
        return 0.0
    return float((series > 0).mean() * 100)


def summarize_by_sentiment(df: pd.DataFrame) -> pd.DataFrame:
    grouped = (
        df.groupby("sentiment", dropna=False)
        .agg(
            trades=("closed_pnl", "count"),
            total_pnl=("closed_pnl", "sum"),
            average_pnl=("closed_pnl", "mean"),
            median_pnl=("closed_pnl", "median"),
            win_rate_pct=("closed_pnl", win_rate),
        )
        .reset_index()
        .sort_values("total_pnl", ascending=False)
    )

    if "leverage" in df.columns:
        leverage = df.groupby("sentiment")["leverage"].mean().rename("average_leverage")
        grouped = grouped.merge(leverage, on="sentiment", how="left")

    if "size" in df.columns:
        size = df.groupby("sentiment")["size"].mean().rename("average_trade_size")
        grouped = grouped.merge(size, on="sentiment", how="left")

    return grouped


def summarize_side_by_sentiment(df: pd.DataFrame) -> pd.DataFrame:
    if "side" not in df.columns:
        return pd.DataFrame()

    return (
        df.groupby(["sentiment", "side"], dropna=False)
        .agg(
            trades=("closed_pnl", "count"),
            total_pnl=("closed_pnl", "sum"),
            average_pnl=("closed_pnl", "mean"),
            win_rate_pct=("closed_pnl", win_rate),
        )
        .reset_index()
        .sort_values(["sentiment", "total_pnl"], ascending=[True, False])
    )


def top_accounts(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    if "account" not in df.columns:
        return pd.DataFrame()

    return (
        df.groupby("account")
        .agg(
            trades=("closed_pnl", "count"),
            total_pnl=("closed_pnl", "sum"),
            average_pnl=("closed_pnl", "mean"),
            win_rate_pct=("closed_pnl", win_rate),
        )
        .reset_index()
        .sort_values("total_pnl", ascending=False)
        .head(limit)
    )


def symbol_performance(df: pd.DataFrame, limit: int = 10) -> pd.DataFrame:
    if "symbol" not in df.columns:
        return pd.DataFrame()

    return (
        df.groupby("symbol")
        .agg(
            trades=("closed_pnl", "count"),
            total_pnl=("closed_pnl", "sum"),
            average_pnl=("closed_pnl", "mean"),
            win_rate_pct=("closed_pnl", win_rate),
        )
        .reset_index()
        .sort_values("total_pnl", ascending=False)
        .head(limit)
    )


def daily_pnl(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("date")
        .agg(total_pnl=("closed_pnl", "sum"), trades=("closed_pnl", "count"))
        .reset_index()
        .sort_values("date")
    )


def build_summary_tables(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "sentiment": summarize_by_sentiment(df),
        "side_by_sentiment": summarize_side_by_sentiment(df),
        "top_accounts": top_accounts(df),
        "symbols": symbol_performance(df),
        "daily_pnl": daily_pnl(df),
    }
