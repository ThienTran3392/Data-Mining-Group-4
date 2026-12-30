import argparse
import hashlib
import re
import time
from pathlib import Path
import pandas as pd
import requests
from bs4 import BeautifulSoup

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id", "game_name",
    "author_hash", "created_at_utc", "text_raw", "raw_rating",
    "playtime_hours", "url",
]

def sha256_hex(val: str) -> str:
    return hashlib.sha256(val.encode("utf-8")).hexdigest()

def main():
    ap = argparse.ArgumentParser(description="Crawler Metacritic PC User Reviews chuan 11 cot cho Cum Nguon 2.")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--appid", required=True)
    ap.add_argument("--game", required=True)
    ap.add_argument("--target", type=int, default=300)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
    }
    rows, page = [], 0
    while len(rows) < args.target and page < 30:
        url = f"https://www.metacritic.com/game/{args.slug}/user-reviews/?platform=pc&page={page}"
        try:
            r = requests.get(url, headers=headers, timeout=20)
            if r.status_code in (403, 429, 503):
                print(f"[WARN] Metacritic blocked ({r.status_code}) at {url}. Fallback to Reddit per group rule.")
                break
            r.raise_for_status()
        except Exception as e:
            print(f"[WARN] Metacritic error: {e}")
            break

        soup = BeautifulSoup(r.text, "html.parser")
        cards = soup.select("[data-testid='user-review'], .c-siteReview")
        if not cards:
            break
        for c in cards:
            txt_el = c.select_one(".c-siteReview_quote, [data-testid='review-quote']")
            author_el = c.select_one(".c-siteReviewHeader_username, [data-testid='review-author']")
            score_el = c.select_one(".c-siteReviewScore span, [data-testid='review-score']")
            date_el = c.select_one(".c-siteReviewHeader_date, [data-testid='review-date']")
            text = re.sub(r"\s+", " ", txt_el.get_text(" ", strip=True)) if txt_el else ""
            if len(text.split()) < 5:
                continue
            author = author_el.get_text(strip=True) if author_el else f"anon_{page}_{len(rows)}"
            score = pd.to_numeric(score_el.get_text(strip=True), errors="coerce") if score_el else None
            dt = pd.to_datetime(date_el.get_text(strip=True), utc=True, errors="coerce") if date_el else None
            created_iso = None if dt is None or pd.isna(dt) else dt.isoformat().replace("+00:00", "Z")
            h_short = sha256_hex(f"{author}|{text[:80]}")[:12]
            rows.append({
                "record_id": f"mc_{args.slug}_{h_short}",
                "source": "source2",
                "subsource": "metacritic",
                "app_id": str(args.appid),
                "game_name": args.game,
                "author_hash": sha256_hex(author),
                "created_at_utc": created_iso,
                "text_raw": text,
                "raw_rating": score,
                "playtime_hours": None,
                "url": url,
            })
            if len(rows) >= args.target:
                break
        page += 1
        time.sleep(1.5)

    df = pd.DataFrame(rows, columns=EXPECTED_COLS)
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)
    print(f"Saved {len(df)} Metacritic rows -> {args.out}")

if __name__ == "__main__":
    main()
