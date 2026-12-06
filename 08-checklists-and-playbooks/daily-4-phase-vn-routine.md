---
title: "Lộ Trình 10 Phút/Ngày & 4 Khung Giờ Telegram Phiên Việt Nam"
aliases: ["Lộ trình hàng ngày", "4 Pha Phiên VN", "Daily Routine"]
tags: [routine, telegram, automation, discipline]
pillar: "08-checklists-and-playbooks"
updated: "2026-12-06"
---

# ⏰ Lộ Trình 10 Phút/Ngày & 4 Khung Giờ Telegram Phiên Việt Nam

> **Thuộc Chương 8:** `08-checklists-and-playbooks/` | **Tự động hóa 100% từ server `http://10.7.0.19:8686`**

---

## 1. Lịch Phát Sóng Telegram Tự Động (Thứ 2 – Thứ 6)

| Khung giờ | Bản tin tự động từ Bot `@mybctcckbot` | Việc bạn cần làm (chỉ 2–3 phút) |
| :---: | :--- | :--- |
| **08:40** | 🌅 **Trước phiên (`/kehoach`)** — Regime VN-Index + 3 nhóm hành động + Hạn mức Risk Budget | Lên sẵn lệnh `LO` (nếu có mã chạm vùng mua/chặn lãi), không bị bảng điện dẫn dắt. |
| **11:35** | ☀️ **Giữa phiên (`/nhandinh`)** — Lãi/Lỗ phiên sáng + Top kéo/đè danh mục | Chỉ liếc nhanh 1 phút, không giao dịch cảm tính. |
| **14:15** | ⏰ **Trước ATC (`/kehoach`)** — Nhắc các mã đang chạm ngưỡng hành động trước ATC | Xử lý các lệnh cần chốt/cơ cấu trước khi vào 15 phút nhiễu ATC. |
| **15:10** | 🌆 **Chốt phiên (`/risk`)** — Chốt NAV cuối ngày (tự lưu Snapshot) + Beta + VaR 95% | Chạy `python -B scripts/sync_live_from_server.py` (cuối ngày hoặc cuối tuần) để đồng bộ vào Obsidian `invest-book`. |
| **Trong phiên** | ⚡ **Cảnh báo Đột biến Real-Time (`±3.5%`, Trailing Stop, Hồi cơ cấu)** | Chỉ hành động khi có cảnh báo thật (cooldown 45 phút/mã chống spam). |

## 2. Bộ Lệnh Telegram 2 Chiều Nhanh Nhất Cho Danh Mục Của Bạn
- `/danhmuccuatoi` — Hồ sơ định lượng 2 phần đầy đủ nhất (Thị trường, Kinh tế lượng, Buffett Gate, 4 nhóm hành động & 3 Kịch bản có điều kiện).
- `/risk` — Bảng kiểm toán Beta, EWMA Vol, VaR/CVaR (VNĐ), Cụm tương quan & Stress-Test.
- `/kehoach` — 3 việc cần làm hôm nay + Hạn mức mua thêm (VNĐ/CP).
- `/nhandinh` — Nhận định VN-Index & tác động lên 15 mã của bạn.
- `/explain <THUẬT NGỮ>` — Tra cứu nhanh 12 chuyên đề Học viện CK (`VAR`, `BETA`, `MOAT`, `BUFFETT`, `OBSIDIAN`...).

---

## Liên Kết Chéo
- [Checklist 10 điểm Trước khi Mua](pre-buy-investment-checklist.md)
- [Quy trình Ứng phó khi Màn hình Đỏ rực](red-screen-panic-protocol.md)
- [Trang chủ Dashboard](../Home.md)
