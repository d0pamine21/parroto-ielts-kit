"""Tạo 4-AI/Huong-dan-cho-AI.md và skill parroto-lop-hoc từ ai_body.md và lessons.py.
Chạy: python3 build_ai.py <thư mục 4-AI> <file du-lieu-32-bai.csv>
"""
import os, sys, shutil
import lessons
OUT = sys.argv[1] if len(sys.argv) > 1 else "ai"
CSV = sys.argv[2] if len(sys.argv) > 2 else "du-lieu-32-bai.csv"
L = lessons.L
rows = ["| Tuần | Bài | Tên bài | Cấp | Độ dài | Số câu | Dictation | Tốc độ | Slug |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
for x in L:
    rows.append(f"| {x['tuan']} | {x['bai']} | {x['ten']} | {x['cap']} | {x['do_dai']} | {x['so_cau']} | {x['che_do']} | {x['toc_do']} | `{x['slug']}` |")
moc = ["| Tuần | Mục tiêu Dictation | Mục tiêu Shadowing |", "| --- | --- | --- |"]
for w in range(1, 17):
    a = sum(x["so_cau"] for x in L if x["tuan"] == w); b = sum(x["cau_shadow"] for x in L if x["tuan"] == w)
    moc.append(f"| {w} | {a} | {b} |")
here = os.path.dirname(os.path.abspath(__file__))
body = open(os.path.join(here, "ai_body.md"), encoding="utf-8").read()
body = body.replace("{{LESSON_TABLE}}", "\n".join(rows)).replace("{{MOC_TABLE}}", "\n".join(moc))
os.makedirs(os.path.join(OUT, "parroto-lop-hoc", "references"), exist_ok=True)
open(os.path.join(OUT, "Huong-dan-cho-AI.md"), "w", encoding="utf-8").write(
    "<!-- Cách dùng: dán toàn bộ file này vào phần hướng dẫn (instructions) của một Project trên Claude, ChatGPT hoặc Gemini, "
    "hoặc đính kèm vào đầu cuộc trò chuyện. Kèm thêm Bang-theo-doi-hoc-vien.xlsx nếu muốn AI cập nhật bảng. -->\n\n" + body)
skill = ("---\nname: parroto-lop-hoc\ndescription: Chạy chương trình luyện nghe nói 16 tuần trên Parroto cho lớp IELTS band 4.5. "
         "Dùng khi giáo viên nhờ soạn tin nhắn Parroto tuần, kiểm tra hồ sơ Parroto của học sinh, cập nhật bảng theo dõi học viên hoặc thay bài trong lộ trình.\n---\n\n"
         + body + "\n\n## Tài liệu kèm theo\n\n- `references/du-lieu-32-bai.csv`: 32 bài với số câu, chế độ, tốc độ, link Dictation và Shadowing.\n")
open(os.path.join(OUT, "parroto-lop-hoc", "SKILL.md"), "w", encoding="utf-8").write(skill)
shutil.copy(CSV, os.path.join(OUT, "parroto-lop-hoc", "references", "du-lieu-32-bai.csv"))
print("AI: ok")
