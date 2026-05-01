# TraderPulse

TraderPulse analyzes the relationship between Bitcoin market sentiment and Hyperliquid trader performance. The project combines the Bitcoin Fear and Greed dataset with historical trader execution data to uncover patterns in profitability, leverage, trade direction, volume, and account behavior.

## Objective

Explore whether trader performance changes across sentiment phases such as Fear, Greed, Extreme Fear, Extreme Greed, and Neutral, then convert the findings into practical trading strategy insights.

## Project Structure

```text
TraderPulse/
  data/
    raw/
      historical_trader_data.csv
      fear_greed_index.csv
    processed/
      merged_trader_sentiment.csv
  notebooks/
    final_analysis.ipynb
  reports/
    charts/
    TraderPulse_Final_Report.md
  src/
    analysis.py
    data_cleaning.py
    run_analysis.py
    visualizations.py
  requirements.txt
```

## Dataset Setup

Download the two assignment datasets and place them here:

```text
data/raw/historical_trader_data.csv
data/raw/fear_greed_index.csv
```

Expected sentiment columns:

- `Date`
- `Classification`

Expected trader columns include:

- `account`
- `symbol`
- `execution price`
- `size`
- `side`
- `time`
- `closedPnL`
- `leverage`

The cleaning code normalizes column names, so small variations such as spaces, underscores, and casing should still work.

## Run The Analysis

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full pipeline:

```bash
python src/run_analysis.py
```

This creates:

- `data/processed/merged_trader_sentiment.csv`
- charts in `reports/charts/`
- a Markdown report at `reports/TraderPulse_Final_Report.md`

## Key Questions

- Are traders more profitable during Fear or Greed?
- Does leverage increase during Greed?
- Are long or short trades better in different sentiment phases?
- Which accounts perform consistently across market sentiment changes?
- Does market sentiment influence trading volume and risk-taking?
