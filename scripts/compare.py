"""Compare the simulated AI answer with the reference solution on a CSV file.

Usage:  python scripts/compare.py data/sample_transactions.csv
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from revenue import model_response, reference  # noqa: E402


def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    ref_totals, ref_skipped = reference.monthly_net_revenue(rows)
    try:
        ai_totals, ai_skipped = model_response.monthly_net_revenue(rows)
        ai_error = None
    except Exception as exc:  # the AI answer may crash on bad input
        ai_totals, ai_skipped, ai_error = {}, "-", f"{type(exc).__name__}: {exc}"

    print(f"Rows read: {len(rows)}")
    print()
    print(f"{'Month':<9}{'AI answer':>12}{'Reference':>12}   Result")
    print("-" * 44)
    for month in sorted(set(ref_totals) | set(ai_totals)):
        ai = ai_totals.get(month)
        ref = ref_totals.get(month)
        ai_txt = "-" if ai is None else f"{ai:.2f}"
        ref_txt = "-" if ref is None else f"{ref:.2f}"
        ok = ai_txt == ref_txt
        print(f"{month:<9}{ai_txt:>12}{ref_txt:>12}   {'OK' if ok else 'WRONG'}")
    print("-" * 44)
    print(f"{'Skipped':<9}{str(ai_skipped):>12}{str(ref_skipped):>12}")
    if ai_error:
        print()
        print(f"AI answer crashed: {ai_error}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_transactions.csv")
