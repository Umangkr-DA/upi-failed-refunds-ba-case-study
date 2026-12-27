# Stakeholders and RACI

Interest and influence ratings are assumptions for the case study.

| Stakeholder | Interest | Influence | Needs |
|---|---|---|---|
| Customer (payer) | Money back quickly | Low | Deadline, live status, one place to escalate |
| Payer bank (issuer) | Meet deadline, avoid compensation cost | High | Clear case data, fewer duplicate complaints |
| Beneficiary bank / merchant | Confirm or reverse the credit | Medium | Timely notice of failed credits |
| Payment app (GPay, PhonePe, Paytm) | User trust, fewer tickets | High (owns the screen) | Case data from banks and NPCI |
| NPCI | Reliable UPI, working dispute process | High | Fewer disputes reaching escalation |
| RBI | Customer protection, compliance | Highest (sets rules) | Evidence compensation is paid |

## RACI
R = does the work, A = accountable, C = consulted, I = informed. A real mapping would be confirmed with each party.

| Activity | Customer | Payer bank | Beneficiary bank / merchant | Payment app | NPCI | RBI |
|---|---|---|---|---|---|---|
| Set reversal deadlines | I | I | I | I | R | A |
| Reverse a failed debit by deadline | I | A | R | I | C | I |
| Show deadline and live status | I | C | C | A/R | C | I |
| Credit customer with compensation* | I | A/R | C | I | R | I |
| Take and track a complaint | R | R | C | A | C | I |
| Escalate an unresolved case | R | C | I | R | A | I |
| Decide an Ombudsman complaint | R | C | I | I | I | A/R |

\*Per NPCI OC 93, the remitting (payer) bank credits its customer the amount plus compensation and NPCI debits the beneficiary bank, so the payer bank is accountable and the beneficiary bank is consulted. If instead the payee is credited late, the payee is compensated. See [open item 1](../01-rules/open-items.md).
