# Sales Data Analysis
A beginner Python analysis of a reproducible fictional retail dataset. It demonstrates cleaning, grouped summaries, visualisation and cautious interpretation.

## Data source
`generate_data.py` creates the sample using random seed 42. These are not real business or customer records. There are 180 base rows, one exact duplicate and three deliberately invalid rows. One region is missing. Each row represents one product sale line, not a multi-product order.

## Run
Use Python 3.10 or newer from this folder:
```sh
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python generate_data.py
python analyze.py
python -m unittest test_analysis.py
```
The supplied data and outputs are included so you can inspect results before running the code.

## Cleaning decisions
Trim text, remove exact duplicate rows, reject invalid dates, missing required values, non-positive or fractional quantities and invalid prices. Keep missing regions as Unknown rather than guessing. Conflicting duplicate sale IDs stop the analysis for review. Revenue uses integer cents and is not profit.

## Outputs
Read [findings](outputs/findings.md) and [quality report](outputs/quality_report.json).

![Monthly revenue](outputs/monthly_revenue.png)
![Product revenue](outputs/product_revenue.png)
![Region revenue](outputs/region_revenue.png)

CSV outputs contain cleaned records, rejected records and grouped totals. All findings refer only to this generated sample. There is no prediction model or claim of real-world business impact.

## Development note
Created as an AI-assisted guided learning project for an internship portfolio. Review and explain the cleaning decisions before presenting it. Record your own improvements rather than claiming prior independent work.

## Next exercise
Add a quantity-by-product chart and explain why its ranking may differ from revenue.
