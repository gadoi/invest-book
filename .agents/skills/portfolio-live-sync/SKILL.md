---
name: portfolio-live-sync
description: Đồng bộ dữ liệu Real-Time 15 mã, Tiền mặt NAV, Kinh tế lượng (Beta, Alpha, EWMA, VaR 95%, Regime, Stress-Test) và Buffett Gate từ server http://10.7.0.19:8686 vào invest-book.
---
# Skill: Đồng Bộ Danh Mục Live (`portfolio-live-sync`)

1. Chạy lệnh: `python -B scripts/sync_live_from_server.py` tại thư mục gốc `invest-book`.
2. Script sẽ gọi `GET http://10.7.0.19:8686/api/v17/my_portfolio` và `GET http://10.7.0.19:8686/api/v18/econometric_risk`.
3. Tự động cập nhật:
   - `portfolio/00-portfolio-dashboard.md`
   - `portfolio/holdings/<TICKER>.md` (toàn bộ các mã đang nắm giữ)
   - `journal/YYYY-MM-DD.md` (chỉ tạo nếu chưa có hôm nay, hoặc cập nhật khối số liệu đầu ngày mà giữ nguyên ghi chú tay)
4. **Quy tắc bất biến:** Chỉ tạo file mẫu trong `portfolio/theses/<TICKER>_Thesis.md` nếu chưa tồn tại — **TUYỆT ĐỐI KHÔNG ghi đè** phiếu luận điểm Buffett & Kill Switch mà người dùng đã viết tay!
