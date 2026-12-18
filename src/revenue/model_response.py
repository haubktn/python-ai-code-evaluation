"""Simulated AI model answer. It runs, but contains 5 bugs (see evaluation/REPORT.md)."""
def monthly_net_revenue(rows):
    data = {r["id"]: r for r in rows}          # dedupe
    totals = {}
    skipped = 0
    for r in data.values():
        if not r.get("amount"):
            skipped += 1
            continue
        amount = float(r["amount"])
        if r["type"] == "refund":
            amount = -amount
        month = r["timestamp"][:7]             # "YYYY-MM"
        totals[month] = totals.get(month, 0) + amount
    return {m: round(v, 2) for m, v in sorted(totals.items())}, skipped
