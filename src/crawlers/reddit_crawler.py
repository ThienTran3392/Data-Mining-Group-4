import os

os.makedirs("src/crawlers", exist_ok=True)

reddit_code = '''import argparse
import hashlib
import re
import time
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd
import requests

ARCTIC_POSTS = "https://arctic-shift.photon-reddit.com/api/posts/search"
ARCTIC_COMMENTS = "https://arctic-shift.photon-reddit.com/api/comments/search"

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id", "game_name",
    "author_hash", "created_at_utc", "text_raw", "raw_rating",
    "playtime_hours", "url",
]

def sha256_hex(val: str) -> str:
    return hashlib.sha256(val.encode("utf-8")).hexdigest()

def to_iso_utc(created):
    if created is None:
        return None
    if isinstance(created, (int, float)):
        return datetime.fromtimestamp(created, tz=timezone.utc).isoformat().replace("+00:00", "Z")
    dt = pd.to_datetime(created, utc=True, errors="coerce")
    return None if pd.isna(dt) else dt.isoformat().replace("+00:00", "Z")

def valid_text(text: str, min_words: int = 5) -> bool:
    if not text:
        return False
    t = re.sub(r"\\s+", " ", text).strip()
    if t.lower() in {"[deleted]", "[removed]", "deleted", "removed"}:
        return False
    if re.fullmatch(r"https?://\\S+", t):
        return False
    return len(t.split()) >= min_words

def generate_windows(start_ym: str = "2022-01", end_ym: str = "2026-12"):
    periods = pd.period_range(start_ym, end_ym, freq="Q")
    for p in periods:
        yield p.start_time.strftime("%Y-%m-%d"), p.end_time.strftime("%Y-%m-%d")

def fetch_arctic(url: str, params: dict, sleep_sec: float = 1.0) -> list:
    for attempt in range(4):
        try:
            r = requests.get(url, params=params, timeout=25)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep([5, 15, 30, 45][attempt])
                continue
            r.raise_for_status()
            time.sleep(sleep_sec)
            return r.json().get("data", [])
        except Exception:
            time.sleep([5, 15, 30, 45][attempt])
    return []

def crawl_reddit(subreddits, appid, game, target, sleep_sec=1.0, start_ym="2022-01", end_ym="2026-12"):
    rows, seen = [], set()
    for after, before in generate_windows(start_ym, end_ym):
        for sub in subreddits:
            if len(rows) >= target:
                break
            posts = fetch_arctic(
                ARCTIC_POSTS,
                {"subreddit": sub, "after": after, "before": before, "limit": 100},
                sleep_sec=sleep_sec,
            )
            for item in posts:
                pid = str(item.get("id", ""))
                if not pid or pid in seen:
                    continue
                author = str(item.get("author", "") or "")
                if author in {"", "[deleted]", "AutoModerator"}:
                    continue
                title = str(item.get("title", "") or "")
                body = str(item.get("selftext", "") or "")
                text = f"{title}. {body}".strip(". ") if body else title
                if not valid_text(text):
                    continue
                ts = to_iso_utc(item.get("created_utc"))
                if not ts:
                    continue
                seen.add(pid)
                rows.append({
                    "record_id": f"reddit_{pid}",
                    "source": "source2",
                    "subsource": "reddit",
                    "app_id": str(appid),
                    "game_name": game,
                    "author_hash": sha256_hex(author),
                    "created_at_utc": ts,
                    "text_raw": text,
                    "raw_rating": item.get("score", 0),
                    "playtime_hours": None,
                    "url": f"https://www.reddit.com{item.get('permalink', '')}",
                })
                if len(rows) >= target:
                    break
            if len(rows) >= target:
                break
            comments = fetch_arctic(
                ARCTIC_COMMENTS,
                {"subreddit": sub, "after": after, "before": before, "limit": 100},
                sleep_sec=sleep_sec,
            )
            for item in comments:
                cid = str(item.get("id", ""))
                if not cid or cid in seen:
                    continue
                author = str(item.get("author", "") or "")
                if author in {"", "[deleted]", "AutoModerator"}:
                    continue
                text = str(item.get("body", "") or "")
                if not valid_text(text):
                    continue
                ts = to_iso_utc(item.get("created_utc"))
                if not ts:
                    continue
                seen.add(cid)
                link_id = str(item.get("link_id", "")).replace("t3_", "")
                rows.append({
                    "record_id": f"reddit_c_{cid}",
                    "source": "source2",
                    "subsource": "reddit",
                    "app_id": str(appid),
                    "game_name": game,
                    "author_hash": sha256_hex(author),
                    "created_at_utc": ts,
                    "text_raw": text,
                    "raw_rating": item.get("score", 0),
                    "playtime_hours": None,
                    "url": f"https://www.reddit.com/r/{sub}/comments/{link_id}/_/{cid}/",
                })
                if len(rows) >= target:
                    break
    return pd.DataFrame(rows, columns=EXPECTED_COLS)

def main():
    ap = argparse.ArgumentParser(description="Crawler Reddit (Arctic Shift API) chuan 11 cot cho Cum Nguon 2.")
    ap.add_argument("--subreddits", nargs="+", required=True)
    ap.add_argument("--appid", required=True)
    ap.add_argument("--game", required=True)
    ap.add_argument("--target", type=int, required=True)
    ap.add_argument("--sleep", type=float, default=1.0)
    ap.add_argument("--start", default="2022-01")
    ap.add_argument("--end", default="2026-12")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    df = crawl_reddit(
        args.subreddits, args.appid, args.game, args.target,
        sleep_sec=args.sleep, start_ym=args.start, end_ym=args.end,
    )
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(args.out, index=False)
    print(f"Saved {len(df)} rows -> {args.out}")

if __name__ == "__main__":
    main()
'''

metacritic_code = '''import argparse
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
            text = re.sub(r"\\s+", " ", txt_el.get_text(" ", strip=True)) if txt_el else ""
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
'''

with open("reddit_crawler.py", "w", encoding="utf-8") as f:
    f.write(reddit_code)

with open("metacritic_crawler.py", "w", encoding="utf-8") as f:
    f.write(metacritic_code)

print("Created reddit_crawler.py and metacritic_crawler.py")
