# Spot-check record (10 borderline Play Store rows)

Rule applied: include only if money was debited, the payment was shown failed or pending, and it had not completed when the review was written. If a review says the payment completed, it is excluded. If the outcome is ambiguous, it is excluded. The RBI/NPCI failed-transaction rule covers a debit that did not complete; a completed payment is not reversed, and a late credit compensates the payee (NPCI OC 93).

| ID | First call | Final call | Reason |
|---|---|---|---|
| PS-001 | Exclude | Exclude | Debit happened only after 2 to 3 hours and completed |
| PS-003 | Exclude | Exclude | Both payments completed; the extra deduction is a duplicate payment, a merchant-refund dispute outside the failed-transaction rule |
| PS-004 | Include | **Exclude (changed)** | The review says the money reached the receiver after 2 days; payment completed, no reversal owed. It is a real example of the late-completion path in UAT-17 |
| PS-014 | Include | Include | Recharge debited, service not received, 11 days later still unresolved; fits "debited, no confirmation at merchant" (T+5) |
| PS-019 | Exclude | Exclude | Ambiguous whether the money was returned or paid to the biller late |
| PS-027 | Exclude | Exclude | Payments completed; deduction was delayed |
| PS-036 | Exclude | Exclude | Says the money is not deducted when the payment fails |
| PS-040 | Include | Include | Debit taken, status stuck on Processing, no completion stated |
| PS-048 | Include | Include | Debited, receiver not credited, no refund after about 2 months |
| PS-059 | Exclude | Exclude | Reads as no debit |

**Result: 10 checked, 1 changed.** The author challenged PS-003 and PS-004 and asked for the remaining rows to be decided against the project scope and the RBI/NPCI rules. All other included Play Store rows were re-scanned for any statement that the payment completed; none was found.
