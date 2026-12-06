# Sổ Tay Vận Hành AI & Bộ Định Tuyến Vault (`AGENTS.md` — `invest-book`)

> File này kết nối kho tri thức **Second Brain Đầu Tư Chứng Khoán Thực Chiến (`invest-book`)** với **Antigravity** theo kiến trúc **Karpathy LLM Wiki / `claude-obsidian` Native**, tích hợp trực tiếp dữ liệu định lượng Real-Time từ máy chủ **`http://10.7.0.19:8686`** và thư viện sách gốc trên ổ **`D:\2026\HOCTAP\`**.

---

## 1. Bản Chất Hệ Thống & Nguyên Tắc Chống Ảo Giác

- **Mục tiêu:** Xây dựng bộ não thứ hai (*Second Brain*) kết hợp **Định lượng Hiện đại (BCTC 35 quy tắc, Kinh tế lượng OLS/EWMA/VaR/Risk-Parity)** với **Triết lý Bất biến (Buffett, Dalio, Howard Marks, Soros, Taleb, Tài chính Hành vi & Thần kinh học Áp lực)**.
- **Nguyên tắc Cứng (Zero-Hallucination & Critical Filter):**
  1. **Không bịa số liệu:** Mọi con số về giá, Beta, Alpha, VaR 95%, NAV, điểm BCTC phải kéo trực tiếp từ server `http://10.7.0.19:8686` qua `scripts/sync_live_from_server.py`.
  2. **Không nịnh, không bê nguyên mô hình cổ điển lỗi thời:** Mọi kiến thức từ sách cũ phải đi qua bộ lọc [Những Thứ KHÔNG Bê Nguyên 2026](06-critical-thinking-and-anti-fallacies/what-not-to-copy-in-2026.md).
  3. **Ngôn ngữ:** Tiếng Việt chuẩn mực, sắc nét, kèm thuật ngữ chuyên ngành Tiếng Anh trong ngoặc đơn.

---

## 2. Phân Tầng Dữ Liệu (3-Tier Karpathy Wiki Pattern)

| Tầng | Thư mục / Nguồn | Quyền của AI Agent |
| :--- | :--- | :--- |
| **Tầng 1 — Nguồn Thô (*Immutable*)** | `raw/` và 5 thư mục sách gốc tại `D:\2026\HOCTAP\Thi truong` & `D:\2026\HOCTAP\tam ly` | **BẤT BIẾN (READ-ONLY)** — Tuyệt đối không sửa/xóa tài liệu gốc |
| **Tầng 2A — Tri Thức & Chuyên Khảo (*Wiki*)** | `01-buffett-and-moat/` → `08-checklists-and-playbooks/`, `books/` | **AI biên dịch, mở rộng, liên kết chéo** theo đúng [SCHEMA.md](SCHEMA.md) |
| **Tầng 2B — Dữ Liệu Live & Luận Điểm Tay** | `portfolio/holdings/` (Auto-Sync) vs. **`portfolio/theses/` & `journal/` (Ghi chú tay)** | `holdings/` được ghi đè khi sync; **`theses/` TUYỆT ĐỐI KHÔNG GHI ĐÈ** nếu file đã tồn tại |
| **Tầng 3 — Mục Lục & Điều Hướng** | `SUMMARY.md`, `Home.md` | **Index-First** — luôn đọc trước khi tìm kiếm và cập nhật ngay khi thêm bài mới |

---

## 3. Bộ Định Tuyến Theo Từ Khóa (Keyword Router — Chuẩn `claude-obsidian`)

| Ý định / Lệnh của người dùng | Skill / File cần nạp trước | Hành động chuẩn |
| :--- | :--- | :--- |
| "Nạp sách mới", "Ingest PDF/bài trong `raw/`", "Mở rộng chương" | `.agents/skills/invest-book-ingest/SKILL.md` + `SCHEMA.md` | Đọc `SUMMARY.md` → chắt lọc thực chiến 2026 → biên dịch vào đúng chương → gắn link `file:///` → cập nhật `SUMMARY.md` & `books/` |
| "Đồng bộ danh mục từ server", "Cập nhật giá & Kinh tế lượng", "Sync live" | `.agents/skills/portfolio-live-sync/SKILL.md` | Chạy `python -B scripts/sync_live_from_server.py` → cập nhật `portfolio/00-portfolio-dashboard.md`, `portfolio/holdings/*.md` & `journal/YYYY-MM-DD.md` |
| "Viết/sửa ghi chú Obsidian", "Vẽ sơ đồ Mermaid" | `.agents/skills/obsidian-markdown-craft/SKILL.md` | Giữ YAML `title`/`aliases`/`tags`, dùng liên kết tương đối chuẩn Obsidian, Mermaid xuống dòng bằng `<br/>` |
| "Kiểm tra link hỏng", "Audit Vault", "Lint" | `.agents/skills/wiki-lint/SKILL.md` | Quét toàn bộ `.md`: 0 broken internal links, 0 broken `file:///` book links, 0 Mermaid `\n`, 100% file được lập chỉ mục trong `SUMMARY.md` |

---

## 4. Ranh Giới Hành Vi Cứng (Hard Boundaries)

1. **Đọc `SUMMARY.md` trước (`Index-First`):** Luôn đọc [SUMMARY.md](SUMMARY.md) trước khi tìm file để tránh quét thừa và trùng lặp nội dung.
2. **Bảo toàn 100% Luận điểm tay (`portfolio/theses/`):** Chỉ tạo file mẫu khi chưa có; không bao giờ ghi đè phần phân tích Moat, Ban lãnh đạo và Kill Switch do người dùng tự viết.
3. **Mermaid chuẩn `<br/>`:** Mọi xuống dòng trong nhãn node Mermaid bắt buộc dùng `<br/>` (tuyệt đối không dùng `\n`).
4. **Link mở sách gốc:** Mọi đường dẫn tới file PDF/EPUB trên ổ `D:\` phải dùng chuẩn `[Tên sách](file:///D:/2026/HOCTAP/...)` với khoảng trắng được mã hóa `%20` để bấm 1 lần trong Obsidian mở thẳng file!
