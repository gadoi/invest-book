---
title: "Hồi quy OLS CAPM (Beta, Jensen's Alpha, R²) & Biến động EWMA"
aliases: ["CAPM Beta", "Jensen's Alpha", "EWMA Volatility", "GARCH", "OLS"]
tags: [econometrics, beta, alpha, ewma, garch, quant]
pillar: "04-econometrics-and-active-risk"
updated: "2026-12-06"
---

# 📐 Hồi Quy OLS CAPM ($\beta, \alpha, R^2$) & Biến Động EWMA ($\lambda = 0.94$)

> **Thuộc Chương 4:** `04-econometrics-and-active-risk/` | **Chạy trực tiếp trên hệ thống:** Module `econometric_risk_engine.py` (`GET /api/v18/econometric_risk`, Telegram `/risk`)

---

## 1. Kinh Tế Lượng Thực Chiến Dùng Để Làm Gì (Và KHÔNG Làm Gì)?

Các quỹ định lượng chuyên nghiệp **KHÔNG dùng kinh tế lượng (ARIMA/LSTM) để đoán giá ngày mai tăng hay giảm** (vì chuỗi giá ngắn hạn là nhiễu ngẫu nhiên cao). Sức mạnh thực sự của Kinh tế lượng là **đo lường chính xác cấu trúc rủi ro của danh mục bằng số liệu thật**:

### Mô hình Hồi quy OLS CAPM trên 120 phiên OHLCV:
$$R_{i,t} = \alpha_i + \beta_i R_{\text{VNINDEX},t} + \varepsilon_{i,t}$$

- **Beta ($\beta_i$):** Độ nhạy của cổ phiếu theo `VNINDEX`. Beta toàn danh mục $\beta_p = \sum w_i \beta_i$. Nếu $\beta_p = 0.73$, khi VN-Index rơi `-5%`, danh mục dự kiến chỉ chịu tác động khoảng `-3.6%`.
- **Jensen's Alpha ($\alpha_i$, quy năm %):** Lợi nhuận vượt trội thực sự *sau khi đã trừ đi phần chạy theo thị trường*. Alpha dương kéo dài là mã dẫn dắt thật; Alpha âm sâu kéo dài là bẫy giá trị.
- **Hệ số xác định ($R^2$):** Bao nhiêu % biến động của cổ phiếu do thị trường chung chi phối.

---

## 2. Biến Động Thích Nghi EWMA (RiskMetrics $\lambda = 0.94$ — Họ GARCH)

Thị trường tài chính có hiện tượng **Co cụm biến động (Volatility Clustering)**: phiên yên bình đi liền nhau, phiên bão tố nối tiếp nhau. Công thức EWMA đặt trọng số cao hơn cho các phiên gần nhất:
$$\sigma_t^2 = \lambda \sigma_{t-1}^2 + (1 - \lambda) r_{t-1}^2 \quad (\lambda = 0.94)$$

| Mức EWMA Volatility quy năm | Phân loại rủi ro | Hành động phân bổ tỷ trọng |
| :--- | :--- | :--- |
| **`< 25%/năm`** | Biến động thấp / Phòng thủ | Có thể nắm giữ tỷ trọng lõi cao (`10–15% NAV`) nếu BCTC Hạng A+ |
| **`25% – 40%/năm`** | Biến động trung bình (Bank / Thép / Dầu) | Giữ tỷ trọng vừa phải, giải ngân chia nhịp |
| **`> 45%/năm`** | Biến động rất cao (dễ giật sàn) | Bắt buộc thu gọn tỷ trọng theo [Inverse-Vol Risk Parity](regime-risk-parity-kelly-sizing.md) |

---

## 3. Liên Kết Chéo
- [Ma trận Tương quan, Cụm Rủi ro & VaR / CVaR](correlation-clusters-and-var-cvar.md)
- [Market Regime, Risk-Parity & 0.25x Kelly](regime-risk-parity-kelly-sizing.md)
- [Dashboard Danh mục 15 mã (Beta & EWMA Live)](../portfolio/00-portfolio-dashboard.md)
