# Hướng Dẫn Xuất Bản `https://gadoi.github.io/invest-book/` Có Màn Hình Đăng Nhập AES-256

## 1. Xuất bản lên GitHub Pages (3 phút — giống hệt `boisaiskill`)
1. Tạo repository mới trên GitHub: **`https://github.com/gadoi/invest-book`**.
2. Vào **Settings → Secrets and variables → Actions → New repository secret**:
   - Name: **`INVEST_BOOK_PASSWORD`**
   - Secret: Nhập **mật khẩu đăng nhập riêng của bạn** (mật khẩu này sẽ dùng để mở khóa trang web `https://gadoi.github.io/invest-book/`).
3. Chạy lệnh đẩy mã nguồn từ máy của bạn:
   ```powershell
   cd "C:\Users\gd\.gemini\antigravity\scratch\invest-book"
   git init -b main
   git add .
   git commit -m "feat: invest-book second brain + 20 digitized books + MkDocs AES-256"
   git remote add origin https://github.com/gadoi/invest-book.git
   git push -u origin main
   ```
4. Sau ~1 phút khi GitHub Actions chạy xanh, vào **Settings → Pages → Build and deployment**: chọn Branch **`gh-pages`** (`/ (root)`) → Save.
5. Truy cập **`https://gadoi.github.io/invest-book/`** → nhập mật khẩu `INVEST_BOOK_PASSWORD` bạn vừa đặt!

## 2. Gắn Domain Riêng (Tùy chọn)
- Tạo file `CNAME` chứa tên miền của bạn (VD: `invest.tenmiencuaban.com`) và trỏ bản ghi DNS `CNAME` về `gadoi.github.io`.

## 3. Lưu ý Bảo mật
- Thư mục `portfolio/` và `journal/` đã được đưa vào `.gitignore` và `exclude_docs` nên **số dư tiền thật 15 mã của bạn không bao giờ bị đẩy lên GitHub**.
- Nếu sau này bạn muốn **repo GitHub là Private hoàn toàn** và đăng nhập bằng **Email OTP / Google** ở tầng Edge: chỉ cần nối repo Private đó sang **Cloudflare Pages** (lệnh build: `pip install -r requirements-docs.txt && mkdocs build -d _site`) và bật **Cloudflare Zero Trust Access** (miễn phí tới 50 tài khoản).
