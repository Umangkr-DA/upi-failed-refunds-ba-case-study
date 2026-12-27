# Gap analysis and root causes

Working hypothesis: the rule sets a deadline and automatic compensation, and the customer sees none of it. Each gap stays a hypothesis until [the evidence](../02-evidence/README.md) confirms it.

| Dimension | What the rule says | What the customer likely sees (hypothesis) | Evidence that confirms it |
|---|---|---|---|
| Deadline | Fixed by payment type: T+1 or T+5 | App does not say which applies | Code C1, survey Q3 |
| Status | Rule table does not cover status visibility | "Pending" with no timeline | Code C1, survey Q3 |
| Compensation | ₹100 per day, paid without a complaint | Not shown, or customer has to ask | Code C3, survey Q5 |
| Escalation | App, bank, NPCI, Ombudsman | Customer chases several parties | Code C4, survey Q4 |
| Complaint trail | Reference number given in app | Trail split across app, bank, merchant | Code C5 |

## Pain points
- **P1** No deadline matched to the payment type, or live status shown
- **P2** Three separate contacts, no single trail
- **P3** No automatic escalation when the deadline passes
- **P4** Compensation due is not shown or explained

## Root causes (hypotheses)
- **RC1 (P1):** the app shows transaction state, not the regulatory clock, so T+1 and T+5 look the same.
- **RC2 (P2, P3):** reversal and compensation sit with banks while the customer's only screen is the app, so no party owns the whole case.
- **RC3 (P4):** compensation is meant to be automatic, so nothing prompts the app or bank to explain it.

## What the public evidence says so far (n = 45 in-scope X posts and Play Store reviews)

| Pain point | Signal | Strength |
|---|---|---|
| P1 | C1 is the primary code in 7 cases and mentioned in 9. Screenshots from apps show generic windows ("2 working days", a date five days out, "unable to update status"), none matched to the payment type | **Survey Q3 (n = 28):** 8 said yes, 12 somewhat, 8 no. Supported, and refined from "nothing shown" to "nothing matched to the payment type" ([in-app audit](../02-evidence/in-app-messages.md)) |
| P2 | C4 (several parties) is mentioned in 5 cases, mostly app-versus-bank hand-offs | Weak in public posts. **Survey Q4 (n = 28):** 7 contacted more than one party, 9 only the payment app, 6 nobody. Partly supported |
| P3 | C5 (complaint stuck, no update) is mentioned in 12 cases and C2 (delay beyond a stated window) in 9 | Supported by the public posts; the survey has no question on escalation |
| P4 | None of the 45 coded complaints (Play Store and X) mentions compensation or RBI deadlines | Consistent with P4, but absence in a complaint is weak evidence. **Survey Q5 (n = 28):** 11 did not know compensation exists, 3 said no, 2 said yes. Supported |

C6 (debited, no refund, no timing given) is the primary code in 22 cases, so most public posts cannot confirm a missed deadline on their own.

## Existing-solution check
NPCI's UPI Help (pilot, 2025) already offers status checks and complaint tracking, so the gap is narrower than "no complaint channel". The claim to test is that nobody shows the deadline for the payment type, an overdue flag and accrued compensation on the payment itself. See [existing-solutions.md](existing-solutions.md). This is a hypothesis until UPI Help and the apps are checked.
