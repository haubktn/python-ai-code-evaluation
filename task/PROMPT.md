# Task given to the AI model

Write `monthly_net_revenue(rows)` in Python.

Each row is a dict with:

| Field | Example | Notes |
|---|---|---|
| `id` | `"T001"` | Transaction id |
| `timestamp` | `"2026-03-31T23:30:00-04:00"` | ISO 8601 with a UTC offset |
| `amount` | `"30.00"`, `"-4.00"`, `"N/A"` | Text, as read from a CSV file |
| `type` | `"sale"` or `"refund"` | |

Return `(totals, skipped)`, where `totals` maps `"YYYY-MM"` to the month's net revenue, sorted by month, and `skipped` is the number of rows ignored.

Rules:

1. Group by calendar month **in UTC**.
2. Refunds reduce revenue. A refund amount may arrive signed (`-4.00`) or unsigned (`4.00`).
3. Duplicate ids: keep the **first** occurrence only.
4. Use exact cents, rounded **half-up**. No floating-point errors.
5. Blank or invalid amounts are skipped and counted.

## Why this is hard for a model

Each rule hides a trap that a quick, plausible answer gets wrong, while the code still runs and looks correct:

- slicing the timestamp text ignores the UTC offset;
- a dict comprehension keeps the last duplicate, not the first;
- negating every refund flips an already negative amount back to positive;
- `float` and `round()` turn 1.105 into 1.10;
- `if not amount` catches an empty string but not `" "` or `"N/A"`.
