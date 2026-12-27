"""Draw the survey charts (SVG) from survey_responses.csv.
Usage (from the scripts folder):  python make_survey_charts.py   (needs matplotlib)"""
import csv, os
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = os.path.join(base, "charts"); os.makedirs(out, exist_ok=True)
rows = list(csv.reader(open(os.path.join(base, "survey_responses.csv"), encoding="utf-8-sig")))[1:]
yes = [r for r in rows if r[1].strip() == "Yes"]; n = len(yes)

def bar(fname, title, order, data, color="#2f6f9f"):
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    vals = [data.get(k, 0) for k in order]
    ax.barh(order[::-1], vals[::-1], color=color)
    for i, v in enumerate(vals[::-1]): ax.text(v + 0.2, i, str(v), va="center", fontsize=9)
    ax.set_title(title, fontsize=10, loc="left"); ax.set_xlabel("Respondents")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(out, fname)); plt.close(fig)

c = lambda i: Counter(r[i].strip() for r in yes)
bar("survey_q2_refund_time.svg", f"How long did the refund take? (n = {n})", ["Same day","1 to 2 days","3 to 5 days","Over 5 days","Still waiting"], c(2))
bar("survey_q3_deadline_shown.svg", f"Did the app show when the money would come back? (n = {n})", ["Yes","Somewhat","No"], c(3))
bar("survey_q4_contacted.svg", f"Whom did you contact? (n = {n})", ["Payment app","My bank","Merchant or receiver","More than one","Nobody"], c(4))
bar("survey_q5_compensation.svg", f"Did you receive compensation? (n = {n})", ["Yes","No","Not applicable (refund was on time)","Did not know it exists"], c(5))

print("charts written to", out)
