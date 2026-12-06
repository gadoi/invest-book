# Quy Chuẩn Cấu Trúc Tài Liệu (`SCHEMA.md` — `invest-book`)

## 1. YAML Frontmatter Bắt Buộc
Mọi bài chuyên khảo trong `01-...` đến `08-...` và `books/` phải bắt đầu bằng khối YAML chuẩn:

```yaml
---
title: "Tiêu đề Tiếng Việt rõ ràng (Thuật ngữ Tiếng Anh)"
aliases: ["Tên ngắn gọn", "Thuật ngữ tiếng Anh"]
tags: [chu-de-chinh, thuc-chien-2026]
pillar: "04-econometrics-and-active-risk"
updated: "2026-12-06"
---
```

## 2. Cấu Trúc 5 Phần Chuẩn Của Một Bài Chuyên Khảo
1. **Tiêu đề `#` + Khối trích dẫn `>`** nêu rõ thuộc chương nào, nguồn sách gốc (có link `file:///`) và mục tiêu thực chiến.
2. **Bản chất học thuật & Cơ chế vận hành:** Giải thích trực quan, có bảng so sánh hoặc sơ đồ `mermaid` (xuống dòng bằng `<br/>`).
3. **Ứng dụng thực chiến trên TTCK Việt Nam (2026) & Danh mục 15 mã:** Chỉ rõ cách gắn vào hệ thống `http://10.7.0.19:8686` (Tab 10, Phòng Lab Kinh tế lượng, Telegram `/danhmuccuatoi`).
4. **Bẫy F0 & Giới hạn cần tránh (Anti-Hallucination):** Nêu thẳng giới hạn của mô hình và sai lầm phổ biến.
5. **Liên kết chéo & Nguồn sách gốc:** Liên kết tương đối sang các chương liên quan + link `file:///` mở thẳng PDF/EPUB gốc.

## 3. Quy Ước Tên File & Liên Kết
- Dùng `kebab-case` không dấu tiếng Việt cho file chuyên khảo (`buffett-business-integrity-gate.md`).
- Dùng mã viết hoa cho hồ sơ cổ phiếu (`portfolio/holdings/FPT.md`, `portfolio/theses/FPT_Thesis.md`).
- Dùng liên kết tương đối chuẩn Markdown (`[Tên bài](../04-econometrics-and-active-risk/capm-beta-alpha-and-ewma-vol.md)`) để chạy mượt trên cả Obsidian lẫn GitHub/VS Code.
