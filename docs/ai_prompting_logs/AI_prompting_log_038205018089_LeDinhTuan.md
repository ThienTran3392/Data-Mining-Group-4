# AI Prompting Log — Thành viên Nhóm 4 (Data Mining)

> Quy định bắt buộc: Mỗi thành viên duy trì 01 file riêng tại `docs/ai_prompting_logs/AI_prompting_log_<MSSV>_<HoTenKhongDau>.md` (ví dụ: `AI_prompting_log_072206002792_TranNgocThien.md`) và cập nhật **hàng tuần trước 20:00 Chủ Nhật**.
> Bắt buộc ghi rõ **phần kiểm chứng và chỉnh sửa của con người (Human Verification)** để minh bạch học thuật khi giảng viên kiểm tra.

## Thông tin Thành viên

- **Họ và Tên:** Lê Đình Tuấn
- **MSSV:** `038205018089`
- **Chuyên ngành:** `Network Computer`
- **Vai trò trong Nhóm 4:** Crawl / xử lý Nguồn 2 (Metacritic / Reddit — CS2 `730`, Apex Legends `1172470`)

## Bảng Nhật ký Prompting Hàng tuần

| STT | Ngày | Tuần | Mã Task | Công cụ / Model AI sử dụng | Mục tiêu công việc | Prompt gốc (Tóm tắt hoặc trích nguyên văn) | Kết quả AI trả về | Kiểm chứng & Chỉnh sửa của Thành viên (Rất quan trọng!) | File / Commit liên quan |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-31 | Tuần 1 | S2-PILOT-1 | Gemini / AI Assistant | Viết pilot lấy Reddit `new.json` | Viết `source2_pilot.py` lấy Reddit `new.json` | Trả về script pilot | Chạy thực tế bị HTTP 403 (0 dòng); xác nhận Reddit chặn request trực tiếp, dừng không ép | `src/crawlers/` (nhánh `Tuan`) |
| 2 | 2026-12-31 | Tuần 1 | S2-PILOT-2 | Gemini / AI Assistant | Viết pilot gọi Arctic Shift API | Viết `source2_arctic_pilot.py` gọi Arctic Shift API | Trả về script pilot | Chạy thực tế bị HTTP 500 (0 dòng); xác nhận lỗi phía server và lưu log | `src/crawlers/` (nhánh `Tuan`) |
| 3 | 2026-12-31 | Tuần 1 | S2-PILOT-3 | Gemini / AI Assistant | Viết pilot lấy Metacritic PC | Viết `source2_mc_pilot.py` lấy Metacritic PC | Trả về script pilot | Chạy thực tế ra 0 cards (0 dòng); báo nhóm và chuyển sang hướng API | `src/crawlers/` (nhánh `Tuan`) |
| 4 | 2026-12-31 | Tuần 1 | S2-MC-FIX | Gemini / AI Assistant | Cập nhật crawler Metacritic PC & giảm 403 | Chuyển crawler sang API PC, lọc nền tảng, retry/403, xuất 11 cột | Trả về bản cập nhật `metacritic_crawler.py` | Rà schema 11 cột, chạy CS2 (50 mẫu) và Apex Legends (163 mẫu, không bị 403); ghi nhận edge-case `None`/lỗi mạng để xử lý tiếp | `src/crawlers/metacritic_crawler.py` (PR #2, nhánh `Tuan`) |
