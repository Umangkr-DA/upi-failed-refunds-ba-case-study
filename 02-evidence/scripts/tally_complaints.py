"""Tally the public-complaint coding sheet. Re-run after any change to codes.
Usage (from the scripts folder):  py tally_complaints.py
"""
import csv, os
from collections import Counter

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "complaints-coding-sheet.csv")
rows = list(csv.DictReader(open(path, encoding="utf-8")))
inc = [r for r in rows if r["scope_decision"] == "include"]
n = len(inc)
print(f"Reviewed {len(rows)}; included {n} (X {sum(r['source']=='X' for r in inc)}, Play Store {sum(r['source']=='Play Store' for r in inc)})")
prim = Counter(r["primary_code"] for r in inc)
anyc = Counter()
for r in inc:
    for c in {r["primary_code"], r["secondary_code"]} - {""}:
        anyc[c] += 1
print("| Code | Primary | Share of N | Mentioned at all |\n|---|---|---|---|")
for c in ["C1", "C2", "C3", "C4", "C5", "C6"]:
    print(f"| {c} | {prim.get(c,0)} | {100*prim.get(c,0)/n:.1f}% | {anyc.get(c,0)} |")
print("Payment type:", dict(Counter(r["payment_type"] for r in inc)))
