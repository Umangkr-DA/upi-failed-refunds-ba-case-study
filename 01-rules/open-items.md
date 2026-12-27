# Open items and design decisions

Source read: NPCI OC 93 (FY 2019-20), "Harmonisation of TAT and customer compensation for failed transaction", a joint IMPS/UPI circular dated 14 Oct 2019 (listed as a reference circular in NPCI's IMPS Consolidated Circular NPCI/IMPS/CC/01, 31 Oct 2026). The PDF is a scan with partly garbled text, so only its readable lines are used below. The worked examples (P2P credited on T+3 and P2M credited on T+7 each earn Rs 200) are stated in the circular and match counting full days after T+1 or T+5.

| # | Open point | Status | What OC 93 says | Design decision |
|---|---|---|---|---|
| 1 | **Who receives compensation** | **Resolved (depends on the outcome)** | *If the amount cannot be credited and is returned:* NPCI debits the beneficiary bank and credits the remitting bank, and the remitting bank credits its customer (transaction amount + compensation) on the same day. *If the beneficiary bank credits the payee late:* the payee's account is credited with compensation | Compensation to the **payer** applies only when the case ends in a reversal or return. If the payment completes late to the payee, the compensation belongs to the payee and the app shows none to the payer. FR-8, US-07 and UAT-17 reflect this |
| 2 | **Compensation day count** | **Confirmed** | Worked examples: a P2P credit on T+3 earns 100 x 2 = Rs 200; a P2M credit on T+7 earns 100 x 2 = Rs 200. Compensation is calculated from the transaction date to the credit or reversal date, and is not applicable if it is within T+1 (P2P) or T+5 (P2M) | FR-8: Rs 100 x full days after the deadline (T+1 or T+5) |
| 3 | **Cut-off time** | **Confirmed** | Beneficiary bank returns the amount by 4 PM on T+1 for UPI (5.30 PM for IMPS); otherwise NPCI debits the beneficiary bank. For merchant transactions the acquiring bank raises the return within 4 days, and the issuing bank credits the customer the same day or by day 5 | FR-2 keeps cut-offs as configurable rules |
| 4 | OC 241 (effective 23 Dec 2026) | **Removed** | Only a secondary source (TeamLease RegTech) reports it; it was not found on NPCI's UPI circular page, so it is not cited anywhere in this repo | Not used. Add back only if the NPCI PDF is found |
| 5 | RBI 2025-26 Ombudsman report figures | **Confirmed** | RBI's own Annual Report of the Ombudsman Scheme 2025-26 gives 3,67,855 complaints at the ORBIs, up 24.14% from 2,96,321 | Cite RBI directly; Moneylife dropped |

Also from OC 93: compensation does not apply to wrong credits or fraudulent transactions (matches the out-of-scope list). Merchant failures use reason code 1065, "account debited but transaction confirmation not received at merchant location".

## Design input from the IMPS Consolidated Circular
- **UDIR (Unified Dispute and Issue Resolution):** members may connect their customer-facing channels to UDIR and expose real-time dispute status. This supports the case card's main dependency. Check that UPI has an equivalent before relying on it.
- Remitter banks must give timely updates on pending transactions, reversals and complaints (cl. 4.1.11) and reverse the debit for a failed transaction (cl. 4.1.12).
- Members must follow RBI's TAT and compensation guidelines (cl. 14); the circular itself states no numbers.
