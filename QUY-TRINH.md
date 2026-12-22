# Quy trình chạy chương trình Parroto

Bản đầy đủ từ lúc chuẩn bị đến cuối khóa, gồm cả website. Checklist 1 trang để in nằm ở [Quy-trinh-van-hanh.pdf](3-Giao-vien/Quy-trinh-van-hanh.pdf) (chưa có phần website).

```mermaid
flowchart LR
  A["Thứ Hai<br>Gửi tin nhắn tuần"] --> B["Thứ Hai đến Thứ Sáu<br>Học sinh luyện"]
  B --> C["Chủ nhật<br>Đọc hồ sơ, nhập Excel"]
  C --> D["Chủ nhật<br>Cập nhật website"]
  D --> E["Khen lớp, nhắn riêng<br>em cần giúp"]
  E --> A
```

## 1. Chuẩn bị, làm một lần

1. Chọn ngày bắt đầu. Tuần 1 luôn bắt đầu vào Thứ Hai.
2. Tạo form nộp link hồ sơ: vào [script.google.com](https://script.google.com), dán file [tao_form_parroto.gs](3-Giao-vien/tao_form_parroto.gs), sửa tên lớp ở dòng `LOP`, chạy hàm `taoFormParroto`. Lấy 3 link trong nhật ký thực thi.
3. Tải [Huong-dan-Parroto.pdf](2-Hoc-sinh/Huong-dan-Parroto.pdf) lên Google Drive, chia sẻ bằng link.
4. Chép [Bang-theo-doi-hoc-vien.xlsx](3-Giao-vien/Bang-theo-doi-hoc-vien.xlsx) vào thư mục `du-lieu-lop/`. Trong bản chép, đổi tên lớp ở sheet `Huong dan` (ô C26 đến C30) và xóa dòng ví dụ ở sheet `Nhap so lieu`.
5. Gửi tin nhắn số 0 trong [Mau-tin-nhan-16-tuan.docx](3-Giao-vien/Mau-tin-nhan-16-tuan.docx): tạo tài khoản, bật hồ sơ Công khai, nộp form.
6. Sau 2 đến 3 ngày, chép họ tên, lớp, link từ Google Sheet vào `Nhap so lieu`. Em nào đã dùng Parroto từ trước thì ghi số câu hiện có vào 2 cột Ban đầu.
7. Muốn có trang web cho lớp thì làm theo [6-Website/README.md](6-Website/README.md), mục Cài đặt.

## 2. Mỗi tuần

| Khi nào | Việc | Dùng gì |
| --- | --- | --- |
| Thứ Hai sáng | Mở thử 2 bài của tuần, gửi tin nhắn tuần | Mau-tin-nhan-16-tuan.docx |
| Thứ Tư, tùy | Nhắc ngắn: đã sang video 2 | Gõ tay |
| Chủ nhật tối | Mở hồ sơ từng em, nhập 2 số | Sheet `Nhap so lieu` |
| Chủ nhật tối | Cập nhật và đăng trang web | `cap_nhat_tuan.py` |
| Chủ nhật tối | Khen chung cả lớp, nhắn riêng em chưa đạt | Sheet `Ket qua` |

Học sinh làm theo lịch này:

| Thứ Hai | Thứ Ba | Thứ Tư | Thứ Năm | Thứ Sáu |
| --- | --- | --- | --- | --- |
| Dictation bài A | Shadowing bài A | Dictation bài B | Shadowing bài B | Ôn và làm bù |

### Đọc hồ sơ

1. Mở link hồ sơ, không cần đăng nhập. Chờ vài giây cho trang tải xong.
2. Tab **NGHE CHÉP**, dòng **Tổng số câu**: nhập vào cột Dictation của tuần.
3. Bấm tab **NHẠI THEO**, dòng **Tổng số câu**: nhập vào cột Shadowing.

Nhập đúng số tích lũy trên hồ sơ, không tự trừ. Link chỉ có `parroto.app/vi/profile` là link sai, nhắc em bấm Chia sẻ để lấy lại.

### Cách tính

Số câu làm thêm trong tuần = số trên hồ sơ tuần này trừ số đã ghi trước đó (tuần đầu thì trừ cột Ban đầu).

Mục tiêu tuần = số câu của 2 bài tuần đó. Từ tuần 13, Shadowing chỉ cần 10 câu mỗi tuần. Mỗi tuần tính riêng, nên em vào trễ hay lỡ một tuần vẫn đạt được tuần sau.

| Kết quả | Nghĩa là | Nên làm |
| --- | --- | --- |
| Đạt | Đủ cả hai | Khen chung |
| Thiếu Shadowing | Đủ Dictation, thiếu Shadowing | Nhắn riêng, gợi ý tai nghe có micro |
| Thiếu Dictation | Đủ Shadowing, thiếu Dictation | Nhắc nghe chép trước, nói sau |
| Chưa đạt | Thiếu cả hai | Hỏi riêng xem vướng ở đâu, không giao thêm |

Em chưa đạt 2 tuần liền: cho làm 1 video mỗi tuần trong 2 tuần, rồi quay lại 2 video.

### Mục tiêu từng tuần

| Tuần | Dictation | Shadowing | Tuần | Dictation | Shadowing |
| --- | --- | --- | --- | --- | --- |
| 1 | 26 | 26 | 9 | 41 | 41 |
| 2 | 23 | 23 | 10 | 40 | 40 |
| 3 | 47 | 47 | 11 | 59 | 59 |
| 4 | 55 | 55 | 12 | 40 | 40 |
| 5 | 47 | 47 | 13 | 117 | 10 |
| 6 | 85 | 85 | 14 | 101 | 10 |
| 7 | 60 | 60 | 15 | 132 | 10 |
| 8 | 55 | 55 | 16 | 125 | 10 |

## 3. Kiểm tra cuối tháng

Học sinh làm lại một bài cũ ở mức khó hơn, chụp phần trăm Bản chép gửi giáo viên.

| Thứ Sáu tuần | Làm lại bài | Mức |
| --- | --- | --- |
| 4 | Do You Like Pizza? | Hard, 1x |
| 8 | Valentine's Day Story | Hard |
| 12 | A Fun Way to Introduce Ourselves | Hard |
| 16 | Cam 17 Test 4 Part 1 | Hard, so với tuần 13 |

Nếu dưới một nửa lớp đạt 2 tuần liền, giữ nguyên mức khó thêm 1 tuần.

## 4. Khi phải đổi bài

1. Chọn bài cùng cấp, dài gần bằng, không có nhãn PRO. Đếm số câu ở cột Bản chép.
2. Sửa tên và số câu ở sheet `Moc tuan` trong bảng theo dõi đang dùng.
3. Sửa bài trong [lessons.py](5-Ma-nguon/scripts/lessons.py).
4. Chạy `python3 tao_lo_trinh.py` trong `6-Website` để trang web dùng bài mới.
5. Muốn tạo lại Word, Excel và hướng dẫn AI thì xem [5-Ma-nguon/README.md](5-Ma-nguon/README.md).

## 5. Cuối khóa

Xem cột Số tuần đạt ở sheet `Ket qua`, khen em đạt từ 12 tuần trở lên. So phần trăm Cam 17 Test 4 Part 1 giữa tuần 13 và tuần 16. Sau đó gỡ trang web của lớp nếu không cần nữa.
