# PHÂN CÔNG CRAWL DỮ LIỆU CHI TIẾT — NHÓM 4 (Thứ 3 29/12/2026 → Thứ 7 02/01/2027)

> **Đề tài:** *Xây dựng Dataset nhằm khai phá đánh giá game FPS trên nền tảng Steam phục vụ phân tích trải nghiệm người chơi theo khía cạnh và phát hiện xu hướng các vấn đề qua thời gian*  
> **Nhóm trưởng (Team Lead):** Trần Ngọc Thiện (`072206002792` — Data Science & AI)  
> **Repository:** `https://github.com/ThienTran3392/Data-Mining-Group-4` (branch `main`)  
> **Cách dùng:** File Markdown này là **bản phân công & theo dõi độc lập chính thức** đặt ngay thư mục gốc (tick `[x]` và điền số mẫu/điểm trực tiếp ngay trong file). *(Bản bảng tính phụ trợ nếu cần xem biểu đồ: [Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx](./Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx))*  
> **Mẫu nhật ký AI bắt buộc:** [docs/AI_PROMPTING_LOG_TEMPLATE.md](./docs/AI_PROMPTING_LOG_TEMPLATE.md)

---

## 0. Mục tiêu & Cổng Hạn chót (Sprint Gates)

Đợt crawl cấp tốc này huy động **đồng thời 8/8 thành viên** trong 5 ngày (`29/12/2026 → 02/01/2027`) để hoàn thành sớm toàn bộ khâu thu thập dữ liệu, tạo vùng đệm an toàn cho việc kiểm định, gán nhãn Gold ABSA và phát hiện xu hướng thời gian trước Tết Đinh Mùi (`06/02/2027`).

| Hạng mục | Chỉ tiêu bắt buộc | Hạn chót | Người chốt / Nghiệm thu |
| :--- | :--- | :---: | :--- |
| **Dữ liệu thô toàn nhóm** | **≥ 20.200 mẫu** (đủ 8 game FPS, ≥ 2 nguồn độc lập) | **21:00 Thứ 6 — 01/01/2027** | Trần Ngọc Thiện |
| **Dữ liệu sạch, duy nhất** | **≥ 12.000 mẫu** *(vượt ngưỡng tối thiểu ≥ 10.000 của giảng viên)* | **22:00 Thứ 7 — 02/01/2027** | Phạm Quốc Bảo & Trần Thanh Tâm |
| **Độc lập nguồn dữ liệu** | **2 nguồn độc lập:** Nguồn 1 (`Steam`) + Nguồn 2 (`Reddit + Metacritic`); Nguồn 2 chiếm **≥ 30%** | Cả tuần | Trương Tuấn Việt & Lê Đình Tuấn |
| **Chống trùng lặp** | **0 mẫu trùng** (chính xác `SHA-256` & gần giống `MinHash/Cosine ≥ 0.85`) trong từng nguồn và liên nguồn | **22:00 Thứ 7 — 02/01/2027** | Trần Thanh Tâm |
| **Lịch sử Patch/Update** | **40–60 mốc** sự kiện bản vá lớn giai đoạn `2022–2027` (`YYYY-MM-DD`) | **22:00 Thứ 7 — 02/01/2027** | Nguyễn Văn Dũng |
| **AI Prompting Log** | **8/8 thành viên** ghi đầy đủ quá trình viết/chạy/kiểm chứng crawler | **22:00 Thứ 7 — 02/01/2027** | Nguyễn Văn Dũng & Trần Ngọc Thiện |
| **Họp nghiệm thu Tuần 1** | Toàn đội báo cáo kết quả, chấm điểm Tuần 1 & chốt kế hoạch EDA/Gold | **20:00 Chủ Nhật — 03/01/2027** | Trần Ngọc Thiện |

---

## 1. Ma trận Phân chia Lô Độc quyền — 0% Trùng lặp Giữa 8 Thành viên

> **Nguyên tắc vàng:** Mỗi thành viên phụ trách **ĐỘC QUYỀN 1 cặp `(Nguồn × 2 Game FPS riêng)`**. Tuyệt đối **không có 2 thành viên nào** cào cùng một nguồn của cùng một game.

### 1.1. Bảng phân công tổng thể theo Thành viên & Chi tiết từng Game

| STT | Thành viên | MSSV | Chuyên ngành | Cụm Nguồn | Game 1 (AppID / Nguồn phụ) & Chỉ tiêu | Game 2 (AppID / Nguồn phụ) & Chỉ tiêu | Tổng Thô | Dự kiến Sạch | Người Check chéo |
| :-: | :--- | :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | **Trương Tuấn Việt** *(Trưởng cụm Nguồn 1)* | `07926003731` | Network Computer | Nguồn 1: Steam API + Patch News | **Counter-Strike 2** (`730`) — **2.000** | **Apex Legends** (`1172470`) — **1.600** | **3.600** | **2.500** | Lê Đình Tuấn |
| 2 | **Phạm Quốc Bảo** | `038206013299` | Data Science & AI | Nguồn 1: Steam API + Patch News | **Rainbow Six Siege** (`359550`) — **1.500** | **Overwatch 2** (`2357570`) — **1.600** | **3.100** | **2.100** | Trần Ngọc Thiện |
| 3 | **Nguyễn Hoàng Hải Đông** | `074206005124` | Data Science & AI | Nguồn 1: Steam API + Patch News | **Team Fortress 2** (`440`) — **1.500** | **Destiny 2** (`1085660`) — **1.500** | **3.000** | **2.000** | Trần Hoàng Khánh Duy |
| 4 | **Trần Ngọc Thiện** *(Nhóm trưởng)* | `072206002792` | Data Science & AI | Nguồn 1: Steam API + Patch News | **THE FINALS** (`2073850`) — **1.400** | **Battlefield 2042** (`1517290`) — **1.400** | **2.800** | **1.900** | Phạm Quốc Bảo |
| 5 | **Lê Đình Tuấn** *(Trưởng cụm Nguồn 2)* | `038205018089` | Network Computer | Nguồn 2: Reddit FPS + Metacritic PC | **Counter-Strike 2** (`r/cs2`, `r/GlobalOffensive`, `counter-strike-2`) — **1.200** | **Apex Legends** (`r/apexlegends`, `apex-legends`) — **1.000** | **2.200** | **1.500** | Trương Tuấn Việt |
| 6 | **Trần Hoàng Khánh Duy** | `070206007301` | Data Science & AI | Nguồn 2: Reddit FPS + Metacritic PC | **Rainbow Six Siege** (`r/Rainbow6`, `tom-clancys-rainbow-six-siege`) — **900** | **Overwatch 2** (`r/Overwatch`, `overwatch-2`) — **1.000** | **1.900** | **1.300** | Nguyễn Hoàng Hải Đông |
| 7 | **Trần Thanh Tâm** | `079205047862` | Smart Logistics | Nguồn 2: Reddit FPS + Metacritic PC | **Team Fortress 2** (`r/tf2`, `team-fortress-2`) — **900** | **Destiny 2** (`r/DestinyTheGame`, `destiny-2`) — **900** | **1.800** | **1.200** | Nguyễn Văn Dũng |
| 8 | **Nguyễn Văn Dũng** | `044206007637` | Smart Logistics | Nguồn 2: Reddit FPS + Metacritic PC | **THE FINALS** (`r/thefinals`, `the-finals`) — **900** | **Battlefield 2042** (`r/battlefield2042`, `battlefield-2042`) — **900** | **1.800** | **1.200** | Trần Thanh Tâm |
| | **TỔNG TOÀN NHÓM** | | | **2 Nguồn Độc lập** | **8 Game FPS (lô Nguồn 1)** | **8 Game FPS (lô Nguồn 2)** | **20.200** | **13.700** | |

### 1.2. Cân đối tỷ trọng giữa 2 Nguồn độc lập

| Cụm nguồn | Thành viên | Nền tảng thu thập | Mục tiêu thô | Tỷ trọng thô | Dự kiến sạch | Cam kết chống trùng |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **Nguồn 1: Steam** | Việt, Bảo, Đông, Thiện (4 người) | Steam Store AppReviews API + `ISteamNews` API | **12.500** | **61.9%** | **8.500** | Mỗi người 2 AppID riêng; lọc trùng `recommendationid` + `SHA-256` |
| **Nguồn 2: Ngoài Steam** | Tuấn, Duy, Tâm, Dũng (4 người) | Reddit FPS Subreddits + Metacritic PC User Reviews | **7.700** | **38.1%** | **5.200** | Mỗi người 2 game/subreddit riêng; kiểm chéo `Cosine ≥ 0.85` với Nguồn 1 |
| **TỔNG CỘNG** | **8/8 thành viên** | **Đủ ≥ 2 nguồn độc lập** | **20.200** | **100.0%** | **13.700** *(chốt cứng ≥ 12.000)* | **0 mẫu trùng** sau kiểm toán Thứ 7 (`02/01/2027`) |

### 1.3. Bảng Theo dõi Tiến độ & Chấm điểm Trực tiếp trên Markdown *(Cập nhật mỗi ngày)*

> Mỗi thành viên tự điền số mẫu thực tế vào cột **Đã Cào (Thô)** / **Mẫu Sạch**; Reviewer hoặc Nhóm trưởng đổi `[ ]` → `[x]` khi đạt mốc ngày và điền **Điểm (/10)** + **Nhận xét**.

| STT | Thành viên | MSSV | Chỉ tiêu Thô | Đã Cào (Thô) | Mẫu Sạch | T3 (29/12) | T4 (30/12) | T5 (31/12) | T6 (01/01) | T7 (02/01) | AI Log | Điểm (/10) | Nhận xét Leader |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **Trương Tuấn Việt** | `07926003731` | 3.600 | 3.600 | 3.600 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 2 | **Phạm Quốc Bảo** | `038206013299` | 3.100 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 3 | **Nguyễn Hoàng Hải Đông** | `074206005124` | 3.000 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 4 | **Trần Ngọc Thiện** | `072206002792` | 2.800 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 5 | **Lê Đình Tuấn** | `038205018089` | 2.200 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 6 | **Trần Hoàng Khánh Duy** | `070206007301` | 1.900 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 7 | **Trần Thanh Tâm** | `079205047862` | 1.800 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| 8 | **Nguyễn Văn Dũng** | `044206007637` | 1.800 | 0 | 0 | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | — | |
| | **TỔNG TOÀN NHÓM** | | **20.200** | **0** | **0** | `0/8` | `0/8` | `0/8` | `0/8` | `0/8` | `0/8` | **—** | Mục tiêu: ≥ 12.000 sạch |

---

## 2. Bảng Điều phối 40 Mã Công việc Theo Từng Ngày (`C1-01` → `C5-08`)

> Đánh dấu trực tiếp `[ ]` → `[x]` tại cột **Hoàn thành** sau khi Reviewer xác nhận đạt DoD *(đồng bộ 1:1 với tab `2_Checklist_Thu3_Thu7` trong [Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx](./Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx))*.

### Ngày 1 — Thứ Ba `29/12/2026` *(Hạn 23:00: Chốt Schema, Script chuẩn & Chạy thử 100 mẫu/người)*

| Mã Việc | Thành viên | Mục tiêu lũy kế | Nhiệm vụ cụ thể | File đầu ra bắt buộc | Tiêu chí nghiệm thu (DoD) | Người check chéo | Hoàn thành |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `C1-01` | **Trần Ngọc Thiện** | Kiểm soát | Khởi tạo thư mục `data/raw/steam/` và `data/raw/source2/`, chốt chuẩn 11 cột CSV/Parquet (`record_id, source, subsource, app_id, game_name, author_hash, created_at_utc, text_raw, raw_rating, playtime_hours, url`) + đẩy repo. | `src/schema/raw_schema.py; docs/RAW_CRAWL_RULES.md` | Cả 8 thành viên pull được schema chuẩn và thống nhất quy tắc đặt tên file không ghi đè nhau. | Phạm Quốc Bảo | `[ ]` |
| `C1-02` | **Trương Tuấn Việt** | 100 | Viết & đẩy script chuẩn `steam_reviews_crawler.py` + `steam_news_crawler.py` (có cursor pagination, lọc thời gian 2022–2026, retry rate-limit, auto-save checkpoint) kèm hướng dẫn chạy 1 lệnh. | `src/crawlers/steam_reviews_crawler.py; src/crawlers/steam_news_crawler.py` | Test chạy thử 100 reviews của CS2 (`730`) ra đúng 11 cột schema chuẩn; Bảo/Đông/Thiện chạy lại được ngay. | Lê Đình Tuấn | `[ ]` |
| `C1-03` | **Lê Đình Tuấn** | 100 | Viết & đẩy script chuẩn `reddit_crawler.py` (dùng JSON/Arctic Shift/PRAW) + `metacritic_crawler.py` cho Nguồn 2 (lọc bài/review ≥ 5 từ, chuẩn UTC) kèm hướng dẫn chạy 1 lệnh. | `src/crawlers/reddit_crawler.py; src/crawlers/metacritic_crawler.py` | Test chạy thử 100 mẫu CS2 ngoài Steam ra đúng 11 cột schema chuẩn; Duy/Tâm/Dũng chạy lại được ngay. | Trương Tuấn Việt | `[ ]` |
| `C1-04` | **Phạm Quốc Bảo** | 100 | Cài đặt môi trường Python, kéo script của Việt và cào thử nghiệm 100 mẫu đầu tiên của Rainbow Six Siege (`359550`) & Overwatch 2 (`2357570`) kiểm tra lỗi encoding/BBCode. | `data/raw/steam/pilot_359550_2357570_bao.parquet` | Chạy thành công không lỗi API/Unicode; báo ngay cho Việt nếu có bug phân trang. | Trương Tuấn Việt | `[ ]` |
| `C1-05` | **Nguyễn Hoàng Hải Đông** | 100 | Cài đặt môi trường, chạy thử nghiệm 100 mẫu của Team Fortress 2 (`440`) & Destiny 2 (`1085660`) và kiểm tra phân bố tháng (`YYYY-MM`) có trải đều nhiều năm không. | `data/raw/steam/pilot_440_1085660_dong.parquet` | Xác nhận lấy được reviews phân tầng nhiều năm chứ không chỉ dồn vào tháng hiện tại. | Trần Ngọc Thiện | `[ ]` |
| `C1-06` | **Trần Hoàng Khánh Duy** | 100 | Cài đặt môi trường, kéo script của Tuấn và chạy thử nghiệm 100 mẫu Nguồn 2 của Rainbow Six Siege (`r/Rainbow6`) & Overwatch 2 (`r/Overwatch`) + kiểm tra thiếu cột. | `data/raw/source2/pilot_r6_ow2_duy.parquet` | File thử nghiệm đủ 11 cột, author đã băm SHA-256 ẩn danh và timestamp UTC hợp lệ. | Lê Đình Tuấn | `[ ]` |
| `C1-07` | **Trần Thanh Tâm** | 100 | Chạy thử nghiệm 100 mẫu Nguồn 2 của Team Fortress 2 (`r/tf2`) & Destiny 2 (`r/DestinyTheGame`); viết sẵn script `check_batch_dedup.py` để chuẩn bị kiểm trùng cho cả nhóm. | `data/raw/source2/pilot_tf2_d2_tam.parquet; src/preprocessing/check_batch_dedup.py` | Script `check_batch_dedup.py` phát hiện được dòng trùng test và xuất bảng đếm số dòng theo người. | Trần Ngọc Thiện | `[ ]` |
| `C1-08` | **Nguyễn Văn Dũng** | 100 | Chạy thử nghiệm 100 mẫu Nguồn 2 của THE FINALS (`r/thefinals`) & Battlefield 2042 (`r/battlefield2042`); lập bảng từ khóa lọc bài thảo luận lỗi/trải nghiệm (loại meme/ảnh trống). | `data/raw/source2/pilot_finals_bf2042_dung.parquet; docs/reddit_filter_keywords.txt` | File pilot có ≥ 90% bài chứa văn bản đánh giá thực chất (≥ 5 từ), không dính post chỉ có ảnh. | Trần Thanh Tâm | `[ ]` |

### Ngày 2 — Thứ Tư `30/12/2026` *(Hạn 22:00: Cào Đợt 1 — Đạt ≥ 50% chỉ tiêu mỗi người)*

| Mã Việc | Thành viên | Mục tiêu lũy kế | Nhiệm vụ cụ thể | File đầu ra bắt buộc | Tiêu chí nghiệm thu (DoD) | Người check chéo | Hoàn thành |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `C2-01` | **Trương Tuấn Việt** | 1.800 | Cào Đợt 1 Steam Reviews + Steam News cho CS2 (`730`) & Apex Legends (`1172470`), đạt tối thiểu 50% chỉ tiêu (≥ 1.800 reviews + news) phân bố đều các quý 2022–2026. | `data/raw/steam/steam_730_1172470_viet_p1.parquet` | Đạt ≥ 1.800 dòng hợp lệ; không trùng `recommendationid` nội bộ; backup xong trước 22:00. | Lê Đình Tuấn | `[ ]` |
| `C2-02` | **Phạm Quốc Bảo** | 1.550 | Cào Đợt 1 Steam Reviews + Steam News cho Rainbow Six Siege (`359550`) & Overwatch 2 (`2357570`), đạt ≥ 50% chỉ tiêu (≥ 1.550 reviews + news). | `data/raw/steam/steam_359550_2357570_bao_p1.parquet` | Đạt ≥ 1.550 dòng hợp lệ; lưu riêng file Steam News để Dũng ghép timeline. | Trần Ngọc Thiện | `[ ]` |
| `C2-03` | **Nguyễn Hoàng Hải Đông** | 1.500 | Cào Đợt 1 Steam Reviews + Steam News cho Team Fortress 2 (`440`) & Destiny 2 (`1085660`), đạt ≥ 50% chỉ tiêu (≥ 1.500 reviews + news). | `data/raw/steam/steam_440_1085660_dong_p1.parquet` | Đạt ≥ 1.500 dòng hợp lệ có timestamp UTC trải dài 2022–2026. | Trần Hoàng Khánh Duy | `[ ]` |
| `C2-04` | **Trần Ngọc Thiện** | 1.400 | Cào Đợt 1 Steam Reviews + Steam News cho THE FINALS (`2073850`) & Battlefield 2042 (`1517290`), đạt ≥ 50% chỉ tiêu (≥ 1.400 reviews + news) + kiểm tra tiến độ cuối ngày. | `data/raw/steam/steam_2073850_1517290_thien_p1.parquet` | Đạt ≥ 1.400 dòng hợp lệ + tổng hợp tình hình Đợt 1 toàn nhóm lúc 22:30. | Phạm Quốc Bảo | `[ ]` |
| `C2-05` | **Lê Đình Tuấn** | 1.100 | Cào Đợt 1 Nguồn 2 (Reddit `r/cs2`, `r/GlobalOffensive`, `r/apexlegends` + Metacritic PC) đạt ≥ 50% chỉ tiêu (≥ 1.100 mẫu), lọc bỏ bài < 5 từ/bài xóa `[deleted]`. | `data/raw/source2/source2_cs2_apex_tuan_p1.parquet` | Đạt ≥ 1.100 mẫu ngoài Steam sạch đẹp, đầy đủ metadata và timestamp. | Trương Tuấn Việt | `[ ]` |
| `C2-06` | **Trần Hoàng Khánh Duy** | 950 | Cào Đợt 1 Nguồn 2 (Reddit `r/Rainbow6`, `r/Overwatch` + Metacritic PC) đạt ≥ 50% chỉ tiêu (≥ 950 mẫu) + chạy audit nhanh kiểm tra chất lượng văn bản Đợt 1. | `data/raw/source2/source2_r6_ow2_duy_p1.parquet` | Đạt ≥ 950 mẫu + gửi cảnh báo lỗi format (nếu có) cho các thành viên khác ngay tối 30/12. | Nguyễn Hoàng Hải Đông | `[ ]` |
| `C2-07` | **Trần Thanh Tâm** | 900 | Cào Đợt 1 Nguồn 2 (Reddit `r/tf2`, `r/DestinyTheGame` + Metacritic PC) đạt ≥ 50% chỉ tiêu (≥ 900 mẫu) + chạy `check_batch_dedup` trên toàn bộ file Đợt 1. | `data/raw/source2/source2_tf2_d2_tam_p1.parquet` | Đạt ≥ 900 mẫu + xác nhận không có 2 thành viên nào cào trùng lặp game/ID nhau. | Nguyễn Văn Dũng | `[ ]` |
| `C2-08` | **Nguyễn Văn Dũng** | 900 | Cào Đợt 1 Nguồn 2 (Reddit `r/thefinals`, `r/battlefield2042` + Metacritic PC) đạt ≥ 50% chỉ tiêu (≥ 900 mẫu) + bắt đầu gom bảng mốc Patch lớn 2022–2026. | `data/raw/source2/source2_finals_bf2042_dung_p1.parquet` | Đạt ≥ 900 mẫu ngoài Steam sạch hợp lệ. | Trần Thanh Tâm | `[ ]` |

### Ngày 3 — Thứ Năm `31/12/2026` *(Hạn 18:00 trước Giao thừa Dương lịch: Cào Đợt 2 — Đạt ≥ 85% chỉ tiêu)*

| Mã Việc | Thành viên | Mục tiêu lũy kế | Nhiệm vụ cụ thể | File đầu ra bắt buộc | Tiêu chí nghiệm thu (DoD) | Người check chéo | Hoàn thành |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `C3-01` | **Trương Tuấn Việt** | 3.060 | Cào Đợt 2 nâng tổng CS2 (`730`) & Apex (`1172470`) lên ≥ 85% chỉ tiêu (≥ 3.060 mẫu) + hỗ trợ xử lý lỗi cursor/rate-limit nếu Bảo/Đông/Thiện gặp trục trặc. | `data/raw/steam/steam_730_1172470_viet_p2.parquet` | Lũy kế đạt ≥ 3.060 mẫu trước 18:00 ngày 31/12. | Lê Đình Tuấn | `[ ]` |
| `C3-02` | **Phạm Quốc Bảo** | 2.650 | Cào Đợt 2 nâng tổng Rainbow Six Siege (`359550`) & Overwatch 2 (`2357570`) lên ≥ 85% chỉ tiêu (≥ 2.650 mẫu) tập trung thêm giai đoạn review-bomb & cập nhật lớn. | `data/raw/steam/steam_359550_2357570_bao_p2.parquet` | Lũy kế đạt ≥ 2.650 mẫu trước 18:00 ngày 31/12. | Trần Ngọc Thiện | `[ ]` |
| `C3-03` | **Nguyễn Hoàng Hải Đông** | 2.550 | Cào Đợt 2 nâng tổng Team Fortress 2 (`440`) & Destiny 2 (`1085660`) lên ≥ 85% chỉ tiêu (≥ 2.550 mẫu), đảm bảo có đủ mẫu giai đoạn `#SaveTF2` / `#FixTF2` & DLCs. | `data/raw/steam/steam_440_1085660_dong_p2.parquet` | Lũy kế đạt ≥ 2.550 mẫu + kiểm đếm mật độ theo từng tháng của 8 game. | Trần Hoàng Khánh Duy | `[ ]` |
| `C3-04` | **Trần Ngọc Thiện** | 2.400 | Cào Đợt 2 nâng tổng THE FINALS (`2073850`) & Battlefield 2042 (`1517290`) lên ≥ 85% chỉ tiêu (≥ 2.400 mẫu) + kiểm tra tiến độ toàn đội trước tối 31/12. | `data/raw/steam/steam_2073850_1517290_thien_p2.parquet` | Lũy kế đạt ≥ 2.400 mẫu; nhắc nhở các bạn còn chậm đạt mốc 85%. | Phạm Quốc Bảo | `[ ]` |
| `C3-05` | **Lê Đình Tuấn** | 1.870 | Cào Đợt 2 nâng tổng Nguồn 2 (CS2 + Apex) lên ≥ 85% chỉ tiêu (≥ 1.870 mẫu), bổ sung thêm bình luận chất lượng dưới các thread thảo luận patch/lỗi. | `data/raw/source2/source2_cs2_apex_tuan_p2.parquet` | Lũy kế đạt ≥ 1.870 mẫu ngoài Steam trước 18:00 ngày 31/12. | Trương Tuấn Việt | `[ ]` |
| `C3-06` | **Trần Hoàng Khánh Duy** | 1.620 | Cào Đợt 2 nâng tổng Nguồn 2 (Rainbow Six Siege + Overwatch 2) lên ≥ 85% chỉ tiêu (≥ 1.620 mẫu) + chạy script thống kê số dòng sạch dự kiến toàn nhóm. | `data/raw/source2/source2_r6_ow2_duy_p2.parquet` | Lũy kế đạt ≥ 1.620 mẫu + xuất bảng thống kê tỷ lệ rác ước tính cho từng game. | Nguyễn Hoàng Hải Đông | `[ ]` |
| `C3-07` | **Trần Thanh Tâm** | 1.550 | Cào Đợt 2 nâng tổng Nguồn 2 (TF2 + Destiny 2) lên ≥ 85% chỉ tiêu (≥ 1.550 mẫu) + chạy thử nghiệm khử trùng lặp chéo lần 1 giữa Nguồn 1 và Nguồn 2. | `data/raw/source2/source2_tf2_d2_tam_p2.parquet` | Lũy kế đạt ≥ 1.550 mẫu + xác nhận tỷ lệ trùng chéo giữa Steam và Reddit/Metacritic gần 0%. | Nguyễn Văn Dũng | `[ ]` |
| `C3-08` | **Nguyễn Văn Dũng** | 1.550 | Cào Đợt 2 nâng tổng Nguồn 2 (THE FINALS + Battlefield 2042) lên ≥ 85% chỉ tiêu (≥ 1.550 mẫu) + cập nhật bảng sự kiện Patch lớn từ Steam News. | `data/raw/source2/source2_finals_bf2042_dung_p2.parquet` | Lũy kế đạt ≥ 1.550 mẫu + bảng Patch có tối thiểu 30 mốc sự kiện bước đầu. | Trần Thanh Tâm | `[ ]` |

### Ngày 4 — Thứ Sáu `01/01/2027` *(**MỐC THỨ 6** — Hạn 21:00: Hoàn tất 100% chỉ tiêu thô ≥ 20.200 mẫu)*

| Mã Việc | Thành viên | Mục tiêu lũy kế | Nhiệm vụ cụ thể | File đầu ra bắt buộc | Tiêu chí nghiệm thu (DoD) | Người check chéo | Hoàn thành |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `C4-01` | **Trương Tuấn Việt** | 3.600 | HOÀN TẤT 100% chỉ tiêu CS2 (`730`) & Apex Legends (`1172470`) ≥ 3.600 mẫu Steam Reviews + đầy đủ Steam News; đóng gói thành 1 file hoàn chỉnh của Việt. | `data/raw/steam/FINAL_steam_730_1172470_viet.parquet` | Đạt 100% ≥ 3.600 mẫu thô chuẩn schema; nộp trước 21:00 Thứ 6 ngày 01/01/2027. | Lê Đình Tuấn | `[ ]` |
| `C4-02` | **Phạm Quốc Bảo** | 3.100 | HOÀN TẤT 100% chỉ tiêu Rainbow Six Siege (`359550`) & Overwatch 2 (`2357570`) ≥ 3.100 mẫu Steam Reviews + News; chạy lọc rác thử nghiệm để ước lượng mẫu sạch. | `data/raw/steam/FINAL_steam_359550_2357570_bao.parquet` | Đạt 100% ≥ 3.100 mẫu thô; tỷ lệ mẫu sạch dự kiến ≥ 2.100 mẫu. | Trần Ngọc Thiện | `[ ]` |
| `C4-03` | **Nguyễn Hoàng Hải Đông** | 3.000 | HOÀN TẤT 100% chỉ tiêu Team Fortress 2 (`440`) & Destiny 2 (`1085660`) ≥ 3.000 mẫu Steam Reviews + News; kiểm tra độ phủ các tháng 2022–2026 không bị đứt đoạn. | `data/raw/steam/FINAL_steam_440_1085660_dong.parquet` | Đạt 100% ≥ 3.000 mẫu thô; mỗi game phủ đủ tối thiểu 24 tháng dữ liệu. | Trần Hoàng Khánh Duy | `[ ]` |
| `C4-04` | **Trần Ngọc Thiện** | 2.800 | HOÀN TẤT 100% chỉ tiêu THE FINALS (`2073850`) & Battlefield 2042 (`1517290`) ≥ 2.800 mẫu Steam Reviews + News; kiểm tra nhận file cuối Thứ 6 của cả 8 người. | `data/raw/steam/FINAL_steam_2073850_1517290_thien.parquet` | Đạt 100% ≥ 2.800 mẫu thô + chốt danh sách cần cào bù (nếu có) sang sáng Thứ 7. | Phạm Quốc Bảo | `[ ]` |
| `C4-05` | **Lê Đình Tuấn** | 2.200 | HOÀN TẤT 100% chỉ tiêu Nguồn 2 (CS2 + Apex) ≥ 2.200 mẫu Reddit/Metacritic; kiểm tra độ sạch văn bản và hỗ trợ Duy/Tâm/Dũng cào nốt nếu bị nghẽn. | `data/raw/source2/FINAL_source2_cs2_apex_tuan.parquet` | Đạt 100% ≥ 2.200 mẫu Nguồn 2 chuẩn schema trước 21:00 Thứ 6 ngày 01/01/2027. | Trương Tuấn Việt | `[ ]` |
| `C4-06` | **Trần Hoàng Khánh Duy** | 1.900 | HOÀN TẤT 100% chỉ tiêu Nguồn 2 (Rainbow Six Siege + Overwatch 2) ≥ 1.900 mẫu Reddit/Metacritic; chạy audit phân bố độ dài & ngôn ngữ toàn bộ file FINAL Thứ 6. | `data/raw/source2/FINAL_source2_r6_ow2_duy.parquet` | Đạt 100% ≥ 1.900 mẫu + xuất báo cáo kiểm tra cuối Thứ 6 chỉ rõ chỗ cần bù sáng Thứ 7. | Nguyễn Hoàng Hải Đông | `[ ]` |
| `C4-07` | **Trần Thanh Tâm** | 1.800 | HOÀN TẤT 100% chỉ tiêu Nguồn 2 (TF2 + Destiny 2) ≥ 1.800 mẫu Reddit/Metacritic + chạy script kiểm tra trùng lặp tổng lực trên toàn bộ file Thứ 6. | `data/raw/source2/FINAL_source2_tf2_d2_tam.parquet` | Đạt 100% ≥ 1.800 mẫu + xuất danh sách dòng trùng (nếu có) để loại bỏ trước Thứ 7. | Nguyễn Văn Dũng | `[ ]` |
| `C4-08` | **Nguyễn Văn Dũng** | 1.800 | HOÀN TẤT 100% chỉ tiêu Nguồn 2 (THE FINALS + Battlefield 2042) ≥ 1.800 mẫu Reddit/Metacritic + hoàn thiện bản đầy đủ `game_patch_events.csv` (40–60 mốc). | `data/raw/source2/FINAL_source2_finals_bf2042_dung.parquet; data/raw/game_patch_events.csv` | Đạt 100% ≥ 1.800 mẫu + đủ 40–60 mốc sự kiện Patch chuẩn ngày `YYYY-MM-DD`. | Trần Thanh Tâm | `[ ]` |

### Ngày 5 — Thứ Bảy `02/01/2027` *(**MỐC THỨ 7** — Hạn 22:00: Cào bù, Lọc nhiễu, Khử trùng 0% & Chốt ≥ 12.000 mẫu sạch)*

| Mã Việc | Thành viên | Mục tiêu | Nhiệm vụ cụ thể | File đầu ra bắt buộc | Tiêu chí nghiệm thu (DoD) | Người check chéo | Hoàn thành |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `C5-01` | **Trương Tuấn Việt** | Kiểm soát | Cào bù các tháng/game Nguồn 1 còn mỏng mẫu theo báo cáo tối Thứ 6 của Duy; đóng gói trọn bộ Steam News & Steam Reviews (mục tiêu tổng Nguồn 1 ≥ 12.500 thô). | `data/raw/steam/steam_all_8games_merged.parquet; data/raw/steam_news_all.parquet` | 100% file Nguồn 1 sạch, không lỗi schema; sẵn sàng bàn giao Thiện gộp bộ Input Dataset. | Lê Đình Tuấn | `[ ]` |
| `C5-02` | **Lê Đình Tuấn** | Kiểm soát | Cào bù các game Nguồn 2 còn thiếu tỷ trọng (đảm bảo Nguồn 2 chiếm ≥ 30% tổng bộ dữ liệu) và đóng gói chuẩn Nguồn 2 (mục tiêu tổng Nguồn 2 ≥ 7.700 thô). | `data/raw/source2/source2_all_8games_merged.parquet` | 100% file Nguồn 2 chuẩn schema; tỷ lệ văn bản hợp lệ ≥ 85%. | Trương Tuấn Việt | `[ ]` |
| `C5-03` | **Trần Ngọc Thiện** | Kiểm soát | Gộp toàn bộ file của 8 thành viên thành 1 Raw Input Dataset thống nhất (`raw_multisource_input.parquet`), kiểm tra đủ ≥ 20.000 dòng thô từ ≥ 2 nguồn độc lập. | `data/input/raw_multisource_input.parquet` | Gộp thành công 0 lỗi; đủ 8 game FPS & đủ 2 nguồn lớn; cập nhật điểm cho cả 8 thành viên. | Phạm Quốc Bảo | `[ ]` |
| `C5-04` | **Phạm Quốc Bảo** | Kiểm soát | Chạy script lọc nhiễu/spam (loại ASCII art, review < 5 từ, ngôn ngữ ngoài mục tiêu) trên toàn bộ `raw_multisource_input` trước bước khử trùng lặp của Tâm. | `data/interim/cleaned_sprint1.parquet` | Dữ liệu sau lọc vẫn đạt ≥ 13.000–14.000 dòng sạch trước khi khử trùng lặp. | Trần Ngọc Thiện | `[ ]` |
| `C5-05` | **Trần Thanh Tâm** | Kiểm soát | Chạy khử trùng lặp (Exact SHA-256 + MinHash/Cosine ≥ 0.85) nội nguồn & liên nguồn; xác nhận chốt cuối ngày Thứ 7 đạt ≥ 12.000 mẫu sạch duy nhất (> 10.000) & 0% trùng! | `data/input/steam_fps_input_clean_v1.parquet; docs/SPRINT1_DEDUP_REPORT.md` | Audit chứng minh: ≥ 12.000 mẫu sạch duy nhất (vượt ngưỡng 10.000 của thầy), 0 cặp trùng lặp. | Phạm Quốc Bảo | `[ ]` |
| `C5-06` | **Nguyễn Hoàng Hải Đông** | Kiểm soát | Kiểm tra độ phủ thời gian theo từng tháng (`YYYY-MM`) × 8 game trên tập sạch 12.000+ mẫu; xác nhận đủ dữ liệu cho bài toán phát hiện xu hướng vấn đề qua thời gian. | `docs/SPRINT1_TEMPORAL_COVERAGE.csv` | Không có game nào bị trống chuỗi thời gian dài; sẵn sàng cho EDA & Gán nhãn tuần sau. | Trần Hoàng Khánh Duy | `[ ]` |
| `C5-07` | **Trần Hoàng Khánh Duy** | Kiểm soát | Chạy thống kê tổng hợp cuối đợt cào (Số lượng theo 8 người, theo 8 game, theo 2 nguồn, phân bố số từ & playtime) phục vụ cuộc họp chốt tuần. | `docs/SPRINT1_DATA_SUMMARY.md` | Báo cáo rõ từng người đóng góp bao nhiêu mẫu sạch hợp lệ. | Trần Ngọc Thiện | `[ ]` |
| `C5-08` | **Nguyễn Văn Dũng** | Kiểm soát | Khớp nối khóa `game_name`/`app_id` giữa bảng `game_patch_events.csv` với tập sạch 12.000+ mẫu và kiểm tra đủ 8/8 thành viên nộp `AI_prompting_log` cho đợt cào này. | `data/raw/game_patch_events.csv; docs/ai_prompting_logs/ (8 files Tuần 1)` | 8/8 thành viên có `AI_prompting_log` ghi nhận quá trình viết/chạy crawler; xong trước 22:00 Thứ 7 `02/01/2027`! | Trần Ngọc Thiện | `[ ]` |

---

## 3. Phiếu Giao việc Chi tiết Từng Cá nhân *(Copy gửi riêng vào nhóm chat)*

### 3.1. Trương Tuấn Việt (`07926003731` — Network Computer)
- **Vai trò đợt Crawl:** Trưởng cụm Nguồn 1 (`Steam Store AppReviews API` + `ISteamNews API`)
- **Người kiểm tra bài của bạn:** `Lê Đình Tuấn` | **Người bạn kiểm tra chéo:** `Lê Đình Tuấn`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_07926003731_TruongTuanViet.md`

| Game được giao | `app_id` | Tên chuẩn `game_name` | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :---: | :---: | :---: |
| Counter-Strike 2 | `730` | `Counter-Strike 2` | **2.000** | 1.400 | 60–80 mẫu/tháng *(09/2023–12/2026; hoặc lấy thêm CS:GO 2022–08/2023)* |
| Apex Legends | `1172470` | `Apex Legends` | **1.600** | 1.100 | 45–60 mẫu/tháng *(2022–2026)* |

```bash
# Ví dụ lệnh chạy chuẩn cho Cụm Nguồn 1 (Việt thiết kế tham số tương ứng trong C1-02)
python src/crawlers/steam_reviews_crawler.py --appids 730 1172470 --targets 2000 1600 --monthly-cap 75 --out data/raw/steam/FINAL_steam_730_1172470_viet.parquet
python src/crawlers/steam_news_crawler.py --appids 730 1172470 --out data/raw/steam/news_730_1172470_viet.parquet
```

- [x] **T3 29/12 (`C1-02`, hạn 23:00):** Viết & đẩy `steam_reviews_crawler.py` + `steam_news_crawler.py` (cursor pagination, lọc 2022–2026, retry rate-limit, auto-save checkpoint) kèm hướng dẫn chạy 1 lệnh; test 100 reviews CS2 (`730`).
- [x] **T4 30/12 (`C2-01`, hạn 22:00):** Đạt ≥ **1.800** mẫu → `data/raw/steam/steam_730_1172470_viet_p1.parquet`.
- [x] **T5 31/12 (`C3-01`, hạn 18:00):** Đạt ≥ **3.060** mẫu → `data/raw/steam/steam_730_1172470_viet_p2.parquet`; hỗ trợ Bảo/Đông/Thiện nếu gặp lỗi cursor/rate-limit.
- [x] **T6 01/01 (`C4-01`, hạn 21:00):** Đạt 100% ≥ **3.600** mẫu + Steam News → `data/raw/steam/FINAL_steam_730_1172470_viet.parquet`.
- [ ] **T7 02/01 (`C5-01`, hạn 22:00):** Cào bù tháng/game Steam mỏng mẫu theo báo cáo của Duy, gộp toàn bộ Nguồn 1 → `data/raw/steam/steam_all_8games_merged.parquet` + `data/raw/steam_news_all.parquet`.
- [x] Cập nhật `AI_prompting_log_07926003731_TruongTuanViet.md` trước 22:00 T7 `02/01/2027`.

---

### 3.2. Phạm Quốc Bảo (`038206013299` — Data Science & AI)
- **Vai trò đợt Crawl:** Thành viên cụm Nguồn 1 (`Steam`) + Phụ trách lọc nhiễu/spam sơ bộ
- **Người kiểm tra bài của bạn:** `Trần Ngọc Thiện` | **Người bạn kiểm tra chéo:** `Trần Ngọc Thiện`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_038206013299_PhamQuocBao.md`

| Game được giao | `app_id` | Tên chuẩn `game_name` | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :---: | :---: | :---: |
| Rainbow Six Siege | `359550` | `Rainbow Six Siege` | **1.500** | 1.000 | 45–60 mẫu/tháng *(2022–2026)* |
| Overwatch 2 | `2357570` | `Overwatch 2` | **1.600** | 1.100 | 60–80 mẫu/tháng *(08/2023–12/2026, chú ý đợt Steam launch review-bomb)* |

```bash
python src/crawlers/steam_reviews_crawler.py --appids 359550 2357570 --targets 1500 1600 --monthly-cap 75 --out data/raw/steam/FINAL_steam_359550_2357570_bao.parquet
python src/crawlers/steam_news_crawler.py --appids 359550 2357570 --out data/raw/steam/news_359550_2357570_bao.parquet
```

- [ ] **T3 29/12 (`C1-04`, hạn 23:00):** Cài môi trường, kéo script của Việt, test 100 mẫu kiểm tra encoding/BBCode → `data/raw/steam/pilot_359550_2357570_bao.parquet`.
- [ ] **T4 30/12 (`C2-02`, hạn 22:00):** Đạt ≥ **1.550** mẫu + Steam News lưu riêng → `data/raw/steam/steam_359550_2357570_bao_p1.parquet`.
- [ ] **T5 31/12 (`C3-02`, hạn 18:00):** Đạt ≥ **2.650** mẫu (ưu tiên phủ thêm đợt review-bomb Overwatch 2 & bản cập nhật lớn) → `data/raw/steam/steam_359550_2357570_bao_p2.parquet`.
- [ ] **T6 01/01 (`C4-02`, hạn 21:00):** Đạt 100% ≥ **3.100** mẫu + chạy lọc rác thử nghiệm ước lượng mẫu sạch (≥ 2.100) → `data/raw/steam/FINAL_steam_359550_2357570_bao.parquet`.
- [ ] **T7 02/01 (`C5-04`, hạn 22:00):** Chạy lọc nhiễu/spam (ASCII art, `< 5` từ, sai ngôn ngữ) trên `data/input/raw_multisource_input.parquet` → `data/interim/cleaned_sprint1.parquet` (giữ ≥ 13.000–14.000 dòng sạch trước khử trùng).
- [ ] Cập nhật `AI_prompting_log_038206013299_PhamQuocBao.md` trước 22:00 T7 `02/01/2027`.

---

### 3.3. Nguyễn Hoàng Hải Đông (`074206005124` — Data Science & AI)
- **Vai trò đợt Crawl:** Thành viên cụm Nguồn 1 (`Steam`) + Kiểm tra độ phủ chuỗi thời gian
- **Người kiểm tra bài của bạn:** `Trần Hoàng Khánh Duy` | **Người bạn kiểm tra chéo:** `Trần Hoàng Khánh Duy`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_074206005124_NguyenHoangHaiDong.md`

| Game được giao | `app_id` | Tên chuẩn `game_name` | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :---: | :---: | :---: |
| Team Fortress 2 | `440` | `Team Fortress 2` | **1.500** | 1.000 | 45–60 mẫu/tháng *(2022–2026, chú ý đợt #SaveTF2 & #FixTF2)* |
| Destiny 2 | `1085660` | `Destiny 2` | **1.500** | 1.000 | 45–60 mẫu/tháng *(2022–2026, phủ các đợt DLC lớn)* |

```bash
python src/crawlers/steam_reviews_crawler.py --appids 440 1085660 --targets 1500 1500 --monthly-cap 65 --out data/raw/steam/FINAL_steam_440_1085660_dong.parquet
python src/crawlers/steam_news_crawler.py --appids 440 1085660 --out data/raw/steam/news_440_1085660_dong.parquet
```

- [ ] **T3 29/12 (`C1-05`, hạn 23:00):** Cài môi trường, test 100 mẫu và kiểm tra phân bố tháng `YYYY-MM` → `data/raw/steam/pilot_440_1085660_dong.parquet`.
- [ ] **T4 30/12 (`C2-03`, hạn 22:00):** Đạt ≥ **1.500** mẫu trải dài 2022–2026 → `data/raw/steam/steam_440_1085660_dong_p1.parquet`.
- [ ] **T5 31/12 (`C3-03`, hạn 18:00):** Đạt ≥ **2.550** mẫu (đủ giai đoạn `#SaveTF2` / `#FixTF2` & DLC Destiny 2) + kiểm đếm mật độ theo tháng của 8 game → `data/raw/steam/steam_440_1085660_dong_p2.parquet`.
- [ ] **T6 01/01 (`C4-03`, hạn 21:00):** Đạt 100% ≥ **3.000** mẫu, mỗi game phủ ≥ 24 tháng liên tục → `data/raw/steam/FINAL_steam_440_1085660_dong.parquet`.
- [ ] **T7 02/01 (`C5-06`, hạn 22:00):** Kiểm tra độ phủ theo tháng (`YYYY-MM`) × 8 game trên bộ sạch 12.000+ → `docs/SPRINT1_TEMPORAL_COVERAGE.csv`.
- [ ] Cập nhật `AI_prompting_log_074206005124_NguyenHoangHaiDong.md` trước 22:00 T7 `02/01/2027`.

---

### 3.4. Trần Ngọc Thiện (`072206002792` — Data Science & AI — **Nhóm trưởng**)
- **Vai trò đợt Crawl:** Nhóm trưởng điều phối + Cụm Nguồn 1 (`Steam`) + Hợp nhất `raw_multisource_input.parquet`
- **Người kiểm tra bài của bạn:** `Phạm Quốc Bảo` | **Người bạn kiểm tra chéo:** `Phạm Quốc Bảo`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_072206002792_TranNgocThien.md`

| Game được giao | `app_id` | Tên chuẩn `game_name` | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :---: | :---: | :---: |
| THE FINALS | `2073850` | `THE FINALS` | **1.400** | 950 | 60–80 mẫu/tháng *(12/2023–12/2026)* |
| Battlefield 2042 | `1517290` | `Battlefield 2042` | **1.400** | 950 | 45–60 mẫu/tháng *(2022–2026)* |

```bash
python src/crawlers/steam_reviews_crawler.py --appids 2073850 1517290 --targets 1400 1400 --monthly-cap 75 --out data/raw/steam/FINAL_steam_2073850_1517290_thien.parquet
python src/crawlers/steam_news_crawler.py --appids 2073850 1517290 --out data/raw/steam/news_2073850_1517290_thien.parquet
```

- [ ] **T3 29/12 (`C1-01`, hạn 23:00):** Tạo thư mục `data/raw/steam/`, `data/raw/source2/`, chốt chuẩn 11 cột → `src/schema/raw_schema.py`, `docs/RAW_CRAWL_RULES.md`.
- [ ] **T4 30/12 (`C2-04`, hạn 22:00):** Đạt ≥ **1.400** mẫu → `data/raw/steam/steam_2073850_1517290_thien_p1.parquet`; tổng hợp tiến độ Đợt 1 toàn nhóm lúc 22:30.
- [ ] **T5 31/12 (`C3-04`, hạn 18:00):** Đạt ≥ **2.400** mẫu → `data/raw/steam/steam_2073850_1517290_thien_p2.parquet`; nhắc các bạn còn chậm đạt mốc 85%.
- [ ] **T6 01/01 (`C4-04`, hạn 21:00):** Đạt 100% ≥ **2.800** mẫu → `data/raw/steam/FINAL_steam_2073850_1517290_thien.parquet`; kiểm tra nhận đủ 8/8 file `FINAL_...` và chốt danh sách cào bù sáng T7.
- [ ] **T7 02/01 (`C5-03`, hạn 22:00):** Gộp toàn bộ dữ liệu 8 người → `data/input/raw_multisource_input.parquet` (≥ 20.000 dòng, đủ 8 game & 2 nguồn); chấm điểm trực tiếp tại Mục 1.3 (tùy chọn đồng bộ sang file Excel nếu cần biểu đồ).
- [ ] Cập nhật `AI_prompting_log_072206002792_TranNgocThien.md` trước 22:00 T7 `02/01/2027`.

---

### 3.5. Lê Đình Tuấn (`038205018089` — Network Computer)
- **Vai trò đợt Crawl:** Trưởng cụm Nguồn 2 (`Reddit FPS` + `Metacritic PC`)
- **Người kiểm tra bài của bạn:** `Trương Tuấn Việt` | **Người bạn kiểm tra chéo:** `Trương Tuấn Việt`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_038205018089_LeDinhTuan.md`

| Game được giao | `app_id` | Subreddit (Nguồn 2A) | Metacritic Slug (Nguồn 2B) | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| Counter-Strike 2 | `730` | `r/cs2`, `r/GlobalOffensive` | `counter-strike-2` | **1.200** | 820 | 30–50 mẫu/tháng *(2022–2026)* |
| Apex Legends | `1172470` | `r/apexlegends` | `apex-legends` | **1.000** | 680 | 25–40 mẫu/tháng *(2022–2026)* |

```bash
# Ví dụ lệnh chạy chuẩn cho Cụm Nguồn 2 (Tuấn thiết kế tham số tương ứng trong C1-03)
python src/crawlers/reddit_crawler.py --subreddits cs2 GlobalOffensive --appid 730 --game "Counter-Strike 2" --target 900 --out data/raw/source2/reddit_cs2_tuan.parquet
python src/crawlers/metacritic_crawler.py --slug counter-strike-2 --appid 730 --game "Counter-Strike 2" --target 300 --out data/raw/source2/mc_cs2_tuan.parquet
```

- [ ] **T3 29/12 (`C1-03`, hạn 23:00):** Viết & đẩy `reddit_crawler.py` (Arctic Shift / JSON / PRAW) + `metacritic_crawler.py` (lọc ≥ 5 từ, chuẩn UTC, băm SHA-256 tác giả) kèm hướng dẫn chạy 1 lệnh; test 100 mẫu CS2 ngoài Steam.
- [ ] **T4 30/12 (`C2-05`, hạn 22:00):** Đạt ≥ **1.100** mẫu (bỏ bài `< 5` từ / `[deleted]`) → `data/raw/source2/source2_cs2_apex_tuan_p1.parquet`.
- [ ] **T5 31/12 (`C3-05`, hạn 18:00):** Đạt ≥ **1.870** mẫu (bổ sung bình luận chất lượng dưới thread patch/lỗi) → `data/raw/source2/source2_cs2_apex_tuan_p2.parquet`.
- [ ] **T6 01/01 (`C4-05`, hạn 21:00):** Đạt 100% ≥ **2.200** mẫu → `data/raw/source2/FINAL_source2_cs2_apex_tuan.parquet`; hỗ trợ Duy/Tâm/Dũng xử lý nếu bị chặn/Cloudflare.
- [ ] **T7 02/01 (`C5-02`, hạn 22:00):** Cào bù Nguồn 2 đảm bảo Nguồn 2 chiếm ≥ 30% tổng bộ dữ liệu, gộp toàn bộ Nguồn 2 → `data/raw/source2/source2_all_8games_merged.parquet`.
- [ ] Cập nhật `AI_prompting_log_038205018089_LeDinhTuan.md` trước 22:00 T7 `02/01/2027`.

---

### 3.6. Trần Hoàng Khánh Duy (`070206007301` — Data Science & AI)
- **Vai trò đợt Crawl:** Thành viên cụm Nguồn 2 (`Reddit + Metacritic`) + Audit chất lượng dữ liệu toàn nhóm
- **Người kiểm tra bài của bạn:** `Nguyễn Hoàng Hải Đông` | **Người bạn kiểm tra chéo:** `Nguyễn Hoàng Hải Đông`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_070206007301_TranHoangKhanhDuy.md`

| Game được giao | `app_id` | Subreddit (Nguồn 2A) | Metacritic Slug (Nguồn 2B) | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| Rainbow Six Siege | `359550` | `r/Rainbow6` | `tom-clancys-rainbow-six-siege` | **900** | 620 | 25–35 mẫu/tháng *(2022–2026)* |
| Overwatch 2 | `2357570` | `r/Overwatch` | `overwatch-2` | **1.000** | 680 | 30–40 mẫu/tháng *(2022–2026)* |

```bash
python src/crawlers/reddit_crawler.py --subreddits Rainbow6 --appid 359550 --game "Rainbow Six Siege" --target 700 --out data/raw/source2/reddit_r6_duy.parquet
python src/crawlers/metacritic_crawler.py --slug tom-clancys-rainbow-six-siege --appid 359550 --game "Rainbow Six Siege" --target 200 --out data/raw/source2/mc_r6_duy.parquet
```

- [ ] **T3 29/12 (`C1-06`, hạn 23:00):** Cài môi trường, kéo script của Tuấn, test 100 mẫu kiểm tra đủ 11 cột, `author_hash` SHA-256 & UTC → `data/raw/source2/pilot_r6_ow2_duy.parquet`.
- [ ] **T4 30/12 (`C2-06`, hạn 22:00):** Đạt ≥ **950** mẫu → `data/raw/source2/source2_r6_ow2_duy_p1.parquet`; chạy audit nhanh chất lượng văn bản Đợt 1 của cả nhóm và cảnh báo lỗi ngay trong tối.
- [ ] **T5 31/12 (`C3-06`, hạn 18:00):** Đạt ≥ **1.620** mẫu → `data/raw/source2/source2_r6_ow2_duy_p2.parquet`; ước tính tỷ lệ rác từng game.
- [ ] **T6 01/01 (`C4-06`, hạn 21:00):** Đạt 100% ≥ **1.900** mẫu → `data/raw/source2/FINAL_source2_r6_ow2_duy.parquet`; chạy audit độ dài/ngôn ngữ và báo Việt + Tuấn danh sách tháng/game cần cào bù.
- [ ] **T7 02/01 (`C5-07`, hạn 22:00):** Xuất báo cáo thống kê cuối đợt (theo 8 người, 8 game, 2 nguồn, số từ & playtime) → `docs/SPRINT1_DATA_SUMMARY.md`.
- [ ] Cập nhật `AI_prompting_log_070206007301_TranHoangKhanhDuy.md` trước 22:00 T7 `02/01/2027`.

---

### 3.7. Trần Thanh Tâm (`079205047862` — Smart Logistics)
- **Vai trò đợt Crawl:** Thành viên cụm Nguồn 2 (`Reddit + Metacritic`) + Chủ trì kiểm trùng & khử trùng lặp 0%
- **Người kiểm tra bài của bạn:** `Nguyễn Văn Dũng` | **Người bạn kiểm tra chéo:** `Nguyễn Văn Dũng`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_079205047862_TranThanhTam.md`

| Game được giao | `app_id` | Subreddit (Nguồn 2A) | Metacritic Slug (Nguồn 2B) | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| Team Fortress 2 | `440` | `r/tf2` | `team-fortress-2` | **900** | 600 | 25–35 mẫu/tháng *(2022–2026)* |
| Destiny 2 | `1085660` | `r/DestinyTheGame` | `destiny-2` | **900** | 600 | 25–35 mẫu/tháng *(2022–2026)* |

```bash
python src/crawlers/reddit_crawler.py --subreddits tf2 --appid 440 --game "Team Fortress 2" --target 700 --out data/raw/source2/reddit_tf2_tam.parquet
python src/crawlers/metacritic_crawler.py --slug team-fortress-2 --appid 440 --game "Team Fortress 2" --target 200 --out data/raw/source2/mc_tf2_tam.parquet
```

- [ ] **T3 29/12 (`C1-07`, hạn 23:00):** Test 100 mẫu → `data/raw/source2/pilot_tf2_d2_tam.parquet`; viết sẵn `src/preprocessing/check_batch_dedup.py` (phát hiện trùng + đếm dòng theo người).
- [ ] **T4 30/12 (`C2-07`, hạn 22:00):** Đạt ≥ **900** mẫu → `data/raw/source2/source2_tf2_d2_tam_p1.parquet`; chạy `check_batch_dedup.py` trên toàn bộ file Đợt 1 của nhóm.
- [ ] **T5 31/12 (`C3-07`, hạn 18:00):** Đạt ≥ **1.550** mẫu → `data/raw/source2/source2_tf2_d2_tam_p2.parquet`; thử nghiệm khử trùng lặp chéo lần 1 giữa Nguồn 1 và Nguồn 2.
- [ ] **T6 01/01 (`C4-07`, hạn 21:00):** Đạt 100% ≥ **1.800** mẫu → `data/raw/source2/FINAL_source2_tf2_d2_tam.parquet`; chạy kiểm tra trùng tổng lực trên file `FINAL_...` và gửi danh sách dòng trùng cần bỏ.
- [ ] **T7 02/01 (`C5-05`, hạn 22:00):** Khử trùng lặp chính xác (`SHA-256`) + gần trùng (`MinHash/Cosine ≥ 0.85`) nội & liên nguồn → `data/input/steam_fps_input_clean_v1.parquet` + `docs/SPRINT1_DEDUP_REPORT.md` (chứng minh **≥ 12.000 mẫu sạch, 0 cặp trùng**).
- [ ] Cập nhật `AI_prompting_log_079205047862_TranThanhTam.md` trước 22:00 T7 `02/01/2027`.

---

### 3.8. Nguyễn Văn Dũng (`044206007637` — Smart Logistics)
- **Vai trò đợt Crawl:** Thành viên cụm Nguồn 2 (`Reddit + Metacritic`) + Tổng hợp Patch Timeline & Audit `AI_prompting_log`
- **Người kiểm tra bài của bạn:** `Trần Thanh Tâm` | **Người bạn kiểm tra chéo:** `Trần Thanh Tâm`
- **File nhật ký AI bắt buộc:** `docs/ai_prompting_logs/AI_prompting_log_044206007637_NguyenVanDung.md`

| Game được giao | `app_id` | Subreddit (Nguồn 2A) | Metacritic Slug (Nguồn 2B) | Chỉ tiêu thô | Dự kiến sạch | Trần mẫu/tháng khuyến nghị |
| :--- | :---: | :--- | :--- | :---: | :---: | :---: |
| THE FINALS | `2073850` | `r/thefinals` | `the-finals` | **900** | 600 | 35–45 mẫu/tháng *(12/2023–12/2026)* |
| Battlefield 2042 | `1517290` | `r/battlefield2042` | `battlefield-2042` | **900** | 600 | 25–35 mẫu/tháng *(2022–2026)* |

```bash
python src/crawlers/reddit_crawler.py --subreddits thefinals --appid 2073850 --game "THE FINALS" --target 700 --out data/raw/source2/reddit_finals_dung.parquet
python src/crawlers/metacritic_crawler.py --slug the-finals --appid 2073850 --game "THE FINALS" --target 200 --out data/raw/source2/mc_finals_dung.parquet
```

- [ ] **T3 29/12 (`C1-08`, hạn 23:00):** Test 100 mẫu → `data/raw/source2/pilot_finals_bf2042_dung.parquet`; lập danh sách từ khóa lọc bài thảo luận lỗi/trải nghiệm (loại meme/ảnh trống) → `docs/reddit_filter_keywords.txt`.
- [ ] **T4 30/12 (`C2-08`, hạn 22:00):** Đạt ≥ **900** mẫu → `data/raw/source2/source2_finals_bf2042_dung_p1.parquet`; bắt đầu gom mốc bản cập nhật lớn 2022–2026.
- [ ] **T5 31/12 (`C3-08`, hạn 18:00):** Đạt ≥ **1.550** mẫu → `data/raw/source2/source2_finals_bf2042_dung_p2.parquet`; bảng `game_patch_events.csv` đạt ≥ 30 mốc bước đầu.
- [ ] **T6 01/01 (`C4-08`, hạn 21:00):** Đạt 100% ≥ **1.800** mẫu → `data/raw/source2/FINAL_source2_finals_bf2042_dung.parquet`; hoàn thiện `data/raw/game_patch_events.csv` (40–60 mốc, ngày `YYYY-MM-DD`).
- [ ] **T7 02/01 (`C5-08`, hạn 22:00):** Khớp `app_id`/`game_name` giữa `game_patch_events.csv` với bộ sạch 12.000+ mẫu và kiểm tra **8/8 thành viên** đã nộp `AI_prompting_log`.
- [ ] Cập nhật `AI_prompting_log_044206007637_NguyenVanDung.md` trước 22:00 T7 `02/01/2027`.

---

## 4. Hướng dẫn Kỹ thuật API & Lấy Dữ liệu Trải Đều Thời Gian (`2022–2026`)

### 4.1. Nguồn 1 — Steam Store AppReviews API & `ISteamNews` API

- **Reviews endpoint:**
  ```text
  https://store.steampowered.com/appreviews/<appid>?json=1&filter=recent&language=english&num_per_page=100&cursor=<urlencoded_cursor>
  ```
  - **Vì sao dùng `filter=recent` + phân trang `cursor` + trần `60–80 mẫu/tháng/game`?** Nếu dùng `filter=all` (mặc định), Steam sẽ trả chủ yếu review nhiều upvote (lệch về review hài/cũ hoặc các đợt drama viral). Dùng `filter=recent`, lùi dần bằng `cursor` (URL-encode bằng `urllib.parse.quote(cursor)`) và **đặt trần `60–80 mẫu/tháng/game`** (phần dư bỏ qua để tiếp tục lùi về tháng trước) giúp dữ liệu phủ đều giai đoạn `2022–2026` phục vụ phát hiện xu hướng thời gian!
  - **Lưu ý rate-limit:** Đặt `time.sleep(0.5–1.5)` giữa mỗi request; khi gặp HTTP `429`/`5xx`, đợi tăng dần (`backoff`: 5s → 15s → 30s) và tự lưu checkpoint mỗi `200` dòng.

- **Patch/News endpoint (phụ trợ đối chiếu thời gian):**
  ```text
  https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=<appid>&count=100&maxlength=0&format=json
  ```

- **Ánh xạ trường JSON Steam → Schema chuẩn 11 cột:**

| Trường JSON Steam (`reviews[i]`) | Cột Schema Chuẩn | Quy tắc chuyển đổi |
| :--- | :--- | :--- |
| `recommendationid` | `record_id` | Gắn tiền tố: `f"steam_{appid}_{recommendationid}"` |
| *(hằng số)* | `source` / `subsource` | `"steam"` / `"steam_appreviews"` |
| `appid` (tham số gọi) | `app_id` / `game_name` | Chuỗi AppID & tên chuẩn theo Mục 1 |
| `author.steamid` | `author_hash` | `hashlib.sha256(str(steamid).encode()).hexdigest()` |
| `timestamp_created` (Unix sec) | `created_at_utc` | `datetime.fromtimestamp(ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")` |
| `review` | `text_raw` | Giữ nguyên văn (lọc bỏ `< 5` từ, chuỗi rỗng, ASCII art) |
| `voted_up` (`bool`) | `raw_rating` | `1` nếu `True`, `0` nếu `False` |
| `author.playtime_forever` (phút) | `playtime_hours` | `round(playtime_forever / 60.0, 2)` |
| *(ghép URL)* | `url` | `f"https://steamcommunity.com/profiles/{author.steamid}/recommended/{appid}/"` *(hoặc link review)* |

### 4.2. Nguồn 2 — Reddit FPS Communities & Metacritic PC User Reviews

- **Reddit (không cần OAuth key phức tạp, lấy theo cửa sổ thời gian):**
  - Endpoint ưu tiên: **Arctic Shift public API** (hỗ trợ lọc `after` / `before` để vượt giới hạn ~1.000 bài gần nhất của listing mặc định Reddit):
    ```text
    https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=<sub_name>&after=<YYYY-MM-DD>&before=<YYYY-MM-DD>&limit=100
    https://arctic-shift.photon-reddit.com/api/comments/search?subreddit=<sub_name>&after=<YYYY-MM-DD>&before=<YYYY-MM-DD>&limit=100
    ```
    Bước nhảy khuyến nghị: **theo từng quý hoặc từng tháng** xuyên suốt `2022–2026` (riêng `THE FINALS` từ `12/2023`). Lọc giữ các bài/bình luận có nội dung thảo luận trải nghiệm, lỗi, server, anti-cheat, monetization, cập nhật (dùng `docs/reddit_filter_keywords.txt` của Dũng).
  - Phương án dự phòng cho Reddit: `https://old.reddit.com/r/<sub_name>/search.json?q=<keyword>&restrict_sr=1&sort=top&t=year&limit=100` (bắt buộc gắn header `User-Agent` riêng và nghỉ `1.5–2.0` giây giữa các lệnh gọi).
  - **Ánh xạ:** `record_id = f"reddit_{post_or_comment_id}"`, `source = "source2"`, `subsource = "reddit"`, `author_hash = sha256(author)` (bỏ `[deleted]` / `AutoModerator`), `raw_rating = score`, `playtime_hours = None`.

- **Metacritic PC User Reviews:**
  - Endpoint mẫu: `https://www.metacritic.com/game/<slug>/user-reviews/?platform=pc` (slug chuẩn từng game nằm ở bảng Mục 3.5–3.8).
  - **Ánh xạ:** `record_id = f"mc_{slug}_{hash_short}"`, `source = "source2"`, `subsource = "metacritic"`, `raw_rating = user_score` (`0–10`), `playtime_hours = None`.
  - **Quy tắc xử lý khi bị chặn / thiếu review (QUAN TRỌNG):** Nếu Metacritic chặn truy cập (403/Cloudflare) hoặc có **< 200 user reviews PC** đối với game mới/F2P, **báo ngay cho `Lê Đình Tuấn` (Trưởng cụm Nguồn 2)** và **bù toàn bộ phần chỉ tiêu còn thiếu bằng Reddit của đúng game đó** (vẫn tính 100% là Nguồn 2 độc lập). **Tuyệt đối không** cào lấn sang game của thành viên khác.

---

## 5. Quy chuẩn Schema 11 Cột, Đặt Tên File & Code Tự Kiểm Tra

### 5.1. Schema 11 cột bắt buộc (dùng chung cho cả Nguồn 1 & Nguồn 2)

| # | Tên cột | Kiểu dữ liệu | Ví dụ | Quy tắc bắt buộc |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `record_id` | `string` | `steam_730_184920112` | Duy nhất toàn dataset; tiền tố `steam_`, `reddit_` hoặc `mc_` |
| 2 | `source` | `string` | `steam` / `source2` | Chỉ nhận đúng 2 giá trị chuẩn: `"steam"` hoặc `"source2"` |
| 3 | `subsource` | `string` | `steam_appreviews` / `reddit` / `metacritic` | Nền tảng cào thực tế |
| 4 | `app_id` | `string` | `730` | AppID Steam chuẩn của game (cả dòng Reddit/Metacritic cũng điền AppID này) |
| 5 | `game_name` | `string` | `Counter-Strike 2` | Khớp chính xác bảng Mục 1.1 |
| 6 | `author_hash` | `string` | `a8f31c...` (64 ký tự hex) | **Bắt buộc** băm `SHA-256` để ẩn danh & chống data leakage khi chia train/val/test |
| 7 | `created_at_utc` | `string (ISO-8601)` | `2024-05-12T14:30:00Z` | Giờ UTC chuẩn ISO-8601; trải dài `2022–2026/2027` |
| 8 | `text_raw` | `string` | `Game freezes after update...` | Nguyên văn tiếng Anh, **≥ 5 từ**; loại rỗng, `[deleted]`, chỉ ảnh/link/emoji |
| 9 | `raw_rating` | `float / int` | `1` / `0` / `7` | Steam: `1/0`; Reddit: upvote score; Metacritic: `0–10` |
| 10 | `playtime_hours` | `float / null` | `425.5` | Steam: số giờ chơi thực; Nguồn 2: để `null/NaN` |
| 11 | `url` | `string` | `https://...` | Link bài viết hoặc review gốc để đối chiếu kiểm chứng |

### 5.2. Quy tắc đặt tên file (tránh ghi đè trên GitHub)

```text
data/raw/steam/
  ├── pilot_<appid1>_<appid2>_<ten>.parquet          # Thứ 3 (29/12)
  ├── steam_<appid1>_<appid2>_<ten>_p1.parquet       # Thứ 4 (30/12 — >= 50%)
  ├── steam_<appid1>_<appid2>_<ten>_p2.parquet       # Thứ 5 (31/12 — >= 85%)
  └── FINAL_steam_<appid1>_<appid2>_<ten>.parquet    # Thứ 6 (01/01 — 100%)

data/raw/source2/
  ├── pilot_<game1>_<game2>_<ten>.parquet            # Thứ 3 (29/12)
  ├── source2_<game1>_<game2>_<ten>_p1.parquet       # Thứ 4 (30/12 — >= 50%)
  ├── source2_<game1>_<game2>_<ten>_p2.parquet       # Thứ 5 (31/12 — >= 85%)
  └── FINAL_source2_<game1>_<game2>_<ten>.parquet    # Thứ 6 (01/01 — 100%)
```

- `<ten>` viết thường, không dấu: `viet`, `bao`, `dong`, `thien`, `tuan`, `duy`, `tam`, `dung`.
- Ưu tiên định dạng **`.parquet`** (nén `snappy`/`zstd`, nhẹ hơn CSV 4–6 lần); nếu xuất `.csv` bắt buộc dùng `encoding="utf-8"`.

### 5.3. Đoạn Python tự kiểm tra trước khi nộp (`verify_my_file.py`)

Mỗi thành viên **bắt buộc** chạy đoạn kiểm tra nhanh này trên file của mình trước khi push GitHub hoặc báo `Chờ duyệt`:

```python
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
```

---

## 6. Cơ chế Chống Trùng lặp 3 Tầng (`0%` Nội nguồn & Liên nguồn)

1. **Tầng 1 — Thiết kế chia lô độc quyền:** 8 thành viên nắm giữ 8 cặp `(Nguồn × 2 Game)` tách biệt hoàn toàn, triệt tiêu trùng lặp ngay từ khâu phân công.
2. **Tầng 2 — Khử trùng ngay khi cào & nộp ngày:** Trong từng script crawler và file `check_batch_dedup.py`, loại ngay dòng trùng `record_id` và trùng văn bản chuẩn hóa `SHA-256(re.sub(r"\s+", " ", text.lower().strip()))`.
3. **Tầng 3 — Kiểm toán tổng lực tối Thứ 7 (`02/01/2027`, Trần Thanh Tâm chủ trì):**
   - Chạy **Exact Match** (`SHA-256`) và **Near-Duplicate Detection** (`MinHash LSH` / `TF-IDF Cosine ≥ 0.85`) cả **trong từng nguồn** (`Steam↔Steam`, `Source2↔Source2`) lẫn **xuyên nguồn** (`Steam↔Source2`).
   - Xuất báo cáo `docs/SPRINT1_DEDUP_REPORT.md` ghi rõ: số mẫu trước khử trùng, số cặp trùng nội nguồn đã xóa, số cặp trùng liên nguồn đã xóa và xác nhận **`0` cặp trùng còn lại** trong `data/input/steam_fps_input_clean_v1.parquet`.

---

## 7. Quy trình Nộp File Hàng Ngày & Thang Chấm Điểm Đợt Crawl

### 7.1. Quy trình 5 bước mỗi ngày *(Cập nhật trực tiếp trên file Markdown này)*

1. Chạy script tự kiểm tra (Mục 5.3) cho tới khi in ra `OK | ...`.
2. Đẩy file dữ liệu đúng tên, đúng thư mục (Mục 5.2) lên GitHub nhánh `main` *(nếu file `> 100 MB`, tải lên Google Drive nhóm và ghi link + checksum SHA-256 trong `data/README.md`)*.
3. Cập nhật trực tiếp vào chính file `PHAN_CONG_CAO_DU_LIEU.md` này (rồi commit lên GitHub):
   - Mục **1.3**: điền số mẫu **Đã Cào (Thô)** và **Mẫu Sạch** của bạn.
   - Mục **3** (phiếu cá nhân của bạn): tick `- [x]` ở đầu việc trong ngày đã nộp.
4. **Người kiểm tra chéo (Reviewer)** soát đúng 11 cột, đúng 2 game được giao, đủ số lượng, không trùng lặp và xác nhận cho Nhóm trưởng.
5. **Nhóm trưởng (`Trần Ngọc Thiện`)** đổi `[ ]` → `[x]` ở **Mục 1.3** + cột **Hoàn thành** ở **Mục 2** và điền **Điểm (/10)** + **Nhận xét** *(tùy chọn đồng bộ sang [Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx](./Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx) nếu muốn xem biểu đồ)*.

### 7.2. Thang chấm điểm đợt Crawl (`0–10`)

| Mức điểm | Tiêu chí đánh giá |
| :---: | :--- |
| **9.0 – 10.0** | Đạt/vượt 100% chỉ tiêu đúng hoặc sớm hạn, file sạch pass `verify_my_file.py` ngay lần đầu, độ phủ thời gian đều, hỗ trợ tốt đồng đội, `AI_prompting_log` đầy đủ có kiểm chứng rõ ràng. |
| **7.5 – 8.9** | Đạt 100% chỉ tiêu đúng hạn (`21:00` T6 / `22:00` T7), sửa nhanh lỗi nhỏ sau phản hồi Reviewer, có nộp `AI_prompting_log`. |
| **5.0 – 7.4** | Trễ mốc ngày `1`–`2` lần hoặc thiếu `< 20%` chỉ tiêu phải bù sang T7, hoặc `verify_my_file.py` lỗi format/timestamp phải sửa lại nhiều lần, hoặc thiếu mục kiểm chứng trong `AI_prompting_log`. |
| **< 5.0** | Không nộp file `FINAL_...`, thiếu `≥ 20%` chỉ tiêu gây nghẽn bước gộp/lọc trùng toàn nhóm, hoặc cào sai/trùng game người khác mà không báo. |

> **Bảo mật:** Tuyệt đối **không** commit API key, cookie đăng nhập, token Reddit hay mật khẩu lên GitHub hoặc dán vào `AI_prompting_log`.

---

## 8. Checklist Nghiệm thu Cuối Đợt — Tối Thứ 7 `02/01/2027` (`22:00`)

*(Nhóm trưởng kiểm tra trước khi chốt họp `20:00` Chủ Nhật `03/01/2027`)*

- [ ] Đủ **8/8 file `FINAL_...`** (4 file Steam + 4 file Nguồn 2), tất cả đều pass `verify_my_file.py`.
- [ ] File gộp `data/input/raw_multisource_input.parquet` đạt **≥ 20.000 dòng thô**.
- [ ] Đủ **8/8 game FPS Steam** và **2 nguồn độc lập**; tỷ trọng **Nguồn 2 ≥ 30%** (mục tiêu `~38.1%`).
- [ ] File sạch `data/input/steam_fps_input_clean_v1.parquet` đạt **≥ 12.000 mẫu sạch duy nhất** *(vượt chuẩn ≥ 10.000 của thầy)*.
- [ ] `docs/SPRINT1_DEDUP_REPORT.md` xác nhận **0 mẫu trùng** (chính xác `SHA-256` & gần giống `Cosine ≥ 0.85`) cả trong cùng nguồn và giữa `steam` ↔ `source2`.
- [ ] `docs/SPRINT1_TEMPORAL_COVERAGE.csv` xác nhận không có game nào bị trống dữ liệu nhiều tháng liền trong giai đoạn `2022–2026`.
- [ ] `docs/SPRINT1_DATA_SUMMARY.md` đầy đủ bảng đóng góp thực tế của từng thành viên, phân bố số từ & giờ chơi.
- [ ] `data/raw/game_patch_events.csv` đạt **40–60 mốc** bản cập nhật lớn chuẩn `YYYY-MM-DD`, đã khớp khóa `app_id`/`game_name`.
- [ ] Đủ **8/8 file `AI_prompting_log`** tại `docs/ai_prompting_logs/` ghi nhận quá trình viết/chạy/kiểm chứng crawler.
- [ ] Đã hoàn tất tick trạng thái `[x]` & chấm điểm cả 8 thành viên ngay tại Mục **1.3** của file `PHAN_CONG_CAO_DU_LIEU.md` *(và đồng bộ sang [Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx](./Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx) nếu cần biểu đồ)*.
