# Evaluation of the AI answer

File reviewed: [`src/revenue/model_response.py`](../src/revenue/model_response.py)
Tests: [`tests/test_revenue.py`](../tests/test_revenue.py), run with `pytest --impl model`

## Result

**1 of 6 tests passed.** The code runs and looks reasonable, but it gives wrong totals on realistic data and crashes on invalid input.

| # | Rule | Test | AI answer | Reference |
|---|---|---|---|---|
| 1 | Sale and refund in one month | `test_sale_and_refund_in_same_month` | PASS | PASS |
| 2 | Month taken in UTC | `test_month_is_taken_in_utc` | FAIL | PASS |
| 3 | Duplicate id keeps first row | `test_duplicate_id_keeps_first_row` | FAIL | PASS |
| 4 | Signed refund not negated twice | `test_signed_refund_is_not_negated_twice` | FAIL | PASS |
| 5 | Exact cents, half-up | `test_exact_cents_rounded_half_up` | FAIL | PASS |
| 6 | Invalid amounts skipped and counted | `test_blank_and_invalid_amounts_are_skipped_and_counted` | FAIL (crash) | PASS |

## Bugs found

1. **Floating-point money.** `float(amount)` and `round(v, 2)` lose cents: 0.105 + 1.00 gives 1.10 instead of 1.11. Fix: `decimal.Decimal` with `quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`.
2. **Month taken from local time.** `timestamp[:7]` reads the date text and ignores the offset, so 31 March 23:30 at UTC-4 is counted in March instead of April. Fix: parse with `datetime.fromisoformat` and convert with `.astimezone(timezone.utc)`.
3. **Last duplicate wins.** `{r["id"]: r for r in rows}` overwrites earlier rows, so the second copy of a transaction is kept. Fix: track seen ids and skip repeats.
4. **Double negation of refunds.** A refund sent as `-4.00` becomes `+4.00`. Fix: take `abs(amount)` before applying the sign for refunds.
5. **Invalid amounts crash the function.** `if not r.get("amount")` catches `""` but not `" "` or `"N/A"`, and `float()` then raises `ValueError`. Fix: strip the text and catch `decimal.InvalidOperation`.

## On real data

`python scripts/compare.py data/sample_transactions.csv`

| Month | AI answer | Reference |
|---|---|---|
| 2026-03 | 120.00 | 70.00 |
| 2026-04 | 104.11 | 67.11 |

With one `N/A` amount added (`data/transactions_with_invalid_row.csv`), the AI answer crashes and returns nothing.

## Scorecard (1 = poor, 5 = excellent)

| Criterion | Score | Reason |
|---|---|---|
| Correctness | 1 | Wrong totals in 4 of 5 rule cases |
| Robustness | 1 | Crashes on a single invalid value |
| Readability | 4 | Short and easy to follow; the comments hide the bugs rather than explain them |
| Instruction following | 2 | Ignores the UTC, first-duplicate and half-up rules |
