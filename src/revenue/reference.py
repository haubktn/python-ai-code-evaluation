"""Reference solution: monthly net revenue (UTC), exact cents."""
from collections import OrderedDict
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

CENT = Decimal("0.01")

def monthly_net_revenue(rows):
    seen = set()
    totals = {}
    skipped = 0
    for row in rows:
        tid = row.get("id")
        if tid in seen:
            continue                      # duplicates: keep FIRST occurrence
        seen.add(tid)
        raw = (row.get("amount") or "").strip()
        try:
            amount = abs(Decimal(raw))     # refunds may arrive signed or unsigned
        except InvalidOperation:
            skipped += 1
            continue
        if row.get("type") == "refund":
            amount = -amount
        ts = datetime.fromisoformat(row["timestamp"]).astimezone(timezone.utc)
        key = f"{ts.year:04d}-{ts.month:02d}"
        totals[key] = totals.get(key, Decimal("0")) + amount
    result = OrderedDict(
        (k, totals[k].quantize(CENT, rounding=ROUND_HALF_UP)) for k in sorted(totals)
    )
    return result, skipped
