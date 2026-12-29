# AI Prompting Log — Thành viên Nhóm 4 (Data Mining)

> **Quy định bắt buộc:** Mỗi thành viên duy trì **01 file riêng** tại `docs/ai_prompting_logs/AI_prompting_log_<MSSV>_<HoTenKhongDau>.md` (ví dụ: `AI_prompting_log_072206002792_TranNgocThien.md`) và cập nhật **hàng tuần trước 20:00 Chủ Nhật**.  
> Bắt buộc ghi rõ **phần kiểm chứng và chỉnh sửa của con người (Human Verification)** để minh bạch học thuật khi giảng viên kiểm tra.

## Thông tin Thành viên
- **Họ và Tên:** `<Điền họ tên>`
- **MSSV:** `<Điền MSSV>`
- **Chuyên ngành:** `<Data Science & AI / Network Computer / Smart Logistics>`
- **Vai trò trong Nhóm 4:** `<Vai trò>`

---

## Bảng Nhật ký Prompting Hàng tuần

| STT | Ngày | Tuần | Mã Task | Công cụ / Model AI sử dụng | Mục tiêu công việc | Prompt gốc (Tóm tắt hoặc trích nguyên văn) | Kết quả AI trả về | Kiểm chứng & Chỉnh sửa của Thành viên (Rất quan trọng!) | File / Commit liên quan |
| :-: | :--- | :-: | :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `2026-12-30` | Tuần 1 | `W1-T01` | Ví dụ: Gemini / ChatGPT / Claude | Thiết kế schema JSON cho Steam API | *"Hãy đề xuất schema chuẩn lưu trữ Steam AppReviews API kèm timestamp và playtime..."* | Trả về 15 trường JSON và kiểu dữ liệu Parquet | Bổ sung thêm trường `source`, `dedup_hash`, ép kiểu UTC `int64 -> datetime64[ns, UTC]` để khớp Nguồn 2 | `src/schema/input_schema.py` |
| 2 | | | | | | | | | |

---

## Checklist Tự kiểm tra trước khi Nộp Log (Cuối mỗi tuần)
- [ ] Đã ghi đầy đủ mọi phiên dùng AI hỗ trợ viết code, làm sạch dữ liệu, gán nhãn, vẽ biểu đồ, viết báo cáo hoặc làm slide trong tuần?
- [ ] Đã nêu rõ **cách tự kiểm chứng** (chạy test gì, phát hiện lỗi gì do AI sinh ra và đã sửa thế nào)?
- [ ] Không chứa API key, token, mật khẩu hay thông tin nhạy cảm trong nội dung prompt?
- [ ] Đã commit file lên GitHub và báo cáo Nhóm trưởng vào cuộc họp 20:00 Chủ Nhật?
