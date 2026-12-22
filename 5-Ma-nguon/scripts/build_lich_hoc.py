"""Tạo Lich-hoc-Parroto-4-thang.xlsx: sheet Lich hoc (32 bài) và Tong quan.
Chạy: python3 build_lich_hoc.py [thư mục đầu ra]
"""
import os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from lessons import L

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
F = "Arial"
NAVY = "262B52"; ICE = "EEF1FA"; GRID = "D3D8EA"; GREY = "5E6380"
thin = Side(style="thin", color=GRID)
B = Border(left=thin, right=thin, top=thin, bottom=thin)
hfont = Font(name=F, bold=True, color="FFFFFF", size=11)
hfill = PatternFill("solid", fgColor=NAVY)
body = Font(name=F, size=10)
link = Font(name=F, size=10, color="1F5FBF", underline="single")
wrap = Alignment(wrap_text=True, vertical="top")
DAYS = {"A": ("Thứ Hai", "Thứ Ba"), "B": ("Thứ Tư", "Thứ Năm")}


def header(ws, row, cols):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = hfont; cell.fill = hfill; cell.border = B
        cell.alignment = Alignment(wrap_text=True, vertical="center")


wb = Workbook()
ws = wb.active; ws.title = "Lich hoc"
ws["A1"] = "Lộ trình Parroto 4 tháng cho band 4.5"; ws["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
ws["A2"] = ("Mỗi tuần 2 video, 16 tuần, 32 video. Thứ Hai Dictation bài A, Thứ Ba Shadowing bài A, "
            "Thứ Tư Dictation bài B, Thứ Năm Shadowing bài B, Thứ Sáu ôn và bù. Khoảng 15 phút/ngày "
            "(đề Cambridge 20 đến 25 phút). Tất cả bài miễn phí (không nhãn PRO). Số câu đếm ngày 20/11/2026.")
ws["A2"].font = Font(name=F, size=10, italic=True, color=GREY)
cols = ["STT", "Tháng", "Tuần", "Bài", "Ngày Dictation", "Ngày Shadowing", "Tên bài", "Cấp", "Độ dài",
        "Số câu", "Dictation", "Tốc độ", "Link Dictation", "Link Shadowing", "Ghi chú"]
header(ws, 4, cols)
r = 5
for i, x in enumerate(L, 1):
    vals = [i, x["thang"], x["tuan"], x["bai"], DAYS[x["bai"]][0], DAYS[x["bai"]][1], x["ten"], x["cap"],
            x["do_dai"], x["so_cau"], x["che_do"], x["toc_do"], None, None, x["ghi_chu"]]
    for c, v in enumerate(vals, 1):
        cell = ws.cell(row=r, column=c, value=v); cell.font = body; cell.border = B; cell.alignment = wrap
    for c, key, label in ((13, "link_dictation", "Mở Dictation"), (14, "link_shadowing", "Mở Shadowing")):
        cell = ws.cell(row=r, column=c, value=label)
        cell.hyperlink = x[key]; cell.font = link; cell.border = B
    if x["thang"] % 2 == 0:
        for c in range(1, 16):
            ws.cell(row=r, column=c).fill = PatternFill("solid", fgColor=ICE)
    r += 1
last = r - 1
for i, wdt in enumerate([5, 7, 6, 5, 11, 11, 38, 6, 9, 7, 9, 8, 15, 15, 46], 1):
    ws.column_dimensions[chr(64 + i)].width = wdt
ws.freeze_panes = "H5"
ws.auto_filter.ref = f"A4:O{last}"

s2 = wb.create_sheet("Tong quan")
s2["A1"] = "Tổng quan theo tháng"; s2["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
header(s2, 3, ["Tháng", "Cấp độ bài", "Loại bài", "Dictation", "Tốc độ", "Số bài", "Số câu", "Bài tích lũy", "Mốc chuỗi ngày"])
months = [
    (1, "A1 lên A2", "Bài hát hoạt hình, hội thoại ngắn, truyện, sitcom", "Easy tuần 1 và 2, Normal từ tuần 3", "0.75x, 1x từ tuần 4", 20),
    (2, "A2", "Truyện, trailer phim hoạt hình, bài nghe dài chủ đề quen", "Normal", "1x", 40),
    (3, "B1", "Hội thoại kiểu podcast về chủ đề Speaking, đời sống", "Normal, Hard với clip dưới 1 phút", "1x", 60),
    (4, "B1, đề thật", "Cambridge IELTS 16 đến 18, Part 1 và Part 2", "Hard cho Part 1, Normal cho Part 2", "1x", 80),
]
for i, (m, lv, kind, mode, sp, streak) in enumerate(months):
    row = 4 + i
    vals = [m, lv, kind, mode, sp,
            f"=COUNTIF('Lich hoc'!$B$5:$B${last},A{row})",
            f"=SUMIF('Lich hoc'!$B$5:$B${last},A{row},'Lich hoc'!$J$5:$J${last})",
            f"=SUM($F$4:F{row})", streak]
    for c, v in enumerate(vals, 1):
        cell = s2.cell(row=row, column=c, value=v); cell.font = body; cell.border = B; cell.alignment = wrap
s2.cell(row=8, column=5, value="Tổng").font = Font(name=F, bold=True, size=10)
s2["F8"] = "=SUM(F4:F7)"; s2["G8"] = "=SUM(G4:G7)"
for c in ("F8", "G8"):
    s2[c].font = Font(name=F, bold=True, size=10); s2[c].border = B
s2["A10"] = ("Mốc chuỗi ngày = 5 ngày học mỗi tuần x 4 tuần, cộng dồn. Thứ Sáu tuần 4, 8, 12: kiểm tra cuối tháng "
             "(làm lại bài đầu tháng ở mức khó hơn, chụp phần trăm Bản chép gửi giáo viên). Thứ Sáu tuần 16: kiểm tra "
             "cuối khóa (làm lại Cam 17 Test 4 Part 1 mức Hard, so phần trăm với tuần 13).")
s2["A10"].font = Font(name=F, size=10, italic=True, color=GREY)
s2["A10"].alignment = Alignment(wrap_text=True, vertical="top")
s2.merge_cells("A10:I12")
for col, wdt in zip("ABCDEFGHI", [7, 12, 44, 30, 18, 8, 8, 12, 14]):
    s2.column_dimensions[col].width = wdt

os.makedirs(OUT, exist_ok=True)
wb.save(os.path.join(OUT, "Lich-hoc-Parroto-4-thang.xlsx"))
print("Lich hoc:", len(L), "bai")
