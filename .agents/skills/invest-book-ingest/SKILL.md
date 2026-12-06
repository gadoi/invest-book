---
name: invest-book-ingest
description: Nạp sách mới, báo cáo CTCK, PDF hoặc ghi chú từ raw/ hay 5 thư mục ổ D vào đúng chương trong invest-book theo chuẩn claude-obsidian (Index-First, không ảo giác, có lọc phê phán 2026).
---
# Skill: Nạp Tri Thức Mới (`invest-book-ingest`)

1. **Đọc `SUMMARY.md` và `SCHEMA.md` trước** để xác định chương đích và tránh tạo bài trùng lặp.
2. **Đọc nguồn thô trong `raw/` hoặc đường dẫn ổ `D:\2026\HOCTAP\...`** (tuyệt đối không sửa/xóa nguồn gốc).
3. **Áp dụng Bộ lọc Phê phán 2026:** Tách bạch tinh hoa học thuật/tâm lý bất biến với kỹ thuật lỗi thời (tham chiếu `06-critical-thinking-and-anti-fallacies/what-not-to-copy-in-2026.md`).
4. **Biên dịch vào chương đích** theo cấu trúc 5 phần của `SCHEMA.md`, gắn link `file:///` mở thẳng file gốc (mã hóa `%20` cho dấu cách) và liên kết chéo sang các chương liên quan.
5. **Đồng bộ Tầng 3:** Cập nhật `SUMMARY.md`, `Home.md` (nếu là chương/khái niệm lớn) và `books/` (nếu là sách mới), sau đó chạy `wiki-lint`.
