"""Tạo trang mẫu trang-mau/index.html bằng dữ liệu giả (tên bịa). Cũng là cách thử nhanh xem script chạy được không."""
import json, os, shutil, subprocess, sys, tempfile

import openpyxl

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # in được tiếng Việt cả khi Windows không dùng UTF-8

HERE = os.path.dirname(os.path.abspath(__file__))
BANG = os.path.join(HERE, "..", "3-Giao-vien", "Bang-theo-doi-hoc-vien.xlsx")
# Số tích lũy tuần 1 đến 4, tên giả
HS = {
    "Nguyễn Minh Khang": [(26, 26), (49, 49), (96, 96), (151, 151)],
    "Trần Bảo Châu": [(30, 14), (55, 30), (110, 60), (166, 70)],
    "Lê Gia Huy": [(26, 26), (40, 52), (75, 99), (120, 155)],
    "Phạm Ngọc Linh": [(12, 10), (20, 18), (35, 30), (92, 88)],
    "Võ Đức Long": [None, (23, 23), (72, 70), (130, 126)],
}
with tempfile.TemporaryDirectory() as tmp:
    x = os.path.join(tmp, "bang.xlsx")
    wb = openpyxl.load_workbook(BANG)
    n = wb["Nhap so lieu"]
    for i, (ten, so) in enumerate(HS.items()):
        r = 5 + i
        n.cell(r, 2).value, n.cell(r, 3).value = ten, "Lớp 1"
        n.cell(r, 5).value = n.cell(r, 6).value = None
        for w in range(16):
            v = so[w] if w < len(so) and so[w] else (None, None)
            n.cell(r, 7 + 2 * w).value, n.cell(r, 8 + 2 * w).value = v if w < 3 else (None, None)
    wb.save(x)
    json.dump({"lop": "Lớp 1", "ten_trang": "Lớp mẫu", "giao_vien": "Dữ liệu giả để xem thử", "ngay_bat_dau": "09/11/2026"},
              open(os.path.join(tmp, "cau-hinh.json"), "w", encoding="utf-8"), ensure_ascii=False)
    tuan4 = os.path.join(tmp, "tuan4.json")
    json.dump({t: s[3] for t, s in HS.items()}, open(tuan4, "w", encoding="utf-8"), ensure_ascii=False)
    chay = [sys.executable, os.path.join(HERE, "cap_nhat_tuan.py")]
    for w, ngay in ((1, "15/11/2026"), (2, "22/11/2026"), (3, "29/11/2026")):
        subprocess.run(chay + [str(w), ngay, x, "-", tmp], check=True)
    subprocess.run(chay + ["4", "06/12/2026", x, tuan4, tmp], check=True)
    os.makedirs(os.path.join(HERE, "trang-mau"), exist_ok=True)
    shutil.copy(os.path.join(tmp, "site", "index.html"), os.path.join(HERE, "trang-mau", "index.html"))
print("ok trang-mau/index.html")
