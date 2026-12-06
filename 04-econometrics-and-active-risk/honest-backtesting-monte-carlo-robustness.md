---
title: "Kiểm Định Trung Thực (Honest Backtesting): Out-of-Sample, Monte Carlo & Chống Overfitting"
aliases: ["Honest Backtesting", "Monte Carlo Bootstrap", "Out-of-Sample", "Profit Factor", "Expectancy"]
tags: [econometrics, backtesting, monte-carlo, robustness, anti-overfitting]
pillar: "04-econometrics-and-active-risk"
updated: "2026-12-06"
---

# 🧪 Kiểm Định Trung Thực (Honest Backtesting): Out-of-Sample, Monte Carlo & Chống Overfitting

> **Thuộc Chương 4:** `04-econometrics-and-active-risk/` | **Chắt lọc từ:** Chuẩn kiểm định bền vững (*Robustness Testing*) & tích hợp trực tiếp vào Phòng Lab Kinh tế lượng Tab 10 (`http://10.7.0.19:8686`, `v18.3`)

---

## 1. Vì Sao 90% Kết Quả Backtest Trên Mạng Là Ảo Giác (Overfitting)?

Khi ai đó thử 500 tổ hợp tham số `RSI / MACD / MA` trên dữ liệu quá khứ và khoe bộ tham số lãi `+300%`, đó gần như chắc chắn là **Overfitting (Khớp nhiễu quá khứ)** — mô hình chỉ học thuộc lòng các đợt sóng cũ và sẽ thua lỗ ngay khi chạy tiền thật.

Để kiểm định trung thực một chiến lược hoặc cấu trúc danh mục, bắt buộc phải vượt qua **3 bài kiểm tra bền vững (Robustness Tests)**:

```mermaid
flowchart LR
    T1["1. Tách Mẫu 70/30<br/>In-Sample (70%) vs.<br/>Out-of-Sample (30%)"] --> T2["2. Ổn Định Theo Kỳ Con<br/>(Rolling Sub-Periods)<br/>Thắng >= 4/6 giai đoạn"]
    T2 --> T3["3. Monte Carlo Bootstrap<br/>Xáo trộn 1,000 kịch bản<br/>Đo Max DD 95% & Xấu 5%"]
    T3 --> V["✅ Chiến Lược / Danh Mục<br/>Đạt Chuẩn Thực Chiến"]
```

---

## 2. 4 Thước Đo Cốt Lõi Của Kiểm Định Trung Thực

1. **Out-of-Sample Split (`70% / 30%`):** Chỉ được thiết kế quy tắc trên `70%` dữ liệu đầu và **chấm điểm trên `30%` dữ liệu chưa từng thấy**. Nếu hiệu suất trên phần Out-of-Sample sụp đổ → loại bỏ ngay.
2. **Monte Carlo Bootstrap (1,000 kịch bản):** Lấy chuỗi lợi suất hàng ngày thực tế của danh mục 15 mã, xáo trộn ngẫu nhiên có hoàn lại `1,000` lần cho chân trời `60 phiên (~1 Quý)` để đo:
   - **Trung vị (50th percentile):** Kết quả kỳ vọng trung tâm.
   - **Phân vị xấu 5% (5th percentile — Bad Case):** Mức lỗ có thể gặp trong 5% kịch bản xui rủi.
   - **Max Drawdown 95% (`dd95`):** Cú sụt giảm từ đỉnh xuống đáy nặng nhất ở ngưỡng 95% — dùng trực tiếp để kiểm tra ngưỡng chịu đựng thần kinh!
3. **Rolling Sub-Period Consistency (Độ ổn định theo kỳ con):** Chia dữ liệu lịch sử thành `6 kỳ con` đều nhau và đếm số kỳ danh mục vượt trội `VNINDEX`. Danh mục tốt phải ổn định qua nhiều bối cảnh thị trường, không chỉ ăn may đúng 1 sóng.
4. **Profit Factor & Expectancy (Kỳ vọng toán học):**
   $$\text{Profit Factor} = \frac{\sum \text{Lãi các lệnh thắng}}{\sum |\text{Lỗ các lệnh thua}|} > 1.5 \qquad \text{Expectancy} = (P_{\text{win}} \times \bar{W}) - (P_{\text{loss}} \times |\bar{L}|) > 0$$

---

## 3. Ma Trận Hợp Lưu 4 Trạng Thái (`Cơ Bản × Xu Hướng Giá`)

Để kết hợp mượt mà giữa **Đầu tư Giá trị Buffett** và **Xu hướng kỹ thuật MA20**, hệ thống Tab 10 phân loại mọi cổ phiếu thành 4 ô rõ ràng:

| Buffett Gate (Cơ bản) | Giá ≥ MA20 (Xu hướng Tăng) | Giá < MA20 (Xu hướng Giảm/Điều chỉnh) |
| :--- | :--- | :--- |
| **🛡️ DN KHỎE** | **✅ Đồng thuận Tăng:** Nắm giữ / Gia tăng đúng nhịp | **⏳ Chiết khấu chờ nền:** Không bán tháo — chia nhịp tích sản kiên nhẫn |
| **🚨 DN YẾU / PHA LOÃNG** | **⚠️ Bẫy hồi kỹ thuật:** Giá tăng nhưng nền tảng yếu → **Cơ hội CƠ CẤU!** | **🚫 Xấu cả 2 chiều:** Cấm bắt đáy, tuân thủ cắt lỗ ATR |

---

## 4. Liên Kết Chéo
- [Hồi quy OLS CAPM & Biến động EWMA](capm-beta-alpha-and-ewma-vol.md)
- [Ma trận Tương quan & VaR / CVaR](correlation-clusters-and-var-cvar.md)
- [Buffett Business Integrity Gate](../01-buffett-and-moat/buffett-business-integrity-gate.md)
- [Taleb — Đuôi béo & Nhiễu vs. Tín hiệu](../05-behavioral-finance-and-neuroscience/taleb-fat-tails-and-randomness.md)
