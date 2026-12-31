# AI Prompting Log — Nguyễn Hoàng Hải Đông

## Thông tin Thành viên
- **Họ và Tên:** Nguyễn Hoàng Hải Đông
- **MSSV:** 074206005124
- **Chuyên ngành:** Data Science & AI
- **Vai trò trong Nhóm 4:** Thu thập và kiểm tra dữ liệu Steam cho Team Fortress 2 (AppID 440) và Destiny 2 (AppID 1086060); hỗ trợ kiểm tra độ phủ thời gian và ghi nhận tiến độ.

---

## Bảng Nhật ký Prompting Hàng tuần

| STT | Ngày | Tuần | Mã Task | Công cụ / Model AI sử dụng | Mục tiêu công việc | Prompt gốc (Tóm tắt hoặc trích nguyên văn) | Kết quả AI trả về | Kiểm chứng & Chỉnh sửa của Thành viên (Human Verification) | File / Commit liên quan |
| :-: | :--- | :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-31 | Tuần 1 | W1-T01 | ChatGPT | Xử lý lỗi kết nối Steam khi chạy crawler | Hướng dẫn kiểm tra lỗi không phân giải được tên miền `steamcommunity.com` khi chạy Python crawler trên macOS. | Đề xuất kiểm tra DNS bằng `nslookup`, kiểm tra phân giải tên miền bằng Python và điều chỉnh DNS mạng nếu cần. | Tự chạy `nslookup steamcommunity.com` và `socket.gethostbyname()` trong Terminal. Sau khi điều chỉnh DNS, tên miền đã phân giải được và crawler có thể tiếp tục chạy. | `src/crawlers/steam_reviews_crawler.py` |
| 2 | 2026-12-31 | Tuần 1 | W1-T02 | ChatGPT | Kiểm tra logic Steam Reviews crawler | Phân tích cách crawler lấy review, sử dụng bộ lọc, giới hạn số lượng, giới hạn mẫu theo tháng và lưu checkpoint. | Giải thích luồng `crawl_one_game`, cách xử lý review trùng lặp, giới hạn số mẫu và các điểm cần kiểm tra về checkpoint, phân bố thời gian. | Đối chiếu giải thích với mã nguồn bằng cách đọc các đoạn code trong `steam_reviews_crawler.py`. Ghi nhận crawler có ghi checkpoint trong quá trình thu thập, nhưng checkpoint cũ bị xóa khi bắt đầu chạy lại và chưa có cơ chế resume từ checkpoint; đồng thời lưu ý giới hạn mẫu mỗi tháng không bảo đảm mọi tháng đều có dữ liệu. | `src/crawlers/steam_reviews_crawler.py` |
| 3 | 2026-12-31 | Tuần 1 | W1-T03 | ChatGPT | Chạy thử thu thập Steam Reviews cho Team Fortress 2 | Hướng dẫn chạy thử crawler với AppID 440, mục tiêu 20 review, giai đoạn 2022-01 đến 2026-12 và tối thiểu 5 từ mỗi review. | Đưa ra lệnh chạy thử và cách đọc kết quả thu thập theo số mẫu, số tháng và số năm. | Tự chạy lệnh trong môi trường `.venv`. Terminal xác nhận thu được 20/20 review sau 7 trang, phủ 17 tháng trong giai đoạn kiểm tra. Đây chỉ là dữ liệu pilot, chưa phải dữ liệu sản xuất đạt quota. | `data/raw/steam/pilot_440_dong.parquet` |
| 4 | 2026-12-31 | Tuần 1 | W1-T04 | ChatGPT | Kiểm tra chất lượng dữ liệu pilot | Hướng dẫn kiểm tra số dòng, số cột, tên cột, ID trùng lặp, nội dung rỗng và phân bố thời gian của file Parquet. | Đề xuất kiểm tra schema, dữ liệu thiếu, ID trùng lặp và thống kê review theo năm/tháng. | Tự kiểm tra file bằng Python/Pandas. Kết quả: 20 dòng, 11 cột; không có ID trùng lặp và không có review thiếu nội dung. Phân bố năm: 2022 có 4, 2023 có 6, 2024 có 8, 2025 có 2; chưa có mẫu năm 2026. Cần tiếp tục cải thiện độ phủ thời gian. | `data/raw/steam/pilot_440_dong.parquet` |
| 5 | 2026-12-31 | Tuần 1 | W1-T05 | ChatGPT | Quản lý file và chuẩn bị nộp GitHub | Hướng dẫn tạo `.gitignore`, loại trừ môi trường ảo và checkpoint, đồng thời tạo file AI Prompting Log cá nhân mà không ghi đè log thành viên khác. | Đề xuất các quy tắc ignore phù hợp và lệnh tạo thư mục/file log cá nhân. | Tự chạy `git status` và `ls -lah docs/ai_prompting_logs/`. Xác nhận checkpoint không còn xuất hiện trong danh sách file chưa theo dõi; file log cá nhân đã được tạo riêng, file của Trương Tuấn Việt vẫn được giữ nguyên. | `.gitignore`; `docs/ai_prompting_logs/AI_prompting_log_074206005124_NguyenHoangHaiDong.md` |

---

## Checklist Tự kiểm tra trước khi Nộp Log

- [x] Đã ghi lại các phiên AI hỗ trợ những công việc đã thực hiện và kiểm tra trong giai đoạn này.
- [x] Đã nêu cách tự kiểm chứng bằng Terminal, Python/Pandas và đối chiếu mã nguồn.
- [x] Không đưa API key, token, mật khẩu hoặc thông tin nhạy cảm vào nhật ký.
- [ ] Đã rà soát và bổ sung các phiên sử dụng AI khác trong tuần nếu có.
- [ ] Đã commit file lên GitHub và báo cáo Nhóm trưởng.

---

## Ghi chú tiến độ tại ngày 31/12/2026

- Đã chạy thử thu thập 20 review của Team Fortress 2 (AppID 440).
- File pilot hiện có 20 dòng và 11 cột.
- Chưa hoàn thành quota thu thập chính thức.
- Chưa xác nhận kết quả pilot cho Destiny 2 (AppID 1086060).
- Cần tiếp tục kiểm tra độ phủ thời gian, phương pháp lấy mẫu và khả năng đáp ứng schema trước khi thu thập số lượng lớn.
- Các kết quả trên là kết quả kiểm thử ban đầu, chưa được xem là dữ liệu đã nghiệm thu.