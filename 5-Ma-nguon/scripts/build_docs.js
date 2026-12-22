// Tạo các tài liệu Word của bộ Parroto: lộ trình, hướng dẫn giáo viên, quy trình, mẫu tin nhắn, đọc trước.
// Chạy: node build_docs.js <thư mục đầu ra>   (cần lessons.json cùng thư mục, tạo từ lessons.py)
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, LevelFormat, ExternalHyperlink, PageOrientation, BorderStyle, Footer, PageNumber,
} = require("docx");

const OUT = process.argv[2] || ".";
const L = JSON.parse(fs.readFileSync(path.join(__dirname, "lessons.json"), "utf8"));
const FONT = "Arial";
const NAVY = "262B52", ICE = "EEF1FA", GRID = "C9CFE3", GREY = "5E6380", LINK = "1F5FBF";
const VERSION = "Phiên bản 20/11/2026";

// ---------- helpers ----------
const run = (t, o = {}) => new TextRun({ text: t, font: FONT, size: o.size || 21, bold: o.bold, italics: o.italics, color: o.color });
const link = (t, url, o = {}) => new ExternalHyperlink({ link: url, children: [new TextRun({ text: t, font: FONT, size: o.size || 21, color: LINK, underline: {} })] });
function P(parts, o = {}) {
  if (typeof parts === "string") parts = [run(parts, o)];
  return new Paragraph({ children: parts, spacing: { after: o.after ?? 120, before: o.before ?? 0 }, alignment: o.align, keepNext: o.keepNext });
}
const H1 = (t) => new Paragraph({ heading: "Heading1", children: [new TextRun({ text: t })] });
const H2 = (t) => new Paragraph({ heading: "Heading2", children: [new TextRun({ text: t })] });
const Title = (t) => new Paragraph({ heading: "Title", children: [new TextRun({ text: t })] });
const Sub = (t) => P([run(t, { color: GREY, italics: true })], { after: 240 });
const bullet = (parts, lvl = 0) => new Paragraph({ numbering: { reference: "bul", level: lvl }, spacing: { after: 60 },
  children: typeof parts === "string" ? [run(parts)] : parts });
let numRef = 0;
function numbered(items) {
  const ref = "num" + (numRef++);
  numberingConfigs.push({ reference: ref, levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 440, hanging: 300 } } } }] });
  return items.map((it) => new Paragraph({ numbering: { reference: ref, level: 0 }, spacing: { after: 80 },
    children: typeof it === "string" ? [run(it)] : it }));
}
const numberingConfigs = [
  { reference: "bul", levels: [
    { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 440, hanging: 260 } } } },
    { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 880, hanging: 260 } } } },
  ] },
];
const border = { style: BorderStyle.SINGLE, size: 4, color: GRID };
const borders = { top: border, bottom: border, left: border, right: border };
function cellParas(v, header) {
  // v: string | array of runs | array of arrays (paragraphs)
  if (typeof v === "string") return [new Paragraph({ children: [run(v, { bold: header, color: header ? "FFFFFF" : undefined, size: 19 })] })];
  if (Array.isArray(v) && v.length && Array.isArray(v[0])) return v.map((p) => new Paragraph({ children: p, spacing: { after: 40 } }));
  return [new Paragraph({ children: v })];
}
function table(widths, header, rows, o = {}) {
  const total = widths.reduce((a, b) => a + b, 0);
  const mk = (cells, isH, shade) => new TableRow({ tableHeader: isH, cantSplit: true, children: cells.map((c, i) => new TableCell({
    width: { size: widths[i], type: WidthType.DXA }, borders,
    shading: isH ? { type: ShadingType.CLEAR, color: "auto", fill: NAVY } : shade ? { type: ShadingType.CLEAR, color: "auto", fill: ICE } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: cellParas(c, isH) })) });
  return new Table({ width: { size: total, type: WidthType.DXA }, columnWidths: widths,
    rows: [mk(header, true), ...rows.map((r, i) => mk(r, false, o.zebra && i % 2 === 1))] });
}
const gap = () => P("", { after: 60 });
const small = (t) => run(t, { size: 18, color: GREY });

function doc(children, o = {}) {
  const land = o.landscape;
  return new Document({
    creator: "Mr Michael", title: o.title,
    styles: {
      default: { document: { run: { font: FONT, size: 21 } } },
      paragraphStyles: [
        { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", run: { font: FONT, size: 40, bold: true, color: NAVY }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
        { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 30, bold: true, color: NAVY }, paragraph: { spacing: { before: 320, after: 120 }, keepNext: true, outlineLevel: 0 } },
        { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 24, bold: true, color: NAVY }, paragraph: { spacing: { before: 220, after: 100 }, keepNext: true, outlineLevel: 1 } },
      ],
    },
    numbering: { config: numberingConfigs },
    sections: [{
      properties: { page: { size: { width: 11906, height: 16838, orientation: land ? PageOrientation.LANDSCAPE : PageOrientation.PORTRAIT },
        margin: { top: 1000, bottom: 1000, left: 1100, right: 1100 } } },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
        new TextRun({ text: (o.title || "") + "  ·  " + VERSION + "  ·  trang ", font: FONT, size: 16, color: GREY }),
        new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 16, color: GREY })] })] }) },
      children,
    }],
  });
}
async function save(d, name) {
  const buf = await Packer.toBuffer(d);
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, name), buf);
  console.log("wrote", name);
}

// ---------- dữ liệu dùng chung ----------
const byWeek = (w, ab) => L.find((x) => x.tuan === w && x.bai === ab);
const WEEK_NOTE = {
  1: "Easy, 0.75x", 2: "Easy, 0.75x", 3: "Lần đầu thử Normal, vẫn 0.75x", 4: "Lần đầu thử 1x. Thứ Sáu: kiểm tra cuối tháng",
  5: "Bỏ hẳn Easy từ tháng này", 6: "Daily Routine dài gần 5 phút, chủ đề Part 1. Chưa xong thì làm tiếp Thứ Sáu",
  7: "Trailer phim hoạt hình Nhật lồng tiếng Anh", 8: "Giới từ vị trí cho Listening Part 2 (bản đồ). Thứ Sáu: kiểm tra cuối tháng",
  9: "Fun Way dưới 1 phút: thử Hard", 10: "Chủ đề Part 2: người, sở thích. Flying dùng Hard. Sau khi shadow, tự nói 1 phút cùng câu hỏi",
  11: "Chủ đề Part 1 và 3: thói quen, công việc", 12: "Good Advice dùng Hard. Thứ Sáu: kiểm tra cuối tháng",
  13: "Part 1: hội thoại điền form, chép đúng tên và số. Shadowing 5 câu có đáp án", 14: "Chú ý đánh vần tên, số điện thoại. Part 2 dùng Normal",
  15: "Bài B dài nhất khóa, chưa xong thì làm tiếp Thứ Sáu", 16: "Hai phần của cùng một đề. Thứ Sáu: kiểm tra cuối khóa",
};
const MONTHS = [
  { m: 1, name: "Tháng 1: tạo thói quen (A1 lên A2)", lead: "Bài hát hoạt hình, hội thoại ngắn, truyện và sitcom. Câu ngắn, lặp lại nhiều, học sinh làm đúng ngay từ ngày đầu. Easy tuần 1 và 2, Normal từ tuần 3, tốc độ 1x từ tuần 4." },
  { m: 2, name: "Tháng 2: nghe dài hơn (A2)", lead: "Dictation Normal, tốc độ 1x. Clip dài nhất tháng là Daily Routine (4:46, 69 câu), làm chưa xong thì làm tiếp Thứ Sáu." },
  { m: 3, name: "Tháng 3: hội thoại B1 về chủ đề Speaking", lead: "Dictation Normal, clip dưới 1 phút thử Hard. Nhiều bài là hội thoại kiểu podcast trả lời đúng dạng câu hỏi Speaking Part 2. Sau khi shadow, học sinh tự nói 1 phút cùng câu hỏi đó." },
  { m: 4, name: "Tháng 4: bài nghe Cambridge IELTS (B1)", lead: "Audio thật trong sách Cambridge IELTS 16 đến 18, mỗi bài 3.5 đến 5.5 phút. Ngày Dictation cần 20 đến 25 phút, chưa xong thì làm tiếp Thứ Sáu. Part 1 dùng Hard vì phải chép đúng tên riêng, số, ngày tháng. Part 2 dùng Normal. Shadowing chỉ cần 5 câu có chứa đáp án." },
];
const MONTH_TESTS = [
  ["1 (Thứ Sáu tuần 4)", "Do You Like Pizza?", "Hard, tốc độ 1x"],
  ["2 (Thứ Sáu tuần 8)", "Valentine's Day Story", "Hard"],
  ["3 (Thứ Sáu tuần 12)", "A Fun Way to Introduce Ourselves", "Hard"],
  ["4 (Thứ Sáu tuần 16)", "Cam 17 Test 4 Part 1", "Hard, so với lần làm ở tuần 13"],
];
const WEEK_ROWS = [
  ["Thứ Hai", "Dictation bài A", "Chế độ và tốc độ theo tuần, không dùng Hiện tất cả từ. Ghi 3 đến 5 từ nghe sai vào vở"],
  ["Thứ Ba", "Shadowing bài A", "Bật Tự động dừng, mỗi câu ghi âm tối đa 3 lần"],
  ["Thứ Tư", "Dictation bài B", "Như Thứ Hai"],
  ["Thứ Năm", "Shadowing bài B", "Như Thứ Ba"],
  ["Thứ Sáu", "Ôn và bù", "Làm nốt phần chưa xong. Xong hết thì shadow lại cả bài khó hơn trong tuần, không dừng"],
];
const sumCau = (m) => L.filter((x) => x.thang === m).reduce((a, x) => a + x.so_cau, 0);

// =====================================================================
// 1. LỘ TRÌNH
// =====================================================================
async function loTrinh() {
  const W = [800, 5300, 5300, 3240]; // landscape A4 content ~14640
  const c = [];
  c.push(Title("Lộ trình Parroto 4 tháng cho band 4.5"));
  c.push(Sub(VERSION + ". Soạn bởi Mr Michael (ThS. BS. Nguyễn Mạnh Cường)."));
  c.push(P("Mỗi tuần 2 video, mỗi video làm cả Dictation (nghe chép) và Shadowing (nói nhại theo). Mỗi ngày khoảng 15 phút, 5 ngày một tuần, trong 16 tuần, tổng 32 video. Mỗi tháng lên một bậc: tháng 1 bài hát và clip vui A1, tháng 2 truyện và trailer A2, tháng 3 hội thoại B1 về chủ đề IELTS Speaking, tháng 4 bài nghe Cambridge IELTS Part 1 và Part 2. Tất cả bài đều miễn phí (không có nhãn PRO), kiểm tra ngày 20/11/2026."));
  c.push(H1("Lịch một tuần"));
  c.push(P("Mỗi video học 2 ngày liền: hôm trước nghe chép, hôm sau nói theo cùng video đó. Ngày Shadowing học sinh đã biết hết từ, nên chỉ cần tập trung vào âm và ngữ điệu."));
  c.push(table([2000, 3000, 9640], ["Ngày", "Việc", "Cách làm"], WEEK_ROWS));
  c.push(P("Bài dưới 2 phút xong trong 15 phút. Bài dài (Daily Routine, đề Cambridge) cần 20 đến 25 phút, hoặc làm tiếp vào Thứ Sáu.", { before: 120 }));
  c.push(H1("Bốn tháng"));
  c.push(table([1700, 1500, 3700, 2700, 1800, 1200, 2040],
    ["Tháng", "Cấp độ bài", "Loại bài", "Dictation", "Tốc độ", "Số câu", "Cuối tháng"], [
      ["1 (tuần 1 đến 4)", "A1 lên A2", "Bài hát hoạt hình, hội thoại ngắn, truyện, sitcom", "Easy tuần 1 và 2, Normal từ tuần 3", "0.75x, 1x từ tuần 4", String(sumCau(1)), "8 bài, chuỗi 20 ngày"],
      ["2 (tuần 5 đến 8)", "A2", "Truyện, trailer phim hoạt hình, bài nghe dài về chủ đề quen", "Normal", "1x", String(sumCau(2)), "16 bài, chuỗi 40 ngày"],
      ["3 (tuần 9 đến 12)", "B1", "Hội thoại kiểu podcast về chủ đề Speaking, đời sống", "Normal, Hard với clip dưới 1 phút", "1x", String(sumCau(3)), "24 bài, chuỗi 60 ngày"],
      ["4 (tuần 13 đến 16)", "B1, đề thật", "Cambridge IELTS 16 đến 18, Part 1 và Part 2", "Hard cho Part 1, Normal cho Part 2", "1x", String(sumCau(4)), "32 bài, chuỗi 80 ngày"],
    ]));
  c.push(P("Nếu lớp thấy bài tháng 1 quá trẻ con, có thể bắt đầu thẳng từ tuần 3. Tháng 4 chỉ nên bắt đầu khi học sinh đã làm Normal ổn ở tháng 3.", { before: 120 }));
  for (const mo of MONTHS) {
    c.push(H1(mo.name));
    c.push(P(mo.lead));
    const rows = [];
    for (let w = (mo.m - 1) * 4 + 1; w <= mo.m * 4; w++) {
      const cell = (x) => [
        [link(x.ten, x.link_dictation, { size: 19 })],
        [small(`${x.cap}, ${x.do_dai}, ${x.so_cau} câu. Dictation ${x.che_do}, ${x.toc_do}. `), link("Mở Shadowing", x.link_shadowing, { size: 18 })],
      ];
      rows.push([String(w), cell(byWeek(w, "A")), cell(byWeek(w, "B")), WEEK_NOTE[w]]);
    }
    c.push(table(W, ["Tuần", "Bài A: Thứ Hai Dictation, Thứ Ba Shadowing", "Bài B: Thứ Tư Dictation, Thứ Năm Shadowing", "Ghi chú"], rows, { zebra: true }));
    c.push(P([small("Tên bài mở chế độ Dictation. Mở Shadowing là cùng video ở chế độ Shadowing.")], { before: 80 }));
  }
  c.push(H1("Kiểm tra cuối tháng"));
  c.push(P("Thứ Sáu tuần cuối mỗi tháng, học sinh làm lại bài đầu tiên của tháng ở mức khó hơn một bậc, rồi chụp màn hình phần trăm Bản chép gửi giáo viên. Bài đầu tháng giờ thấy dễ, nên học sinh tự thấy mình tiến bộ."));
  c.push(table([3600, 6000, 5040], ["Cuối tháng", "Làm lại bài", "Mức"], MONTH_TESTS));
  c.push(H1("Mẹo giữ thói quen"));
  ["Học cùng một giờ mỗi ngày, gắn với việc đã quen làm (ví dụ ngay sau bữa tối).",
   "Hết 15 phút thì dừng, kể cả khi chưa xong bài. Thứ Sáu làm bù.",
   "Bỏ 1 ngày được, không bỏ 2 ngày liền.",
   "Cuối tuần gửi câu thích nhất vào nhóm lớp. Giáo viên chọn 1 câu hay nhất để cả lớp shadow chung.",
   "Dùng tai nghe có micro, học trên app điện thoại nếu không có máy tính."].forEach((t) => c.push(bullet(t)));
  await save(doc(c, { landscape: true, title: "Lộ trình Parroto 4 tháng" }), "Lo-trinh-Parroto-4-thang.docx");
}

// =====================================================================
// 2. HƯỚNG DẪN GIÁO VIÊN
// =====================================================================
async function huongDanGV() {
  const c = [];
  c.push(Title("Hướng dẫn cho giáo viên"));
  c.push(Sub("Chương trình luyện nghe nói 16 tuần trên Parroto cho lớp IELTS band 4.5. " + VERSION + "."));
  c.push(P("Học sinh luyện Dictation (nghe chép) và Shadowing (nói nhại theo) trên parroto.app, mỗi tuần 2 video, khoảng 15 phút mỗi ngày. Giáo viên không cần tài khoản trả phí và không cần học sinh nộp bài. Mỗi Chủ nhật, giáo viên mở hồ sơ công khai của từng em, đọc 2 con số rồi nhập vào bảng theo dõi. Một lớp 20 em mất khoảng 15 phút mỗi tuần."));

  c.push(H1("1. Chuẩn bị cho lớp mới"));
  c.push(P("Làm một lần, khoảng 30 phút, nên xong trước Thứ Hai tuần 1."));
  c.push(...numbered([
    [run("Đọc "), run("Lo-trinh-Parroto-4-thang.pdf", { bold: true }), run(" và chọn ngày bắt đầu. Tuần 1 luôn bắt đầu vào Thứ Hai.")],
    [run("Tạo form nộp link hồ sơ. Vào script.google.com, bấm Dự án mới, dán toàn bộ file "), run("tao_form_parroto.gs", { bold: true }),
      run(". Sửa danh sách lớp ở dòng LOP đầu file, bấm Lưu, chọn hàm taoFormParroto rồi bấm Chạy. Lần đầu Google hỏi quyền: chọn tài khoản, Advanced, Go to project, Allow. Mở Nhật ký thực thi để lấy 3 link: link gửi học sinh, link sửa form, link Google Sheet câu trả lời.")],
    "Không muốn chạy script thì tự tạo Google Form 3 câu: Họ và tên, Lớp, Link profile Parroto (thêm kiểm tra câu trả lời phải chứa parroto.app). Liên kết form với một Google Sheet.",
    [run("Tải "), run("Huong-dan-Parroto.pdf", { bold: true }), run(" lên Google Drive, chia sẻ ở chế độ Bất kỳ ai có đường liên kết. Muốn sửa slide (ví dụ đổi link form trên slide 11) thì sửa file .pptx rồi xuất lại PDF.")],
    [run("Mở "), run("Bang-theo-doi-hoc-vien.xlsx", { bold: true }), run(", sheet Huong dan, đổi tên lớp ở ô C26 đến C30. Xóa dòng ví dụ (dòng 5) ở sheet Nhap so lieu.")],
    [run("Gửi tin nhắn số 0 trong "), run("Mau-tin-nhan-16-tuan.docx", { bold: true }), run(" (tạo tài khoản và nộp form), thay link form và link hướng dẫn.")],
    "Nếu được, dành 5 phút trong buổi học đầu cho học sinh làm thử 3 câu Dictation mức Easy và 3 câu Shadowing ngay tại lớp. Học sinh làm thử một lần ở lớp thì ở nhà ít vướng hơn hẳn.",
    "Sau 2 đến 3 ngày, mở Google Sheet câu trả lời, chép họ tên, lớp, link vào sheet Nhap so lieu. Em nào đã dùng Parroto từ trước thì mở hồ sơ, ghi số câu hiện có vào 2 cột Ban đầu.",
  ]));

  c.push(H1("2. Việc mỗi tuần"));
  c.push(table([1900, 4200, 3536], ["Khi nào", "Việc", "Dùng file"], [
    ["Thứ Hai sáng", "Gửi tin nhắn tuần vào nhóm lớp", "Mau-tin-nhan-16-tuan.docx"],
    ["Thứ Tư (tùy)", "Nhắc ngắn: đã qua video 2 của tuần", "Gõ tay, 1 câu"],
    ["Chủ nhật tối", "Mở hồ sơ từng em, nhập số câu Dictation và Shadowing", "Bang-theo-doi-hoc-vien.xlsx, sheet Nhap so lieu"],
    ["Chủ nhật tối", "Xem kết quả, khen cả lớp, nhắn riêng em chưa đạt", "Sheet Ket qua, Tong hop lop. Mẫu nhắc riêng trong file tin nhắn"],
  ]));

  c.push(H1("3. Đọc hồ sơ Parroto"));
  c.push(P("Mở link hồ sơ học sinh đã nộp, không cần đăng nhập. Thẻ hồ sơ hiện những mục sau."));
  c.push(table([3200, 6436], ["Mục trên hồ sơ", "Ý nghĩa"], [
    ["Số cạnh ngọn lửa", "Chuỗi ngày học liên tiếp hiện tại"],
    ["Chuỗi dài nhất", "Chuỗi ngày liên tiếp dài nhất từ trước tới giờ"],
    ["Tổng thời gian học", "Tổng thời gian trên Parroto, kể cả bài ngoài lộ trình"],
    ["Hoạt động cuối", "Lần học gần nhất (ví dụ 2 ngày trước)"],
    ["Tab NGHE CHÉP, Tổng số câu", "Số câu đã nghe chép, tích lũy. Nhập vào cột Dictation"],
    ["Tab NHẠI THEO, Tổng số câu", "Bấm tab Nhại theo trên thẻ hồ sơ để xem. Nhập vào cột Shadowing"],
  ]));
  c.push(P("Hồ sơ công khai không ghi tên bài hay ngày làm từng bài. Vì vậy bảng theo dõi lấy số câu tăng thêm trong tuần rồi so với mục tiêu tuần. Muốn chắc học sinh làm đúng bài, nhờ em chụp màn hình cột Bản chép của bài trong tuần.", { before: 120 }));
  c.push(P("Link đúng có dạng parroto.app/vi/profile/ kèm một dãy mã. Link chỉ có parroto.app/vi/profile là học sinh copy sai từ thanh địa chỉ. Trang báo hồ sơ riêng tư là học sinh chưa bật Công khai."));

  c.push(H1("4. Đọc kết quả và xử lý"));
  c.push(P("Mục tiêu mỗi tuần là số câu của 2 bài trong tuần đó. Ví dụ tuần 2 là 23 câu Dictation và 23 câu Shadowing. Bảng lấy số câu trên hồ sơ trừ số của lần ghi trước, nên mỗi tuần tính riêng, không cộng dồn. Học sinh bắt đầu trễ vẫn đạt được từ tuần em bắt đầu. Tháng 4 chỉ yêu cầu shadow 5 câu có đáp án mỗi bài."));
  c.push(table([2000, 3600, 4036], ["Kết quả", "Thường là do", "Nên làm"], [
    ["Đạt", "Học đều", "Khen chung trong nhóm lớp (số bạn đạt), không nêu tên bạn chưa đạt"],
    ["Thiếu Shadowing", "Ngại nói, không có micro, học trên điện thoại ở chỗ đông người. Đây là trường hợp hay gặp nhất", "Nhắn riêng, nhắc làm Shadowing 2 bài của tuần, gợi ý dùng tai nghe có micro"],
    ["Thiếu Dictation", "Làm Shadowing trước, bỏ qua Dictation", "Nhắc thứ tự: nghe chép trước, nói theo sau"],
    ["Chưa đạt", "Bài khó, thiếu thời gian, lỗi tài khoản hoặc micro", "Hỏi riêng xem vướng ở đâu. Không giao thêm bài"],
    ["Số câu cao bất thường", "Làm lại nhiều lần hoặc làm bài ngoài lộ trình", "Không sao. Nếu nghi ngờ, xin ảnh chụp Bản chép bài tuần"],
    ["Chưa đạt 2 tuần liền", "Bị đuối", "Cho làm 1 video mỗi tuần trong 2 tuần, sau đó quay lại 2 video"],
  ]));

  c.push(H1("5. Kiểm tra cuối tháng"));
  c.push(P("Thứ Sáu tuần 4, 8, 12 và 16, học sinh làm lại một bài cũ ở mức khó hơn rồi gửi ảnh chụp phần trăm Bản chép. So với lần đầu để thấy tiến bộ."));
  c.push(table([2600, 3900, 3136], ["Cuối tháng", "Làm lại bài", "Mức"], MONTH_TESTS));

  c.push(H1("6. Điều chỉnh lộ trình"));
  ["Parroto có thể đổi một bài sang PRO hoặc gỡ bài. Mở bài trước khi gửi tin nhắn tuần. Bài bị khóa thì thay bằng bài cùng cấp, độ dài gần bằng, không có nhãn PRO.",
   "Đổi bài thì sửa tên và số câu ở sheet Moc tuan của bảng theo dõi. Số câu đếm bằng cách mở bài, cột Bản chép đánh số #1, #2... đến câu cuối.",
   "Lớp yếu hơn band 4.5: làm tháng 1 thêm 2 tuần, hoặc giữ 0.75x đến hết tháng 2.",
   "Lớp khá hơn: bắt đầu từ tuần 3, hoặc dùng Normal ngay từ tuần 1.",
   "Mỗi bài đều có cả chế độ Dictation và Shadowing với cùng một mã bài trong link, chỉ khác chữ dictation hay shadowing."].forEach((t) => c.push(bullet(t)));

  c.push(H1("7. Câu hỏi thường gặp"));
  c.push(table([3600, 6036], ["Vấn đề", "Cách xử lý"], [
    ["Học sinh không có máy tính", "Dùng app Parroto trên điện thoại (App Store, Google Play), đăng nhập cùng tài khoản"],
    ["Đăng nhập Google hoặc Apple bị lỗi", "Đăng nhập bằng email"],
    ["Bấm Ghi âm không có tiếng", "Cho phép trình duyệt dùng micro (biểu tượng ổ khóa cạnh địa chỉ web), kiểm tra micro tai nghe"],
    ["Video quá nhanh", "Bấm 1x để giảm xuống 0.75x hoặc 0.5x"],
    ["Học trên app và web khác tiến độ", "Đăng nhập cùng một tài khoản trên cả hai"],
    ["Không mở được link hồ sơ", "Học sinh đổi Quyền riêng tư hồ sơ sang Công khai, bấm Chia sẻ để lấy link, nộp lại form"],
    ["Bấm con mắt hoặc Hiện tất cả từ", "Được, nhưng từ bị lộ tính là lỗi. Chỉ dùng khi đã nghe 3 lần vẫn không ra"],
  ]));
  c.push(P([small("Giao diện và danh sách bài của Parroto có thể thay đổi. Thông tin trong tài liệu này kiểm tra ngày 20/11/2026.")], { before: 160 }));
  await save(doc(c, { title: "Hướng dẫn cho giáo viên" }), "Huong-dan-giao-vien.docx");
}

// =====================================================================
// 3. QUY TRÌNH VẬN HÀNH (1 đến 2 trang)
// =====================================================================
async function quyTrinh() {
  const c = [];
  c.push(Title("Quy trình vận hành"));
  c.push(Sub("Bản tóm tắt 1 trang để in. Chi tiết xem Huong-dan-giao-vien. " + VERSION + "."));
  const block = (h, items) => { c.push(H2(h)); items.forEach((t) => c.push(bullet(t))); };
  block("Trước tuần 1 (một lần)", [
    "Chọn ngày bắt đầu (Thứ Hai).",
    "Tạo Google Form nộp link hồ sơ (tao_form_parroto.gs) và Google Sheet câu trả lời.",
    "Đưa Huong-dan-Parroto.pdf lên Drive, chia sẻ bằng link.",
    "Đổi tên lớp trong Bang-theo-doi-hoc-vien.xlsx, xóa dòng ví dụ.",
    "Gửi tin nhắn số 0: tạo tài khoản, bật hồ sơ Công khai, nộp form.",
    "Cho học sinh làm thử 3 câu Dictation và 3 câu Shadowing tại lớp (nếu có buổi học).",
  ]);
  block("Mỗi tuần", [
    "Thứ Hai: mở thử 2 bài của tuần (còn miễn phí không), gửi tin nhắn tuần.",
    "Thứ Tư: nhắc ngắn nếu cần.",
    "Chủ nhật: chép link mới từ sheet câu trả lời. Mở hồ sơ từng em, nhập Tổng số câu tab NGHE CHÉP vào cột Dictation, tab NHẠI THEO vào cột Shadowing.",
    "Chủ nhật: xem sheet Ket qua. Khen chung cả lớp, nhắn riêng em Thiếu Shadowing hoặc Chưa đạt.",
  ]);
  block("Cuối mỗi tháng (Thứ Sáu tuần 4, 8, 12)", [
    "Gửi tin kiểm tra cuối tháng: làm lại bài đầu tháng ở mức khó hơn, chụp phần trăm Bản chép.",
    "Gom ảnh chụp, ghi phần trăm vào cột ghi chú hoặc sổ lớp.",
    "Xem sheet Tong hop lop: nếu dưới một nửa lớp đạt 2 tuần liền, cân nhắc giữ nguyên mức khó thêm 1 tuần.",
  ]);
  block("Cuối khóa (tuần 16)", [
    "Thứ Sáu: kiểm tra cuối khóa, làm lại Cam 17 Test 4 Part 1 mức Hard, so phần trăm với tuần 13.",
    "Tổng kết số tuần đạt của từng em (cột Số tuần đạt), khen em đạt từ 12 tuần trở lên.",
  ]);
  c.push(H2("Mục tiêu từng tuần (số câu Dictation / Shadowing làm thêm trong tuần)"));
  const mocNC = [], mocNT = []; let a = 0, b = 0;
  for (let w = 1; w <= 16; w++) {
    const x = byWeek(w, "A"), y = byWeek(w, "B");
    mocNC.push(x.so_cau + y.so_cau); mocNT.push(x.cau_shadow + y.cau_shadow);
  }
  const rows = [];
  for (let i = 0; i < 4; i++) rows.push([`Tháng ${i + 1}`, ...[0, 1, 2, 3].map((j) => `${mocNC[i * 4 + j]} / ${mocNT[i * 4 + j]}`)]);
  c.push(table([1800, 1959, 1959, 1959, 1959], ["", "Tuần 1 của tháng", "Tuần 2", "Tuần 3", "Tuần 4"], rows));
  await save(doc(c, { title: "Quy trình vận hành" }), "Quy-trinh-van-hanh.docx");
}

// =====================================================================
// 4. MẪU TIN NHẮN
// =====================================================================
const STUDENT_NOTE = {
  1: "Tuần đầu để Easy cho quen. Hạn chế bấm con mắt vì từ bị lộ sẽ tính là lỗi.",
  2: "Nhớ làm cả Shadowing, [GV] xem được số câu nhại theo trên hồ sơ của từng em.",
  3: "Tuần này chuyển sang mức Normal, vẫn để tốc độ 0.75x.",
  4: "Tuần này lên tốc độ 1x. Thứ Sáu kiểm tra cuối tháng: làm lại Do You Like Pizza? mức Hard, tốc độ 1x, chụp phần trăm Bản chép gửi [GV].",
  5: "Từ tháng này bỏ hẳn Easy, dùng Normal.",
  6: "Daily Routine dài gần 5 phút, chưa xong thì làm tiếp Thứ Sáu.",
  7: "Tuần này là 2 bài vui, làm đủ cả Shadowing nha.",
  8: "Thứ Sáu kiểm tra cuối tháng: làm lại Valentine's Day Story mức Hard, chụp phần trăm Bản chép gửi [GV].",
  9: "Bài 1 dưới 1 phút nên thử mức Hard (gõ cả câu).",
  10: "Shadow xong Who I'd Like to Meet thì tự nói 1 phút trả lời cùng câu hỏi đó.",
  11: "Hai bài này là chủ đề hay gặp trong Speaking Part 1 và Part 3, ghi lại vài cụm hay dùng được.",
  12: "Thứ Sáu kiểm tra cuối tháng: làm lại A Fun Way to Introduce Ourselves mức Hard, chụp phần trăm Bản chép gửi [GV].",
  13: "Từ tuần này là bài nghe Cambridge thật. Part 1 dùng Hard, chép đúng tên và số. Shadowing chỉ cần 5 câu có đáp án. Ngày Dictation cần khoảng 20 đến 25 phút.",
  14: "Bài 2 là Part 2, dùng Normal.",
  15: "Bài 2 dài nhất khóa, chưa xong thì làm tiếp Thứ Sáu.",
  16: "Thứ Sáu kiểm tra cuối khóa: làm lại Cam 17 Test 4 Part 1 mức Hard, không bấm con mắt, chụp phần trăm Bản chép gửi [GV].",
};
async function tinNhan() {
  const c = [];
  const msg = (lines) => {
    lines.forEach((t, i) => c.push(new Paragraph({ spacing: { after: 20 }, shading: { type: ShadingType.CLEAR, color: "auto", fill: "F4F6FB" },
      indent: { left: 200, right: 200 }, children: [run(t, { size: 20 })] })));
    c.push(gap());
  };
  c.push(Title("Mẫu tin nhắn 16 tuần"));
  c.push(Sub(VERSION + ". Copy nguyên khung, thay các chỗ trong ngoặc vuông."));
  c.push(P("Thay [TÊN LỚP] bằng tên lớp, [GV] bằng cách học sinh gọi giáo viên (Mr, cô, thầy...), [LINK FORM] bằng link form nộp hồ sơ, [LINK HƯỚNG DẪN] bằng link file Huong-dan-Parroto.pdf trên Drive. Trước khi gửi, mở thử 2 link bài của tuần để chắc bài vẫn miễn phí."));
  c.push(H1("0. Tạo tài khoản và nộp link hồ sơ"));
  c.push(P("Gửi trước Thứ Hai tuần 1."));
  msg([
    "[TÊN LỚP] ơi, từ tuần này lớp mình luyện nghe nói mỗi ngày trên Parroto nhé. Hướng dẫn có hình từng bước ở đây: [LINK HƯỚNG DẪN]",
    "- Vào parroto.app, tạo tài khoản rồi đăng nhập",
    "- Vào Hồ sơ, đổi tên thành họ tên thật, chỉnh Quyền riêng tư thành Công khai",
    "- Bấm nút Chia sẻ trong Hồ sơ để copy link hồ sơ",
    "- Điền form này: [LINK FORM] (Họ và tên, Lớp, Link profile vừa copy)",
    "Nhớ dán link từ nút Chia sẻ, đừng copy link trên thanh địa chỉ. Nộp form trước tối Chủ nhật nha!",
  ]);
  for (let w = 1; w <= 16; w++) {
    const a = byWeek(w, "A"), b = byWeek(w, "B");
    c.push(H2(`Tuần ${w}: gửi Thứ Hai`));
    msg([
      `[TÊN LỚP] ơi, tuần ${w} Parroto mình làm 2 video này nhé:`,
      `- Thứ Hai, Thứ Ba: ${a.ten} (Dictation mức ${a.che_do}, tốc độ ${a.toc_do})`,
      `Dictation ${a.link_dictation}`,
      `Shadowing ${a.link_shadowing}`,
      `- Thứ Tư, Thứ Năm: ${b.ten} (Dictation mức ${b.che_do}, tốc độ ${b.toc_do})`,
      `Dictation ${b.link_dictation}`,
      `Shadowing ${b.link_shadowing}`,
      `- Thứ Sáu làm nốt phần còn thiếu.`,
      `- ${STUDENT_NOTE[w]}`,
    ]);
  }
  c.push(H1("Tin nhắn Chủ nhật và nhắc riêng"));
  c.push(H2("Khen chung cả lớp"));
  msg(["[TÊN LỚP] ơi, tuần [SỐ] có [X]/[Y] bạn làm đủ cả Dictation và Shadowing. Giữ nhịp này nha, tuần sau mình tiếp tục!"]);
  c.push(H2("Thiếu Shadowing (nhắn riêng)"));
  msg(["[Tên] ơi, tuần này em nghe chép đủ rồi, còn Shadowing mới được [X] câu. Em làm thêm Shadowing 2 bài của tuần nhé, mỗi câu ghi âm ít nhất 1 lần. Dùng tai nghe có micro sẽ dễ hơn."]);
  c.push(H2("Thiếu Dictation (nhắn riêng)"));
  msg(["[Tên] ơi, em nhớ làm Dictation trước rồi mới Shadowing nhé. Làm Dictation xong thì lúc Shadowing em đã biết hết từ, sẽ dễ hơn nhiều."]);
  c.push(H2("Chưa đạt (nhắn riêng)"));
  msg(["[Tên] ơi, tuần này hồ sơ Parroto của em chưa có nhiều hoạt động. Em đang vướng chỗ nào không (bài khó, máy, micro, thời gian)? Nhắn [GV] để mình chỉnh cho vừa nha."]);
  c.push(H2("Chưa nộp link hồ sơ"));
  msg(["[TÊN LỚP] ơi, bạn nào chưa nộp link hồ sơ Parroto thì nộp ở đây nhé: [LINK FORM]. Nhớ để hồ sơ ở chế độ Công khai."]);
  await save(doc(c, { title: "Mẫu tin nhắn 16 tuần" }), "Mau-tin-nhan-16-tuan.docx");
}

// =====================================================================
// 5. ĐỌC TRƯỚC
// =====================================================================
async function docTruoc() {
  const c = [];
  c.push(Title("Bộ tài liệu Parroto cho lớp IELTS band 4.5"));
  c.push(Sub(VERSION + ". Soạn bởi Mr Michael (ThS. BS. Nguyễn Mạnh Cường)."));
  c.push(P("Bộ này giúp một lớp IELTS khoảng band 4.5 luyện nghe nói 15 phút mỗi ngày trên Parroto (parroto.app, miễn phí) trong 16 tuần. Học sinh làm Dictation (nghe chép) và Shadowing (nói nhại theo), mỗi tuần 2 video. Giáo viên theo dõi qua hồ sơ công khai của từng em, mỗi Chủ nhật khoảng 15 phút cho một lớp."));
  c.push(H1("Trong bộ có gì"));
  c.push(table([3300, 3900, 2436], ["File", "Dùng để", "Dành cho"], [
    ["1-Lo-trinh/Lo-trinh-Parroto-4-thang.pdf (.docx)", "Lộ trình 16 tuần, 32 video có link, lịch một tuần, kiểm tra cuối tháng", "Giáo viên, học sinh"],
    ["1-Lo-trinh/Lich-hoc-Parroto-4-thang.xlsx", "Cùng lộ trình dạng bảng, có số câu từng bài, lọc được", "Giáo viên"],
    ["2-Hoc-sinh/Huong-dan-Parroto.pdf (.pptx)", "12 slide có ảnh: tạo tài khoản, Dictation, Shadowing, nộp link hồ sơ", "Học sinh"],
    ["3-Giao-vien/Huong-dan-giao-vien.docx (.pdf)", "Chuẩn bị lớp mới, việc mỗi tuần, đọc hồ sơ, xử lý từng trường hợp", "Giáo viên"],
    ["3-Giao-vien/Quy-trinh-van-hanh.docx (.pdf)", "Checklist 1 trang để in", "Giáo viên"],
    ["3-Giao-vien/Mau-tin-nhan-16-tuan.docx", "Tin nhắn soạn sẵn cho 16 tuần và các tin nhắc riêng", "Giáo viên"],
    ["3-Giao-vien/Bang-theo-doi-hoc-vien.xlsx", "Nhập số câu trên hồ sơ mỗi Chủ nhật, tự so số câu làm thêm với mục tiêu tuần", "Giáo viên"],
    ["3-Giao-vien/tao_form_parroto.gs", "Script tạo Google Form nộp link hồ sơ và Sheet câu trả lời", "Giáo viên"],
    ["4-AI/Huong-dan-cho-AI.md", "Dán vào Claude, ChatGPT hoặc Gemini để AI soạn tin nhắn, kiểm tra hồ sơ, cập nhật bảng", "Trợ lý AI"],
    ["4-AI/parroto-lop-hoc/", "Cùng nội dung dạng skill của Claude, kèm dữ liệu 32 bài", "Trợ lý AI"],
    ["5-Ma-nguon/", "Script tạo lại các file khi đổi bài, ảnh chụp màn hình Parroto", "Người sửa bộ tài liệu"],
  ]));
  c.push(H1("Bắt đầu trong 30 phút"));
  c.push(...numbered([
    "Đọc Quy-trinh-van-hanh (1 trang) và lướt Lo-trinh-Parroto-4-thang.",
    "Tạo Google Form nộp link hồ sơ (mục 1 của Huong-dan-giao-vien).",
    "Đưa Huong-dan-Parroto.pdf lên Drive, lấy link chia sẻ.",
    "Đổi tên lớp trong Bang-theo-doi-hoc-vien.xlsx.",
    "Gửi tin nhắn số 0, rồi tin nhắn tuần 1 vào Thứ Hai.",
  ]));
  c.push(H1("Lưu ý"));
  ["Tất cả 32 bài miễn phí tại ngày 20/11/2026. Parroto có thể đổi bài sang PRO, nên mở thử bài trước khi gửi tin nhắn tuần.",
   "Bảng theo dõi tính số câu làm thêm mỗi tuần từ số trên hồ sơ, vì hồ sơ công khai không ghi tên bài. Đạt mục tiêu tuần nghĩa là học đủ khối lượng của tuần đó.",
   "Bộ tài liệu dùng tự do cho việc dạy học. Khi chia sẻ lại, giữ tên người soạn."].forEach((t) => c.push(bullet(t)));
  await save(doc(c, { title: "Đọc trước" }), "00-Doc-truoc.docx");
}

(async () => { await loTrinh(); await huongDanGV(); await quyTrinh(); await tinNhan(); await docTruoc(); })();
