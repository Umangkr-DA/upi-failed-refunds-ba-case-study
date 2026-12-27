# Requirements (BRD and FRD)

**Business objective:** cut the time customers spend chasing failed-transaction refunds, and the number of support contacts per case, by showing the applicable deadline, a live status, and escalation when the deadline is missed.

**Scope in:** debited-but-failed P2P and merchant payments; status and deadline; complaint and escalation; compensation visibility.
**Scope out:** fraud and scam disputes, wrong-recipient transfers, merchant settlement, NPCI core infrastructure.

## Status definitions (release 1)
| Status | Meaning |
|---|---|
| Pending | Debited, failed, awaiting reversal (also shown for any unknown bank response) |
| Reversed | Money returned |
| Overdue | Deadline passed with no reversal |
| Compensation due | Overdue case where compensation is owed and not yet credited |
| Closed | Money returned and nothing outstanding. In release 1 an on-time reversal moves to Closed automatically, and a compensation credit (US-08) closes a compensation case |

## Business requirements
| ID | Requirement | Pain point |
|---|---|---|
| BR-1 | Customer sees the applicable deadline (T+1 or T+5) for every debited-but-failed payment | P1 |
| BR-2 | Customer sees a live status until the money is back | P1 |
| BR-3 | Customer is alerted before the deadline and when it is missed | P3 |
| BR-4 | Customer can escalate in one step with details prefilled | P2, P3 |
| BR-5 | Customer sees compensation due and when it is credited | P4 |
| BR-6 | Every contact on a case sits in one trail | P2 |

## Functional requirements
| ID | Requirement | Serves |
|---|---|---|
| FR-1 | Classify a failed debit as P2P or merchant from transaction data | BR-1 |
| FR-2 | Deadline = transaction date + 1 day (P2P) or + 5 days (merchant); bank cut-offs such as 4 PM are configurable rules | BR-1 |
| FR-3 | Case card with amount, date, payment type, deadline, status | BR-1, BR-2 |
| FR-4 | Set status from bank and NPCI responses: Pending, Reversed, Overdue, Compensation due, Closed; Pending for any unknown response | BR-2 |
| FR-5 | Alert on every status change and before the deadline | BR-3 |
| FR-6 | Mark Overdue when the deadline passes without reversal | BR-3 |
| FR-7 | One-tap escalation creating a complaint with prefilled details and a reference number | BR-4 |
| FR-8 | Compensation due to the payer = Rs 100 x full days after the deadline (T+1 or T+5) until the payer's account is credited with the reversal. While the case is overdue, show the amount accrued so far with a note that it is payable only if the case ends in a reversal or return; show it as due only when the case ends in a reversal or return; if the payment completes late to the payee, show none to the payer and say the payee is compensated (OC 93, [open item 1](../01-rules/open-items.md)) | BR-5 |
| FR-9 | Confirmation when compensation is credited | BR-5 |
| FR-10 | One dated timeline of every alert, complaint and status change | BR-6 |
| FR-11 | Two-sentence rule explanation on the case card | BR-1 |
| FR-12 | Show how to file with the RBI Ombudsman when an escalated case stays unresolved | BR-4 |
| FR-13 | Export a case summary (transaction, deadline, timeline, complaint reference) | BR-6 |
| FR-14 | Support-agent view of the same timeline and deadline | BR-6 |

## Non-functional requirements (targets are proposals)
| ID | Requirement |
|---|---|
| NFR-1 | Accuracy: deadline and compensation match the RBI circular in every test case |
| NFR-2 | Timeliness: status change shows within 1 minute of bank or NPCI update |
| NFR-3 | Privacy: notifications carry no account or card numbers; only the customer sees case details |
| NFR-4 | Clarity: rule explained in two plain sentences, in the app's supported languages |
| NFR-5 | Availability: case card available whenever the app is |
