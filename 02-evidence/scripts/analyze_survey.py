"""
Summarise the Google Forms survey export (CSV). Counts only: with n this small, percentages mislead.
Usage:  py analyze_survey.py path\\to\\responses.csv
Writes survey_results.md next to the CSV. If the file name suggests simulated data
(synthetic, simulated, test, dummy, fake) the output is stamped SIMULATED and saved under a different name.
"""
import csv, os, sys
from collections import Counter

OPTS = {
    2: ("Q2. How long did the refund take?", ["Same day", "1 to 2 days", "3 to 5 days", "Over 5 days", "Still waiting"]),
    3: ("Q3. Did the app show when the money would come back?", ["Yes", "Somewhat", "No"]),
    4: ("Q4. Whom did you contact?", ["Payment app", "My bank", "Merchant or receiver", "More than one", "Nobody"]),
    5: ("Q5. Did you receive compensation for the delay?", ["Yes", "No", "Not applicable (refund was on time)", "Did not know it exists"]),
}

def main(path):
    rows = list(csv.reader(open(path, encoding="utf-8-sig")))
    body = [r + [""] * (6 - len(r)) for r in rows[1:] if any(c.strip() for c in r)]
    yes = [r for r in body if r[1].strip() == "Yes"]
    sim = any(w in os.path.basename(path).lower() for w in ("synthetic", "simulated", "test", "dummy", "fake"))
    out = []
    if sim:
        out += ["# SIMULATED DATA: NOT FINDINGS. Do not publish, cite or put on a resume.", ""]
    out += ["# Survey results", "", f"- Source file: {os.path.basename(path)}",
            f"- Responses received: {len(body)}", f"- Answered Yes to Q1 (n): {len(yes)}",
            f"- Answered No to Q1: {sum(1 for r in body if r[1].strip() == 'No')}", "",
            "Q2 to Q5 are counts among the n who answered Yes to Q1. Indicative only, not representative.", ""]
    for i, (title, opts) in OPTS.items():
        c = Counter(r[i].strip() for r in yes)
        out += [f"## {title}", "", "| Answer | Count |", "|---|---|"]
        out += [f"| {o} | {c.get(o, 0)} |" for o in opts]
        extra = [k for k in c if k not in opts]
        out += [f"| (other: {k}) | {c[k]} |" for k in extra] + [""]
    flags = []
    for n, r in enumerate(body, 2):
        if r[1].strip() == "Yes" and any(not r[i].strip() for i in (2, 3, 4, 5)):
            flags.append(f"row {n}: answered Yes but left Q2 to Q5 blank")
        if r[2].strip() == "Still waiting" and r[5].strip() == "Yes":
            flags.append(f"row {n}: still waiting for the refund but says compensation was received")
    out += ["## Data checks", ""] + ([f"- {f}" for f in flags] if flags else ["- No inconsistent rows found."])
    name = "survey_results_SIMULATED.md" if sim else "survey_results.md"
    dest = os.path.join(os.path.dirname(os.path.abspath(path)), name)
    open(dest, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"Wrote {dest}")
    print("\n".join(out[:8]))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: py analyze_survey.py responses.csv")
    main(sys.argv[1])
