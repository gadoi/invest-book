---
title: Sơ Đồ Kiến Trúc Tổng Thể, Luồng 3 AI Agent & Chấm Điểm 6 Tiêu Chí (v20.0)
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

![Tổng thể hệ thống chứng khoán AI v20.0](../assets/diagram-1-tong-the-v20.png)

---

## 2️⃣ Luồng 3 AI Agent Liên Kết & Hermes Chatbot 2 Tầng

![Luồng liên kết 3 AI Agent & Hermes Chatbot 2 tầng](../assets/diagram-2-luong-3-ai-agent-v20.png)

---

## 3️⃣ Cơ Chế Chấm Điểm 6 Tiêu Chí Kiểm Chứng (`0–100đ`)

![Cơ chế chấm điểm 6 Tiêu chí kiểm chứng](../assets/diagram-3-cham-diem-rattle-v20.png)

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
| `/chamdiem` | Chấm điểm 6 Tiêu chí kiểm chứng (`0–100đ`) | `vn-bctc-forensic-auditor` |
| `/cases` | Mini-SOAR Cases kèm 3 nút 1 chạm | `vn-macro-oil-fed-strategist` |
| `/chuky` | 3 tín hiệu Hiệp 1↔2 + FED/Brent | `invest-book-second-brain` |
| `/menu` | Bàn phím 6 nút + chat tự nhiên | **`mcp-vn-stock` (10 tools)** |
