# Options considered

Ratings are judgements made for the case study.

| Option | What it is | Customer visibility | Needs from others | Verdict |
|---|---|---|---|---|
| **A. In-app case card** | App opens a case with deadline, status, escalation, compensation | High: same screen as the payment | Status data from banks and NPCI | **Recommended** |
| B. Bank SMS on failure | Payer bank texts deadline and status | Medium: one-way, no escalation | Bank only | Useful add-on, not enough alone |
| C. Shared NPCI status portal | One public lookup for any failed debit | Medium: customer must find it | NPCI build and every bank | Strong but slow, outside one app's control. NPCI's UPI Help (pilot, 2025) already covers part of this |
| D. Status quo | Rules exist, no new visibility | Low | Nothing | Rejected: it is the problem |

Existing solutions are compared in [existing-solutions.md](existing-solutions.md): Option A is meant to build on UPI Help / UDIR, not replace it.

**Why A:** it is the only option that puts deadline, status and escalation on the screen the customer already uses. If bank data is unavailable, it degrades to a deadline-only card (see risks).
