from pathlib import Path
import pandas as pd

STEAM_DIR = Path("data/raw/steam")


def merge_parquet(pattern: str, dedup_col: str, output_name: str):
    files = sorted(f for f in STEAM_DIR.glob(pattern) if f.name != output_name)
    if not files:
        print(f"[Bỏ qua] Không có file khớp '{pattern}' trong {STEAM_DIR}")
        return

    dfs = []
    for f in files:
        part = pd.read_parquet(f)
        print(f"  + {f.name}: {len(part):,} dòng")
        dfs.append(part)

    merged = pd.concat(dfs, ignore_index=True)
    if dedup_col in merged.columns:
        before = len(merged)
        merged = merged.drop_duplicates(subset=[dedup_col]).reset_index(drop=True)
        print(f"  -> Đã loại {before - len(merged):,} dòng trùng '{dedup_col}'")

    out_path = STEAM_DIR / output_name
    merged.to_parquet(out_path, index=False)
    print(f"[HOÀN TẤT] {out_path}: {len(merged):,} dòng\n")


if __name__ == "__main__":
    merge_parquet("FINAL_steam_*.parquet", "record_id", "steam_all_8games_merged.parquet")
    merge_parquet("news_*.parquet", "news_id", "steam_news_all.parquet")