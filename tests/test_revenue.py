"""Six tests, one per rule in task/PROMPT.md.

Run against the reference solution:   pytest
Run against the simulated AI answer:  pytest --impl model
"""
from decimal import Decimal


def as_text(result):
    """Normalise (totals, skipped) so Decimal and float results compare as text."""
    totals, skipped = result
    return {month: f"{Decimal(str(value)):.2f}" for month, value in totals.items()}, skipped


def row(id_, timestamp, amount, type_="sale"):
    return {"id": id_, "timestamp": timestamp, "amount": amount, "type": type_}


def test_sale_and_refund_in_same_month(monthly_net_revenue):
    rows = [
        row("1", "2026-03-05T10:00:00+00:00", "100.00"),
        row("2", "2026-03-06T10:00:00+00:00", "30.00", "refund"),
    ]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-03": "70.00"}, 0)


def test_month_is_taken_in_utc(monthly_net_revenue):
    # 31 March 23:30 in New York (UTC-4) is 1 April 03:30 UTC.
    rows = [row("1", "2026-03-31T23:30:00-04:00", "50.00")]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-04": "50.00"}, 0)


def test_duplicate_id_keeps_first_row(monthly_net_revenue):
    rows = [
        row("7", "2026-05-01T09:00:00+00:00", "20.00"),
        row("7", "2026-05-01T09:00:00+00:00", "99.00"),
    ]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-05": "20.00"}, 0)


def test_signed_refund_is_not_negated_twice(monthly_net_revenue):
    rows = [
        row("1", "2026-06-01T00:00:00+00:00", "10.00"),
        row("2", "2026-06-02T00:00:00+00:00", "-4.00", "refund"),
    ]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-06": "6.00"}, 0)


def test_exact_cents_rounded_half_up(monthly_net_revenue):
    # 0.105 + 1.00 = 1.105, which rounds half-up to 1.11. Binary floats give 1.10.
    rows = [
        row("1", "2026-07-01T00:00:00+00:00", "0.105"),
        row("2", "2026-07-01T00:00:00+00:00", "1.00"),
    ]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-07": "1.11"}, 0)


def test_blank_and_invalid_amounts_are_skipped_and_counted(monthly_net_revenue):
    rows = [
        row("1", "2026-08-01T00:00:00+00:00", " "),
        row("2", "2026-08-01T00:00:00+00:00", "N/A"),
        row("3", "2026-08-01T00:00:00+00:00", "5.00"),
    ]
    assert as_text(monthly_net_revenue(rows)) == ({"2026-08": "5.00"}, 2)
