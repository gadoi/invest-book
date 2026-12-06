---
title: "Market Regime Switching, Inverse-Vol Risk Parity & 0.25x Kelly"
aliases: ["Market Regime", "Risk Parity", "Fractional Kelly", "Risk Budget 1.5%"]
tags: [active-risk, regime-switching, risk-parity, kelly, position-sizing]
pillar: "04-econometrics-and-active-risk"
updated: "2026-12-06"
---

# 🛡️ Quản Lý Rủi Ro Chủ Động: Regime Switching, Risk Parity & 0.25x Kelly

> **Thuộc Chương 4:** `04-econometrics-and-active-risk/` | **Triết lý:** Kiểm soát khoản lỗ tối đa **TRƯỚC KHI BẤM NÚT MUA**, không đợi lỗ `-25%` mới cuống cuồng xử lý.

---

## 1. Chuyển Chế Độ Thị Trường (Market Regime Switching)

Hệ thống tự động đo trạng thái `VNINDEX` so với `MA20`, `MA50` và `EWMA Volatility` để chuyển đổi 3 thế trận:

| Chế độ (Regime) | Điều kiện định lượng | Khuyến nghị CP / Tiền | Hệ số siết ATR Stop |
| :--- | :--- | :---: | :---: |
| **🟢 RISK-ON** | `VNI >= MA20 >= MA50` và `EWMA Vol < 24%` | `85% CP / 15% Tiền` | `1.00x` (nới rộng để gồng lãi) |
| **🟡 SIDEWAY** | Phân hóa quanh `MA20/MA50` | `72% CP / 28% Tiền` | `0.95x` (mua hỗ trợ S1, bán R1) |
| **🔴 RISK-OFF** | `VNI < MA50` hoặc `EWMA Vol >= 28%` | `55% CP / 45% Tiền` | `0.85x` (siết chặt bảo vệ vốn) |

---

## 2. 3 Lớp Khóa Kích Thước Vị Thế (Position Sizing)

1. **Inverse-Volatility + BCTC Quality Risk Parity (Cảm hứng Ray Dalio):** Mã biến động thấp + điểm BCTC/10N cao được cầm tỷ trọng lớn hơn; mã biến động mạnh hoặc rủi ro pha loãng bị tự động thu gọn tỷ trọng đề xuất.
2. **Ngân sách Rủi ro (`Risk Budget ≤ 1.5% NAV / lệnh`):**
   $$\text{Giá trị vị thế tối đa} = \frac{1.5\% \times \text{NAV}}{\text{Khoảng cách tới ATR Stop (\%)}}$$
   *Ví dụ:* Trên danh mục `~136 triệu`, rủi ro tối đa 1 lệnh là `~2.04 triệu đ`. Nếu khoảng cách tới ATR Stop là `8%`, vị thế tối đa an toàn là `2.04tr / 8% ≈ 25.5 triệu đ`.
3. **Fractional Kelly (`0.25x Kelly`) + Trần cứng `18% NAV/mã`:** Dùng 1/4 Kelly để tăng trưởng lãi kép bền vững mà loại bỏ hoàn toàn nguy cơ cháy tài khoản do ước lượng sai xác suất.

---

## 3. Liên Kết Chéo
- [Con lắc Tâm lý Howard Marks](../02-macro-and-debt-cycles/howard-marks-cycle-and-pendulum.md)
- [Checklist 10 điểm Trước khi Mua](../08-checklists-and-playbooks/pre-buy-investment-checklist.md)
- [Dashboard Danh mục 15 mã](../portfolio/00-portfolio-dashboard.md)
