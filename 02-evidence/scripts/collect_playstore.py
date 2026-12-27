"""
Collect CANDIDATE Play Store reviews about debited-but-failed UPI payments.

Outputs (in ./output):
  playstore_candidates.csv  every review that passed the keyword filter
  playstore_sample.csv      random sample for manual scope coding
  playstore_run_log.txt     parameters and counts, for the README method note

Nothing here is a finding. Every row still needs a manual scope decision.
Usernames are never stored.
"""
import argparse, csv, os, random, re, time
from datetime import datetime, timedelta

from google_play_scraper import reviews, Sort

APPS = {
    "GPay": "com.google.android.apps.nbu.paisa.user",
    "PhonePe": "com.phonepe.app",
    "Paytm": "net.one97.paytm",
    "BHIM": "in.org.npci.upiapp",
}

DEBIT = re.compile(r"(debit|deduct|money cut|amount cut|cut from|paisa cut|paise? kat|kat (gaya|gaye|gya)|पैसे कट|कट गया|कट गए)", re.I)
FAIL = re.compile(
    r"(fail|pending|processing|stuck|not (received|credited|refunded|returned)|refund|revers|"
    r"didn'?t (get|receive)|nahi (mila|aaya)|wapas nahi|रिफंड|फेल|वापस नहीं|पेंडिंग)", re.I)
SKIP = re.compile(r"(scam|fraud|cheat|hack|phishing|wrong (number|account|upi|person|id))", re.I)


def is_candidate(text):
    """Keyword filter: debit word AND failure/refund word, and no fraud/wrong-recipient word."""
    if not text:
        return False
    return bool(DEBIT.search(text) and FAIL.search(text) and not SKIP.search(text))


def fetch(pkg, lang, score, cutoff, max_reviews, pause):
    out, token = [], None
    while len(out) < max_reviews:
        batch, token = reviews(pkg, lang=lang, country="in", sort=Sort.NEWEST,
                               count=200, filter_score_with=score, continuation_token=token)
        if not batch:
            break
        out.extend(batch)
        print(f"  {pkg} stars={score}: {len(out)} reviews so far, oldest {batch[-1]['at']:%Y-%m-%d}", flush=True)
        if batch[-1]["at"] < cutoff or token is None:
            break
        time.sleep(pause)
    return [r for r in out if r["at"] >= cutoff]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--months", type=int, default=12, help="how far back to look")
    ap.add_argument("--max-per-score", type=int, default=2000)
    ap.add_argument("--langs", default="en", help="comma list, e.g. en,hi")
    ap.add_argument("--per-app", type=int, default=15, help="random sample size per app (stratified)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--pause", type=float, default=1.5, help="seconds between requests")
    a = ap.parse_args()

    os.makedirs("output", exist_ok=True)
    cutoff = datetime.now() - timedelta(days=30 * a.months)
    seen, rows, log = set(), [], []
    log.append(f"Run date: {datetime.now():%Y-%m-%d %H:%M}")
    log.append(f"Window: reviews since {cutoff:%Y-%m-%d}; scores 1-2 only; langs={a.langs}; country=in")
    log.append(f"Apps: {', '.join(APPS)}; sort=newest; keyword filter = debit word AND failure/refund word, minus fraud/wrong-recipient words")

    for app, pkg in APPS.items():
        fetched = matched = 0
        oldest = None
        print(f"Starting {app}...", flush=True)
        for lang in a.langs.split(","):
            for score in (1, 2):
                try:
                    batch = fetch(pkg, lang, score, cutoff, a.max_per_score, a.pause)
                except Exception as e:
                    log.append(f"ERROR {app} lang={lang} score={score}: {e}")
                    continue
                fetched += len(batch)
                if batch:
                    o = min(r["at"] for r in batch)
                    oldest = o if oldest is None else min(oldest, o)
                for r in batch:
                    rid = r["reviewId"]
                    if rid in seen or not is_candidate(r["content"]):
                        continue
                    seen.add(rid)
                    matched += 1
                    rows.append({
                        "app": app, "date": r["at"].date().isoformat(), "score": r["score"],
                        "link": f"https://play.google.com/store/apps/details?id={pkg}&reviewId={rid}",
                        "text": (r["content"] or "").replace("\n", " ").strip(),
                    })
        back = oldest.strftime("%Y-%m-%d") if oldest else "n/a"
        log.append(f"{app}: fetched {fetched} (back to {back}), kept {matched} candidates")

    rows.sort(key=lambda x: x["date"], reverse=True)
    fields = ["app", "date", "score", "link", "text"]
    with open("output/playstore_candidates.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    random.seed(a.seed)
    sample = []
    for app in APPS:
        pool = [r for r in rows if r["app"] == app]
        sample += random.sample(pool, min(a.per_app, len(pool)))
    cols = ["ID", "source", "date", "link", "payment_type", "days_since_debit", "scope_decision",
            "exclusion_reason", "primary_code", "secondary_code", "short_paraphrase", "app", "score", "text"]
    with open("output/playstore_sample.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for i, r in enumerate(sample, 1):
            w.writerow({"ID": f"PS-{i:03d}", "source": "Play Store", "date": r["date"], "link": r["link"],
                        "app": r["app"], "score": r["score"], "text": r["text"]})

    log.append(f"Total candidates: {len(rows)}; stratified random sample, up to {a.per_app} per app (seed {a.seed}): {len(sample)}")
    open("output/playstore_run_log.txt", "w", encoding="utf-8").write("\n".join(log) + "\n")
    print("\n".join(log))


if __name__ == "__main__":
    main()
