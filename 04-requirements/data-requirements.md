# Data requirements for the case card

The card needs a handful of facts per failed debit. This is the dependency the whole proposal rests on, so it is written out here. Source of each field is a proposal to confirm with a bank or app partner; **exact status codes are not listed because I have not seen NPCI's UPI specification.** Where UDIR or UPI Help could supply a field, that is noted as a possibility, not a confirmed fact.

## Fields

| Field | Used for | Likely source | Needed for |
|---|---|---|---|
| Transaction reference | Link the card to the payment and the complaint | Payment app | All |
| Debit date and time | Start of the clock (T) | Payment app / payer bank | US-01, 10 |
| Amount | Card header, complaint details | Payment app | US-01, 05 |
| Payment type (person to person or merchant) | Choose T+1 or T+5 | Payment app (payee type) | US-10 |
| Outcome status from the bank | Pending, failed, reversed, completed | Payer bank or NPCI (UDIR could expose it) | US-02 |
| Outcome date and time | Decide on time, overdue or late | Payer bank or NPCI | US-02, 04, 07 |
| Reversal or return posted (date, amount) | Reversed, or start of compensation days | Payer bank | US-02, 07 |
| Compensation credit (date, amount) | Confirm compensation and close the case | Payer bank | US-08 |
| Complaint reference | Show after escalation, export | Complaint system (UDIR or app) | US-05, 13 |

## Mapping to the five statuses

| What the app learns | Status shown |
|---|---|
| Debited, outcome not confirmed, or any unrecognised response | Pending |
| Reversal posted on or before the deadline | Reversed, then Closed |
| Deadline passed (derived by the app from debit time and payment type) and no reversal | Overdue |
| Reversal posted after the deadline | Compensation due |
| Payment completes late to the payee | Closed (completed); no payer compensation |
| Compensation credit posted | Closed |

Rules: Overdue and Compensation due are **derived by the app** from dates, not reported by banks. Only the outcome, the reversal and the compensation credit have to come from a bank or NPCI. If the feed is down, the card shows the deadline only (UAT-18).

## Questions to put to a partner
1. Can the bank or NPCI send the outcome and reversal events to the app in near real time?
2. Does UPI Help / UDIR expose a complaint reference and status that an app can show?
3. Who confirms the compensation credit, and in what form?
