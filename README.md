# Group 4 — Data Mining Project: Steam FPS Player Experience & Temporal Issue Dataset

> **Đề tài:** *Xây dựng Dataset nhằm khai phá đánh giá game FPS trên nền tảng Steam phục vụ phân tích trải nghiệm người chơi theo khía cạnh và phát hiện xu hướng các vấn đề qua thời gian*  
> **Thời gian thực hiện:** `29/12/2026` → `26/02/2027` (Sẵn sàng báo cáo từ `25/02/2027`)

---

## 1. Thành viên Nhóm 4

| STT | Họ và Tên | MSSV | Chuyên ngành | Vai trò |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Trần Ngọc Thiện** | `072206002792` | Data Science & AI | **Nhóm trưởng** — Kiến trúc Pipeline, Schema Input/Output, ABSA Integration, QA |
| 2 | **Phạm Quốc Bảo** | `038206013299` | Data Science & AI | Tech Lead NLP & Mô hình ABSA |
| 3 | **Nguyễn Hoàng Hải Đông** | `074206005124` | Data Science & AI | Lead Topic Modeling & Phát hiện Xu hướng Thời gian |
| 4 | **Trần Hoàng Khánh Duy** | `070206007301` | Data Science & AI | Lead EDA, Feature Engineering & Error Analysis |
| 5 | **Trương Tuấn Việt** | `07926003731` | Network Computer | Lead Crawler Nguồn 1 (Steam Reviews & Steam News API) |
| 6 | **Lê Đình Tuấn** | `038205018089` | Network Computer | Lead Crawler Nguồn 2 (Reddit FPS & Metacritic PC) & Packaging |
| 7 | **Trần Thanh Tâm** | `079205047862` | Smart Logistics | Lead Data Ops, Deduplication QA, Data Dictionary & Slides |
| 8 | **Nguyễn Văn Dũng** | `044206007637` | Smart Logistics | Lead Patch Timeline, Insights, PDF Compilation & Logistics |

---

## 2. Cấu trúc Thư mục Dự án Chuẩn (Target Architecture)

```text
Data-Mining-Group-4/
├── AGENTS.md                                      # Bộ nhớ dự án & Quy chuẩn kỹ thuật cho team/AI
├── README.md                                      # Tài liệu tổng quan dự án
├── PHAN_CONG_CAO_DU_LIEU.md                       # File MD phân công & theo dõi cào dữ liệu độc lập (29/12/2026 -> 02/01/2027)
├── Group4_KeHoach_Checklist_DanhGia_Tuan.xlsx     # File bảng tính phân công & chấm điểm hàng tuần (Google Sheets ready)
├── Group4_PhanCong_Crawl_Tuan1_29Dec_02Jan.xlsx   # Phân công crawl dữ liệu 8 người (29/12/2026 -> 02/01/2027)
├── docs/
│   ├── KE_HOACH_PHAN_CONG_CHITIET.md              # Chi tiết phân công 9 tuần, gắn kết chéo & DoD từng task
│   ├── PHAN_CONG_CRAWL_TUAN1.md                   # Sổ tay phân công crawl 8 người chi tiết (29/12/2026 -> 02/01/2027)
│   ├── AI_PROMPTING_LOG_TEMPLATE.md               # Mẫu nhật ký AI bắt buộc cho từng thành viên
│   └── ai_prompting_logs/                         # Nơi lưu log của đủ 8 thành viên (cập nhật hàng tuần)
├── data/
│   ├── raw/                                       # Dữ liệu cào thô gốc theo từng nguồn (Steam, Reddit, Metacritic)
│   ├── input/                                     # INPUT DATASET hợp nhất đa nguồn chưa gán nhãn (>= 15.000 mẫu thô)
│   ├── gold/                                      # Tập Gold Standard 1.200–1.500 mẫu gán nhãn chuẩn (IAA >= 0.75)
│   └── output/                                    # OUTPUT DATASET cuối (>= 12.000 mẫu sạch duy nhất, ABSA + Issue + Trend)
├── src/
│   ├── crawlers/                                  # Scraper Nguồn 1 (Steam) & Nguồn 2 (Reddit/Metacritic)
│   ├── preprocessing/                             # Làm sạch văn bản & Khử trùng lặp đa nguồn (Hash + MinHash/Cosine)
│   ├── labeling/                                  # Guideline, sinh mẫu gán nhãn & tính Cohen's Kappa
│   ├── modeling/                                  # Mô hình ABSA (Baseline + Transformer) & Inference toàn tập
│   ├── trend_detection/                           # Topic Modeling + Chuỗi thời gian + Spike Detection + Patch Alignment
│   └── evaluation/                                # EDA, Error Analysis & Kiểm thử tự động
├── tests/                                         # Automated Data Quality & Schema Gates (>=10k, >=2 sources, 0 dupes)
├── report/                                        # Báo cáo học thuật hoàn chỉnh (.pdf & nguồn LaTeX/DOCX)
└── slides/                                        # Slide thuyết trình (.pptx / Canva PDF export)
```

---

## 3. Lộ trình 9 Tuần Cốt lõi (29/12/2026 → 26/02/2027)

| Tuần | Thời gian | Mục tiêu trọng tâm | Cổng kiểm soát (Milestone Gate) |
| :-: | :--- | :--- | :--- |
| **Tuần 1** | 29/12/2026 – 03/01/2027 | Khởi động, Chốt Schema Input/Output, Setup Git & Pilot Crawl | **Gate 1:** Pipeline thử nghiệm `>= 1.000` mẫu từ 2 nguồn |
| **Tuần 2** | 04/01/2027 – 10/01/2027 | Crawl quy mô lớn Nguồn 1 (Steam) & Nguồn 2 (Reddit/Metacritic) + Patch Notes | **Gate 2:** Thu đủ `>= 18.000` mẫu thô + timeline patch |
| **Tuần 3** | 11/01/2027 – 17/01/2027 | Crawl bù, Làm sạch & Khử trùng lặp liên nguồn | **Gate 3:** Chốt **Input Dataset** sạch duy nhất `>= 12.000` mẫu (`0` trùng) |
| **Tuần 4** | 18/01/2027 – 24/01/2027 | EDA chuyên sâu & Gán nhãn tập Gold Standard | **Gate 4:** `>= 1.200` mẫu Gold ABSA đạt IAA $\kappa \ge 0.75$ |
| **Tuần 5** | 25/01/2027 – 31/01/2027 | Huấn luyện mô hình ABSA & Suy luận mở rộng toàn bộ Dataset | **Gate 5:** Hoàn thành gán nhãn khía cạnh & cảm xúc trên `>= 12.000` mẫu |
| **Tuần 6** | 01/02/2027 – 07/02/2027 | Topic Modeling, Phát hiện Xu hướng Thời gian & Đối chiếu Patch *(Xong kỹ thuật trước Tết 04/02!)* | **Gate 6:** Chốt **Output Dataset** + Bảng xu hướng vấn đề |
| **Tuần 7** | 08/02/2027 – 14/02/2027 | *(Tuần Tết Mùng 3–9)* Rà soát lỗi nhẹ, viết nháp Báo cáo & cập nhật AI Log | **Gate 7:** Đủ bản nháp các chương báo cáo & `AI_prompting_log` 8/8 |
| **Tuần 8** | 15/02/2027 – 21/02/2027 | Hoàn thiện Báo cáo PDF, Slide Thuyết trình (PPTX/Canva) & Đóng gói Code/Data | **Gate 8:** Full draft PDF + Slides + Reproducibility pass |
| **Tuần 9** | 22/02/2027 – 26/02/2027 | Code Freeze (`23/02`), Tổng duyệt 2 vòng (`24–25/02`), Sẵn sàng nộp/báo cáo (`25–26/02`) | **Gate 9:** Nộp hoàn chỉnh & Báo cáo xuất sắc trước/đúng `26/02/2027` |
