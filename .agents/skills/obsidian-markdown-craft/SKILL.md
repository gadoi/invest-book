---
name: obsidian-markdown-craft
description: Viết và chỉnh sửa ghi chú Markdown chuẩn Obsidian trong invest-book (YAML frontmatter, liên kết tương đối, Mermaid <br/>, link mở file PDF/EPUB gốc bằng file:///).
---
# Skill: Chuẩn Hóa Obsidian Markdown (`obsidian-markdown-craft`)

1. Luôn giữ YAML frontmatter đầy đủ (`title`, `aliases`, `tags`, `pillar`, `updated`).
2. Dùng liên kết Markdown tương đối (`[Tên bài](../04-econometrics-and-active-risk/capm-beta-alpha-and-ewma-vol.md)`) để chạy mượt trên cả Obsidian Graph View lẫn VS Code/GitHub.
3. Mọi nhãn xuống dòng trong sơ đồ `mermaid` bắt buộc dùng `<br/>` (không dùng `\n`) và bọc dấu ngoặc kép `"..."` nếu chứa ngoặc đơn hoặc ký tự đặc biệt.
4. Mọi link mở sách gốc trên ổ `D:\` dùng chuẩn `[Tên sách](file:///D:/2026/HOCTAP/...)` với `%20` thay cho dấu cách.
5. Tuyệt đối không ghi đè file luận điểm tay trong `portfolio/theses/` trừ khi người dùng yêu cầu sửa rõ ràng.
