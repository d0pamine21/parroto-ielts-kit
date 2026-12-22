"""Cập nhật trang web Parroto một tuần cho một lớp.

Cách 1, đã nhập số vào Excel bằng tay:
  python3 cap_nhat_tuan.py <tuần> <ngày lấy số dd/mm/yyyy> <Bang-theo-doi-hoc-vien.xlsx>
Cách 2, có số trong file JSON (ví dụ do AI đọc hồ sơ), script ghi vào Excel giúp:
  python3 cap_nhat_tuan.py <tuần> <ngày lấy số dd/mm/yyyy> <Bang-theo-doi-hoc-vien.xlsx> <so-lieu.json>

so-lieu.json: {"Họ và tên đầy đủ": [dictation, shadowing], ...}, số TÍCH LŨY đúng như trên hồ sơ.

Việc script làm:
  1. Nếu có so-lieu.json: ghi số vào sheet "Nhap so lieu", đúng cột của tuần. Đóng Excel trước khi chạy.
  2. Tạo lại ket-qua.csv. Mỗi tuần lấy số câu làm thêm so với mục tiêu tuần (số câu của 2 bài tuần đó).
  3. Tạo lại site/index.html. Trang chỉ có tên rút gọn, ví dụ "Trần Thị Bình" thành "T. Bình".
"""
import csv, json, os, subprocess, sys, unicodedata
from datetime import datetime

import openpyxl

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")  # in được tiếng Việt cả khi Windows không dùng UTF-8

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) not in (4, 5, 6):
    raise SystemExit(__doc__)
tuan, ngay, xlsx = int(sys.argv[1]), sys.argv[2], sys.argv[3]
json_path = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] != "-" else None
WORK = sys.argv[5] if len(sys.argv) > 5 else HERE  # thư mục chứa cau-hinh.json, ket-qua.csv, site
datetime.strptime(ngay, "%d/%m/%Y")
if not 1 <= tuan <= 16:
    raise SystemExit("Tuần phải từ 1 đến 16.")

cfg_path = os.path.join(WORK, "cau-hinh.json")
cfg = json.load(open(cfg_path, encoding="utf-8"))
sach = lambda s: unicodedata.normalize("NFC", " ".join(str(s or "").split()))
norm = lambda s: sach(s).lower()

lt = list(csv.DictReader(open(os.path.join(HERE, "lo-trinh.csv"), encoding="utf-8")))
moc = {int(r["tuan"]): (int(r["moc_dictation"]), int(r["moc_shadowing"])) for r in lt}
muc_tieu = {w: tuple(a - b for a, b in zip(moc[w], moc.get(w - 1, (0, 0)))) for w in moc}

wb = openpyxl.load_workbook(xlsx)
n = wb["Nhap so lieu"]
cot = lambda w: 7 + (w - 1) * 2  # cột Dictation của tuần w, Shadowing là cột kế bên
if n.cell(3, cot(tuan)).value != f"Tuần {tuan}":
    raise SystemExit(f"Không thấy tiêu đề 'Tuần {tuan}' đúng chỗ trong sheet Nhap so lieu.")
hs = {}  # họ tên đầy đủ -> dòng
for r in range(5, n.max_row + 1):
    ten = sach(n.cell(r, 2).value)
    if not ten or "(ví dụ)" in ten or norm(n.cell(r, 3).value) != norm(cfg["lop"]):
        continue
    if norm(ten) in map(norm, hs):
        raise SystemExit(f"Dòng {r}: trùng họ tên với một dòng khác trong lớp.")
    hs[ten] = r
if not hs:
    raise SystemExit(f"Không có học sinh nào thuộc lớp '{cfg['lop']}'. Kiểm tra mục lop trong cau-hinh.json.")


def ten_hien_thi(ds):
    """Tên trên trang web. Trùng thì thêm chữ cái cho đến khi khác nhau."""
    rieng = {norm(k): v for k, v in cfg.get("ten_hien_thi", {}).items()}
    ra = {}
    for k in range(1, 8):
        for t in ds:
            w = t.split()
            ra[t] = rieng.get(norm(t)) or (t if len(w) < 2 else f"{w[-2][:k]}. {w[-1]}")
        trung = [t for t in ds if list(ra.values()).count(ra[t]) > 1]
        if not trung:
            return ra
    raise SystemExit("Các bạn sau trùng tên hiển thị, đặt tên riêng ở mục ten_hien_thi trong cau-hinh.json: " + ", ".join(trung))


ten = ten_hien_thi(list(hs))
khong_thay = []
if json_path:
    dong = {norm(t): r for t, r in hs.items()}
    for t, (d, s) in json.load(open(json_path, encoding="utf-8")).items():
        r = dong.get(norm(t))
        if not r:
            khong_thay.append(t)
            continue
        n.cell(r, cot(tuan)).value, n.cell(r, cot(tuan) + 1).value = int(d), int(s)
    wb.save(xlsx)


def ket_qua(d, s, md, ms):
    if d >= md and s >= ms: return "Đạt"
    if d >= md: return "Thiếu Shadowing"
    if s >= ms: return "Thiếu Dictation"
    return "Chưa đạt"


csv_path = os.path.join(WORK, "ket-qua.csv")
ngay_cu = {}
if os.path.exists(csv_path):
    ngay_cu = {int(r["tuan"]): r["ngay_lay_so"] for r in csv.DictReader(open(csv_path, encoding="utf-8"))}
ngay_cu[tuan] = ngay

out = []
for t, r in hs.items():
    bd, bs = int(n.cell(r, 5).value or 0), int(n.cell(r, 6).value or 0)
    pd, ps = bd, bs  # số cao nhất đã ghi trước tuần đang xét
    for w in range(1, 17):
        d, s = n.cell(r, cot(w)).value, n.cell(r, cot(w) + 1).value
        if d is None and s is None:
            continue
        d, s = int(d or 0), int(s or 0)
        md, ms = muc_tieu[w]
        out.append([ten[t], w, d - bd, s - bs, d - pd, s - ps, md, ms, ket_qua(d - pd, s - ps, md, ms), ngay_cu.get(w, "")])
        pd, ps = max(pd, d), max(ps, s)
out.sort(key=lambda x: (x[0], x[1]))
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    wr = csv.writer(f)
    wr.writerow(["hoc_vien", "tuan", "dictation", "shadowing", "them_dictation", "them_shadowing",
                 "muc_tieu_dictation", "muc_tieu_shadowing", "ket_qua", "ngay_lay_so"])
    wr.writerows(out)
subprocess.run([sys.executable, os.path.join(HERE, "build_static.py"), WORK, os.path.join(WORK, "site"), cfg_path], check=True)

nay = [x for x in out if x[1] == tuan]
print(f"Tuần {tuan}, mục tiêu {muc_tieu[tuan][0]} Dictation và {muc_tieu[tuan][1]} Shadowing.")
print(f"Đạt {sum(x[8] == 'Đạt' for x in nay)} trên {len(nay)} bạn có số. Lớp có {len(hs)} bạn.")
co_so = {x[0] for x in nay}
if [t for t in hs if ten[t] not in co_so]:
    print("Chưa có số tuần này:", ", ".join(t for t in hs if ten[t] not in co_so))
if khong_thay:
    print("Không tìm thấy trong Excel (kiểm tra lại tên):", ", ".join(khong_thay))
