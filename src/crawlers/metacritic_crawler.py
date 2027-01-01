
import argparse
import hashlib
import re
import time
from pathlib import Path

import pandas as pd
import requests

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id",
    "game_name", "author_hash", "created_at_utc",
    "text_raw", "raw_rating", "playtime_hours", "url"
]

API_URL = "https://backend.metacritic.com/reviews/metacritic/user/games/{}/platform/pc/web"


def sha256_hex(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def crawl_metacritic(slug, appid, game, target=1200,
                     start="2022-01-01",
                     end="2026-12-31",
                     sleep_sec=1.5):

    url = API_URL.format(slug)

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json"
    }

    rows = []
    seen_ids = set()
    offset = 0
    limit = 50
    total = None

    platform_counts = {}

    session = requests.Session()

    while True:

        params = {
            "offset": offset,
            "limit": limit,
            "filterBySentiment": "all",
            "sort": "date"
        }

        response = None
        blocked = False

        for attempt in range(3):
            try:
                response = session.get(
                    url,
                    params=params,
                    headers=headers,
                    timeout=(10, 25)
                )

                if response.status_code == 403:
                    blocked = True
                    break

                if response.status_code in (429, 500, 502, 503):
                    time.sleep(5 * (attempt + 1))
                    continue

                response.raise_for_status()
                break

            except requests.RequestException as error:
                print("[WARNING]", error)
                time.sleep(5 * (attempt + 1))

        if blocked:
            print(f"HTTP 403 tại offset={offset}: dừng, giữ lại dữ liệu đã lấy.")
            break

        if response is None or response.status_code != 200:
            raise RuntimeError("Không truy cập được Metacritic API.")

        result = response.json().get("data") or {}
        reviews = result.get("items") or []

        if total is None:
            total = int(result.get("totalResults") or 0)
            print("Tổng review API:", total)

        if not reviews:
            break

        if offset == 0:
            print("MẪU:", reviews[0])

        for item in reviews:

            platform = str(item.get("platform", "")).strip()
            platform_counts[platform] = (
                platform_counts.get(platform, 0) + 1
            )

            # Chỉ lấy review PC
            if platform and platform.casefold() != "pc":
                continue

            review_id = str(item.get("id", "")).strip()
            text = re.sub(
                r"\s+", " ",
                str(item.get("quote", ""))
            ).strip()

            author = str(item.get("author", "")).strip()

            date = pd.to_datetime(
                item.get("date"),
                utc=True,
                errors="coerce"
            )

            score = pd.to_numeric(
                item.get("score"),
                errors="coerce"
            )

            if not review_id or review_id in seen_ids:
                continue

            if not author or len(text.split()) < 5:
                continue

            if pd.isna(date) or pd.isna(score):
                continue

            if not 0 <= score <= 10:
                continue

            date_only = date.strftime("%Y-%m-%d")

            if not start <= date_only <= end:
                continue

            seen_ids.add(review_id)

            rows.append({
                "record_id": f"mc_{slug}_{review_id}",
                "source": "source2",
                "subsource": "metacritic",
                "app_id": str(appid),
                "game_name": game,
                "author_hash": sha256_hex(author),
                "created_at_utc": date_only + "T00:00:00Z",
                "text_raw": text,
                "raw_rating": int(score),
                "playtime_hours": None,
                "url": (
                    f"https://www.metacritic.com/game/"
                    f"{slug}/user-reviews/"
                )
            })

            if target > 0 and len(rows) >= target:
                break

        print(
            f"Đã đọc {offset + len(reviews)}/{total} | "
            f"PC hợp lệ: {len(rows)}"
        )

        if target > 0 and len(rows) >= target:
            break

        offset += len(reviews)

        if total and offset >= total:
            break

        time.sleep(sleep_sec)

    print("\nPhân bố nền tảng:", platform_counts)

    return pd.DataFrame(rows, columns=EXPECTED_COLS)


def main():

    parser = argparse.ArgumentParser(
        description="Metacritic PC Reviews Crawler"
    )

    parser.add_argument("--slug", required=True)
    parser.add_argument("--appid", required=True)
    parser.add_argument("--game", required=True)
    parser.add_argument("--target", type=int, default=300)
    parser.add_argument("--start", default="2022-01-01")
    parser.add_argument("--end", default="2026-12-31")
    parser.add_argument("--sleep", type=float, default=1.5)
    parser.add_argument("--out", required=True)

    args = parser.parse_args()

    df = crawl_metacritic(
        slug=args.slug,
        appid=args.appid,
        game=args.game,
        target=args.target,
        start=args.start,
        end=args.end,
        sleep_sec=args.sleep
    )

    if df.empty:
        print("\nKhông có review PC hợp lệ. Không tạo file rỗng.")
        return

    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)

    df = df.drop_duplicates(
        subset=["record_id"]
    )

    df = df[~df["text_raw"].str.lower().duplicated()]
    df = df[EXPECTED_COLS]

    df.to_parquet(output, index=False)

    print("\n===== HOÀN THÀNH =====")
    print("Số mẫu:", len(df))
    print("Số cột:", len(df.columns))
    print("Đường dẫn:", output)


if __name__ == "__main__":
    main()
