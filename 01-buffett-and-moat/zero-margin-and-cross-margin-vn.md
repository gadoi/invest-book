---
title: "Luật Zero-Margin & Cơ chế Call Margin Chéo trên TTCK Việt Nam"
aliases: ["Zero Margin", "Call Margin Chéo", "Đòn bẩy tài chính"]
tags: [zero-margin, risk-management, buffett, vn-market]
pillar: "01-buffett-and-moat"
updated: "2026-12-06"
---

# 🚫 Luật Zero-Margin & Cơ Chế Call Margin Chéo Trên TTCK Việt Nam

> **Thuộc Chương 1:** `01-buffett-and-moat/` | **Nguyên lý Buffett:** *"Bên cho vay không chờ bạn đúng đâu. Bạn bị buộc phải bán ra đúng lúc giá chạm đáy."*

---

## 1. Tại Sao Tiền Vay (Margin) Phá Hủy Mọi Lợi Thế Dài Hạn?

Khi bạn mua cổ phiếu bằng **100% tiền thật**, thời gian là đồng minh của bạn: giá có thể giảm `-30%` rồi 18 tháng sau vượt đỉnh mới nếu doanh nghiệp khỏe. Nhưng khi bạn dùng **Margin**, thời gian trở thành kẻ thù vì 2 lý do toán học:
1. **Bất đối xứng sụt giảm:** Dùng Margin tỷ lệ 1:1, cổ phiếu chỉ cần giảm `-35%` là vốn chủ của bạn bay `-70%` và chạm ngưỡng bị công ty chứng khoán bán giải chấp (Force Sell).
2. **Hiệu ứng Call Margin Chéo (Cross-Margin Liquidation) đặc thù ở Việt Nam:** Khi thị trường rơi mạnh và các mã đầu cơ/BĐS nằm sàn trắng bên mua (không bán được), hệ thống quản trị rủi ro tự động của CTCK sẽ **bán thẳng các mã tốt thanh khoản cao trong cùng tài khoản** (như `FPT, HPG, CTG, TCB, MBB`) để thu hồi nợ!

```mermaid
flowchart LR
    A["VN-Index giảm sốc -4% đến -7%"] --> B["Mã đầu cơ / nợ cao<br/>nằm sàn mất thanh khoản"]
    B --> C["CTCK kích hoạt<br/>CALL MARGIN CHÉO"]
    C --> D["Bán tháo cưỡng bức các mã<br/>đầu ngành thanh khoản cao"]
    D --> E["Người dùng Margin:<br/>Bị đá văng đúng đáy"]
    D --> F["Người cầm 100% Tiền thật + Cash:<br/>Sống sót & mua tài sản giá rẻ"]
```

---

## 2. Kiểm Tra Sống Sót Drawdown (Drawdown Survival Test)

Trong báo cáo `/danhmuccuatoi` và [Dashboard Danh mục](../portfolio/00-portfolio-dashboard.md), hệ thống luôn tính chỉ số **Zero-Margin Survival**:
- **Kịch bản `-30%`:** Giá trị cổ phiếu × `0.70` + Tiền mặt sẵn có (`Cash Reserve`).
- **Kịch bản `-50%` (kiểu 2009 / 2022):** Giá trị cổ phiếu × `0.50` + Tiền mặt sẵn có.
- **Quy tắc sống còn:** Với 100% tiền thật (`Margin = 0`), bạn **không bao giờ mất quyền tự quyết tài sản**, và lớp đệm `Cash Reserve` (35–45% trong chế độ `RISK-OFF`) cho phép bạn mua chính những cổ phiếu Hạng A+ bị người khác bán giải chấp.

---

## 3. Liên Kết Chéo
- [Buffett Business Integrity Gate](buffett-business-integrity-gate.md)
- [Tính phản hồi Soros (Reflexivity)](../02-macro-and-debt-cycles/soros-reflexivity-and-kindleberger.md)
- [Market Regime Switching & Tỷ lệ Tiền mặt](../04-econometrics-and-active-risk/regime-risk-parity-kelly-sizing.md)
