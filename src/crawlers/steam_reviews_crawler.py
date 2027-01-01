import argparse
import hashlib
import json
import re
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

HOMECONTENT_URL = "https://steamcommunity.com/app/{appid}/homecontent/"

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id", "game_name",
    "author_hash", "created_at_utc", "text_raw", "raw_rating",
    "playtime_hours", "url",
]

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

DEFAULT_FILTERS = ["toprated", "trendyear", "trendsixmonths", "trendthreemonths", "mostrecent"]
BACKOFF_DELAYS = [5, 15, 30, 45]


def sha256_hex(val: str) -> str:
    return hashlib.sha256(str(val).encode("utf-8")).hexdigest()


def normalize_for_hash(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower().strip())


def is_valid_text(text: str, min_words: int = 5) -> bool:
    if not text:
        return False
    cleaned = re.sub(r"\s+", " ", text).strip()
    if cleaned.lower() in {"[deleted]", "[removed]", "deleted", "removed"}:
        return False
    if re.fullmatch(r"https?://\S+", cleaned):
        return False
    words = cleaned.split()
    if len(words) < min_words:
        return False
    if len({w.lower() for w in words}) < 3:
        return False
    compact = cleaned.replace(" ", "")
    alpha_count = len(re.findall(r"[A-Za-z]", compact))
    if alpha_count < 10 or (alpha_count / max(len(compact), 1)) < 0.35:
        return False
    return True


def parse_steam_date(raw: str) -> str | None:
    if not raw:
        return None
    s = re.sub(r"\s+", " ", raw).strip()
    s = re.split(r"(?i)last\s+edited", s)[0].strip()
    s = re.sub(r"(?i)^posted(?:\s+on)?\s*:?\s*", "", s).strip(" .")
    now_utc = datetime.now(timezone.utc)

    for fmt in ("%B %d, %Y", "%b %d, %Y", "%d %B, %Y", "%d %b, %Y", "%d %B %Y", "%d %b %Y"):
        try:
            dt = datetime.strptime(s, fmt).replace(tzinfo=timezone.utc)
            return dt.isoformat().replace("+00:00", "Z")
        except ValueError:
            continue

    for fmt in ("%B %d", "%b %d", "%d %B", "%d %b"):
        try:
            dt = datetime.strptime(s, fmt).replace(year=now_utc.year, tzinfo=timezone.utc)
            if dt > now_utc:
                dt = dt.replace(year=now_utc.year - 1)
            return dt.isoformat().replace("+00:00", "Z")
        except ValueError:
            continue

    dt = pd.to_datetime(s, utc=True, errors="coerce")
    if pd.isna(dt):
        return None
    return dt.isoformat().replace("+00:00", "Z")


def parse_playtime_hours(raw: str) -> float:
    if not raw:
        return 0.0
    m = re.search(r"([\d,]+(?:\.\d+)?)\s*hrs?\s+on\s+record", raw, re.I)
    if not m:
        m = re.search(r"([\d,]+(?:\.\d+)?)", raw)
    if not m:
        return 0.0
    try:
        return round(float(m.group(1).replace(",", "")), 2)
    except ValueError:
        return 0.0


def build_session() -> requests.Session:
    s = requests.Session()
    s.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/131.0.0.0 Safari/537.36"
        ),
        "Accept": "text/html, */*; q=0.01",
        "Accept-Language": "en-US,en;q=0.9",
        "X-Requested-With": "XMLHttpRequest",
    })
    s.cookies.update({
        "birthtime": "283993201",
        "lastagecheckage": "1-0-1979",
        "wants_mature_content": "1",
        "mature_content": "1",
    })
    return s


def fetch_html(session: requests.Session, appid: str, params: dict, sleep_sec: float) -> str | None:
    url = HOMECONTENT_URL.format(appid=appid)
    headers = {"Referer": f"https://steamcommunity.com/app/{appid}/reviews/"}
    for attempt, delay in enumerate(BACKOFF_DELAYS):
        try:
            r = session.get(url, params=params, headers=headers, timeout=25)
            if r.status_code in (403, 429) or r.status_code >= 500:
                print(f"  [HTTP {r.status_code}] Đợi {delay}s (lần {attempt + 1}/{len(BACKOFF_DELAYS)})...")
                time.sleep(delay)
                continue
            r.raise_for_status()
            time.sleep(sleep_sec)
            return r.text
        except requests.RequestException as exc:
            print(f"  [Lỗi mạng] AppID {appid}: {exc} -> đợi {delay}s...")
            time.sleep(delay)
    return None


def parse_card(card, appid: str, game_name: str, subsource: str, min_words: int) -> dict | None:
    title_el = card.select_one(".apphub_CardContentTitle, .reviewInfo .title, .title")
    title_text = title_el.get_text(" ", strip=True).lower() if title_el else ""
    if "not recommended" in title_text:
        raw_rating = 0
    elif "recommended" in title_text:
        raw_rating = 1
    else:
        return None

    date_el = card.select_one(".date_posted")
    iso_utc = parse_steam_date(date_el.get_text(" ", strip=True) if date_el else "")
    if not iso_utc:
        return None

    text_el = card.select_one(".apphub_CardTextContent")
    if not text_el:
        return None
    text_copy = BeautifulSoup(str(text_el), "html.parser")
    for junk in text_copy.select(
        ".date_posted, .early_access_review, .received_compensation, .refunded, .review_was_helpful"
    ):
        junk.decompose()
    for br in text_copy.find_all("br"):
        br.replace_with(" ")
    text_raw = re.sub(r"\s+", " ", text_copy.get_text(" ", strip=True)).strip()
    if not is_valid_text(text_raw, min_words=min_words):
        return None

    hours_el = card.select_one(".hours")
    playtime_hours = parse_playtime_hours(hours_el.get_text(" ", strip=True) if hours_el else "")

    review_url = (card.get("data-modal-content-url") or "").strip()
    if not review_url:
        link_el = card.select_one("a[href*='/recommended/']")
        review_url = link_el["href"].strip() if link_el else f"https://store.steampowered.com/app/{appid}/"

    author_el = card.select_one(".apphub_CardContentAuthorName a")
    author_seed = ""
    if author_el:
        author_seed = (author_el.get("href") or author_el.get_text(strip=True)).strip()
    if not author_seed:
        author_seed = review_url

    card_html = str(card)
    m = re.search(r"UserReviewVote(?:Up|Down|Tag)\([^)]*'(\d{6,})'", card_html)
    if not m:
        m = re.search(r"(?:ReviewPopup|review_)(\d{6,})", card_html, re.I)
    rid = m.group(1) if m else sha256_hex(f"{appid}|{review_url}|{text_raw[:120]}")[:16]

    return {
        "record_id": f"steam_{appid}_{rid}",
        "source": "steam",
        "subsource": subsource,
        "app_id": str(appid),
        "game_name": game_name,
        "author_hash": sha256_hex(author_seed),
        "created_at_utc": iso_utc,
        "text_raw": text_raw,
        "raw_rating": raw_rating,
        "playtime_hours": playtime_hours,
        "url": review_url,
    }


def extract_next_form_params(soup: BeautifulSoup) -> dict | None:
    form = soup.select_one("form[id^='MoreContentForm']")
    if not form:
        for f in soup.select("form"):
            if f.select_one("input[name='userreviewscursor']") or f.select_one("input[name='userreviewsoffset']"):
                form = f
                break
    if not form:
        return None
    params = {}
    for inp in form.select("input[name]"):
        params[inp["name"]] = inp.get("value", "")
    return params if params else None


def save_rows_jsonl(path: Path, buffer: list[dict]):
    if not buffer:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        for row in buffer:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def crawl_one_game(
    session: requests.Session,
    appid: str,
    target: int,
    monthly_cap: int,
    start_ym: str,
    end_ym: str,
    language: str,
    min_words: int,
    sleep_sec: float,
    filters: list[str],
    max_pages_per_filter: int,
    subsource: str,
    ckpt_dir: Path,
) -> list[dict]:
    game_name = APP_ID_TO_NAME.get(appid, f"AppID_{appid}")
    ckpt_path = ckpt_dir / f"steam_hc_{appid}_ckpt.jsonl"
    rows, seen_ids, seen_text_hashes = [], set(), set()
    month_counts: Counter = Counter()
    year_counts: Counter = Counter()

    if ckpt_path.exists():
        with ckpt_path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue
                rid = str(rec.get("record_id", ""))
                ym = str(rec.get("created_at_utc", ""))[:7]
                text_raw = str(rec.get("text_raw") or "")
                if not rid or rid in seen_ids or ym < start_ym or ym > end_ym:
                    continue
                if not is_valid_text(text_raw, min_words=min_words):
                    continue
                if monthly_cap > 0 and month_counts[ym] >= monthly_cap:
                    continue
                t_hash = sha256_hex(normalize_for_hash(text_raw))
                if t_hash in seen_text_hashes:
                    continue
                rows.append(rec)
                seen_ids.add(rid)
                seen_text_hashes.add(t_hash)
                month_counts[ym] += 1
                year_counts[ym[:4]] += 1
                if len(rows) >= target:
                    break
        print(f"  [Resume] Đã nạp lại {len(rows)} mẫu từ checkpoint {ckpt_path}")

    print(f"[Bắt đầu] {game_name} ({appid}) | mục tiêu={target} | trần/tháng={monthly_cap} | {start_ym}..{end_ym}")

    for browsefilter in filters:
        if len(rows) >= target:
            break

        params = {
            "userreviewsoffset": "0",
            "p": "1",
            "numperpage": "10",
            "browsefilter": browsefilter,
            "l": "english",
            "appHubSubSection": "10",
            "filterLanguage": language,
            "forceanon": "1",
        }
        seen_signatures = set()
        buffer: list[dict] = []
        pages = 0
        print(f"  -- Bộ lọc: {browsefilter} --")

        while len(rows) < target and pages < max_pages_per_filter:
            sig = (params.get("p", ""), params.get("userreviewsoffset", ""), params.get("userreviewscursor", ""))
            if sig in seen_signatures:
                break
            seen_signatures.add(sig)

            html = fetch_html(session, appid, params, sleep_sec=sleep_sec)
            if not html:
                break

            soup = BeautifulSoup(html, "html.parser")
            cards = soup.select(".apphub_Card")
            if not cards:
                if pages == 0:
                    print(f"  [Cảnh báo] Không thấy .apphub_Card. Mẫu HTML: {html[:250]!r}")
                break

            pages += 1
            for card in cards:
                rec = parse_card(card, appid, game_name, subsource=subsource, min_words=min_words)
                if not rec:
                    continue
                ym = rec["created_at_utc"][:7]
                if ym < start_ym or ym > end_ym:
                    continue
                if rec["record_id"] in seen_ids:
                    continue
                if monthly_cap > 0 and month_counts[ym] >= monthly_cap:
                    continue
                t_hash = sha256_hex(normalize_for_hash(rec["text_raw"]))
                if t_hash in seen_text_hashes:
                    continue

                rows.append(rec)
                buffer.append(rec)
                seen_ids.add(rec["record_id"])
                seen_text_hashes.add(t_hash)
                month_counts[ym] += 1
                year_counts[ym[:4]] += 1
                if len(rows) >= target:
                    break

            if pages % 15 == 0 or len(rows) >= target:
                save_rows_jsonl(ckpt_path, buffer)
                buffer.clear()
                print(
                    f"    -> {game_name} [{browsefilter}] trang {pages}: "
                    f"{len(rows)}/{target} mẫu | phủ {len(month_counts)} tháng | năm: {dict(sorted(year_counts.items()))}"
                )

            next_params = extract_next_form_params(soup)
            if not next_params:
                break
            params = next_params

        save_rows_jsonl(ckpt_path, buffer)
        buffer.clear()

    print(f"[Xong game] {game_name}: {len(rows)}/{target} mẫu | phủ {len(month_counts)} tháng | năm: {dict(sorted(year_counts.items()))}")
    if month_counts:
        ms = sorted(month_counts.items())
        print(f"   Tháng đầu: {ms[:5]} | Tháng cuối: {ms[-5:]}")
    return rows


def main():
    ap = argparse.ArgumentParser(description="Crawler Steam Community Reviews (homecontent) chuan 11 cot")
    ap.add_argument("--appids", nargs="+", required=True)
    ap.add_argument("--targets", nargs="+", type=int, required=True)
    ap.add_argument("--monthly-cap", type=int, default=75, help="0 = không giới hạn")
    ap.add_argument("--start", default="2022-01")
    ap.add_argument("--end", default="2026-12")
    ap.add_argument("--language", default="english")
    ap.add_argument("--min-words", type=int, default=5)
    ap.add_argument("--sleep", type=float, default=0.35)
    ap.add_argument("--filters", nargs="+", default=DEFAULT_FILTERS)
    ap.add_argument("--max-pages-per-filter", type=int, default=180)
    ap.add_argument("--subsource", default="steam_community_reviews")
    ap.add_argument("--checkpoint-dir", default="_steam_checkpoints")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    appids = [str(a).strip() for a in args.appids]
    targets = args.targets * len(appids) if len(args.targets) == 1 else args.targets
    if len(targets) != len(appids):
        raise ValueError("Số lượng --targets phải bằng số lượng --appids (hoặc 1 số dùng chung).")

    session = build_session()
    ckpt_dir = Path(args.checkpoint_dir)
    all_rows = []
    for appid, target in zip(appids, targets):
        all_rows.extend(
            crawl_one_game(
                session=session,
                appid=appid,
                target=target,
                monthly_cap=args.monthly_cap,
                start_ym=args.start,
                end_ym=args.end,
                language=args.language,
                min_words=args.min_words,
                sleep_sec=args.sleep,
                filters=args.filters,
                max_pages_per_filter=args.max_pages_per_filter,
                subsource=args.subsource,
                ckpt_dir=ckpt_dir,
            )
        )

    df = pd.DataFrame(all_rows, columns=EXPECTED_COLS)
    if not df.empty:
        df = df.drop_duplicates(subset=["record_id"]).reset_index(drop=True)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out_path, index=False)
    print(f"\n[HOÀN TẤT] Đã lưu {len(df):,} dòng ({len(df.columns)} cột) -> {out_path}")


if __name__ == "__main__":
    main()
