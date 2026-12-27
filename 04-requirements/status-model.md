# Case status model

The case card moves through five statuses (FR-4). Escalation is an action, not a status: it can be taken at any point after Overdue.

```mermaid
stateDiagram-v2
    [*] --> Pending: debit fails
    Pending --> Pending: unknown bank response
    Pending --> Reversed: reversal before the deadline
    Reversed --> Closed: nothing outstanding
    Pending --> Closed: payment completes on time
    Pending --> Overdue: deadline passes, no reversal
    Overdue --> CompDue: reversal arrives late
    state "Compensation due" as CompDue
    CompDue --> Closed: compensation credited (US-08)
    Overdue --> Closed: payment completes late to the payee, no payer compensation (UAT-17)
```

| Status | Entered when | Compensation shown to the payer |
|---|---|---|
| Pending | Debit failed, awaiting outcome, or any unknown bank response | No |
| Reversed | Money returned within the deadline | No |
| Overdue | Deadline (T+1 P2P, T+5 merchant) passes with no reversal | Amount accrued so far (Rs 100 x days), payable only if the case ends in a reversal or return |
| Compensation due | Reversal arrives after the deadline | Yes: Rs 100 x full days after the deadline |
| Closed | Money returned and nothing outstanding, or payment completed | No outstanding amount |

**Real-world example of the late-completion path:** a public review (PS-004) describes a vendor QR payment that was debited, showed "in progress" with an update promised in 2 days, and then reached the receiver after 2 days. Under this model the card would show Pending, then Overdue, then Closed with no payer compensation (UAT-17). The review is not counted as a failed-debit case.
