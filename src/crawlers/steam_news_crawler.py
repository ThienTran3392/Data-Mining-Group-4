import argparse
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

STEAM_NEWS_URL = "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/"

APP_ID_TO_NAME = {
    "730": "Counter-Strike 2",
    "1172470": "Apex Legends",
    "359550": "Rainbow Six Siege",
    "2357570": "Overwatch 2",
    "440": "Team Fortress 2",
    "1085660": "Destiny 2",
    "2073850": "THE FINALS",
    "1517290": "Battlefield 2042",
}

NEWS_COLS = [
    "news_id", "app_id", "game_name", "title", "contents",
    "url", "author", "feedlabel", "feedname", "is_external_url",
    "published_at_utc", "year_month",
]

BACKOFF_DELAYS = [5, 15, 30, 45]


def parse_ym_bounds(start_ym: str, end_ym: str) -> tuple[int, int]:
    start_dt = pd.Timestamp(f"{start_ym}-01", tz="UTC")
    end_dt = (pd.Timestamp(f"{end_ym}-01", tz="UTC") + pd.offsets.MonthEnd(1)).replace(
        hour=23, minute=59, second=59
    )
    return int(start_dt.timestamp()), int(end_dt.timestamp())


def fetch_news_for_app(
    appid: str,
    start_ym: str,
    end_ym: str,
    max_items: int,
    sleep_sec: float,
) -> list[dict]:
    game_name = APP_ID_TO_NAME.get(appid, f"AppID_{appid}")
    start_ts, end_ts = parse_ym_bounds(start_ym, end_ym)

    rows, seen_gids = [], set()
    enddate = end_ts
    consecutive_old = 0

    print(f"[Bắt đầu News] {game_name} ({appid}) | {start_ym}..{end_ym}")

    while len(rows) < max_items:
        params = {
            "appid": appid,
            "count": 100,
            "maxlength": 0,
            "enddate": enddate,
            "format": "json",
        }
        data = None
        for attempt, delay in enumerate(BACKOFF_DELAYS):
            try:
                resp = requests.get(STEAM_NEWS_URL, params=params, timeout=25)
                if resp.status_code == 429 or resp.status_code >= 500:
                    time.sleep(delay)
                    continue
                resp.raise_for_status()
                data = resp.json()
                break
            except Exception as exc:
                print(f"  [Lỗi News] {appid}: {exc} -> đợi {delay}s (lần {attempt + 1})")
                time.sleep(delay)

        if not data:
            break
        items = data.get("appnews", {}).get("newsitems", [])
        if not items:
            break

        oldest_ts = None
        added = 0
        for item in items:
            gid = str(item.get("gid", "")).strip()
            ts = int(item.get("date", 0) or 0)
            if oldest_ts is None or ts < oldest_ts:
                oldest_ts = ts
            if not gid or gid in seen_gids or ts > end_ts or ts < start_ts:
                continue

            seen_gids.add(gid)
            added += 1
            iso_utc = datetime.fromtimestamp(ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")
            rows.append({
                "news_id": gid,
                "app_id": str(appid),
                "game_name": game_name,
                "title": (item.get("title") or "").strip(),
                "contents": (item.get("contents") or "").strip(),
                "url": item.get("url") or "",
                "author": item.get("author") or "",
                "feedlabel": item.get("feedlabel") or "",
                "feedname": item.get("feedname") or "",
                "is_external_url": bool(item.get("is_external_url", False)),
                "published_at_utc": iso_utc,
                "year_month": iso_utc[:7],
            })
            if len(rows) >= max_items:
                break

        print(f"  -> {game_name}: {len(rows)} tin")
        if oldest_ts is None or oldest_ts >= enddate:
            break
        if oldest_ts < start_ts:
            consecutive_old += 1
            if consecutive_old >= 2:
                break
        if added == 0 and oldest_ts < start_ts:
            break

        enddate = oldest_ts - 1
        time.sleep(sleep_sec)

    return rows


def main():
    parser = argparse.ArgumentParser(description="Crawler ISteamNews / Patch Notes cho Cụm Nguồn 1")
    parser.add_argument("--appids", nargs="+", required=True, help="VD: 730 1172470")
    parser.add_argument("--start", default="2022-01")
    parser.add_argument("--end", default="2026-12")
    parser.add_argument("--max-per-game", type=int, default=1500)
    parser.add_argument("--sleep", type=float, default=0.5)
    parser.add_argument("--out", required=True, help="VD: data/raw/steam/news_730_1172470_viet.parquet")
    args = parser.parse_args()

    all_rows = []
    for appid in args.appids:
        all_rows.extend(
            fetch_news_for_app(str(appid).strip(), args.start, args.end, args.max_per_game, args.sleep)
        )

    df = pd.DataFrame(all_rows, columns=NEWS_COLS)
    if not df.empty:
        df = df.drop_duplicates(subset=["news_id"]).reset_index(drop=True)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out_path, index=False)
    print(f"[HOÀN TẤT] Đã lưu {len(df):,} tin tức/patch -> {out_path}")


if __name__ == "__main__":
    main()