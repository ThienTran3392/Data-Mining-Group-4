import re, sys, pandas as pd

EXPECTED_COLS = [
    "record_id", "source", "subsource", "app_id", "game_name",
    "author_hash", "created_at_utc", "text_raw", "raw_rating",
    "playtime_hours", "url",
]

# Cách chạy: python verify_my_file.py <duong_dan_file> <appid1> <appid2>
path, allowed = sys.argv[1], set(sys.argv[2:])
df = pd.read_parquet(path) if path.endswith(".parquet") else pd.read_csv(path)

assert list(df.columns) == EXPECTED_COLS, f"Sai cột/thứ tự cột: {list(df.columns)}"
assert df["record_id"].nunique() == len(df), "Phát hiện record_id bị trùng!"
assert set(df["app_id"].astype(str)).issubset(allowed), f"Dính nhầm game ngoài lô: {set(df['app_id'].astype(str)) - allowed}"
assert df["text_raw"].fillna("").str.split().str.len().ge(5).all(), "Còn dòng text_raw < 5 từ hoặc rỗng!"
assert pd.to_datetime(df["created_at_utc"], utc=True, errors="coerce").notna().all(), "Có timestamp UTC lỗi!"
assert df["author_hash"].fillna("").str.match(r"^[0-9a-f]{64}$").all(), "author_hash chưa đúng chuẩn SHA-256 (64 ký tự hex)!"

print(f"OK | {path} | {len(df):,} dòng | Game: {df['app_id'].value_counts().to_dict()}")