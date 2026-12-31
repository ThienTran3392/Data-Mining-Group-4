# BÁO CÁO TIẾN ĐỘ THU THẬP DỮ LIỆU STEAM

**Thành viên:** Nguyễn Hoàng Hải Đông  
**MSSV:** 074206005124  
**Nhóm:** 4  
**Ngày báo cáo:** 31/12/2026  
**Phạm vi:** Steam Reviews – Team Fortress 2 và Destiny 2

---

## 1. Mục tiêu được phân công

Thu thập và kiểm tra dữ liệu đánh giá người dùng trên Steam cho hai trò chơi:

| Trò chơi | AppID | Mục tiêu dữ liệu thô |
|---|---:|---:|
| Team Fortress 2 | 440 | 1.500 reviews |
| Destiny 2 | 1086060 | 1.500 reviews |
| **Tổng cộng** | | **3.000 reviews** |

Khoảng thời gian yêu cầu: 2022–2026.

Dữ liệu cần được kiểm tra về cấu trúc, nội dung, ID trùng lặp, thời gian và khả năng sử dụng cho các bước phân tích tiếp theo.

## 2. Công việc đã thực hiện

### 2.1. Thiết lập môi trường

- Sử dụng Python trong môi trường ảo `.venv`.
- Kiểm tra lỗi phân giải tên miền `steamcommunity.com`.
- Sử dụng `nslookup` và Python `socket.gethostbyname()` để kiểm tra DNS.
- Điều chỉnh DNS mạng để khắc phục lỗi kết nối trong quá trình chạy thử crawler.
- Tạo `.gitignore` để loại trừ môi trường ảo, file cache Python, biến môi trường và thư mục checkpoint.

### 2.2. Kiểm tra crawler

Đã đọc và kiểm tra logic trong:

`src/crawlers/steam_reviews_crawler.py`

Các nội dung đã xem xét:

- Hàm `crawl_one_game()`.
- Cách sử dụng bộ lọc review.
- Cách loại bỏ ID trùng lặp.
- Giới hạn số lượng review.
- Giới hạn số mẫu theo tháng.
- Cách ghi checkpoint trong quá trình thu thập.

**Vấn đề kỹ thuật ghi nhận:**

1. Checkpoint được ghi trong quá trình crawl nhưng file checkpoint cũ bị xóa khi bắt đầu chạy lại. Hiện chưa có cơ chế resume từ checkpoint.
2. Giới hạn số review mỗi tháng không bảo đảm tất cả các tháng đều có dữ liệu.
3. Cần kiểm tra thêm tính đại diện của dữ liệu khi sử dụng nhiều bộ lọc Steam.
4. Cần tiếp tục kiểm tra độ chính xác của trường thời gian đối với các review có định dạng ngày không đầy đủ.

### 2.3. Chạy thử Team Fortress 2

Đã chạy thử crawler với cấu hình:

| Tham số | Giá trị |
|---|---|
| AppID | 440 |
| Mục tiêu | 20 reviews |
| Khoảng thời gian | 2022-01 đến 2026-12 |
| Số từ tối thiểu | 5 |
| Giới hạn mỗi tháng | 5 |
| Bộ lọc thực tế đã chạy | `toprated` |

**Kết quả chạy thử:**

- Thu thập được 20/20 reviews.
- Dữ liệu được lưu tại `data/raw/steam/pilot_440_dong.parquet`.
- Số trang đã xử lý: 7.
- Số tháng có dữ liệu: 17.
- Số dòng: 20.
- Số cột: 11.

Lưu ý: Vì crawler đạt mục tiêu 20 review ngay trong bộ lọc `toprated`, các bộ lọc tiếp theo chưa được thực hiện trong lần chạy thử này.

## 3. Kiểm tra chất lượng dữ liệu pilot

### 3.1. Cấu trúc dữ liệu

File pilot có 11 cột:

`record_id`, `source`, `subsource`, `app_id`, `game_name`, `author_hash`, `created_at_utc`, `text_raw`, `raw_rating`, `playtime_hours`, `url`.

### 3.2. Kết quả kiểm tra

| Tiêu chí | Kết quả |
|---|---:|
| Tổng số dòng | 20 |
| Tổng số cột | 11 |
| ID trùng lặp | 0 |
| Review thiếu nội dung | 0 |
| Số tháng có dữ liệu | 17 |

### 3.3. Phân bố review theo năm

| Năm | Số review |
|---|---:|
| 2022 | 4 |
| 2023 | 6 |
| 2024 | 8 |
| 2025 | 2 |
| 2026 | 0 |
| **Tổng** | **20** |

Kết quả cho thấy dữ liệu pilot chưa có review năm 2026 và phân bố giữa các năm chưa đồng đều.

Đây là dữ liệu kiểm thử ban đầu, chưa đủ để kết luận crawler có thể đáp ứng yêu cầu độ phủ thời gian của toàn bộ dự án.

## 4. Những vấn đề cần tiếp tục xử lý

| STT | Vấn đề | Hướng xử lý |
|---:|---|---|
| 1 | Chưa đạt số lượng review chính thức | Tiếp tục thu thập theo quota được giao |
| 2 | Chưa có dữ liệu Destiny 2 | Chạy thử và kiểm tra riêng AppID 1086060 |
| 3 | Độ phủ thời gian chưa đồng đều | Thử nghiệm bộ lọc và phương pháp lấy mẫu theo tháng |
| 4 | Chưa có cơ chế resume checkpoint | Cần điều chỉnh logic đọc và tiếp tục từ checkpoint |
| 5 | Chưa kiểm tra đầy đủ các trường dữ liệu | Kiểm tra hash tác giả, thời gian UTC, playtime và schema |
| 6 | Chưa có dữ liệu Steam News | Xác nhận phạm vi và yêu cầu schema với nhóm trước khi triển khai |

**Lưu ý về lấy mẫu:** Không nên xem việc đạt đủ số lượng review là bằng chứng dữ liệu đã đại diện cho toàn bộ giai đoạn 2022–2026. Cần đánh giá thêm phân bố theo tháng, năm và bộ lọc thu thập.

## 5. Trạng thái công việc tại ngày 31/12/2026

| Hạng mục | Trạng thái |
|---|---|
| Thiết lập môi trường Python | Đã thực hiện |
| Khắc phục lỗi DNS | Đã thực hiện |
| Kiểm tra crawler | Đã thực hiện bước đầu |
| Pilot Team Fortress 2 | Đã thu thập 20 reviews |
| Kiểm tra dữ liệu pilot | Đã thực hiện bước đầu |
| Thu thập chính thức Team Fortress 2 | Chưa hoàn thành |
| Pilot Destiny 2 | Chưa thực hiện |
| Thu thập chính thức Destiny 2 | Chưa thực hiện |
| Steam News | Chưa thực hiện |
| Kiểm tra dữ liệu cuối cùng | Chưa hoàn thành |
| AI Prompting Log cá nhân | Đã tạo và cập nhật |
| Báo cáo tiến độ | Đang hoàn thiện |

## 6. File liên quan

- `src/crawlers/steam_reviews_crawler.py`
- `data/raw/steam/pilot_440_dong.parquet`
- `.gitignore`
- `docs/ai_prompting_logs/AI_prompting_log_074206005124_NguyenHoangHaiDong.md`

## 7. Kết luận

Tính đến ngày 31/12/2026, đã thiết lập được môi trường thu thập, khắc phục lỗi kết nối DNS, kiểm tra logic crawler và hoàn thành lần chạy thử đầu tiên cho Team Fortress 2 với 20 reviews.

Dữ liệu pilot có cấu trúc 11 cột, không phát hiện ID trùng lặp và không có review thiếu nội dung trong lần kiểm tra ban đầu.

Tuy nhiên, công việc chưa hoàn thành quota 3.000 reviews được phân công. Destiny 2 chưa có dữ liệu pilot, Steam News chưa được thu thập và độ phủ thời gian của dữ liệu Team Fortress 2 cần tiếp tục cải thiện.

Vì vậy, kết quả hiện tại chỉ được xem là **giai đoạn kiểm thử crawler và kiểm tra dữ liệu ban đầu**, chưa phải dữ liệu chính thức đã nghiệm thu.