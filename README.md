# SCVG — Repo Sileo

Repo APT dạng phẳng dành cho Sileo, có sẵn gói rootless do bạn cung cấp.

## Đưa lên GitHub Pages

1. Tạo repository GitHub công khai tên `SCVG`, nhánh `main`.
2. Giải nén ZIP, đưa **toàn bộ nội dung bên trong** vào thư mục gốc repository. Giữ cả `.github/workflows/update.yml` và `.nojekyll`. Không tải ZIP nguyên khối lên.
3. Vào **Settings → Pages → Build and deployment → Source → GitHub Actions**.
4. Vào **Actions → Update SCVG Sileo repo → Run workflow → main → Run workflow**.
5. Khi job Deploy SCVG thành công, mở URL trong Settings → Pages. Ví dụ: `https://TEN-GITHUB.github.io/SCVG/`.
6. Trên iPhone mở Sileo → Sources → dấu + → dán URL trên → Add Source. Tên nguồn lấy từ trường Label trong Release: SCVG.

Nếu upload bằng trình duyệt bỏ mất thư mục ẩn, dùng Git hoặc GitHub Desktop để đưa đầy đủ file lên. Có thể tạo `.github/workflows/update.yml` trực tiếp trên GitHub nếu cần.

## Thêm gói mới

Đưa file `.deb` vào `debs/` rồi commit/push lên nhánh main. Đặt tên file ASCII, không dấu cách. Workflow tự chạy `build_repo.py`, tạo lại `Packages`, `Packages.gz`, `Packages.bz2`, `Packages.xz`, `Release` và triển khai repo mới lên GitHub Pages. Không phải sửa Release thủ công.

Các chỉ mục mới nằm trong bản Pages đã triển khai, workflow không commit ngược vào nhánh main. Nếu muốn cập nhật các file chỉ mục trong source local, chạy `python3 build_repo.py` trên Linux/WSL có `dpkg-dev`.

## Thông tin gói hiện tại

- Tên hiển thị: TrollVNC (iOSView H.264)
- Package: com.82flex.trollvnc
- Version: 3.2-272+iosview1
- Architecture: iphoneos-arm64 (rootless)
- Depends: firmware (>= 14.0), preferenceloader

## Lưu ý

Repo chưa ký GPG; tùy phiên bản/cấu hình Sileo có thể cảnh báo hoặc từ chối repo không ký. Mã băm kiểm tra tính toàn vẹn không thay thế chữ ký xác thực. File DEB giữ nguyên; chưa cài thử hoặc kiểm tra an toàn mã bên trong. TrollVNC có chức năng điều khiển từ xa, chỉ dùng trên thiết bị bạn quản lý, bảo vệ truy cập. Khi dùng Pages công khai, gói DEB cũng được công khai; hãy bảo đảm quyền phân phối trước khi đăng.
