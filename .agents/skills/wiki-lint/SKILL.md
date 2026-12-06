---
name: wiki-lint
description: Kiểm toán toàn bộ Vault invest-book: kiểm tra 0 broken internal links, 0 broken file:/// book links, 0 lỗi Mermaid \n, và đảm bảo mọi bài chuyên khảo được lập chỉ mục trong SUMMARY.md.
---
# Skill: Kiểm Toán Vault (`wiki-lint`)

Chạy kiểm tra định kỳ sau mỗi lần nạp kiến thức hoặc đồng bộ lớn:
1. Quét toàn bộ file `.md` trong Vault, tách tất cả liên kết `[label](target)`.
2. Với liên kết nội bộ tương đối: xác nhận file đích tồn tại trên đĩa (`0 broken internal links`).
3. Với liên kết `file:///D:/...`: giải mã `%20` và xác nhận file PDF/EPUB gốc thực sự tồn tại trên ổ D (`0 broken book links`).
4. Quét tất cả khối ` ```mermaid ... ``` `: xác nhận không chứa `\n` bên trong nhãn node.
5. Xác nhận mọi file chuyên khảo trong `01-*` → `08-*` và `books/` đều xuất hiện trong `SUMMARY.md`.
