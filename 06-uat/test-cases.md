# UAT test cases

| ID | Scenario | Expected result | Stories |
|---|---|---|---|
| UAT-1 | P2P payment debited on day T and fails | Card shows deadline T+1, labelled person-to-person | US-01, US-10 |
| UAT-2 | Merchant payment debited on day T and fails | Card shows deadline T+5, labelled merchant | US-01, US-10 |
| UAT-3 | Reversal arrives before the deadline | Status goes Pending, Reversed, Closed; no compensation shown | US-02 |
| UAT-4 | Deadline passes with no reversal | Status becomes Overdue and a notification is sent | US-04 |
| UAT-5 | Case is 3 days past the deadline | Card shows ₹300 accrued so far, payable only if the case ends in a reversal | US-07 |
| UAT-6 | Customer taps Escalate on an overdue case | Complaint created with prefilled details; reference number shown | US-05 |
| UAT-7 | Compensation is credited | Status becomes Closed with amount and date shown | US-08 |
| UAT-8 | Open timeline after a full case | Every event appears once, in date order | US-06 |
| UAT-9 | Money returns on the deadline day, then on the day after | No compensation on deadline day; ₹100 for the day after | US-07 |
| UAT-10 | Bank sends an unrecognised status | Card shows Pending, never a wrong status | US-02 |
| UAT-11 | Case pending before deadline, then reversed | Reminder sent while pending, none after reversal | US-03 |
| UAT-12 | Case changes status three times | Exactly three notifications, one per change | US-11 |
| UAT-13 | Open any case card | Two-sentence rule explanation shows | US-09 |
| UAT-14 | Escalated case stays unresolved | Card shows how to file with RBI Ombudsman | US-12 |
| UAT-15 | Export a case summary | File holds transaction, deadline, timeline, complaint reference | US-13 |
| UAT-16 | Support agent opens the same case | Agent sees the same timeline and deadline | US-14 |
| UAT-17 | Payment is debited, then completes late to the payee with no reversal | Case closes as completed; no compensation shown to the payer; card says the payee is compensated | US-07, US-02 |
| UAT-18 | Bank status feed is unavailable | Card shows the deadline and "Status unavailable", stays Pending, never a guessed status | US-02 |
| UAT-19 | Bank posts a reversal after the card already showed Overdue | Status updates to Compensation due; no second Overdue alert | US-04, US-07 |
| UAT-20 | Customer taps Escalate twice | One complaint is created; the same reference number is shown | US-05 |
| UAT-21 | Compensation credit fails or is reported as not credited | Case stays Compensation due and is not Closed | US-08 |
