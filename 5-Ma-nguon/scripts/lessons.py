"""Danh sách 32 bài của lộ trình Parroto 4 tháng (2 video/tuần).
Số câu đếm trên parroto.app ngày 20/11/2026. Dùng chung cho build_xlsx.py, build_theo_doi.py, build_tin_nhan.py.
"""
BASE = "https://parroto.app/vi/lessons/{}/{}"
# Mỗi tuần 2 bài. Bài A: Thứ Hai Dictation, Thứ Ba Shadowing. Bài B: Thứ Tư Dictation, Thứ Năm Shadowing.
# Thứ Sáu: ôn và bù (làm nốt phần chưa xong, shadow lại cả bài khó hơn và ghi âm).
# (tháng, tuần, bài A/B, tên bài, cấp, độ dài, chế độ, tốc độ, slug, ghi chú)
L = []
def add(m, w, ab, t, lv, dur, mode, sp, slug, note=""):
    L.append(dict(thang=m, tuan=w, bai=ab, ten=t, cap=lv, do_dai=dur, che_do=mode, toc_do=sp, slug=slug, ghi_chu=note))
DAYS = {"A": ("Thứ Hai", "Thứ Ba"), "B": ("Thứ Tư", "Thứ Năm")}

# Tháng 1: A1 lên A2
add(1,1,"A","Do You Like Pizza?","A1","1:05","Easy","0.75x","6859ddc0fcbce22c","Hỏi đáp thích và không thích, câu lặp lại")
add(1,1,"B","Where's Maxie?","A1","1:04","Easy","0.75x","fd2b572bfe4c54c7","Câu hỏi Where's...?, hỏi đáp vị trí")
add(1,2,"A","What Do You Want to Do?","A1","1:02","Easy","0.75x","a7bb72d767372309","Mẫu câu want to, dùng lại trong Speaking Part 1")
add(1,2,"B","What day is it today?","A1","1:32","Easy","0.75x","day-what-day-is-it-today-its-wednesday-easy-dialogue-english-video-for-kids","Hội thoại ngắn về thứ trong tuần")
add(1,3,"A","Weather: Describing the Weather","A2","1:22","Normal","0.75x","weather-describing-the-weather","Lần đầu thử Normal. Từ vựng thời tiết, chủ đề Part 1")
add(1,3,"B","The Frightened Lion","A2","2:42","Normal","0.75x","the-frightened-lion","Truyện ngắn")
add(1,4,"A","I Want It That Way (Brooklyn Nine-Nine)","A2","1:28","Normal","1x","i-want-it-that-way-brooklyn-nine-nine","Lần đầu thử 1x. Cảnh hài, giọng Mỹ")
add(1,4,"B","Love mom","A2","2:24","Normal","1x","love-mom","Chủ đề Family. Thứ Sáu: kiểm tra cuối tháng")
# Tháng 2: A2
add(2,5,"A","Valentine's Day Story","A2","2:59","Normal","1x","valentines-day-story-culture-and-history-stories-for-kids","Bỏ hẳn Easy từ tháng này")
add(2,5,"B","The Chicken and the Frog","A2","1:03","Normal","1x","a7743affb39e122c","")
add(2,6,"A","A1 Listening Practice: Daily Routine","A1","4:46","Normal","1x","a1-english-listening-practice-daily-routine","Bài dài, tập nghe lâu. Chủ đề Part 1. Chưa xong thì làm tiếp Thứ Sáu")
add(2,6,"B","When 'tell' doesn't mean 'tell'","A2","1:02","Normal","1x","when-tell-doesnt-mean-tell-english-in-a-minute","BBC, giọng Anh")
add(2,7,"A","The Boy and the Heron trailer","A2","1:56","Normal","1x","the-boy-and-the-heron-official-english-trailer","Phim hoạt hình Nhật lồng tiếng Anh")
add(2,7,"B","April Fools","A2","2:18","Normal","1x","april-fools","")
add(2,8,"A","Prepositions of Place in Conversation","A2","2:56","Normal","1x","prepositions-of-place-in-english-conversation-learn-grammar-vocabulary","Giới từ vị trí, dùng cho Listening Part 2 (bản đồ)")
add(2,8,"B","English in a Minute: Long Shot","A2","1:00","Normal","1x","english-in-a-minute-long-shot","Thứ Sáu: kiểm tra cuối tháng")
# Tháng 3: B1
add(3,9,"A","A Fun Way to Introduce Ourselves","B1","0:58","Hard","1x","a3f894b6372bd9e8","Clip dưới 1 phút: thử Hard")
add(3,9,"B","Eating Like a Bird?","B1","1:15","Normal","1x","eating-like-a-bird","")
add(3,10,"A","Who I'd Like to Meet","B1","1:05","Normal","1x","613136254d788285","Hội thoại kiểu Part 2. Sau khi shadow, tự nói 1 phút cùng câu hỏi")
add(3,10,"B","My Love for Flying","B1","0:57","Hard","1x","2c96b752d3117026","Chủ đề Part 2: sở thích")
add(3,11,"A","How To Wake Up Better","B1","2:13","Normal","1x","how-to-wake-up-better","Thói quen, Part 1")
add(3,11,"B","Why do people work?","B1","2:00","Normal","1x","why-do-people-work","Công việc, Part 3")
add(3,12,"A","Hanoi during Christmas","B1","2:14","Normal","1x","hanoi-during-christmas-vietnam-today","Mô tả thành phố, nơi chốn")
add(3,12,"B","The Value of Good Advice","B1","1:00","Hard","1x","15e0b613ee02c84e","Chủ đề Part 2: lời khuyên. Thứ Sáu: kiểm tra cuối tháng")
# Tháng 4: đề Cambridge
add(4,13,"A","Cam 17 Test 4 Part 1","B1","3:41","Hard","1x","cam-17-test-4-part-1","Part 1: chép đúng tên, số. Chưa xong thì làm tiếp Thứ Sáu")
add(4,13,"B","Cam 18 Test 4 Part 1","B1","3:56","Hard","1x","cam-18-test-4-part-1","Shadow 5 câu có đáp án")
add(4,14,"A","Cam 17 Test 1 Part 1","B1","4:04","Hard","1x","cam-17-test-1-part-1","Chú ý đánh vần tên, số điện thoại")
add(4,14,"B","Cam 17 Test 1 Part 2","B1","4:30","Normal","1x","cam-17-test-1-part-2","Part 2: một người nói")
add(4,15,"A","Cam 16 Test 1 Part 1","B1","4:10","Hard","1x","cam16-test-1-part-1","")
add(4,15,"B","Cam 18 Test 3 Part 2","B1","5:27","Normal","1x","cam-18-test-3-part-2","Bài dài nhất. Chưa xong thì làm tiếp Thứ Sáu")
add(4,16,"A","Cam 17 Test 3 Part 1","B1","4:12","Hard","1x","cam-17-test-3-part-1","Part 1 cuối cùng")
add(4,16,"B","Cam 17 Test 3 Part 2","B1","khoảng 5:00","Normal","1x","cam-17-test-3-part-2","Cùng đề với bài A. Thứ Sáu: kiểm tra cuối khóa, làm lại Cam 17 Test 4 Part 1 mức Hard")


SO_CAU = [14, 12, 16, 7, 16, 31, 27, 28, 27, 20, 69, 16, 29, 31, 37, 18, 20, 21, 20, 20, 33, 26, 20, 20, 57, 60, 65, 36, 81, 51, 72, 53]
for _x, _n in zip(L, SO_CAU):
    _x["so_cau"] = _n
    # Tháng 4 chỉ shadow 5 câu có đáp án mỗi bài
    _x["cau_shadow"] = 5 if _x["thang"] == 4 else _n
    _x["link_dictation"] = BASE.format("dictation", _x["slug"])
    _x["link_shadowing"] = BASE.format("shadowing", _x["slug"])
assert len(L) == 32
