---
title: "Giới Thiệu — Đầu Tư Chứng Khoán Thực Chiến (Invest-Book)"
---

# 🧠 Đầu Tư Chứng Khoán Thực Chiến (`invest-book`)

> **Hệ thống Tri thức + Định lượng + Multi-Agent AI (`v20.0`)** — **Obsidian Second Brain • MkDocs Material (AES-256) • Draw.io • `mcp-vn-stock` • Telegram Hermes Bot**.

---

## 🌐 1. Sơ Đồ Tổng Thể Hệ Thống (`v20.0`)

> 📂 **Tải / mở file Draw.io gốc (3 trang đầy đủ):** [`assets/vn-stock-ai-architecture-v20.drawio`](assets/vn-stock-ai-architecture-v20.drawio)

```mermaid
flowchart LR
    L1["📡 1. Dữ Liệu Live<br/>DNSE • Vietcap IQ<br/>Yahoo FED/Brent • OCR"] --> L2["🧠 2. Máy Chủ Nội Bộ<br/>BCTC 35 QT • RSI/RS<br/>Mini-SOAR • Ollama GPU"]
    L2 --> L3["🧰 3. Tri Thức & MCP<br/>mcp-vn-stock (10 tools)<br/>4 Skills • Invest-Book"]
    L2 --> U1["💻 Web Tab 10 & 8<br/>SVG Gauges • Sparkline"]
    L2 --> U2["📱 Telegram Hermes Bot<br/>/homnay • /chamdiem • /menu"]
    L3 --> U3["🤖 Antigravity AI"]
```

## 🤖 2. Luồng Liên Kết 3 AI Agent & Chống Lặp Câu

```mermaid
flowchart LR
    IN["📡 Dữ liệu Live"] --> A1["🔍 Agent 1<br/>Diff & Anomaly"]
    A1 --> A2["🧭 Agent 2<br/>Dual-Path (🅰️ / 🅱️)"]
    A2 --> A3["🏆 Agent 3<br/>Critic Judge (6 HĐ)"]
    A3 -->|"✅ ≥ 80đ"| TG["📱 Telegram + Web<br/>[ACK] [24h] [Đóng]"]
    A3 -.->|"❌ Lặp / Chưa đạt"| A2
```

## 🏆 3. Chấm Điểm 6 Hợp Đồng Rattle (`0–100đ`)

```mermaid
flowchart LR
    C1["⏱️ C1 Độ tươi (20đ)"] --> J["🏆 Critic Judge<br/>0 – 100 điểm"]
    C2["🧮 C2 Toán học thật (20đ)"] --> J
    C3["🛡️ C3 Kỷ luật 0% Margin (20đ)"] --> J
    C4["🔁 C4 Chống lặp câu (15đ)"] --> J
    C5["🚨 C5 Ngày Đỏ Rực (15đ)"] --> J
    C6["🤖 C6 Bot & SOAR (10đ)"] --> J
    J --> G1["🟢 85–100: Xuất sắc"]
    J --> G2["🟡 70–84: Lưu ý"]
    J --> G3["🔴 &lt;70: Hiệu chỉnh"]
```

---

## 🧰 Bộ 4 Skills & MCP Server (`mcp-vn-stock`)

| Thành phần | Chức năng chính |
|---|---|
| 🔌 **`mcp-vn-stock`** | 10 tools kết nối thẳng AI Agent với dữ liệu live, BCTC, vĩ mô, SOAR & Telegram |
| 🎯 `vn-stock-command-center` | Điều hành danh mục, `/homnay`, `/chamdiem`, OCR TCInvest |
| 🧮 `vn-bctc-forensic-auditor` | BCTC 35 quy tắc, `OCF/NPAT`, Piotroski `F-Score`, pha loãng 10N |
| 🌍 `vn-macro-oil-fed-strategist` | `US10Y (FED)`, `DXY`, `Brent` / Crack Spread, Chu kỳ Hiệp 1↔2 VN |
| 📚 `invest-book-second-brain` | Quản trị Vault Obsidian, Nhật ký 24h, `wiki_lint.py` & GitHub Pages |

## 🚀 Bắt Đầu Nhanh
- 📘 [Hướng dẫn Sơ đồ Kiến trúc & AI Agent (đầy đủ)](08-checklists-and-playbooks/system-ai-architecture-guide.md)
- 🏠 [Trang Chủ Bản Đồ Tư Duy (Home)](Home.md)
- 📚 [Thư Viện 66 Tài Liệu & 20 Sách Số Hóa](books/investment-master-library.md)
- 🌊 [Chu Kỳ Thanh Khoản (Hiệp 1–2) & Tâm Lý TTCK VN](02-macro-and-debt-cycles/crisis-liquidity-sequencing-vn.md)
- 🛡️ [Quy Trình Màn Hình Đỏ Rực](08-checklists-and-playbooks/red-screen-panic-protocol.md)

> 🔒 **Bảo mật:** Số dư tài khoản, API key, token Telegram và thư mục `portfolio/`, `journal/` **chỉ lưu cục bộ** và tự động loại trừ khỏi GitHub / GitHub Pages.
