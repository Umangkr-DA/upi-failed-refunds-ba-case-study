# Success metrics, risks and dependencies

Metrics describe the proposed feature and would be measured in a pilot. The only numbers collected for this case study are baselines from the survey; they come from the real survey (n = 28 who had a failed debit; counts, not percentages).

| Metric | Definition | Baseline | Target |
|---|---|---|---|
| Deadline awareness | Share who say the app showed when money would return | 8 of 28 said yes (12 somewhat, 8 no) | Above baseline |
| Contacts per case | Parties contacted per failed debit | 22 of 28 contacted someone; 7 contacted more than one | 1 (the app) |
| Overdue cases escalated within 1 day | Share of overdue cases escalated within 1 day | Not measured today | Set after pilot |
| Compensation visibility | Share of overdue cases where customer sees compensation due | 2 of 28 received compensation; 11 did not know it exists | 100% |
| Compliance baseline: reversed within deadline | Share of failed debits reversed by T+1 / T+5 | 18 of 28 within 2 days; 10 took 3 days or more (incl. 1 still waiting) | Tracked, not a product target: reversal is a bank obligation (RBI rule = 100%) |

## Risks
| Risk | Impact | Response |
|---|---|---|
| Bank response codes do not map cleanly to statuses | Wrong status shown | Start with the two RBI cases; show Pending for unknown codes |
| Showing deadlines increases complaints | More load on banks and support | Treat as valid cases; track resolution time |
| Compensation calculated wrongly | Loss of trust, legal exposure | Calculate only from the rule; cover in UAT |
| NPCI's UPI Help already covers status and complaints, so the card looks redundant | The proposal may be seen as duplicate work | Position the card as the in-app front end for UPI Help / UDIR (deadline, overdue flag, accrued compensation), and check what UPI Help shows before claiming a gap |
| App shows compensation to the payer when it belongs to the payee (late completion) | US-07 / FR-8 show the wrong amount | Show payer compensation only when the case ends in a reversal or return; covered by UAT-17 |
| Banks do not share status data | No live status | Fall back to a deadline-only card |
| Case details leak through notifications | Privacy breach | No account numbers in any alert |

## Dependencies and assumptions
- Banks and NPCI expose reversal and complaint status to the app (NPCI's UDIR framework lets members expose real-time dispute status; confirm the UPI equivalent).
- The RBI circular's UPI rows stay unchanged.
- Independent case study; no company system assumed.
