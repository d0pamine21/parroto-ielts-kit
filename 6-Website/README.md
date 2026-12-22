# Trang web theo dõi Parroto

Một trang tĩnh cho mỗi lớp. Học sinh chọn tên để xem số câu làm thêm mỗi tuần so với mục tiêu, mở nhanh 2 bài của tuần, và xem bảng của cả lớp. Trang là một file `index.html`, không cần máy chủ hay cơ sở dữ liệu.

Xem thử: tải repo về rồi mở [trang-mau/index.html](trang-mau/index.html) bằng trình duyệt. Tên và số liệu trong trang mẫu là bịa.

## Các file

| File | Việc |
| --- | --- |
| `cau-hinh.json` | Tên lớp, tên giáo viên, ngày bắt đầu |
| `cap_nhat_tuan.py` | Lệnh chạy mỗi tuần: đọc Excel, tính kết quả, dựng trang |
| `build_static.py` | Mẫu giao diện và phần dựng trang, `cap_nhat_tuan.py` tự gọi |
| `lo-trinh.csv` | 32 bài, link và mục tiêu |
| `tao_lo_trinh.py` | Tạo lại `lo-trinh.csv` sau khi đổi bài |
| `tao_trang_mau.py` | Tạo lại trang mẫu, cũng là cách thử nhanh script |
| `so-lieu.mau.json` | Mẫu file số liệu khi không nhập tay vào Excel |

## Cài đặt, làm một lần

Cần Python 3.8 trở lên. Mở Terminal trong thư mục `6-Website`:

```bash
python3 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

Trên Windows, thay `.venv/bin/` bằng `.venv\Scripts\`.

Sửa `cau-hinh.json`:

```json
{
  "lop": "Lớp 1",
  "ten_trang": "Lớp 1",
  "giao_vien": "Mr An",
  "ngay_bat_dau": "09/11/2026",
  "ten_hien_thi": {}
}
```

- `lop` phải giống hệt cột Lớp trong sheet `Nhap so lieu`.
- `ngay_bat_dau` là Thứ Hai của tuần 1.
- `ten_hien_thi` để trống cũng được. Trang tự rút gọn "Trần Thị Bình" thành "T. Bình", và tự thêm chữ nếu trùng. Muốn đặt riêng thì ghi `{"Trần Thị Bình": "Bình B"}`.

## Mỗi tuần

**Cách 1, nhập tay.** Nhập số vào Excel, lưu và đóng file, rồi chạy (ví dụ tuần 2, lấy số ngày 22/11/2026):

```bash
.venv/bin/python cap_nhat_tuan.py 2 22/11/2026 ../du-lieu-lop/Bang-theo-doi-hoc-vien.xlsx
```

**Cách 2, dùng file số liệu.** Tạo `so-lieu.json` theo mẫu `so-lieu.mau.json`, với tên đầy đủ và 2 số tích lũy (Dictation, Shadowing). Script ghi vào Excel giúp:

```bash
.venv/bin/python cap_nhat_tuan.py 2 22/11/2026 ../du-lieu-lop/Bang-theo-doi-hoc-vien.xlsx so-lieu.json
```

Script báo số bạn đạt, bạn chưa có số và tên không khớp. Trang mới nằm ở `site/index.html`. Mở xem trước khi đăng.

Dùng cách 2 xong, mở file Excel một lần và lưu lại để các công thức tính lại.

## Đăng lên GitHub Pages

Mỗi lớp nên có một repo riêng, chỉ chứa `index.html`. Đừng đăng từ repo này.

1. Tạo repo mới trên GitHub, ví dụ `parroto-lop-1`. Tài khoản miễn phí thì repo phải để Public mới dùng được Pages.
2. Bấm **Add file**, **Upload files**, kéo `site/index.html` vào, bấm **Commit changes**.
3. Vào **Settings**, **Pages**. Chọn **Deploy from a branch**, nhánh `main`, thư mục `/ (root)`, bấm **Save**.
4. Chờ 1 đến 2 phút. Trang có địa chỉ `https://<tài-khoản>.github.io/parroto-lop-1/`.

Các tuần sau chỉ cần tải `index.html` mới lên đè.

Thêm `?ten=` và tên hiển thị vào cuối địa chỉ để gửi link riêng cho một em, ví dụ `?ten=T. Bình`.

## Riêng tư

Ai có link đều xem được trang. Thẻ `noindex` chỉ nhắc máy tìm kiếm bỏ qua, không khóa trang. Trang chỉ có tên rút gọn và số câu, không có họ tên đầy đủ hay link hồ sơ. `ket-qua.csv`, `so-lieu.json` và `site/` đã nằm trong `.gitignore`. Riêng `cau-hinh.json` thì không, nên nếu có ghi họ tên thật ở `ten_hien_thi` thì đừng đẩy file đó lên repo công khai.

## Lỗi hay gặp

| Báo lỗi | Cách xử lý |
| --- | --- |
| Không có học sinh nào thuộc lớp | `lop` trong `cau-hinh.json` khác cột Lớp trong Excel |
| Trùng tên hiển thị | Đặt tên riêng ở `ten_hien_thi` |
| `ngay_bat_dau` phải là Thứ Hai | Sửa ngày, dạng dd/mm/yyyy |
| `No module named openpyxl` | Chạy lại bước cài đặt, dùng `.venv/bin/python` |
| `PermissionError` | Đóng file Excel rồi chạy lại |
