# UPI Failed-Transaction Refunds: Business Analysis Case Study

**Problem:** RBI requires a debited-but-failed UPI payment to be reversed by **T+1** (person-to-person) or **T+5** (merchant), with **₹100 per day** compensation after that. Customers cannot see the deadline, the status or the compensation.
**Proposal:** an in-app **case card** that shows all three and lets the customer escalate in one tap.
**Author:** Umang Kumar (UK) · Data Analytics / BA portfolio · Independent case study (no company system studied)

---

## At a glance

| | |
|---|---|
| Recommendation | In-app case card: deadline, live status, overdue flag, one-tap escalation, compensation view ([options](03-analysis/options.md)) |
| Release 1 (MVP) | 7 Must stories of 14 ([backlog](04-requirements/user-stories.md)) |
| Deliverables | Rules, stakeholders and RACI, evidence plan, as-is and to-be flows, gap analysis, options, BRD/FRD, 14 user stories, 3 wireframes, metrics and risks, 21 UAT cases, traceability |
| Short summary | [3-page PDF](docs/UPI_failed_refunds_summary.pdf) ([Word version](docs/UPI_failed_refunds_summary.docx)) |
| Method | Rule analysis, gap analysis, root-cause hypotheses, MoSCoW prioritisation, requirements traceability |

## Start here (3 minutes)

1. **The problem and the rules:** [01-rules/rules.md](01-rules/rules.md)
2. **The evidence:** the charts below, then [02-evidence](02-evidence)
3. **What I decided and why:** [decision log](03-analysis/decision-log.md), [options](03-analysis/options.md) and [what already exists](03-analysis/existing-solutions.md)
4. **What to build:** [user stories](04-requirements/user-stories.md), [release plan](04-requirements/release-plan.md), [status model](04-requirements/status-model.md)
5. **What it looks like:** [wireframes](05-wireframes)

## Evidence status (read this first)

| Layer | Status |
|---|---|
| RBI/NPCI rules | Checked against RBI circular DPSS.CO.PD No. 629 (20 Sep 2019) and NPCI OC 93 (joint IMPS/UPI). Cut-off, day count and compensation recipient confirmed from the OC 93 text. See [open-items](01-rules/open-items.md) |
| Scale of problem | RBI Ombudsman Annual Report 2024-25 (published data) |
| Customer evidence | Public complaints coded (X and Play Store). Survey run: 35 real responses, 28 with a failed debit (counts in [02-evidence](02-evidence/README.md)). No interviews were done. Every pain point is a hypothesis until confirmed |

Nothing in this repo is invented data. All survey responses are from real people.

## Key findings

1. **The rule exists; the customer cannot see it.** Deadline and compensation are set by RBI, but in the messages I audited the payment app shows only a transaction state or a generic window ([rules](01-rules/rules.md)).
2. **Four pain points (hypotheses):** P1 no deadline or live status, P2 three separate contacts and no single trail, P3 no automatic escalation after the deadline, P4 compensation not shown ([gap analysis](03-analysis/gap-analysis.md)).
3. **Three root causes:** the app shows transaction state, not the regulatory clock (RC1); no party owns the whole case (RC2); automatic compensation means nothing prompts anyone to explain it (RC3).
4. **Option A (in-app case card) wins** because it is the only option on the screen the customer already uses ([options](03-analysis/options.md)).
5. **Public complaints (45 in-scope of 73 reviewed, X and Play Store):** no clear status or deadline in 9, complaint stuck with no update in 12, delay beyond a stated window in 9. Apps show generic windows, not deadlines matched to the payment type, and none of the 45 coded complaints mentions compensation.
6. **Survey (n = 28 with a failed debit):** only 8 said the app showed when money would return; 7 contacted more than one party; 11 of the 16 who did not answer "refund was on time" did not know compensation exists, and only 2 got it. Indicative, not representative.
7. **Scale:** RBI's Ombudsman offices recorded 3,67,855 complaints in FY 2025-26, up 24.14% from 2,96,321 (RBI Annual Report of the Ombudsman Scheme 2025-26). The report has no UPI failed-debit count, which is why customer evidence is needed.

## Evidence at a glance

![Causes in the in-scope public complaints](03-analysis/charts/cause_codes.png)

![How long people had waited](03-analysis/charts/days_waited.png)

![Where the cases come from](03-analysis/charts/cases_by_source.png)

Survey (n = 28 with a failed debit): ![Refund time](02-evidence/charts/survey_q2_refund_time.svg) ![Deadline shown](02-evidence/charts/survey_q3_deadline_shown.svg) ![Whom contacted](02-evidence/charts/survey_q4_contacted.svg) ![Compensation](02-evidence/charts/survey_q5_compensation.svg)

Charts are generated from the coding sheet by [make_charts.py](03-analysis/make_charts.py). They describe public posts and reviews only, so they show what goes wrong, not how often.

## The proposed screens

| Where's my money? | Past the deadline | Compensation |
|---|---|---|
| <img src="05-wireframes/figma-screen1-wheres-my-money.png" width="220"> | <img src="05-wireframes/figma-screen2-past-the-deadline.png" width="220"> | <img src="05-wireframes/figma-screen3-compensation.png" width="220"> |

## Repo map

| Folder | Contents |
|---|---|
| [01-rules](01-rules) | Rule table, complaint path, open items, glossary, sources |
| [02-evidence](02-evidence) | Complaint coding sheet, data dictionary, in-app message audit, survey, collection and analysis scripts |
| [03-analysis](03-analysis) | Stakeholders and RACI, flows, gap analysis, options, decision log, charts, existing solutions |
| [04-requirements](04-requirements) | BRD and FRD, data requirements, user stories, release plan, status model, metrics and risks |
| [05-wireframes](05-wireframes) | Three mobile screens plus the escalation-sent state (PNG), with the Figma link |
| [06-uat](06-uat) | 21 UAT cases and traceability matrix |

## Key decisions

| Decision | Why |
|---|---|
| Scope limited to debited-but-failed P2P and merchant payments | OC 93 excludes fraud and wrong credits; keeps the problem testable |
| Recommend an in-app case card (Option A) | Only option on the screen customers already use |
| MVP is the 7 Must stories | Smallest release that removes all four pain points |
| Payer compensation shown only when a case ends in a reversal | If the payee is credited late, the payee is compensated (OC 93) |
| Unknown bank responses show Pending | A wrong status is worse than a cautious one |

All 14 decisions, with alternatives and evidence, are in the [decision log](03-analysis/decision-log.md).

## What I would do next

- Test the three wireframes with 3 to 5 users and record what they say.
- Share the clickable Figma prototype link (the design file is linked in 05-wireframes).
- Validate the status-feed dependency with a bank or app partner, since the whole proposal rests on it.
- Replace "indicative" hypotheses with tested ones as better evidence arrives.

## Limitations

- NPCI's UPI Help (pilot since 2025) already offers status checks and complaint tracking. I have not tested it or the apps' help screens, so "nobody shows a deadline by payment type" is a hypothesis. See [existing-solutions](03-analysis/existing-solutions.md).
- The survey is small (28 respondents with a failed debit) and reached through college groups, friends and hostel mates: indicative, not representative.
- Public complaints skew toward unresolved cases, because people who post and tag a bank or app are mostly the ones still waiting. They show what goes wrong, not how often.
- No interviews or Reddit threads were used. Public-post evidence comes from X and the Play Store only, which cannot show what would have helped.
- Pain points stay hypotheses until the evidence confirms them.
- Internal bank and app processing times are not public, so the as-is flow is built from published rules.
- No company's internal system was studied.
