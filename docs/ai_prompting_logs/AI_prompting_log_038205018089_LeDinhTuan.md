# AI Prompting Log - Lê Đình Tuấn (038205018089)

- Đợt: Crawl Tuần 1 (Nguồn 2: Reddit + Metacritic - CS2 `730`, Apex Legends `1172470`)
- Ngày ghi: 2026-12-31

| Thời điểm / Lần | Mục đích / Prompt | Kết quả | Kiểm chứng & chỉnh sửa của con người |
| :--- | :--- | :--- | :--- |
| Lần 1 | Viết `source2_pilot.py` lấy Reddit `new.json` | HTTP 403 (0 dòng) | Xác nhận Reddit chặn request trực tiếp, dừng không ép |
| Lần 2 | Viết `source2_arctic_pilot.py` gọi Arctic Shift API | HTTP 500 (0 dòng) | Xác nhận API phía server lỗi, lưu log |
| Lần 3 | Viết `source2_mc_pilot.py` lấy Metacritic PC | 0 cards (0 dòng) | Xác nhận không lấy được dữ liệu từ máy hiện tại, báo nhóm |
| Lần 4 | Cập nhật `metacritic_crawler.py` (API PC, lọc nền tảng, xử lý 403) | Đưa lên PR #2 (`Tuan`) | Chạy pilot CS2 (50 mẫu) và Apex Legends (163 mẫu), rà lại schema 11 cột |
