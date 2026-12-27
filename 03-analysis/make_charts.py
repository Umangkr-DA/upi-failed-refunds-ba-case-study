"""Regenerate the README charts from 02-evidence/complaints-coding-sheet.csv.
Usage: py make_charts.py   (needs: pip install matplotlib)
Charts describe public posts and reviews only; they show what goes wrong, not how often."""
import csv, os
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, "..", "02-evidence")
OUT = os.path.join(HERE, "charts")
os.makedirs(OUT, exist_ok=True)
rows = list(csv.DictReader(open(os.path.join(EV, "complaints-coding-sheet.csv"), encoding="utf-8")))
apps = {r["ID"]: r["app"] for r in csv.DictReader(open(os.path.join(EV, "playstore_coded.csv"), encoding="utf-8"))}
inc = [r for r in rows if r["scope_decision"] == "include"]
n = len(inc)
NAVY, LIGHT, GREY, ORANGE, TEAL = "#1f2a44", "#9bbcf0", "#8a919e", "#e07b39", "#2a9d8f"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
NOTE = ""

# 1. cause codes
names = {"C1": "No status or deadline shown", "C2": "Delay beyond a stated window", "C3": "Reversed, compensation not paid",
         "C4": "Several parties contacted", "C5": "Complaint stuck, no update", "C6": "Other / no timing given"}
prim = Counter(r["primary_code"] for r in inc)
anyc = Counter()
for r in inc:
    for c in {r["primary_code"], r["secondary_code"]} - {""}:
        anyc[c] += 1
codes = list(names)
fig, ax = plt.subplots(figsize=(8, 4.6))
y = range(len(codes))
ax.barh([i + 0.2 for i in y], [anyc[c] for c in codes], height=0.38, color=LIGHT, label="Mentioned at all")
ax.barh([i - 0.2 for i in y], [prim[c] for c in codes], height=0.38, color=NAVY, label="Primary cause")
for i, c in enumerate(codes):
    ax.text(prim[c] + 0.3, i - 0.2, str(prim[c]), va="center", fontsize=9)
    ax.text(anyc[c] + 0.3, i + 0.2, str(anyc[c]), va="center", fontsize=9, color=GREY)
ax.set_yticks(list(y)); ax.set_yticklabels([f"{c}  {names[c]}" for c in codes]); ax.invert_yaxis()
ax.set_xlabel("Number of in-scope cases"); ax.legend(frameon=False, loc="upper right")
ax.set_xlim(0, max(anyc.values()) * 1.15)
ax.set_title(f"Causes in {n} in-scope public complaints", loc="left", fontweight="bold")
fig.text(0.01, 0.01, NOTE, fontsize=7.5, color=GREY)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(os.path.join(OUT, "cause_codes.png"), dpi=160); plt.close(fig)

# 2. cases by source
src = Counter(apps.get(r["ID"], "X") if r["source"] == "Play Store" else "X" for r in inc)
order = ["GPay", "PhonePe", "Paytm", "BHIM", "X"]
fig, ax = plt.subplots(figsize=(8, 3.4))
bars = ax.bar(order, [src[o] for o in order], color=[NAVY] * 4 + [TEAL])
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.3, int(b.get_height()), ha="center", fontsize=9)
ax.set_ylabel("In-scope cases"); ax.set_title(f"Where the {n} in-scope cases come from", loc="left", fontweight="bold")
fig.text(0.01, 0.01, "Play Store: stratified random sample, up to 15 reviews per app. X: posts with a recoverable link.", fontsize=7.5, color=GREY)
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(os.path.join(OUT, "cases_by_source.png"), dpi=160); plt.close(fig)

# 3. days waited
def parse(v):
    v = v.strip()
    if v in ("", "unknown", "n/a"): return None
    if v.startswith(">"): return float(v[1:]), "+"
    if v.startswith("~"): return float(v[1:]), "~"
    if "-" in v:
        a, b = v.split("-"); return (float(a) + float(b)) / 2, "~"
    return float(v), ""
pts = []
for r in inc:
    p = parse(r["days_since_debit"])
    if p: pts.append((r["ID"], p[0], p[1], r["payment_type"], r["days_since_debit"]))
pts.sort(key=lambda t: t[1])
col = {"P2P": NAVY, "merchant": ORANGE, "unknown": GREY}
CAP = 25
fig, ax = plt.subplots(figsize=(8, 0.34 * len(pts) + 1.8))
for i, (cid, d, tag, typ, raw) in enumerate(pts):
    ax.barh(i, min(d, CAP), color=col.get(typ, GREY), height=0.65)
    ax.text(min(d, CAP) + 0.4, i, f"{raw} " + ("day" if raw == "1" else "days") + (" (bar cut off)" if d > CAP else ""), va="center", fontsize=8)
ax.set_yticks(range(len(pts))); ax.set_yticklabels([p[0] for p in pts], fontsize=8)
ax.axvline(1, color=NAVY, ls="--", lw=1); ax.axvline(5, color=ORANGE, ls="--", lw=1)
ax.text(1.1, -0.9, "P2P limit T+1", color=NAVY, fontsize=8); ax.text(5.1, -0.9, "merchant limit T+5", color=ORANGE, fontsize=8)
ax.set_xlim(0, CAP + 7); ax.set_ylim(len(pts) - 0.4, -1.4); ax.set_xlabel("Days since debit, as stated in the post or review")
ax.set_title(f"How long people had waited (the {len(pts)} of {n} cases that say)", loc="left", fontweight="bold")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=col[k], label=k) for k in col], frameon=False, loc="upper right", title="Payment type")
fig.text(0.01, 0.005, "Ranges plotted at midpoint; '>' and '~' as written. Payment type is often unknown, so the matching limit is not always clear.", fontsize=7, color=GREY)
fig.tight_layout(rect=(0, 0.025, 1, 1)); fig.savefig(os.path.join(OUT, "days_waited.png"), dpi=160); plt.close(fig)
print("charts written:", sorted(os.listdir(OUT)))
