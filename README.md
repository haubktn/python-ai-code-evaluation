# Python Code Evaluation for AI Training

A sample of AI-training and code-review work: a realistic Python data task, a simulated AI answer with hidden bugs, and a test-backed evaluation.

> **Sample project.** All data is made up for the demo. This is not client work.

## The idea

AI models often write code that runs and looks correct but fails on real data. This project shows how I evaluate such code:

1. **Write a task** whose rules each hide a trap ([`task/PROMPT.md`](task/PROMPT.md)).
2. **Review the AI answer** line by line ([`src/revenue/model_response.py`](src/revenue/model_response.py)).
3. **Prove every bug with a test** ([`tests/test_revenue.py`](tests/test_revenue.py)).
4. **Write a reference fix** that passes every test ([`src/revenue/reference.py`](src/revenue/reference.py)).
5. **Report and score** the answer ([`evaluation/REPORT.md`](evaluation/REPORT.md)).

## Results

| | Tests passed |
|---|---|
| Simulated AI answer | **1 / 6** |
| Reference solution | **6 / 6** |

Five bugs found: floating-point money, month taken from local time instead of UTC, last duplicate kept instead of first, refunds negated twice, and a crash on invalid amounts.

## Run it yourself

Requires Python 3.11 or later.

```bash
pip install -r requirements.txt

# Reference solution: 6 passed
pytest

# Simulated AI answer: 5 failed, 1 passed
pytest --impl model

# Side-by-side totals on a CSV file
python scripts/compare.py data/sample_transactions.csv
python scripts/compare.py data/transactions_with_invalid_row.csv
```

## Project structure

```
task/PROMPT.md                 the task given to the AI model
src/revenue/model_response.py  simulated AI answer (contains 5 bugs)
src/revenue/reference.py       reference solution
tests/test_revenue.py          6 tests, one per rule
tests/conftest.py              --impl option to choose the implementation
scripts/compare.py             side-by-side totals on a CSV file
data/                          demo CSV files
evaluation/REPORT.md           bug report and scorecard
```

## Skills shown

Python · `decimal` · `datetime` and time zones · pytest · code review · debugging · technical writing

## Author

Dang V. · Senior Python Developer & Data Analyst
