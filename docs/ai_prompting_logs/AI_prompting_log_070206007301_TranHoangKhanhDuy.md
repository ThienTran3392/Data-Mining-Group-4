# AI Prompting Log — Sprint 1 (Crawl Dữ Liệu)

- **Thành viên:** Trần Hoàng Khánh Duy (`070206007301`)
- **Cụm nguồn & Game:** Nguồn 2 — Rainbow Six Siege (`359550`), Overwatch 2 (`2357570`)
- **Repo:** `https://github.com/ThienTran3392/Data-Mining-Group-4`

| Thời điểm (UTC+7) | Mục tiêu / Prompt tóm tắt | Kết quả / Đầu ra | Kiểm chứng & Chỉnh sửa của con người |
| :--- | :--- | :--- | :--- |
| 2026-12-31 05:10 | Cài Git, clone repo, kiểm tra `src/crawlers/` | Clone thành công; thấy `reddit_crawler.py` & `metacritic_crawler.py` | Xác nhận thiếu `verify_my_file.py` ở root; cài `pandas`, `pyarrow`, `requests`, `beautifulsoup4` |
| 2026-12-31 05:25 | Chạy `reddit_crawler.py` & `metacritic_crawler.py` | Arctic Shift trả `500` (Technical difficulties); Metacritic trả `403` | Dừng retry backoff dài; xóa file rỗng `mc_r6_duy.parquet`; báo Trưởng cụm Nguồn 2 |
| 2026-12-31 05:34 | Test `old.reddit.com` & `www.reddit.com` JSON | Cả hai trả `403` (HTML `theme-beta`) cho `r/Rainbow6` & `r/Overwatch` | Chuyển sang làm việc độc lập API (`verify_my_file.py`, log AI) và chờ nguồn/mirror từ nhóm |
