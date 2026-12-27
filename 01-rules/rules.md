# Rules: what RBI and NPCI require

Source: RBI circular on harmonisation of turnaround time (TAT) for failed transactions, DPSS.CO.PD No. 629, 20 Sep 2019, in force from 15 Oct 2019.

| Scenario | Who must act | Deadline | Compensation |
|---|---|---|---|
| P2P: payer debited, beneficiary not credited | Beneficiary bank, auto-reversal | T+1 day | ₹100 per day beyond T+1 |
| Merchant: payer debited, no confirmation at merchant | Auto-reversal | T+5 days | ₹100 per day beyond T+5 |

- T is the calendar date of the transaction.
- The deadline is an outer limit; banks are expected to resolve sooner.
- Compensation is paid to the customer's account without waiting for a complaint.
- Domestic transactions only.
- A customer with no redress within the deadline can complain to the RBI Integrated Ombudsman.

## Operating detail (NPCI OC 93, joint IMPS/UPI circular, 14 Oct 2019)

- **P2P:** the beneficiary bank should credit within T+1. If it cannot, it returns the amount by 4 PM on T+1 for UPI (5.30 PM for IMPS); otherwise NPCI debits the beneficiary bank and credits the remitting bank.
- The remitting bank credits its customer the amount plus compensation on the same day, and pays more if it delays.
- If the beneficiary bank credits the payee late, the payee's account is credited with compensation instead.
- **Merchant:** the acquiring bank raises the return within 4 calendar days; otherwise compensation is debited from it. The issuing bank credits its customer the same day or by day 5, and pays additional compensation if delayed.
- **Day count:** compensation runs from the transaction date to the credit or reversal date and is not applicable within T+1 (P2P) or T+5 (merchant). Examples in the circular: a P2P credit on T+3 earns Rs 200; a P2M credit on T+7 earns Rs 200.
- Compensation does not apply to wrong credits or fraudulent transactions, which is why those cases are out of scope.

A **reversal is not a chargeback**. The deadlines apply to the failed debit itself. A chargeback is the bank-to-bank dispute used when a reversal does not happen.

## Complaint path

1. Customer raises a complaint in the UPI app and gets a reference number.
2. The app (TPAP) reviews it.
3. The customer's bank (PSP bank) handles it.
4. NPCI's dispute redressal mechanism takes unresolved cases.
5. RBI Integrated Ombudsman is the last step.

## Recent NPCI changes touching disputes

| Date | Change | Status |
|---|---|---|
| 15 Feb 2025 | Chargebacks accepted or rejected automatically from the beneficiary bank's response (OC 213) | Confirmed |
| 15 Jul 2025 | New chargeback rules incl. good-faith chargeback (OC 184B) | Confirmed |

## Source note
OC 93 is a scanned PDF with partly garbled text. Statements above come from the readable extract. Decisions that depend on it are tracked in [open-items](open-items.md).
