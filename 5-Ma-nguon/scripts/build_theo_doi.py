"""Tạo Bang-theo-doi-hoc-vien.xlsx: giáo viên nhập số câu Dictation, Shadowing trên hồ sơ Parroto
mỗi tối Chủ nhật, bảng tự so số câu làm thêm trong tuần với mục tiêu tuần của lộ trình.
Chạy: python3 build_theo_doi.py [thư mục đầu ra]
"""
import os, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as CL
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.comments import Comment
from lessons import L

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
F = "Arial"
NAVY = "262B52"; ICE = "EEF1FA"; YEL = "FFF2C2"; GRID = "D3D8EA"; GREY = "5E6380"
thin = Side(style="thin", color=GRID)
B = Border(left=thin, right=thin, top=thin, bottom=thin)
hfont = Font(name=F, bold=True, color="FFFFFF", size=10)
hfill = PatternFill("solid", fgColor=NAVY)
body = Font(name=F, size=10)
blue = Font(name=F, size=10, color="0000FF")
note = Font(name=F, size=10, italic=True, color=GREY)
yellow = PatternFill("solid", fgColor=YEL)
center = Alignment(horizontal="center", vertical="center", wrap_text=True)
wrap = Alignment(wrap_text=True, vertical="top")
N = 60                 # số dòng học sinh
R0 = 5                 # dòng học sinh đầu tiên
R1 = R0 + N - 1
WEEKS = 16


def hdr(ws, row, col, text, width=None):
    c = ws.cell(row=row, column=col, value=text)
    c.font = hfont; c.fill = hfill; c.border = B; c.alignment = center
    if width:
        ws.column_dimensions[CL(col)].width = width
    return c


wb = Workbook()

# ---------- Huong dan ----------
h = wb.active; h.title = "Huong dan"
h["A1"] = "Bảng theo dõi học viên Parroto"; h["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
lines = [
    "Bảng này so số câu học sinh làm thêm trên Parroto mỗi tuần với mục tiêu tuần (số câu của 2 bài trong tuần).",
    "Mỗi tuần tính riêng, không cộng dồn. Bạn bắt đầu trễ vẫn đạt được từ tuần bắt đầu.",
    "",
    "Cách dùng mỗi tối Chủ nhật:",
    "1. Mở link hồ sơ của từng học sinh (cột D sheet Nhap so lieu).",
    "2. Tab NGHE CHÉP: đọc dòng Tổng số câu, nhập vào cột Dictation của tuần đó.",
    "3. Bấm tab NHẠI THEO trên thẻ hồ sơ: đọc Tổng số câu, nhập vào cột Shadowing.",
    "4. Xem sheet Ket qua (từng em) và Tong hop lop (cả lớp).",
    "",
    "Ô nền vàng là ô giáo viên nhập. Các ô còn lại tự tính, không sửa.",
    "Số nhập là số TÍCH LŨY trên hồ sơ, không phải số của riêng tuần đó.",
    "Cột Ban đầu: số câu trên hồ sơ trước khi bắt đầu lộ trình (học sinh đã dùng Parroto từ trước). Để trống nếu tài khoản mới.",
    "Dòng 5 sheet Nhap so lieu là ví dụ, xóa khi dùng.",
    "",
    "Ý nghĩa kết quả:",
    "Đạt: số câu làm thêm trong tuần của cả Dictation và Shadowing đều bằng hoặc hơn mục tiêu tuần.",
    "Thiếu Shadowing: Dictation đủ nhưng Shadowing chưa đủ (hay gặp nhất).",
    "Thiếu Dictation: Shadowing đủ nhưng Dictation chưa đủ.",
    "Chưa đạt: cả hai đều dưới mục tiêu tuần.",
    "",
    "Lưu ý: Parroto đếm cả câu làm lại và bài ngoài lộ trình, nên số trên hồ sơ có thể cao hơn số bài thật.",
    "Đạt mục tiêu tuần nghĩa là học đủ khối lượng, chưa chắc đã làm đúng bài được giao. Khi nghi ngờ, hỏi học sinh chụp Bản chép.",
    "Tháng 4 (tuần 13 đến 16) chỉ yêu cầu shadow 5 câu có đáp án mỗi bài, nên mục tiêu Shadowing là 10 câu/tuần.",
    "",
    "Danh sách lớp (sửa tên lớp ở đây, ô C26 đến C30):",
]
for i, t in enumerate(lines, 3):
    h.cell(row=i, column=1, value=t).font = body
h["A3"].font = Font(name=F, size=10, bold=True)
h["A5"].font = Font(name=F, size=10, bold=True)
h["A16"].font = Font(name=F, size=10, bold=True)
for i, cls in enumerate(["Lớp 1", "Lớp 2", "Lớp 3", "", ""], 26):
    c = h.cell(row=i, column=3, value=cls or None); c.fill = yellow; c.border = B; c.font = blue
    h.cell(row=i, column=2, value=f"Lớp {i - 25}").font = note
h.column_dimensions["A"].width = 4
h.column_dimensions["B"].width = 8
h.column_dimensions["C"].width = 16
CLASS_RANGE = "'Huong dan'!$C$26:$C$30"

# ---------- Moc tuan ----------
m = wb.create_sheet("Moc tuan")
m["A1"] = "Mục tiêu số câu theo tuần"; m["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
m["A2"] = "Số câu mỗi bài đếm trên parroto.app ngày 20/11/2026 (chữ xanh là số nhập tay). Mục tiêu tuần là cột Câu Dictation trong tuần và Câu Shadowing trong tuần. Cột tích lũy chỉ để tham khảo. Đổi bài thì sửa tên và số câu ở đây."
m["A2"].font = note
cols = [("Tuần", 6), ("Bài A", 32), ("Câu A", 7), ("Bài B", 32), ("Câu B", 7),
        ("Câu Dictation trong tuần", 11), ("Câu Shadowing trong tuần", 11),
        ("Dictation tích lũy (tham khảo)", 11), ("Shadowing tích lũy (tham khảo)", 11)]
for i, (t, w) in enumerate(cols, 1):
    hdr(m, 4, i, t, w)
m.row_dimensions[4].height = 42
for wk in range(1, WEEKS + 1):
    r = 4 + wk
    a = next(x for x in L if x["tuan"] == wk and x["bai"] == "A")
    b = next(x for x in L if x["tuan"] == wk and x["bai"] == "B")
    vals = [wk, a["ten"], a["so_cau"], b["ten"], b["so_cau"],
            f"=C{r}+E{r}",
            f"=IF(A{r}>=13,10,F{r})",
            f"=SUM($F$5:F{r})",
            f"=SUM($G$5:G{r})"]
    for c, v in enumerate(vals, 1):
        cell = m.cell(row=r, column=c, value=v); cell.border = B; cell.font = body
        if c in (3, 5):
            cell.font = blue
    if (wk - 1) // 4 % 2 == 1:
        for c in range(1, 10):
            m.cell(row=r, column=c).fill = PatternFill("solid", fgColor=ICE)
m["G4"].comment = Comment("Tuần 13 đến 16 (đề Cambridge): mỗi bài chỉ shadow 5 câu có đáp án, nên 10 câu/tuần.", "Lộ trình")
m.freeze_panes = "B5"
MOC_NC = lambda wk: f"'Moc tuan'!$F${4 + wk}"
MOC_NT = lambda wk: f"'Moc tuan'!$G${4 + wk}"

# ---------- Nhap so lieu ----------
n = wb.create_sheet("Nhap so lieu")
n["A1"] = "Nhập số câu tích lũy trên hồ sơ Parroto mỗi tối Chủ nhật"; n["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
n["A2"] = "Ô vàng là ô nhập. Dictation = Tổng số câu tab NGHE CHÉP, Shadowing = Tổng số câu tab NHẠI THEO trên hồ sơ. Dòng 5 là ví dụ, xóa khi dùng."
n["A2"].font = note
for i, (t, w) in enumerate([("STT", 5), ("Họ và tên", 24), ("Lớp", 9), ("Link hồ sơ", 30),
                             ("Ban đầu Dictation", 10), ("Ban đầu Shadowing", 10)], 1):
    hdr(n, 4, i, t, w)
n.cell(row=3, column=5, value="Trước lộ trình").font = Font(name=F, size=9, bold=True, color=NAVY)
NC_COL = {}; NT_COL = {}
for wk in range(1, WEEKS + 1):
    c1 = 7 + (wk - 1) * 2; c2 = c1 + 1
    NC_COL[wk] = CL(c1); NT_COL[wk] = CL(c2)
    n.merge_cells(start_row=3, start_column=c1, end_row=3, end_column=c2)
    t = n.cell(row=3, column=c1, value=f"Tuần {wk}")
    t.font = hfont; t.fill = hfill; t.alignment = center
    hdr(n, 4, c1, "Dictation", 11); hdr(n, 4, c2, "Shadowing", 11)
example = {2: "Nguyễn Văn An (ví dụ)", 3: "Lớp 1", 4: "https://parroto.app/vi/profile/...", 5: 0, 6: 0,
           7: 30, 8: 26, 9: 55, 10: 40, 11: 110, 12: 90}
dv = DataValidation(type="list", formula1=CLASS_RANGE, allow_blank=True)
n.add_data_validation(dv); dv.add(f"C{R0}:C{R1}")
dvn = DataValidation(type="whole", operator="greaterThanOrEqual", formula1="0", allow_blank=True,
                     error="Nhập số nguyên, không âm", showErrorMessage=True)
n.add_data_validation(dvn); dvn.add(f"E{R0}:{CL(6 + WEEKS * 2)}{R1}")
for r in range(R0, R1 + 1):
    n.cell(row=r, column=1, value=r - R0 + 1).font = body
    n.cell(row=r, column=1).border = B
    for c in range(2, 7 + WEEKS * 2):
        cell = n.cell(row=r, column=c); cell.border = B; cell.font = blue; cell.fill = yellow
        if r == R0 and c in example:
            cell.value = example[c]
n.freeze_panes = "E5"

# ---------- Ket qua ----------
k = wb.create_sheet("Ket qua")
k["A1"] = "Kết quả từng học sinh theo tuần"; k["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
k["A2"] = "Tự tính từ sheet Nhap so lieu và Moc tuan. Mỗi tuần so số câu làm thêm trong tuần với mục tiêu tuần. Ô trống là tuần chưa nhập số."
k["A2"].font = note
for i, (t, w) in enumerate([("STT", 5), ("Họ và tên", 24), ("Lớp", 9)], 1):
    hdr(k, 4, i, t, w)
for wk in range(1, WEEKS + 1):
    hdr(k, 4, 3 + wk, f"Tuần {wk}", 16)
cS = 4 + WEEKS; cL = cS + 1; cNC = cS + 2; cNT = cS + 3
hdr(k, 4, cS, "Số tuần đạt", 9); hdr(k, 4, cL, "Tuần gần nhất", 15)
hdr(k, 4, cNC, "Dictation làm thêm tuần gần nhất / mục tiêu", 14); hdr(k, 4, cNT, "Shadowing làm thêm tuần gần nhất / mục tiêu", 14)
k.row_dimensions[4].height = 30
first_w, last_w = CL(4), CL(3 + WEEKS)
for r in range(R0, R1 + 1):
    k.cell(row=r, column=1, value=f"=IF('Nhap so lieu'!B{r}=\"\",\"\",'Nhap so lieu'!A{r})")
    k.cell(row=r, column=2, value=f"=IF('Nhap so lieu'!B{r}=\"\",\"\",'Nhap so lieu'!B{r})")
    k.cell(row=r, column=3, value=f"=IF('Nhap so lieu'!C{r}=\"\",\"\",'Nhap so lieu'!C{r})")
    for wk in range(1, WEEKS + 1):
        # số câu làm thêm trong tuần = số tuần này trừ số lớn nhất đã ghi trước đó (hoặc Ban đầu)
        prev_c = ",".join([f"'Nhap so lieu'!$E{r}"] + [f"'Nhap so lieu'!{NC_COL[j]}{r}" for j in range(1, wk)])
        prev_t = ",".join([f"'Nhap so lieu'!$F{r}"] + [f"'Nhap so lieu'!{NT_COL[j]}{r}" for j in range(1, wk)])
        nc = f"('Nhap so lieu'!{NC_COL[wk]}{r}-MAX({prev_c}))"
        nt = f"('Nhap so lieu'!{NT_COL[wk]}{r}-MAX({prev_t}))"
        okc = f"{nc}>={MOC_NC(wk)}"; okt = f"{nt}>={MOC_NT(wk)}"
        f = (f"=IF(AND('Nhap so lieu'!{NC_COL[wk]}{r}=\"\",'Nhap so lieu'!{NT_COL[wk]}{r}=\"\"),\"\","
             f"IF(AND({okc},{okt}),\"Đạt\",IF({okc},\"Thiếu Shadowing\",IF({okt},\"Thiếu Dictation\",\"Chưa đạt\"))))")
        k.cell(row=r, column=3 + wk, value=f)
    rng = f"{first_w}{r}:{last_w}{r}"
    k.cell(row=r, column=cS, value=f"=IF(B{r}=\"\",\"\",COUNTIF({rng},\"Đạt\"))")
    # số thứ tự tuần gần nhất đã nhập
    lastwk = f"SUMPRODUCT(MAX(({rng}<>\"\")*COLUMN({rng})))-COLUMN(${first_w}{r})+1"
    k.cell(row=r, column=cL, value=f"=IF(COUNTIF({rng},\"?*\")=0,\"\",\"Tuần \"&({lastwk})&\": \"&INDEX({rng},{lastwk}))")
    row = f"'Nhap so lieu'!$G{r}:${CL(6 + WEEKS * 2)}{r}"
    j = f"(COLUMN({row})-6)"
    prev_c = f"MAX('Nhap so lieu'!$E{r},SUMPRODUCT(MAX({row}*(MOD({j},2)=1)*({j}<2*({lastwk})-1))))"
    prev_t = f"MAX('Nhap so lieu'!$F{r},SUMPRODUCT(MAX({row}*(MOD({j},2)=0)*({j}<2*({lastwk})))))"
    nc_last = f"(INDEX({row},2*({lastwk})-1)-{prev_c})"
    nt_last = f"(INDEX({row},2*({lastwk}))-{prev_t})"
    k.cell(row=r, column=cNC, value=f"=IF(COUNTIF({rng},\"?*\")=0,\"\",{nc_last}&\" / \"&INDEX('Moc tuan'!$F$5:$F$20,{lastwk}))")
    k.cell(row=r, column=cNT, value=f"=IF(COUNTIF({rng},\"?*\")=0,\"\",{nt_last}&\" / \"&INDEX('Moc tuan'!$G$5:$G$20,{lastwk}))")
    for c in range(1, cNT + 1):
        cell = k.cell(row=r, column=c); cell.border = B; cell.font = body
        if c > 3:
            cell.alignment = Alignment(horizontal="center")
res = f"D{R0}:{last_w}{R1}"
k.conditional_formatting.add(res, CellIsRule(operator="equal", formula=['"Đạt"'],
                             fill=PatternFill("solid", fgColor="D9F2E3"), font=Font(name=F, color="1E7A46", bold=True)))
k.conditional_formatting.add(res, CellIsRule(operator="equal", formula=['"Chưa đạt"'],
                             fill=PatternFill("solid", fgColor="FBE0DD"), font=Font(name=F, color="B03A2E", bold=True)))
k.conditional_formatting.add(res, FormulaRule(formula=[f'LEFT(D{R0},5)="Thiếu"'],
                             fill=PatternFill("solid", fgColor="FFF0D1"), font=Font(name=F, color="9A6200")))
k.freeze_panes = "D5"

# ---------- Tong hop lop ----------
t = wb.create_sheet("Tong hop lop")
t["A1"] = "Tổng hợp theo lớp"; t["A1"].font = Font(name=F, bold=True, size=14, color=NAVY)
t["A2"] = "Mỗi ô: số học sinh Đạt / số học sinh đã nhập số tuần đó. Tên lớp lấy từ sheet Huong dan."
t["A2"].font = note
hdr(t, 4, 1, "Lớp", 12); hdr(t, 4, 2, "Sĩ số", 8)
for wk in range(1, WEEKS + 1):
    hdr(t, 4, 2 + wk, f"Tuần {wk}", 9)
KC = f"'Ket qua'!$C${R0}:$C${R1}"
for i in range(5):
    r = 5 + i
    t.cell(row=r, column=1, value=f"=IF('Huong dan'!C{26 + i}=\"\",\"\",'Huong dan'!C{26 + i})")
    t.cell(row=r, column=2, value=f"=IF(A{r}=\"\",\"\",COUNTIF({KC},A{r}))")
    for wk in range(1, WEEKS + 1):
        col = f"'Ket qua'!${CL(3 + wk)}${R0}:${CL(3 + wk)}${R1}"
        t.cell(row=r, column=2 + wk,
               value=(f"=IF(A{r}=\"\",\"\",IF(SUMPRODUCT(({KC}=A{r})*({col}<>\"\"))=0,\"\","
                      f"SUMPRODUCT(({KC}=A{r})*({col}=\"Đạt\"))&\"/\"&SUMPRODUCT(({KC}=A{r})*({col}<>\"\"))))"))
    for c in range(1, 3 + WEEKS):
        cell = t.cell(row=r, column=c); cell.border = B; cell.font = body
        cell.alignment = Alignment(horizontal="center")
t.freeze_panes = "C5"

wb.move_sheet("Huong dan", offset=-10)
os.makedirs(OUT, exist_ok=True)
wb.save(os.path.join(OUT, "Bang-theo-doi-hoc-vien.xlsx"))
print("Theo doi: ok")
