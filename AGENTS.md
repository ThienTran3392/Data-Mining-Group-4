# AGENTS.md — Project Memory & Engineering Contract (Group 4 — Data Mining)

> **Lưu ý cho mọi AI Agent & Thành viên Group 4:** File này lưu trữ toàn bộ thông tin cố định của dự án để giữ ngữ cảnh nhất quán xuyên suốt từ `29/12/2026` đến `26/02/2027`. Không tự ý thay đổi thông tin thành viên, yêu cầu giảng viên hoặc deadline nếu Nhóm trưởng chưa xác nhận.

## 1. Thông tin Đề tài (Topic)
- **Tên đề tài:** *"Xây dựng Dataset nhằm khai phá đánh giá game FPS trên nền tảng Steam phục vụ phân tích trải nghiệm người chơi theo khía cạnh và phát hiện xu hướng các vấn đề qua thời gian"*
- **Môn học:** Khai thác dữ liệu (Data Mining)
- **Nhóm thực hiện:** Group 4 (8 thành viên)
- **Repository:** `https://github.com/ThienTran3392/Data-Mining-Group-4` (branch `main`)
- **Ngày khởi động:** `29/12/2026`
- **Hạn chót báo cáo chính thức:** `26/02/2027`
- **Mục tiêu hoàn tất nội bộ (Buffer an toàn):** Hoàn thiện toàn bộ dữ liệu + code + báo cáo + slide trước `23/02/2027`, tổng duyệt (Rehearsal) `24–25/02/2027` để có thể **báo cáo sớm từ 25/02/2027 hoặc đúng hạn 26/02/2027**.
- **Lưu ý lịch Tết Nguyên Đán Đinh Mùi 2027:** Mùng 1 Tết rơi vào Thứ Bảy `06/02/2027` (Đêm Giao thừa `05/02/2027`). Toàn bộ pipeline thu thập dữ liệu, làm sạch, khử trùng lặp, gán nhãn, mô hình ABSA và phát hiện xu hướng thời gian phải hoàn thành kỹ thuật chính **trước Tết (`04/02/2027`, cuối Tuần 6)**.

## 2. Danh sách Thành viên Nhóm 4 (Group 4 Roster)

| STT | Họ và Tên | MSSV | Chuyên ngành | Vai trò chính |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Trần Ngọc Thiện** | `072206002792` | Data Science & AI | **Nhóm trưởng (Team Lead)**, Kiến trúc Pipeline, Chuẩn hóa Schema Input/Output, ABSA Modeling/Integration, QA & Điều phối |
| 2 | **Phạm Quốc Bảo** | `038206013299` | Data Science & AI | Tech Lead NLP & ABSA Modeling (Tiền xử lý, Baseline & Transformer ABSA, Đánh giá mô hình) |
| 3 | **Nguyễn Hoàng Hải Đông** | `074206005124` | Data Science & AI | Lead Topic Modeling & Temporal Trend Detection (BERTopic/LDA, Spike/Change-point Detection, Visualization) |
| 4 | **Trần Hoàng Khánh Duy** | `070206007301` | Data Science & AI | Lead EDA, Feature Engineering, Train/Val/Test Split & Error Analysis |
| 5 | **Trương Tuấn Việt** | `07926003731` | Network Computer | Lead Crawler Nguồn 1 (Steam Store AppReviews API & Steam News/Patch API) |
| 6 | **Lê Đình Tuấn** | `038205018089` | Network Computer | Lead Crawler Nguồn 2 (Reddit FPS Communities + Metacritic PC User Reviews) & Pipeline Packaging |
| 7 | **Trần Thanh Tâm** | `079205047862` | Smart Logistics | Lead Data Operations, Cross-Source Deduplication QA, Data Dictionary & Slide Design |
| 8 | **Nguyễn Văn Dũng** | `044206007637` | Smart Logistics | Lead Patch/Timeline Alignment, Labeling Ops, Business Insights, PDF Report Compilation & Logistics |

## 3. Yêu cầu Bắt buộc của Giảng viên (Hard Constraints)
1. **Kiến trúc Input → Output Dataset rõ ràng:**
   - **Input Dataset:** Bộ dữ liệu thô đa nguồn chưa khai phá (`data/input/raw_steam_fps_multisource_input.parquet` / `.csv`) gồm đánh giá người chơi & metadata từ ít nhất 2 nguồn độc lập (`>= 15,000` mẫu thô trước làm sạch/lọc trùng).
   - **Data Mining Pipeline:** Tiền xử lý → Khử trùng lặp nội & liên nguồn → Gán nhãn & Khai phá khía cạnh/cảm xúc (ABSA) → Khai phá chủ đề vấn đề & Chuỗi thời gian (Temporal Issue Trend Detection).
   - **Output Dataset:** Bộ dữ liệu chuẩn hóa, làm giàu tri thức (`data/output/steam_fps_absa_temporal_output.parquet` / `.csv` + bảng `temporal_issue_trends_monthly.csv` + `train/val/test` splits) đạt **≥ 10.000 mẫu sạch duy nhất** (mục tiêu nhóm: **12.000 – 15.000 mẫu**).
2. **Quy mô & Nguồn dữ liệu:**
   - Có **ít nhất 10.000 mẫu** trong bộ dữ liệu sạch đầu ra (không tính dòng trùng lặp, spam, rỗng).
   - Lấy từ **ít nhất 2 nguồn dữ liệu khác nhau**, ưu tiên tự viết crawler thu thập trực tiếp (**Nguồn 1:** Steam Store AppReviews API; **Nguồn 2:** Reddit FPS Subreddits & Metacritic PC User Reviews; cộng **nguồn phụ trợ đối chiếu thời gian:** Steam News/Patch Notes API `ISteamNews`).
   - **Tuyệt đối không lấy trùng lặp:** Bắt buộc chạy kiểm định trùng lặp chính xác (SHA-256 text hash) và gần trùng (MinHash LSH / TF-IDF Cosine $\ge 0.85$) cả trong cùng nguồn và xuyên nguồn, kèm báo cáo audit chứng minh `0` mẫu trùng trong Output Dataset.
3. **Bộ sản phẩm nộp đầy đủ của môn Khai thác dữ liệu:**
   - `source_code/` (Modular, reproducible, có `README.md`, `requirements.txt`, unit tests, chạy lại được đầu-cuối).
   - `data/` (Input Dataset + Gold Standard Set + Output Dataset + Data Dictionary / Data Card).
   - `report/` (File báo cáo học thuật định dạng `.pdf` chuẩn chỉnh).
   - `slides/` (Slide thuyết trình `.pptx` hoặc Canva export + PDF).
   - `docs/ai_prompting_logs/` (`AI_prompting_log` chi tiết của **từng thành viên — đủ 8 người** + bản tổng hợp).
   - `Group4_KeHoach_Checklist_DanhGia_Tuan.xlsx` (Bảng phân công & checklist đánh giá hàng tuần).

## 4. Khung Khía cạnh Trải nghiệm Game FPS (ABSA Taxonomy Chuẩn)
6 khía cạnh cốt lõi phục vụ gán nhãn và khai phá:
1. `Gameplay_Gunplay` (Cơ chế bắn súng, movement, TTK, map, cân bằng vũ khí/nhân vật)
2. `Performance_Optimization` (FPS drop, giật lag cấu hình, crash, bug đồ họa, memory leak)
3. `Servers_Networking` (Ping cao, packet loss, hit-reg, tickrate, sập server, matchmaking)
4. `AntiCheat_FairPlay` (Gian lận, hacker, bot, smurf, hệ thống VAC/Anti-cheat)
5. `Monetization_DLC` (Microtransactions, battle pass, skin, pay-to-win, giá DLC)
6. `Content_Updates_Community` (Thiếu nội dung mới, chất lượng bản cập nhật/patch, cộng đồng toxic, phản hồi dev)

Mỗi khía cạnh được đánh giá cực tính: `Positive (+1)`, `Neutral (0)`, `Negative (-1)` (hoặc `Not Mentioned`).

## 5. Danh sách Game FPS trên Steam Mục tiêu (Target Flagship FPS Titles)
Đảm bảo 100% là game FPS có mặt trên Steam với lịch sử cập nhật & lượng review lớn qua nhiều năm (2022–2027):
1. **Counter-Strike 2** (`AppID: 730`)
2. **Apex Legends** (`AppID: 1172470`)
3. **Tom Clancy's Rainbow Six Siege** (`AppID: 359550`)
4. **Team Fortress 2** (`AppID: 440`)
5. **Destiny 2** (`AppID: 1085660`)
6. **Overwatch 2** (`AppID: 2357570`)
7. **THE FINALS** (`AppID: 2073850`)
8. **Battlefield 2042** (`AppID: 1517290`) *(kèm dự phòng: Halo Infinite `1240440` / Call of Duty `1938090`)*

## 6. Quy ước Làm việc & Git
- Mỗi task có mã `W<tuần>-T<số>`, có người thực hiện (`Owner`), người kiểm tra chéo (`Reviewer`), input đầu vào và output artifact rõ ràng.
- Review định kỳ hàng tuần: **Chủ Nhật 20:00 (GMT+7)** — cập nhật trạng thái trong bảng Google Sheet/Excel và commit `AI_prompting_log` cá nhân.
- Không commit file raw quá nặng (>100MB) trực tiếp lên GitHub nếu vượt giới hạn Git (dùng `.parquet` nén `snappy`/`zstd` hoặc chia chunk/Git LFS/link Drive kèm checksum SHA-256 trong `data/README.md`).
