# User stories (MoSCoW)

14 stories: 7 Must, 5 Should, 2 Could. Must stories are the smallest release that removes all four pain points.

| ID | Story | Acceptance criteria | Priority |
|---|---|---|---|
| US-01 | As a payer, I want to see the refund deadline for a failed debit, so that I know when to expect my money | Given a debited-but-failed payment, when I open it, I see the deadline date and whether it is T+1 or T+5 | Must |
| US-02 | As a payer, I want a live status on the payment, so that I do not have to ask anyone | Status is one of Pending, Reversed, Overdue, Compensation due or Closed and changes when the bank responds | Must |
| US-03 | As a payer, I want a reminder before the deadline, so that I know when to act | A notification is sent before the deadline for every pending case | Should |
| US-04 | As a payer, I want the case marked overdue when the deadline passes, so that I know my rights now apply | With no reversal at the deadline, status becomes Overdue and I am notified | Must |
| US-05 | As a payer, I want to escalate in one tap, so that I do not repeat details to several parties | Tapping Escalate creates a complaint with details prefilled and shows its reference number | Must |
| US-06 | As a payer, I want one trail for every contact, so that I can show what happened | Every alert, complaint and status change appears in one dated timeline | Should |
| US-07 | As a payer, I want to see the compensation due, so that I can claim what RBI requires | While a case is overdue the card shows the amount accrued so far (Rs 100 x days past the deadline) and says it is paid only if the case ends in a reversal. When it does end in a reversal, the app shows the amount due. If the payment instead completes late to the payee, the app shows no payer compensation | Must |
| US-08 | As a payer, I want confirmation when compensation is credited, so that I know the case is settled | A compensation credit moves the case to Closed and shows amount and date | Must |
| US-09 | As a payer, I want a plain explanation of the rule, so that I understand my rights | Two-sentence explanation of T+1, T+5 and compensation on the case card | Should |
| US-10 | As a payer, I want the app to tell P2P from merchant payments, so that I see the right deadline | Case card shows payment type and matching deadline; the two never swap in test cases | Must |
| US-11 | As a payer, I want an alert on every status change, so that I do not keep checking | A notification follows each status change | Should |
| US-12 | As a payer, I want a link to the RBI Ombudsman when an escalated case stays unresolved, so that I know the next step | After escalation with no resolution, the card explains how to file with the Ombudsman | Could |
| US-13 | As a payer, I want to export a case summary, so that I can share it with my bank | Export holds transaction, deadline, timeline and complaint reference | Could |
| US-14 | As a support agent, I want to see the same case timeline, so that I can help without asking the customer to repeat | Agent view shows the identical timeline and deadline | Should |

**Release 1 = US-01, 02, 04, 05, 07, 08, 10.** Closed is reached by on-time reversal, or by a compensation credit (US-08), in release 1 (see status definitions).
