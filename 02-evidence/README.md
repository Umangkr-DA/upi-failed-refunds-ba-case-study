# Evidence plan

Complaint counts below are final after the Play Store spot-check (10 checked, 1 changed); re-run `scripts/tally_complaints.py` after any change. Survey counts are collected (see section 2). State n for each source. Simulated responses are never findings.

## 0. Published scale data
- RBI Annual Report of the Ombudsman Scheme 2024-25 (1 Dec 2025): 13,34,244 complaints under the Integrated Ombudsman Scheme in FY 2024-25; 2,96,321 reached RBI Ombudsman offices; 91.22% lodged digitally.
- No UPI-specific or failed-debit count in that report.
- RBI Annual Report of the Ombudsman Scheme 2025-26: 3,67,855 complaints at the Ombudsman offices, up 24.14% from 2,96,321; 2,62,074 (71.25%) came through the online portal. No UPI failed-debit count in the part of the report read.
- These are escalated cases, so they understate how often debits fail.

## 1. Public complaints (target 30 to 40)
Sources: X and Play Store (Reddit was not used). Paraphrase, keep the link, omit names and account details. Use [complaints-coding-sheet.csv](complaints-coding-sheet.csv). The `compensation_mentioned` column records yes or no for whether the post or review mentions compensation or RBI deadlines.
- Log **every post you review**, including exclusions, with a `scope_decision` and reason. Count only `include` rows toward N.
- One **primary** cause code per post, plus an optional secondary code. Shares in the table use primary codes.
- Inclusion rule: money debited, payment shown as failed or pending, and no completed payment. Exclude undelivered orders, successful-but-disputed payments, cancelled-booking refunds, fraud and wrong-recipient cases.
- **Do not commit screenshots to GitHub.** They show names, UPI IDs, UTR numbers and partial account numbers. Keep only the paraphrase and the link.

| Code | Cause | Count (primary code) | Share of N (n = 45 in-scope of 73 reviewed) |
|---|---|---|---|
| C1 | No status or deadline shown | 7 | 15.6% |
| C2 | Bank delay beyond the deadline | 4 | 8.9% |
| C3 | Reversed, but compensation not paid | 0 | 0.0% |
| C4 | Contacted more than one party | 4 | 8.9% |
| C5 | Complaint stuck, no update | 8 | 17.8% |
| C6 | Other | 22 | 48.9% |

See also [in-app-messages.md](in-app-messages.md) for what the apps displayed in the screenshots.

## 2. Survey (5 tap questions, 12 to 15 people reached personally)
1. In the last 12 months, did a UPI payment fail while the money was debited? (Yes / No; only Yes continues)
2. How long did the refund take? (Same day / 1 to 2 days / 3 to 5 days / Over 5 days / Still waiting)
3. Did the app show when the money would come back? (Yes / Somewhat / No)
4. Whom did you contact? (Payment app / My bank / Merchant or receiver / More than one / Nobody)
5. Did you receive compensation for the delay? (Yes / No / Not applicable / Did not know it exists)

**Result (real responses, Google Form export, [survey_responses.csv](survey_responses.csv); full tables in [survey_results.md](survey_results.md)):** 35 responses, 28 said Yes to Q1 (n = 28), 7 said No. How reached: the form link was shared in college groups and sent directly to friends and hostel mates. The number of people who saw the link is not known, so no response rate is reported. All respondents are likely students or people in the author's circle, so the sample skews young and campus-based.

| Question (among n = 28) | Counts |
|---|---|
| Q2 Refund time | Same day 5, 1 to 2 days 13, 3 to 5 days 5, Over 5 days 4, Still waiting 1 |
| Q3 App showed when money would return | Yes 8, Somewhat 12, No 8 |
| Q4 Whom contacted | Payment app 9, My bank 3, Merchant or receiver 3, More than one 7, Nobody 6 |
| Q5 Compensation | Yes 2, No 3, Did not know it exists 11, Not applicable (on time) 12 |

Reading the counts:
- 10 of 28 waited 3 days or more (3 to 5 days 5, over 5 days 4, still waiting 1). Q2 buckets cannot be matched to the T+1 / T+5 deadlines, because the payment type is not recorded and "1 to 2 days" straddles T+1.
- Only 8 of 28 said the app showed when the money would return; 20 said "Somewhat" or "No".
- 22 of 28 contacted someone; 7 of those contacted more than one party.
- Among the 16 who did not answer "Not applicable" to Q5, 11 did not know compensation exists and 2 received it.
- Data checks: row 4 says "Still waiting" but "compensation received" (kept, flagged). Four respondents with a same-day refund did not choose "Not applicable" on Q5, so Q5 is read as awareness only, not as proof a deadline was missed.
- Limitation: a small personal sample, indicative and not representative. Counts only, no percentages claimed.

## 3. Sources not used
Reddit threads and interviews were considered and left out. Public-post evidence comes from X and the Play Store only; the survey adds the questions public posts cannot answer (what the app showed, whether people knew compensation exists).

## Play Store collection method (scripted)
Script: [scripts/collect_playstore.py](scripts/collect_playstore.py). Run with `python collect_playstore.py` from the `scripts` folder.
1. Pulls the newest 1 and 2 star reviews (India store) for GPay, PhonePe, Paytm and BHIM from the last 12 months.
2. Keeps reviews that mention a debit **and** a failure or refund word, and drops fraud and wrong-recipient words.
3. Draws a **random sample per app** (up to 15 each, fixed seed), so the sample is not hand-picked and no single app dominates. The window is the newest 2,000 one-star and 2,000 two-star reviews per app, so it may cover less than 12 months; the run log records how far back each app reached.
4. Each sampled review gets a manual scope decision and cause code in the coding sheet. Only `include` rows count toward N.
5. `output/playstore_run_log.txt` records the date, window and counts. Paste those numbers into this section after the run.

Limitations: low-star reviews only; keyword filter can miss paraphrased complaints and Roman-script Hindi beyond the common phrases; each review gives one person's account with no way to verify it. The raw output folder is git-ignored, so only paraphrases and links are committed.

## Play Store run and coding (21 Dec 2026)
- Run log: [playstore_run_log.txt](playstore_run_log.txt). Window: newest 1 and 2 star reviews per app, India store. Paytm and BHIM reached back to 26 Dec 2025; GPay (30 Apr 2026) and PhonePe (20 Apr 2026) hit the 4,000-review cap, so their window is shorter.
- 4 apps, 127 keyword candidates (GPay 21, PhonePe 19, Paytm 16, BHIM 71). A stratified random sample of 60 (up to 15 per app, seed 42) was coded: 42 included, 18 excluded. Coded rows: [playstore_coded.csv](playstore_coded.csv).
- **Coding method:** first-pass coding was AI-assisted; each paraphrase is written in new words. Ten borderline rows were flagged `needs_spot_check` and re-reviewed against the original text and the inclusion rule (record in [spot-check-worksheet.md](spot-check-worksheet.md)). **Spot-check result: 10 checked, 1 changed** (PS-004, include to exclude, because the payment completed).
- Inclusion rule for reviews: money debited and the payment shown failed or pending, not completed at the time of writing. Excluded: payments that were delayed but completed, duplicate-payment disputes, UPI Lite top-ups, AutoPay or mandate disputes, plain service complaints and reviews too vague to judge.
- Code C6 ("other") is large for Play Store reviews because most say "debited, not refunded" with no timing, so a deadline breach cannot be confirmed.

## Survey analysis
After exporting the Google Form responses as CSV, run `py scripts/analyze_survey.py responses.csv`. It writes `survey_results.md` with counts for Q2 to Q5 among respondents who answered Yes to Q1, and flags inconsistent rows. Files whose names suggest simulated data are stamped SIMULATED and are never findings. The file used here, `survey_responses.csv`, is the real Google Form export.

Three X posts (X-02, X-04, X-13) were reviewed but excluded from the counts because their links could not be recovered and they cannot be verified. They stay in the coding sheet for the audit trail.
