"""Tạo lại lo-trinh.csv từ ../5-Ma-nguon/scripts/lessons.py. Chạy sau khi đổi bài: python3 tao_lo_trinh.py"""
import csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "5-Ma-nguon", "scripts"))
from lessons import L

tich_luy = {}
for w in range(1, 17):
    tich_luy[w] = [sum(x[k] for x in L if x["tuan"] <= w) for k in ("so_cau", "cau_shadow")]
with open(os.path.join(HERE, "lo-trinh.csv"), "w", newline="", encoding="utf-8") as f:
    wr = csv.writer(f)
    wr.writerow("tuan,bai,ngay,ten,cap,do_dai,so_cau,che_do,toc_do,link_dictation,link_shadowing,moc_dictation,moc_shadowing".split(","))
    for x in L:
        ngay = "Thứ Hai, Thứ Ba" if x["bai"] == "A" else "Thứ Tư, Thứ Năm"
        wr.writerow([x["tuan"], x["bai"], ngay, x["ten"], x["cap"], x["do_dai"], x["so_cau"], x["che_do"], x["toc_do"],
                     x["link_dictation"], x["link_shadowing"], *tich_luy[x["tuan"]]])
print("ok lo-trinh.csv")
