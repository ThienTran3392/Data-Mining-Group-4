# BÁO CÁO TIẾN ĐỘ THU THẬP DỮ LIỆU STEAM

**Thành viên:** Nguyễn Hoàng Hải Đông  
**MSSV:** 074206005124  
**Nhóm:** 4  
**Ngày báo cáo:** 31/12/2026  
**Phạm vi báo cáo:** Steam Reviews – Team Fortress 2 và Destiny 2

---

## 1. Mục tiêu được phân công

Thu thập dữ liệu đánh giá người dùng Steam cho hai trò chơi trong giai đoạn 2022-01 đến 2026-12.

| Trò chơi | AppID | Mục tiêu review thô |
|---|---:|---:|
| Team Fortress 2 | 440 | 1.500 |
| Destiny 2 | 1085660 | 1.500 |
| **Tổng cộng** | | **3.000** |

Báo cáo này chỉ thống kê **Steam Reviews**. Steam News có cấu trúc dữ liệu riêng và không được cộng vào số lượng review.

## 2. Thiết lập môi trường và kiểm tra crawler

- Sử dụng Python trong môi trường ảo `.venv` trên macOS.
- Khắc phục lỗi phân giải tên miền `steamcommunity.com` bằng cách kiểm tra `nslookup` và `socket.gethostbyname()` rồi điều chỉnh DNS mạng.
- Kiểm tra source `src/crawlers/steam_reviews_crawler.py`, gồm các hàm phân tích review, phân trang, loại trùng, giới hạn số mẫu và lưu checkpoint.
- Crawler sử dụng các bộ lọc `toprated`, `trendyear`, `trendsixmonths`, `trendthreemonths` và `mostrecent`.
- Crawler kiểm tra khoảng ngày từ 2022-01 đến 2026-12, giới hạn số mẫu theo tháng và loại trùng theo ID/hash nội dung trong cùng phiên chạy.

### Hạn chế kỹ thuật ghi nhận

1. Checkpoint được ghi trong quá trình crawl nhưng checkpoint cũ bị xóa khi bắt đầu chạy lại; hiện chưa có cơ chế resume từ checkpoint.
2. `--targets` là số lượng mục tiêu, không bảo đảm crawler luôn thu đủ số mẫu.
3. `monthly_cap` là giới hạn tối đa mỗi tháng, không bảo đảm mọi tháng có số mẫu bằng nhau.
4. Các bộ lọc Steam có thể trả về những review trùng nhau; crawler loại trùng trong phiên chạy, nhưng cần kiểm tra tiếp khi gộp dữ liệu từ nhiều lần chạy.
5. `author_hash` có thể dùng URL review làm giá trị thay thế nếu không lấy được thông tin tác giả từ card.
6. Với chuỗi ngày không có năm, hàm phân tích ngày có thể tự gán năm hiện tại hoặc năm trước. Cần kiểm tra các trường hợp này khi đánh giá chất lượng thời gian.

## 3. Kết quả thu thập Steam Reviews

### 3.1. Tổng số mẫu

| Trò chơi | AppID | Mục tiêu | Thực tế | Còn thiếu | Trạng thái |
|---|---:|---:|---:|---:|---|
| Team Fortress 2 | 440 | 1.500 | 1.204 | 296 | Chưa đạt |
| Destiny 2 | 1085660 | 1.500 | 1.500 | 0 | Đạt số lượng |
| **Tổng** | | **3.000** | **2.704** | **296** | **Chưa hoàn thành** |

Tổng tiến độ số lượng hiện tại là **2.704/3.000 review (90,13%)**. Phần còn thiếu 296 review thuộc Team Fortress 2.

### 3.2. File dữ liệu đã tạo

| File | Nội dung | Số dòng | Dung lượng tại lần kiểm tra |
|---|---|---:|---:|
| `data/raw/steam/steam_440_dong_p1.parquet` | Team Fortress 2 Reviews | 1.204 | Khoảng 403 KB |
| `data/raw/steam/steam_1085660_dong_p1.parquet` | Destiny 2 Reviews | 1.500 | Khoảng 858 KB |
| `data/raw/steam/pilot_440_dong.parquet` | Dữ liệu pilot TF2, tách riêng | 20 | Khoảng 17 KB |

File pilot chỉ phục vụ kiểm thử crawler, không cộng vào tổng 2.704 review chính thức ở bảng trên.

### 3.3. Kiểm tra AppID và độ phủ tháng

Đã dùng Python/Pandas để đọc hai file Parquet và thống kê số dòng, AppID, số tháng có dữ liệu.

| Tiêu chí | Team Fortress 2 | Destiny 2 |
|---|---:|---:|
| Số dòng | 1.204 | 1.500 |
| AppID trong dữ liệu | 440 | 1085660 |
| Số tháng có dữ liệu | 60 | 60 |
| Khoảng thời gian kiểm tra | 2022-01 đến 2026-12 | 2022-01 đến 2026-12 |

Kết quả xác nhận cả hai file có dữ liệu trải trên 60 tháng trong phạm vi 2022-01 đến 2026-12. Độ phủ tháng không đồng nghĩa với phân bố số lượng cân bằng.

## 4. Phân bố thời gian của Team Fortress 2

### 4.1. Theo năm

| Năm | Số review | Tỷ trọng xấp xỉ |
|---|---:|---:|
| 2022 | 85 | 7,1% |
| 2023 | 85 | 7,1% |
| 2024 | 174 | 14,5% |
| 2025 | 104 | 8,6% |
| 2026 | 756 | 62,8% |
| **Tổng** | **1.204** | **100%** |

### 4.2. Nhận xét

- Dữ liệu Team Fortress 2 có bản ghi trong cả 60 tháng của giai đoạn khảo sát.
- Số lượng review tập trung nhiều ở năm 2026: 756/1.204 mẫu.
- Một số tháng đã chạm giới hạn 75 mẫu, gồm 2024-06 và các tháng 2026-06 đến 2026-12.
- Các tháng còn lại có số lượng thấp hơn; tuy nhiên điều đó không bảo đảm Steam còn cung cấp đủ review hợp lệ để bổ sung.
- Phân bố hiện tại có độ lệch thời gian đáng kể. Khi phân tích xu hướng theo năm/tháng, cần nêu rõ hạn chế này và không diễn giải số lượng thu thập như mức độ phổ biến thực tế của review trên toàn bộ Steam.

## 5. Phương pháp và điều kiện lọc dữ liệu

Crawler đang sử dụng các điều kiện chính:

- Khoảng thời gian: `2022-01` đến `2026-12`.
- Ngôn ngữ lọc: English.
- Nội dung review tối thiểu: 5 từ, đồng thời áp dụng các điều kiện kiểm tra nội dung trong hàm `is_valid_text()`.
- Giới hạn mẫu theo tháng trong lần chạy: 75.
- Các bộ lọc duyệt Steam: `toprated`, `trendyear`, `trendsixmonths`, `trendthreemonths`, `mostrecent`.
- Loại trùng trong phiên crawl theo `record_id` và hash của nội dung đã chuẩn hóa.

Các bộ lọc trên là cách Steam sắp xếp/duyệt review; không phải mỗi bộ lọc tương ứng với một khoảng thời gian dữ liệu riêng. Khoảng thời gian thực tế vẫn được kiểm tra bằng điều kiện `start` và `end` trong crawler.

## 6. Kiểm tra cấu trúc và chất lượng dữ liệu

Crawler xuất dữ liệu theo schema 11 cột:

`record_id`, `source`, `subsource`, `app_id`, `game_name`, `author_hash`, `created_at_utc`, `text_raw`, `raw_rating`, `playtime_hours`, `url`.

Đã kiểm tra bằng Pandas:

- Số dòng và AppID của từng file.
- Số tháng có dữ liệu trong mỗi file.
- Phân bố review theo năm và tháng của Team Fortress 2.

**Phạm vi kiểm chứng hiện tại:** các kết quả trên xác nhận số lượng, AppID và độ phủ tháng. Chưa nên tuyên bố toàn bộ dữ liệu đã vượt qua mọi kiểm tra chất lượng như tính duy nhất của tác giả, độ chính xác tuyệt đối của ngày UTC, tính đại diện hoặc nghiệm thu cuối cùng.

## 7. Trạng thái công việc

| Hạng mục | Trạng thái | Ghi chú |
|---|---|---|
| Thiết lập môi trường Python | Đã thực hiện | Dùng `.venv` |
| Khắc phục lỗi DNS | Đã thực hiện | Đã kiểm tra phân giải tên miền |
| Kiểm tra logic crawler | Đã thực hiện bước đầu | Đã đọc các phần chính của source |
| Pilot Team Fortress 2 | Hoàn thành | 20 mẫu, lưu file riêng |
| Thu thập Team Fortress 2 | Chưa đạt quota | 1.204/1.500, còn thiếu 296 |
| Thu thập Destiny 2 | Đạt số lượng | 1.500/1.500 |
| Độ phủ tháng của hai game | Đạt về số tháng có dữ liệu | Mỗi game có dữ liệu trong 60 tháng |
| Đánh giá phân bố thời gian TF2 | Đã thực hiện bước đầu | Dữ liệu tập trung ở năm 2026 |
| Steam News | Chưa thực hiện trong phạm vi báo cáo này | Không cộng vào số lượng Reviews |
| Kiểm tra chất lượng toàn diện | Chưa hoàn thành | Cần kiểm tra sâu hơn trước nghiệm thu |
| AI Prompting Log cá nhân | Đã cập nhật | Ghi lại các phiên hỗ trợ và kiểm chứng |
| Báo cáo tiến độ | Đã cập nhật | Phản ánh số liệu thực tế ngày 31/12/2026 |

## 8. File và Git

Các file liên quan trực tiếp:

- `src/crawlers/steam_reviews_crawler.py` — crawler được kiểm tra và sử dụng; không chỉnh sửa trong đợt cập nhật báo cáo này.
- `data/raw/steam/pilot_440_dong.parquet` — dữ liệu pilot 20 mẫu.
- `data/raw/steam/steam_440_dong_p1.parquet` — 1.204 review Team Fortress 2.
- `data/raw/steam/steam_1085660_dong_p1.parquet` — 1.500 review Destiny 2.
- `docs/ai_prompting_logs/AI_prompting_log_074206005124_NguyenHoangHaiDong.md` — nhật ký prompting cá nhân.
- `docs/REPORT_PROGRESS_STEAM_DONG.md` — báo cáo tiến độ này.

Tại thời điểm kiểm tra Git gần nhất:

- Nhánh hiện tại: `Viet`.
- Nhánh `Viet` đồng bộ với `origin/Viet` trước khi thêm hai file Parquet Reviews mới.
- Hai file `steam_440_dong_p1.parquet` và `steam_1085660_dong_p1.parquet` đang ở trạng thái untracked.
- Chưa thực hiện commit/push hai file Parquet mới và bản cập nhật báo cáo trong lần cập nhật này.

## 9. Công việc tiếp theo

1. Bổ sung 296 review còn thiếu cho Team Fortress 2 theo cách không ghi đè file 1.204 mẫu hiện tại.
2. Trước khi bổ sung, kiểm tra và loại trùng với dữ liệu đã có; không chạy lại crawler theo cách ghi đè file hiện tại.
3. Xem xét cải thiện phân bố thời gian, đặc biệt tỷ trọng mẫu năm 2026 đang cao.
4. Kiểm tra sâu schema, dữ liệu thiếu, ID trùng, nội dung trùng, timestamp và `author_hash`.
5. Xác nhận với nhóm về phạm vi Steam News và schema riêng trước khi thu thập hoặc gộp dữ liệu.
6. Commit/push các file thuộc phạm vi cá nhân lên nhánh `Viet` và thông báo nhóm trưởng/reviewer để kiểm tra.

## 10. Kết luận

Tính đến ngày 31/12/2026, đã thu thập được **2.704 Steam Reviews** cho hai trò chơi: 1.204 review Team Fortress 2 và 1.500 review Destiny 2. Cả hai file đều có dữ liệu trong 60 tháng từ 2022-01 đến 2026-12.

Chỉ tiêu tổng 3.000 review **chưa hoàn thành**, còn thiếu 296 review Team Fortress 2. Ngoài ra, phân bố thời gian của TF2 chưa cân đối do năm 2026 chiếm khoảng 62,8% tổng số mẫu. Vì vậy, dữ liệu hiện tại là kết quả thu thập đang thực hiện, chưa được xem là dữ liệu đã nghiệm thu cuối cùng.
