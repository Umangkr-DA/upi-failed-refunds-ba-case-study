# Data dictionary: complaints-coding-sheet.csv

One row per post or review examined, whether or not it was counted.

| Column | Values | Meaning |
|---|---|---|
| ID | X-nn, PS-nnn | X post or Play Store review. PS rows come from the stratified sample in `playstore_sample.csv` (raw text kept out of the repo) |
| source | X, Play Store | Where it was found |
| date | YYYY-MM-DD | Date posted |
| link | URL or "link not recovered" | Public link, so a reviewer can check it |
| payment_type | P2P, merchant, unknown, n/a | Type of payment, from the text or screenshot |
| days_since_debit | number, range, ">n", "~n", unknown, n/a | Days waited, as stated by the poster |
| scope_decision | include, exclude | Counted or not |
| exclusion_reason | text | Why it was excluded |
| primary_code | C1 to C6 | Main cause (include rows only) |
| secondary_code | C1 to C6 or blank | Second cause if clearly present |
| short_paraphrase | text | Neutral paraphrase, no names or account details |
| compensation_mentioned | yes, no, blank | Whether the post mentions compensation or RBI deadlines |

## Cause codes
| Code | Cause |
|---|---|
| C1 | No status or deadline shown |
| C2 | Bank delay beyond the deadline or stated window |
| C3 | Reversed, but compensation not paid |
| C4 | Contacted more than one party |
| C5 | Complaint stuck, no update |
| C6 | Other, including "debited, not refunded" with no timing given |

## Inclusion rule
Include if money was debited **and** the payment was shown failed or pending **and** it had not completed when the post was written. Exclude: payments that were delayed but completed (including any review that says the money reached the receiver), ambiguous outcomes, duplicate-payment disputes, undelivered orders, cancelled-booking refunds, wrong-recipient or fraud cases, UPI Lite top-ups, AutoPay or mandate disputes, vague posts, and posts whose link cannot be recovered.

## Privacy
Paraphrases only. No usernames, UPI IDs, account numbers or screenshots are stored in the repo.
