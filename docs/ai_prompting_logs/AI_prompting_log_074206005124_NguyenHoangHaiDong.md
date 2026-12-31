# AI Prompting Log — Nguyễn Hoàng Hải Đông

## Thông tin thành viên

- **Họ và tên:** Nguyễn Hoàng Hải Đông
- **MSSV:** 074206005124
- **Chuyên ngành:** Data Science & AI
- **Nhóm:** 4
- **Vai trò:** Thu thập và kiểm tra dữ liệu Steam Reviews cho Team Fortress 2 (AppID 440) và Destiny 2 (AppID 1085660); theo dõi độ phủ thời gian và báo cáo tiến độ.
- **Ngày cập nhật:** 31/12/2026

## Nhật ký sử dụng AI

| STT | Ngày | Mã task | Công cụ / Model | Mục tiêu | Prompt gốc (tóm tắt) | Kết quả AI hỗ trợ | Kiểm chứng và chỉnh sửa của thành viên | File liên quan |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2026-12-31 | W1-T01 | ChatGPT | Khắc phục lỗi kết nối Steam trên macOS | Hướng dẫn xử lý lỗi không phân giải được tên miền `steamcommunity.com` khi chạy Python crawler. | Đề xuất kiểm tra DNS bằng `nslookup` và Python `socket.gethostbyname()`, sau đó kiểm tra lại kết nối. | Tự chạy các lệnh kiểm tra trong Terminal; sau khi điều chỉnh DNS, tên miền phân giải được và crawler tiếp tục hoạt động. | `src/crawlers/steam_reviews_crawler.py` |
| 2 | 2026-12-31 | W1-T02 | ChatGPT | Kiểm tra logic crawler | Phân tích hàm `crawl_one_game()`, bộ lọc, phân trang, loại trùng, monthly cap và checkpoint. | Giải thích luồng xử lý và chỉ ra các giới hạn: checkpoint cũ bị xóa khi chạy lại, chưa có resume; monthly cap không bảo đảm phân bố đều; crawler có thể kết thúc dưới target. | Đối chiếu bằng cách đọc trực tiếp các đoạn mã trong `steam_reviews_crawler.py`; không chỉnh sửa source code trong quá trình kiểm tra này. | `src/crawlers/steam_reviews_crawler.py` |
| 3 | 2026-12-31 | W1-T03 | ChatGPT | Chạy pilot Team Fortress 2 | Hướng dẫn chạy thử AppID 440 với 20 review, thời gian 2022-01 đến 2026-12 và tối thiểu 5 từ. | Hướng dẫn câu lệnh chạy và cách đọc số mẫu, số trang, số tháng/năm. | Tự chạy trong `.venv`; thu được 20/20 review, 11 cột, phủ 17 tháng. Đây là dữ liệu pilot, không cộng thay cho dữ liệu thu thập chính thức. | `data/raw/steam/pilot_440_dong.parquet` |
| 4 | 2026-12-31 | W1-T04 | ChatGPT | Kiểm tra dữ liệu pilot | Hướng dẫn kiểm tra số dòng, schema, ID trùng, nội dung rỗng và phân bố thời gian. | Đề xuất kiểm tra bằng Python/Pandas. | Tự kiểm tra: 20 dòng, 11 cột, không có ID trùng và không có nội dung rỗng. Phân bố năm: 2022: 4; 2023: 6; 2024: 8; 2025: 2; 2026: 0. | `data/raw/steam/pilot_440_dong.parquet` |
| 5 | 2026-12-31 | W1-T05 | ChatGPT | Chuẩn bị quản lý file và Git | Hướng dẫn tạo `.gitignore`, lưu prompting log riêng và kiểm tra trạng thái Git. | Đề xuất loại trừ `.venv`, file cache, biến môi trường và checkpoint; không sửa log của thành viên khác. | Tự kiểm tra `git status`, xác nhận checkpoint được ignore và log cá nhân được tạo riêng. Commit trước đó: `71b83a1`. | `.gitignore`; `docs/ai_prompting_logs/AI_prompting_log_074206005124_NguyenHoangHaiDong.md` |
| 6 | 2026-12-31 | W1-T06 | ChatGPT | Thu thập Steam Reviews cho hai game | Hướng dẫn chạy crawler riêng cho Team Fortress 2 (440) và Destiny 2 (1085660), mục tiêu 1.500 review/game trong giai đoạn 2022–2026. | Đưa ra cấu hình chạy riêng từng AppID, giải thích các tham số target, monthly cap, thời gian, ngôn ngữ và bộ lọc. | Tự chạy crawler và kiểm tra file Parquet bằng Pandas. Kết quả thực tế: TF2 1.204 mẫu; Destiny 2 1.500 mẫu. Không ghi nhận đủ quota TF2. | `data/raw/steam/steam_440_dong_p1.parquet`; `data/raw/steam/steam_1085660_dong_p1.parquet` |
| 7 | 2026-12-31 | W1-T07 | ChatGPT | Phân tích bộ lọc Steam và tình trạng thiếu mẫu | Hỏi ý nghĩa `trendthreemonths`, `trendsixmonths`, `mostrecent` và lý do crawler không tăng số mẫu ở một số trang. | Giải thích đây là các chế độ sắp xếp/duyệt nội dung theo xu hướng hoặc độ mới; không đồng nghĩa với giới hạn khoảng ngày của dữ liệu. Phân tích khả năng gặp review trùng hoặc không đạt điều kiện lọc. | Đối chiếu với `DEFAULT_FILTERS`, điều kiện lọc ngày, loại trùng và log thực tế của crawler. | `src/crawlers/steam_reviews_crawler.py` |
| 8 | 2026-12-31 | W1-T08 | ChatGPT | Kiểm tra số lượng và độ phủ dữ liệu đã thu thập | Hướng dẫn kiểm tra số dòng, AppID và số tháng có dữ liệu trong hai file Parquet. | Đề xuất dùng Pandas để thống kê số lượng theo file, năm và tháng. | Tự chạy lệnh kiểm tra: TF2 có 1.204 dòng, AppID 440, 60 tháng; Destiny 2 có 1.500 dòng, AppID 1085660, 60 tháng. TF2 phân bố theo năm: 2022: 85; 2023: 85; 2024: 174; 2025: 104; 2026: 756. | Hai file `steam_*_dong_p1.parquet` |
| 9 | 2026-12-31 | W1-T09 | ChatGPT | Cập nhật báo cáo tiến độ và chuẩn bị push Git | Hướng dẫn kiểm tra trạng thái Git, nhánh hiện tại và danh sách file Steam trước khi cập nhật báo cáo. | Xác định nhánh hiện tại là `Viet`; hai file Parquet mới đang untracked; hướng dẫn cập nhật tài liệu theo số liệu thực tế trước khi commit. | Tự chạy `git status`, `git branch --show-current` và `ls -lh data/raw/steam/`. Xác nhận chỉ hai file Parquet Reviews mới là untracked tại thời điểm kiểm tra. | `docs/REPORT_PROGRESS_STEAM_DONG.md`; hai file Parquet Reviews |

## Tổng hợp kết quả đã kiểm chứng

| Hạng mục | Team Fortress 2 | Destiny 2 |
|---|---:|---:|
| AppID | 440 | 1085660 |
| Mục tiêu | 1.500 | 1.500 |
| Số mẫu thực tế | 1.204 | 1.500 |
| Số tháng có dữ liệu | 60 | 60 |
| Trạng thái số lượng | Chưa đạt | Đạt |

- Tổng số review hiện có: **2.704/3.000**.
- Còn thiếu: **296 review**, đều thuộc chỉ tiêu Team Fortress 2.
- Độ phủ 60 tháng cho biết dữ liệu có bản ghi ở các tháng trong khoảng 2022-01 đến 2026-12; không có nghĩa số mẫu phân bố đồng đều.
- Phân bố TF2 lệch về năm 2026 (756/1.204 mẫu). Cần lưu ý hạn chế này khi phân tích xu hướng theo thời gian.
- File pilot 20 mẫu vẫn là file kiểm thử riêng, không cộng vào hai file dữ liệu nêu trên.
- Steam News là loại dữ liệu riêng, chưa được tính trong tổng số Steam Reviews này.

## Hạn chế kỹ thuật đã ghi nhận

1. Crawler ghi checkpoint nhưng xóa checkpoint cũ khi bắt đầu chạy; hiện chưa có cơ chế khôi phục phiên crawl bị gián đoạn.
2. `--targets` là mục tiêu, không bảo đảm crawler luôn thu đủ số lượng.
3. `monthly_cap` giới hạn số mẫu tối đa trong tháng, không bảo đảm phân bố cân bằng giữa các tháng.
4. Crawler loại trùng theo `record_id` và hash nội dung trong một lần chạy; cần kiểm tra khi bổ sung/gộp dữ liệu từ nhiều lần chạy.
5. Trường `author_hash` được tạo từ thông tin tác giả tìm thấy trong card; nếu không có thì dùng URL review làm giá trị thay thế. Vì vậy cần thận trọng khi dùng trường này để phân tích tác giả duy nhất.
6. Hàm phân tích ngày có thể gán năm hiện tại/năm trước cho chuỗi ngày không có năm; cần kiểm tra độ chính xác của những bản ghi dạng này.

## Checklist

- [x] Ghi lại các phiên AI hỗ trợ công việc đã thực hiện.
- [x] Ghi rõ cách tự kiểm chứng bằng Terminal, Python/Pandas và đối chiếu source code.
- [x] Không ghi API key, token, mật khẩu hoặc thông tin nhạy cảm.
- [x] Cập nhật số lượng thực tế và phần quota còn thiếu.
- [ ] Commit và push bản cập nhật tài liệu cùng dữ liệu lên GitHub.
- [ ] Báo cáo nhóm trưởng/reviewer để xác nhận trạng thái nghiệm thu.

## Ghi chú

Nhật ký này ghi nhận AI được sử dụng để hỗ trợ giải thích, kiểm tra và đề xuất thao tác. Các lệnh được chạy, kết quả thu thập, số liệu thống kê và quyết định cập nhật file do thành viên tự thực hiện và kiểm chứng. Trạng thái hoàn thành quota không đồng nghĩa với dữ liệu đã được nhóm trưởng hoặc reviewer nghiệm thu.
