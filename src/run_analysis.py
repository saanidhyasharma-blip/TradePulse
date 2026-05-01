from __future__ import annotations

from pathlib import Path

from analysis import build_summary_tables
from data_cleaning import build_merged_dataset
from visualizations import build_charts


REPORT_PATH = Path("reports/TraderPulse_Final_Report.md")


def markdown_table(title: str, table) -> str:
    if table.empty:
        return f"\n## {title}\n\nNo data available for this section.\n"

    rounded = table.round(4)
    headers = list(rounded.columns)
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(["---"] * len(headers)) + " |",
    ]

    for row in rounded.itertuples(index=False, name=None):
        values = ["" if value is None else str(value) for value in row]
        lines.append("| " + " | ".join(values) + " |")

    return f"\n## {title}\n\n" + "\n".join(lines) + "\n"


def build_report(tables: dict) -> str:
    sentiment = tables["sentiment"]
    best_sentiment = "N/A"
    worst_sentiment = "N/A"

    if not sentiment.empty:
        best_sentiment = sentiment.sort_values("average_pnl", ascending=False).iloc[0][
            "sentiment"
        ]
        worst_sentiment = sentiment.sort_values("average_pnl", ascending=True).iloc[0][
            "sentiment"
        ]

    report = f"""# TraderPulse Final Report

## Project Objective

TraderPulse explores the relationship between Bitcoin market sentiment and Hyperliquid trader performance. The analysis merges historical trader executions with the Bitcoin Fear and Greed Index to compare profitability, win rate, leverage, trade direction, and trading activity across sentiment phases.

## Executive Summary

- Best average PnL sentiment phase: **{best_sentiment}**
- Weakest average PnL sentiment phase: **{worst_sentiment}**
- The strategy focus is to identify when sentiment conditions are associated with stronger or weaker trader outcomes.

## Charts Generated

Charts are saved in `reports/charts/`.
"""

    report += markdown_table("Performance By Sentiment", tables["sentiment"])
    report += markdown_table("Trade Side Performance By Sentiment", tables["side_by_sentiment"])
    report += markdown_table("Top Accounts", tables["top_accounts"])
    report += markdown_table("Symbol Performance", tables["symbols"])

    report += """
## Strategy Recommendations

1. Compare average PnL and win rate before increasing position size in a sentiment phase.
2. Treat Extreme Greed as a possible risk-expansion phase and check leverage behavior carefully.
3. During Fear or Extreme Fear, compare long and short trade performance before assuming one direction is safer.
4. Study the top accounts that remain profitable across sentiment phases; consistent performance may indicate stronger risk management.
5. Use sentiment as a context feature, not a standalone buy or sell signal.

## Conclusion

Market sentiment provides useful context for interpreting trader behavior. By combining sentiment labels with trade-level profitability, TraderPulse helps identify conditions where traders become more profitable, more aggressive, or more exposed to downside risk.
"""
    return report


def main() -> None:
    merged = build_merged_dataset()
    tables = build_summary_tables(merged)
    build_charts(merged, tables)

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(build_report(tables), encoding="utf-8")

    print("TraderPulse analysis complete.")
    print("Merged dataset: data/processed/merged_trader_sentiment.csv")
    print("Report: reports/TraderPulse_Final_Report.md")
    print("Charts: reports/charts/")


if __name__ == "__main__":
    main()
