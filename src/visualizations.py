from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


CHART_DIR = Path("reports/charts")


def setup_style() -> None:
    sns.set_theme(style="whitegrid", palette="Set2")


def save_bar_chart(
    data: pd.DataFrame,
    x: str,
    y: str,
    title: str,
    filename: str,
    rotation: int = 20,
) -> None:
    if data.empty or x not in data.columns or y not in data.columns:
        return

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=data, x=x, y=y)
    plt.title(title)
    plt.xlabel(x.replace("_", " ").title())
    plt.ylabel(y.replace("_", " ").title())
    plt.xticks(rotation=rotation, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=160)
    plt.close()


def save_box_plot(df: pd.DataFrame) -> None:
    if df.empty or "sentiment" not in df.columns or "closed_pnl" not in df.columns:
        return

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(11, 6))
    sns.boxplot(data=df, x="sentiment", y="closed_pnl", showfliers=False)
    plt.title("Closed PnL Distribution By Sentiment")
    plt.xlabel("Sentiment")
    plt.ylabel("Closed PnL")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "pnl_distribution_by_sentiment.png", dpi=160)
    plt.close()


def save_daily_pnl_line(daily: pd.DataFrame) -> None:
    if daily.empty:
        return

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(12, 6))
    sns.lineplot(data=daily, x="date", y="total_pnl")
    plt.title("Daily Total Closed PnL")
    plt.xlabel("Date")
    plt.ylabel("Total Closed PnL")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "daily_total_pnl.png", dpi=160)
    plt.close()


def save_side_sentiment_heatmap(side_summary: pd.DataFrame) -> None:
    if side_summary.empty:
        return

    CHART_DIR.mkdir(parents=True, exist_ok=True)
    pivot = side_summary.pivot_table(
        index="sentiment",
        columns="side",
        values="average_pnl",
        aggfunc="mean",
    )

    plt.figure(figsize=(9, 6))
    sns.heatmap(pivot, annot=True, fmt=".2f", cmap="RdYlGn", center=0)
    plt.title("Average PnL By Sentiment And Trade Side")
    plt.xlabel("Trade Side")
    plt.ylabel("Sentiment")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "side_sentiment_heatmap.png", dpi=160)
    plt.close()


def build_charts(df: pd.DataFrame, tables: dict[str, pd.DataFrame]) -> None:
    setup_style()
    sentiment = tables["sentiment"]

    save_bar_chart(
        sentiment,
        "sentiment",
        "average_pnl",
        "Average Closed PnL By Sentiment",
        "average_pnl_by_sentiment.png",
    )
    save_bar_chart(
        sentiment,
        "sentiment",
        "win_rate_pct",
        "Win Rate By Sentiment",
        "win_rate_by_sentiment.png",
    )
    save_bar_chart(
        sentiment,
        "sentiment",
        "trades",
        "Trade Count By Sentiment",
        "trade_count_by_sentiment.png",
    )

    if "average_leverage" in sentiment.columns:
        save_bar_chart(
            sentiment,
            "sentiment",
            "average_leverage",
            "Average Leverage By Sentiment",
            "average_leverage_by_sentiment.png",
        )

    save_box_plot(df)
    save_daily_pnl_line(tables["daily_pnl"])
    save_side_sentiment_heatmap(tables["side_by_sentiment"])
