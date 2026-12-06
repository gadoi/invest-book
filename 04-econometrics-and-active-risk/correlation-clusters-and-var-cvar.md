---
title: "Ma trận Tương quan, Cụm Rủi ro Ngành & VaR / CVaR bằng VNĐ"
aliases: ["VaR 95%", "CVaR", "Expected Shortfall", "Correlation Matrix", "Effective N"]
tags: [econometrics, var, cvar, correlation, cluster-risk]
pillar: "04-econometrics-and-active-risk"
updated: "2026-12-06"
---

# 🔗 Ma Trận Tương Quan, Bẫy Đa Dạng Hóa Ảo & VaR / CVaR Bằng VNĐ

> **Thuộc Chương 4:** `04-econometrics-and-active-risk/` | **Đo trực tiếp trên 15 mã của tôi:** Phòng Lab Tab 10 & lệnh `/risk`

---

## 1. Bẫy Đa Dạng Hóa Ảo (Illusion of Diversification)

Cầm 15 mã cổ phiếu **không có nghĩa là bạn có 15 nguồn rủi ro độc lập**. Khi tính ma trận tương quan thực nghiệm ($\rho_{ij}$) và **Đóng góp Rủi ro biên (Risk Contribution)** từ phương sai danh mục $\sigma_p^2 = \mathbf{w}^T \Sigma \mathbf{w}$:
- **Số mã hiệu dụng ($N_{\text{eff}} = 1 / \sum w_i^2$):** Danh mục 15 mã của bạn thực tế chỉ tương đương **`~10.7` mã đều nhau**.
- **Cụm đồng pha cao thực tế trên danh mục của bạn:**
  - **Cụm Dầu khí (`BSR - PVS`, $\rho \approx 0.75$):** Chỉ chiếm `~17% NAV` nhưng gánh tới **`~25.8%` tổng rủi ro danh mục** vì biến động cao và chạy cùng chiều!
  - **Cụm Ngân hàng (`ACB, CTG, MBB, SHB, TCB`, `CTG-MBB` $\rho \approx 0.71$):** Chiếm `~32.5% NAV` và gánh `~32%` rủi ro.

## 2. VaR 95% & CVaR (Expected Shortfall) Quy Ra VNĐ Thật

| Chỉ số | Ý nghĩa thực chiến bằng tiền VNĐ | Ngưỡng tâm lý an toàn |
| :--- | :--- | :--- |
| **VaR 95% (1 phiên)** | Trong 95% phiên bình thường, mức lỗ 1 ngày không vượt quá con số này (`1.645 × σ_p × NAV`) | Nên giữ **`≤ 2.5% NAV`** để không hoảng loạn |
| **CVaR 95% (Rủi ro đuôi)** | Mức lỗ trung bình nếu rơi vào **5% phiên xấu cực đoan** (`2.063 × σ_p × NAV` — phòng [Đuôi béo Taleb](../05-behavioral-finance-and-neuroscience/taleb-fat-tails-and-randomness.md)) | Luôn dùng CVaR kiểm tra sức chịu đựng thần kinh |
| **Stress-Test `-3% / -5% / -10%`** | Thiệt hại dự kiến từng mã bằng `Beta × Shock` khi VN-Index sập mạnh | Xem ngay trên [Dashboard Danh mục](../portfolio/00-portfolio-dashboard.md) |

---

## 3. Liên Kết Chéo
- [Hồi quy OLS CAPM & EWMA Vol](capm-beta-alpha-and-ewma-vol.md)
- [Market Regime, Risk-Parity & 0.25x Kelly](regime-risk-parity-kelly-sizing.md)
- [Taleb — Đuôi béo (Fat Tails)](../05-behavioral-finance-and-neuroscience/taleb-fat-tails-and-randomness.md)
