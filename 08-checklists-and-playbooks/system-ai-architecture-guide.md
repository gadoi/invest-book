---
title: Sơ Đồ Kiến Trúc Tổng Thể, Luồng 3 AI Agent & Chấm Điểm Rattle (v20.0)
tags:
  - architecture
  - drawio
  - multi-agent
  - rattle-contracts
  - mcp
updated: 2026-12-21
---

# 🌐 Kiến Trúc Hệ Thống AI Đầu Tư Thực Chiến (`v20.0`)

> **📂 File Draw.io gốc (3 trang đầy đủ):** [`assets/vn-stock-ai-architecture-v20.drawio`](../assets/vn-stock-ai-architecture-v20.drawio) — mở trực tiếp bằng **Draw.io Desktop**, **VS Code** hoặc [app.diagrams.net](https://app.diagrams.net).

---

## 1️⃣ Tổng Thể Hệ Thống (4 Tầng Kết Nối)

```mermaid
flowchart LR
    subgraph L1["📡 1. Nguồn Dữ Liệu Live"]
        D1["📈 DNSE Entrade<br/>Giá • OHLCV • RSI"]
        D2["📊 Vietcap IQ<br/>BCTC Quý • F-Score"]
        D3["🌍 Yahoo Global<br/>Brent • Vàng • DXY • US10Y"]
        D4["📸 TCInvest OCR<br/>Ctrl+V • 0% Mật khẩu"]
    end
    subgraph L2["🧠 2. Máy Chủ Nội Bộ"]
        S1["🧮 Lõi BCTC & Định Lượng"]
        S2["🌊 Radar Hiệp 1 ↔ 2"]
        S3["🛡️ Mini-SOAR Tracker"]
        S4["🏆 3-Agent Critic (Rattle)"]
        S5["🔥 Ollama GPU (xả 30s)"]
    end
    subgraph L3["🧰 3. MCP & Tri Thức"]
        M1["🔌 mcp-vn-stock (10 tools)"]
        M2["📚 4 Skills + Invest-Book"]
    end
    subgraph L4["📱 4. Giao Diện"]
        U1["💻 Web Tab 10 & 8"]
        U2["📱 Telegram Hermes Bot"]
        U3["🤖 Antigravity AI"]
    end
    L1 --> L2
    L2 --> L3
    L2 --> U1
    S4 --> U2
    M1 --> U3
```

---

## 2️⃣ Luồng 3 AI Agent Liên Kết & Hermes Chatbot 2 Tầng

```mermaid
flowchart LR
    IN["📡 Dữ liệu Live"] --> A1["🔍 Agent 1<br/>Diff & Anomaly"]
    A1 --> A2["🧭 Agent 2<br/>Dual-Path (🅰️ / 🅱️)"]
    A2 --> A3["🏆 Agent 3<br/>Critic Judge (6 HĐ)"]
    A3 -->|"✅ ≥ 80đ"| OUT["📱 Telegram + Tab 10<br/>[ACK] [24h] [Đóng]"]
    A3 -.->|"❌ Lặp / Chưa đạt"| A2
```

### 💬 Nhánh Hội Thoại Tự Nhiên (Hermes Agent • Nhớ 8 Lượt)
```mermaid
flowchart LR
    U["👤 Hỏi tiếng Việt"] --> R["⚡ Router + typing..."]
    R -->|"Câu ngắn"| Q["📊 Trả tức thì &lt;1s"]
    R -->|"Đa ý / So sánh"| T1["☁️ Tầng 1: Custom API / Strata"]
    T1 -.->|"Hết quota / Tắt"| T2["🔥 Tầng 2: deepseek-v4-pro-9b-32k"]
    T2 --> V["🧹 keep_alive: 30s → 0 VRAM"]
```

---

## 3️⃣ Cơ Chế Chấm Điểm 6 Hợp Đồng Rattle (`0–100đ`)

| Mã HĐ | Tiêu chí kiểm chứng | Điểm | Quy tắc `requires / ensures` |
|---|---|---:|---|
| **`C1`** | ⏱️ Độ tươi Dữ liệu | **20** | `requires(giá_live && BCTC ≥ 11/12)` |
| **`C2`** | 🧮 Không ảo giác Toán học | **20** | `ensures(CP + Tiền == NAV && US10Y > 0)` |
| **`C3`** | 🛡️ Kỷ luật `0% Margin` | **20** | `ensures(tiền < 12% ⇒ khóa_mua_cũ)` |
| **`C4`** | 🔁 Chống lặp câu cũ | **15** | `ensures(hash_mới ≠ hash_trước)` |
| **`C5`** | 🚨 Cảm biến Ngày Đỏ Rực | **15** | `ensures(sập ⇒ bật_2_nhánh_A/B)` |
| **`C6`** | 🤖 Sức khỏe Bot & SOAR | **10** | `requires(AI_config && SOAR_ready)` |

**Thang phân loại:** `🟢 85–100đ Xuất sắc` • `🟡 70–84đ Đạt chuẩn` • `🔴 < 70đ Cần hiệu chỉnh`

---

## 4️⃣ Tra Cứu Nhanh 5 Lệnh Telegram & 4 Skills

| Lệnh Telegram | Tác dụng | Bộ 4 Skills + 1 MCP |
|---|---|---|
| `/homnay` | Diff-First + 2 nhánh Ngày Đỏ Rực | `vn-stock-command-center` |
| `/chamdiem` | Kiểm toán 6 Hợp đồng Rattle (`0–100đ`) | `vn-bctc-forensic-auditor` |
| `/cases` | Mini-SOAR Cases kèm 3 nút 1 chạm | `vn-macro-oil-fed-strategist` |
| `/chuky` | 3 tín hiệu Hiệp 1↔2 + FED/Brent | `invest-book-second-brain` |
| `/menu` | Bàn phím 6 nút + chat tự nhiên | **`mcp-vn-stock` (10 tools)** |
