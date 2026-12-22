# Mã nguồn bộ tài liệu Parroto

Dùng khi cần đổi bài hoặc tạo lại các file. Cần Python 3 (openpyxl) và Node.js (docx).

1. Sửa danh sách bài trong `scripts/lessons.py` (hàm `add`) và số câu trong `SO_CAU` cùng thứ tự.
2. Chạy trong thư mục `scripts`:
   - `python3 build_lich_hoc.py ../../1-Lo-trinh` tạo lại Lich-hoc-Parroto-4-thang.xlsx
   - `python3 build_theo_doi.py ../../3-Giao-vien` tạo lại Bang-theo-doi-hoc-vien.xlsx (bảng trống, mất số liệu đã nhập)
   - `python3 -c "import lessons, json; json.dump(lessons.L, open('lessons.json','w'), ensure_ascii=False)"` rồi `node build_docs.js <thư mục>` tạo lại 5 file Word
   - `python3 build_ai.py ../../4-AI ../../4-AI/du-lieu-32-bai.csv` tạo lại hướng dẫn cho AI
3. Trang web: chạy `python3 tao_lo_trinh.py` trong `6-Website` để cập nhật `lo-trinh.csv`.
4. Xuất PDF từ file Word bằng Word hoặc LibreOffice.

`build_pptx.js` tạo file slide học sinh (pptxgenjs), chạy trong thư mục `scripts`. Bản slide đang dùng đã được sửa tay sau khi tạo (chữ "giáo viên", ô hướng dẫn nộp form), nên chạy lại script sẽ ra bản cũ hơn một chút. Sửa nhỏ thì mở thẳng Huong-dan-Parroto.pptx bằng PowerPoint sẽ nhanh hơn.

Lưu ý: bảng theo dõi đang dùng có số liệu thì đừng tạo lại, chỉ sửa sheet Moc tuan bằng tay. Từ 01/12/2026 bảng tính theo mục tiêu từng tuần (số câu làm thêm trong tuần so với số câu của 2 bài tuần đó), không dùng mốc tích lũy.
