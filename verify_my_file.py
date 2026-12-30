import sys, pandas as pd

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id", "game_name",
    "author_hash", "created_at_utc", "text_raw", "raw_rating",
    "playtime_hours", "url",
]

path, allowed = sys.argv[1], set(sys.argv[2:])
df = pd.read_parquet(path) if path.endswith(".parquet") else pd.read_csv(path)

assert list(df.columns) == EXPECTED_COLS, f"Sai cot/thu tu cot: {list(df.columns)}"
assert df["record_id"].nunique() == len(df), "Phat hien record_id bi trung!"
assert set(df["app_id"].astype(str)).issubset(allowed), f"Dinh nham game ngoai lo: {set(df['app_id'].astype(str)) - allowed}"
assert df["text_raw"].fillna("").str.split().str.len().ge(5).all(), "Con dong text_raw < 5 tu hoac rong!"
assert pd.to_datetime(df["created_at_utc"], utc=True, errors="coerce").notna().all(), "Co timestamp UTC loi!"
assert df["author_hash"].fillna("").str.match(r"^[0-9a-f]{64}$").all(), "author_hash chua dung chuan SHA-256!"

print(f"OK | {path} | {len(df):,} dong | Game: {df['app_id'].value_counts().to_dict()}")
