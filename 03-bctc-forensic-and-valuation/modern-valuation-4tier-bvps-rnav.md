---
title: "Hiện đại hóa Graham: Định giá 4 Tầng BVPS Sạch → RNAV"
aliases: ["Định giá 4 tầng", "BVPS sạch", "RNAV", "Margin of Safety"]
tags: [valuation, bvps, rnav, graham, margin-of-safety]
pillar: "03-bctc-forensic-and-valuation"
updated: "2026-12-06"
---

# 💎 Hiện Đại Hóa Benjamin Graham: Định Giá 4 Tầng BVPS Sạch → RNAV

> **Thuộc Chương 3:** `03-bctc-forensic-and-valuation/` | **Nguồn gốc:** *Nhà đầu tư thông minh (Benjamin Graham)* được nâng cấp cho cấu trúc doanh nghiệp hiện đại 2026 → Xem [Những thứ KHÔNG bê nguyên 2026](../06-critical-thinking-and-anti-fallacies/what-not-to-copy-in-2026.md)

---

## 1. Giữ Nguyên 2 Di Sản Bất Biến — Bỏ Bộ Lọc Cứng 1949

Tiêu chuẩn `P/B < 1.5` của Graham năm 1949 không còn phù hợp với doanh nghiệp công nghệ/dịch vụ hiện đại có ROE 22–28% như `FPT`. Thay vào đó, hệ thống `10.7.0.19:8686` giữ nguyên **Mr. Market** và **Margin of Safety (Biên an toàn)** thông qua **Mô hình Định giá 4 Tầng**:

```mermaid
flowchart TB
    T1["Tầng 1: Tiền mặt ròng & Tài sản thanh khoản<br/>(Sàn bảo vệ cứng tuyệt đối)"] --> T2["Tầng 2: BVPS Sạch<br/>(Loại bỏ lợi thế thương mại & tài sản ảo)"]
    T2 --> T3["Tầng 3: Định giá Thận trọng / Cơ sở<br/>(P/E & P/B chuẩn ngành + Chiết khấu chu kỳ)"]
    T3 --> T4["Tầng 4: RNAV (Giá trị Tài sản Ròng Tái định giá)<br/>(Mục tiêu dài hạn & Trần chống mua đuổi)"]
```

## 2. Quy Tắc Thực Chiến Với RNAV Trong Tab 10
- **Vùng Gia tăng Đẹp:** Thị giá chiết khấu sâu so với RNAV (`Upside RNAV >= +22%`) kết hợp `Bias MA5 <= +2.5%` (không mua đuổi khi giá đã chạy xa nền).
- **Vùng Chốt lời từng phần / Nâng Chặn lãi:** Khi thị giá tiến sát vùng `90–100% RNAV` (`Upside <= +10%`) hoặc quá mua ngắn hạn (`RSI >= 70`, `Bias MA5 > +4.5%`).

---

## 3. Liên Kết Chéo
- [Kiểm toán BCTC 35 Quy tắc](forensic-35-rules-and-parent-con.md)
- [Kinh tế lượng & Quản lý rủi ro chủ động](../04-econometrics-and-active-risk/regime-risk-parity-kelly-sizing.md)
- [Thư viện Sách Gốc](../books/investment-master-library.md)
