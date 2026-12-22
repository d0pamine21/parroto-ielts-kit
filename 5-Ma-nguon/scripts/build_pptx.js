const pptxgen = require("pptxgenjs");
const { applyTheme } = require("/root/.claude/skills/synced/e385c830-7521-4204-9595-32e400064fec_84c831a0-53e7-4788-9866-21e13970bf6c/pptx/scripts/apply_theme.js");

const IMG = "../anh-chup-man-hinh/";  // thư mục ảnh
const THEME = {
  name: "Parroto Lop IELTS",
  headFontFace: "Calibri",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B1F3B", lt1: "FFFFFF", dk2: "262B52", lt2: "EEF1FA",
    accent1: "262B52", accent2: "F2B92C", accent3: "E8590C",
    accent4: "4A8FD9", accent5: "2E9E6B", accent6: "8A8FA8",
    hlink: "4A8FD9", folHlink: "6D5BD0",
  },
};
const HEX = { navy: "262B52", yellow: "F2B92C", orange: "E8590C", ice: "EEF1FA", white: "FFFFFF", ink: "1B1F3B", muted: "5E6380" };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Hướng dẫn dùng Parroto cho lớp IELTS";
pres.author = "ThS. BS. Nguyễn Mạnh Cường";
const C = pres.SchemeColor;

// Layouts
pres.defineSlideMaster({
  title: "TITLE_DARK",
  background: { color: C.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.2, w: 7.4, h: 1.9, fontSize: 44, bold: true, color: C.background1, valign: "bottom" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.7, y: 4.25, w: 7.4, h: 1.4, fontSize: 18, color: C.background2, valign: "top" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "TITLE_ONLY",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 12.3, h: 0.8, fontSize: 32, bold: true, color: C.text2, valign: "middle" }, text: "" } },
  ],
  slideNumber: { x: 12.4, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: C.accent6, align: "right" },
});

// Helpers
function arrow(slide, x1, y1, x2, y2) {
  slide.addShape(pres.shapes.LINE, {
    x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.max(Math.abs(x2 - x1), 0.01), h: Math.max(Math.abs(y2 - y1), 0.01),
    flipH: x2 < x1, flipV: y2 < y1,
    line: { color: HEX.orange, width: 2.5, endArrowType: "triangle" },
    objectName: "Mũi tên",
  });
  // vòng tròn đánh dấu điểm chỉ
  slide.addShape(pres.shapes.OVAL, {
    x: x2 - 0.14, y: y2 - 0.14, w: 0.28, h: 0.28,
    fill: { type: "none" }, line: { color: HEX.orange, width: 2 }, objectName: "Điểm chỉ",
  });
}

function badge(slide, n, x, y) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: 0.42, h: 0.42, fill: { color: C.accent2 }, line: { type: "none" }, objectName: "Số " + n });
  slide.addText(String(n), { x, y, w: 0.42, h: 0.42, fontSize: 14, bold: true, color: C.text2, align: "center", valign: "middle", margin: 0, isTextBox: true });
}

// Callout: rounded box with number + text. Returns anchor point (edge) for the arrow.
function callout(slide, n, text, x, y, w, h, side) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, {
    x, y, w, h, rectRadius: 0.08, fill: { color: C.background2 }, line: { color: "D3D8EA", width: 1 }, objectName: "Chú thích " + n,
  });
  badge(slide, n, x + 0.12, y + (h - 0.42) / 2);
  slide.addText(text, { x: x + 0.64, y: y + 0.05, w: w - 0.76, h: h - 0.1, fontSize: 14, color: C.text1, valign: "middle", margin: 0, isTextBox: true });
  if (side === "left") return [x, y + h / 2];
  if (side === "right") return [x + w, y + h / 2];
  if (side === "top") return [x + w / 2, y];
  return [x + w / 2, y + h];
}

// image placed at (ix,iy,iw) with source pixel size (pw,ph); returns pixel->inch mapper
function placeImage(slide, file, ix, iy, iw, pw, ph, alt) {
  const ih = iw * ph / pw;
  slide.addShape(pres.shapes.RECTANGLE, { x: ix - 0.03, y: iy - 0.03, w: iw + 0.06, h: ih + 0.06, fill: { color: "D3D8EA" }, line: { type: "none" }, objectName: "Khung ảnh" });
  slide.addImage({ path: IMG + file, x: ix, y: iy, w: iw, h: ih, altText: alt });
  return (px, py) => [ix + px * iw / pw, iy + py * ih / ph];
}

// Standard screenshot slide: image left, callouts right
function shotSlide({ section, title, file, pw, ph, alt, items, notes, iw = 8.4, note }) {
  const s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  const map = placeImage(s, file, 0.5, 1.35, iw, pw, ph, alt);
  const cx = 0.5 + iw + 0.45, cw = 13.333 - cx - 0.5;
  const top = 1.35, gap = 0.18;
  const avail = (iw * ph / pw) + (note ? 0 : 0.9);
  const h = Math.min(1.05, (avail - gap * (items.length - 1)) / items.length);
  items = [...items].sort((a, b) => (a.at ? a.at[1] : 1e9) - (b.at ? b.at[1] : 1e9));
  items.forEach((it, i) => {
    const y = top + i * (h + gap);
    const [ax, ay] = callout(s, i + 1, it.text, cx, y, cw, h, "left");
    if (it.at) { const [tx, ty] = map(it.at[0], it.at[1]); arrow(s, ax, ay, tx, ty); }
  });
  if (note) s.addText(note, { x: 0.5, y: 1.35 + iw * ph / pw + 0.2, w: 12.3, h: 0.5, fontSize: 14, italic: true, color: C.accent6, margin: 0, isTextBox: true });
  if (notes) s.addNotes(notes);
  return s;
}

// ---------- Slide 1: title ----------
pres.addSection({ title: "Mở đầu" });
let s = pres.addSlide({ masterName: "TITLE_DARK", sectionTitle: "Mở đầu" });
s.addText("Hướng dẫn dùng Parroto", { placeholder: "title" });
s.addText("Tạo tài khoản, luyện Dictation và Shadowing, nộp link hồ sơ\nLớp IELTS band 4.5", { placeholder: "body" });
s.addShape(pres.shapes.RECTANGLE, { x: 8.55, y: 1.45, w: 4.3, h: 4.6, fill: { color: "3A4070" }, line: { type: "none" }, objectName: "Nền ảnh" });
s.addImage({ path: IMG + "07-shadowing.jpg", x: 8.7, y: 1.6, w: 4.0, h: 4.0 * 552 / 1008, altText: "Màn hình Shadowing" });
s.addImage({ path: IMG + "05-dictation-hard.jpg", x: 8.7, y: 1.6 + 4.0 * 552 / 1008 + 0.15, w: 4.0, h: 4.0 * 552 / 1008, altText: "Màn hình Dictation" });
s.addText("parroto.app/vi", { x: 0.7, y: 6.4, w: 5, h: 0.4, fontSize: 16, bold: true, color: C.accent2, margin: 0, isTextBox: true });
s.addNotes("Giới thiệu Parroto: luyện nghe chép chính tả và shadowing trên video thật, miễn phí với bài không có nhãn PRO.");

// ---------- Slide 2: 4 steps ----------
s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Mở đầu" });
s.addText("4 bước các em cần làm", { placeholder: "title" });
const steps = [
  ["1", "Tạo tài khoản", "Đăng nhập bằng Google, Apple hoặc email. Đổi tên hiển thị thành họ tên thật."],
  ["2", "Luyện nghe", "Dictation: nghe từng câu, gõ lại. Bắt đầu với chế độ Easy."],
  ["3", "Shadowing", "Nghe rồi nói lại theo người bản xứ. Ghi âm để AI chấm phát âm."],
  ["4", "Nộp link hồ sơ", "Để hồ sơ Công khai, bấm Chia sẻ, dán link vào form của thầy."],
];
const cw = 2.75, gapx = 0.43, y0 = 2.0;
steps.forEach((st, i) => {
  const x = 0.5 + i * (cw + gapx);
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: y0, w: cw, h: 3.6, rectRadius: 0.1, fill: { color: i === 3 ? C.text2 : C.background2 }, line: { type: "none" }, objectName: "Bước " + st[0] });
  s.addShape(pres.shapes.OVAL, { x: x + 0.3, y: y0 + 0.35, w: 0.8, h: 0.8, fill: { color: C.accent2 }, line: { type: "none" }, objectName: "Số bước " + st[0] });
  s.addText(st[0], { x: x + 0.3, y: y0 + 0.35, w: 0.8, h: 0.8, fontSize: 28, bold: true, color: C.text2, align: "center", valign: "middle", margin: 0, isTextBox: true });
  s.addText(st[1], { x: x + 0.3, y: y0 + 1.35, w: cw - 0.6, h: 0.5, fontSize: 22, bold: true, color: i === 3 ? C.background1 : C.text2, margin: 0, isTextBox: true });
  s.addText(st[2], { x: x + 0.3, y: y0 + 1.95, w: cw - 0.6, h: 1.4, fontSize: 15, color: i === 3 ? C.background2 : C.text1, valign: "top", margin: 0, isTextBox: true });
  if (i < 3) {
    s.addShape(pres.shapes.LINE, { x: x + cw + 0.06, y: y0 + 1.8, w: gapx - 0.12, h: 0, line: { color: HEX.orange, width: 2.5, endArrowType: "triangle" }, objectName: "Mũi tên bước" });
  }
});
s.addText("Dùng trên web parroto.app/vi hoặc app điện thoại (App Store, Google Play).", { x: 0.5, y: 6.0, w: 12.3, h: 0.45, fontSize: 15, color: C.accent6, margin: 0, isTextBox: true });

// ---------- Slide 3: header Đăng nhập ----------
pres.addSection({ title: "Bước 1: Tạo tài khoản" });
s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Bước 1: Tạo tài khoản" });
s.addText("Bước 1: vào parroto.app/vi và bấm Đăng nhập", { placeholder: "title" });
{
  const map = placeImage(s, "00-header-dang-nhap.png", 0.5, 1.5, 12.3, 2852, 270, "Thanh menu Parroto với nút Đăng nhập");
  const items = [
    { t: "Menu chính: Luyện nghe và Shadowing là hai mục các em dùng nhiều nhất.", at: [600, 171], x: 0.5 },
    { t: "Giao diện tiếng Việt. Nếu đang là tiếng Anh, đổi ở đây.", at: [2326, 171], x: 4.75 },
    { t: "Bấm Đăng nhập (góc phải). Tài khoản mới cũng bấm nút này.", at: [2690, 171], x: 9.0 },
  ];
  items.forEach((it, i) => {
    const [ax, ay] = callout(s, i + 1, it.t, it.x, 4.0, 3.8, 1.05, "top");
    const [tx, ty] = map(it.at[0], it.at[1]);
    arrow(s, ax, ay, tx, ty);
  });
  s.addText("Trên điện thoại: tải app Parroto từ App Store hoặc Google Play, đăng nhập cùng tài khoản để giữ tiến độ.", { x: 0.5, y: 5.6, w: 12.3, h: 0.5, fontSize: 15, color: C.accent6, margin: 0, isTextBox: true });
}

// ---------- Slide 4: login modal (image right, callouts left) ----------
s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Bước 1: Tạo tài khoản" });
s.addText("Chọn một cách đăng nhập", { placeholder: "title" });
{
  const iw = 8.0, ix = 13.333 - 0.5 - iw;
  const map = placeImage(s, "02-dang-nhap.png", ix, 1.3, iw, 1810, 1132, "Cửa sổ đăng nhập Parroto");
  const items = [
    { t: "Nhanh nhất: Tiếp tục với Google (tài khoản Gmail).", at: [80, 312] },
    { t: "Dùng iPhone, iPad, Mac: Tiếp tục với Apple.", at: [80, 449] },
    { t: "Google hay Apple báo lỗi: nhập email vào đây...", at: [80, 643] },
    { t: "...rồi bấm Tiếp tục với email và làm theo hướng dẫn.", at: [80, 780] },
  ];
  items.forEach((it, i) => {
    const [ax, ay] = callout(s, i + 1, it.t, 0.5, 1.45 + i * 1.12, 3.75, 0.95, "right");
    const [tx, ty] = map(it.at[0], it.at[1]);
    arrow(s, ax, ay, tx, ty);
  });
  s.addText("Đăng nhập xong: vào Hồ sơ > Chỉnh sửa, đổi tên thành họ tên thật để thầy nhận ra em.", { x: 0.5, y: 6.55, w: 12.3, h: 0.45, fontSize: 15, bold: true, color: C.accent3, margin: 0, isTextBox: true });
}

// ---------- Bước 2: Dictation ----------
pres.addSection({ title: "Bước 2: Luyện nghe" });
shotSlide({
  section: "Bước 2: Luyện nghe", title: "Bước 2: chọn bài Luyện nghe", file: "03-luyen-nghe.jpg", pw: 1008, ph: 552,
  alt: "Trang Luyện nghe với danh sách chủ đề và bài học",
  items: [
    { text: "Bấm Luyện nghe ở cột trái hoặc thanh menu.", at: [70, 140] },
    { text: "Lọc theo chủ đề: #ielts, #daily, #movie...", at: [600, 349] },
    { text: "Nhãn A1 đến C2 là trình độ bài. Mới bắt đầu chọn A2 hoặc B1.", at: [566, 497] },
    { text: "Bài có nhãn PRO phải trả phí. Chọn bài không có nhãn này.", at: [224, 496] },
  ],
  notes: "Nhấn mạnh: chỉ chọn bài không có nhãn PRO.",
});

shotSlide({
  section: "Bước 2: Luyện nghe", title: "Lần đầu vào bài: chọn ngôn ngữ dịch", file: "04-chon-ngon-ngu.jpg", pw: 1008, ph: 552,
  alt: "Hộp thoại chọn ngôn ngữ dịch",
  items: [
    { text: "Để Tiếng Việt để xem bản dịch từng câu.", at: [503, 322] },
    { text: "Bấm Xác nhận. Hộp thoại chỉ hiện một lần.", at: [597, 366] },
  ],
  note: "Có thể đổi lại sau bằng nút bánh răng trên màn hình bài học.",
});

shotSlide({
  section: "Bước 2: Luyện nghe", title: "Nghe và gõ lại từng câu", file: "05-dictation-hard.jpg", pw: 1008, ph: 552,
  alt: "Màn hình Dictation chế độ Hard, ô từ sai hiện màu đỏ",
  items: [
    { text: "Chọn mức: Easy, Normal, Hard. Mới học dùng Easy.", at: [652, 148] },
    { text: "Bắt đầu để nghe câu, Phát lại để nghe lại.", at: [300, 377] },
    { text: "Gõ câu vừa nghe vào ô này.", at: [700, 280] },
    { text: "Ô đỏ là từ sai. Nghe lại và sửa.", at: [575, 352] },
    { text: "Đúng hết thì bấm Tiếp theo.", at: [651, 494] },
  ],
  notes: "Bấm con mắt hoặc Hiện tất cả từ sẽ bị tính là lỗi.",
});

shotSlide({
  section: "Bước 2: Luyện nghe", title: "Chế độ Easy: chỉ điền từ còn trống", file: "06-dictation-easy.jpg", pw: 864, ph: 473,
  alt: "Chế độ Easy, phần lớn câu đã hiện sẵn",
  items: [
    { text: "Đang ở chế độ Easy.", at: [528, 127] },
    { text: "Chỉ gõ vào chỗ trống. Space qua từ kế, Backspace lùi lại.", at: [530, 227] },
    { text: "Bí quá mới bấm Hiện tất cả từ. Từ bị lộ sẽ trừ điểm.", at: [559, 321] },
    { text: "Cột Bản chép hiện phần trăm hoàn thành của bài.", at: [826, 126] },
  ],
});

// ---------- Bước 3: Shadowing ----------
pres.addSection({ title: "Bước 3: Shadowing" });
shotSlide({
  section: "Bước 3: Shadowing", title: "Bước 3: Shadowing, nghe rồi nói lại", file: "07-shadowing.jpg", pw: 1008, ph: 552,
  alt: "Màn hình Shadowing với câu kèm phiên âm IPA và nút Ghi âm",
  items: [
    { text: "Bật Tự động dừng để video dừng sau mỗi câu.", at: [218, 358] },
    { text: "Bắt đầu để nghe câu mẫu.", at: [472, 368] },
    { text: "Đọc theo câu này, có phiên âm IPA dưới từng từ.", at: [470, 412] },
    { text: "Ghi âm (Shift + `), đọc to, bấm Dừng ghi âm.", at: [540, 453] },
    { text: "Cột phải có bản dịch tiếng Việt. Bật tắt bằng IPA, Trans.", at: [905, 147] },
  ],
  notes: "Cần micro. Khi trình duyệt hỏi quyền micro, bấm Cho phép. Phát lại ghi âm để so với bản gốc.",
});

// ---------- Bước 4 ----------
pres.addSection({ title: "Bước 4: Nộp link" });
shotSlide({
  section: "Bước 4: Nộp link", title: "Bước 4: mở hồ sơ, bật Công khai", file: "08-ho-so.jpg", pw: 1008, ph: 552,
  alt: "Trang hồ sơ với nút Chia sẻ và quyền riêng tư Công khai",
  items: [
    { text: "Bấm tên ở góc dưới cột trái để mở Hồ sơ.", at: [80, 485] },
    { text: "Chỉnh sửa: đổi tên thành họ tên thật.", at: [255, 121] },
    { text: "Quyền riêng tư phải là Công khai, thầy mới xem được.", at: [401, 290] },
    { text: "Thầy sẽ xem thời gian học và tiến độ bài học ở đây.", at: [538, 237] },
  ],
});

shotSlide({
  section: "Bước 4: Nộp link", title: "Bấm Chia sẻ rồi dán link vào form", file: "09-chia-se.jpg", pw: 864, ph: 473,
  alt: "Thông báo Đã sao chép sau khi bấm Chia sẻ",
  items: [
    { text: "Bấm Chia sẻ.", at: [293, 104] },
    { text: "Hiện Đã sao chép: link hồ sơ đã nằm trong bộ nhớ tạm.", at: [760, 40] },
    { text: "Mở form của thầy: điền họ tên, chọn lớp, dán link (Ctrl+V), bấm Gửi." },
  ],
  note: "Đừng copy địa chỉ parroto.app/vi/profile trên thanh trình duyệt. Link đó chỉ mở hồ sơ của người đang đăng nhập.",
});

// ---------- Lỗi thường gặp ----------
s = pres.addSlide({ masterName: "TITLE_ONLY", sectionTitle: "Bước 4: Nộp link" });
s.addText("Lỗi thường gặp", { placeholder: "title" });
const rows = [
  ["Đăng nhập Google hoặc Apple bị lỗi", "Đăng nhập bằng email"],
  ["Bấm Ghi âm không có tiếng", "Cho phép trình duyệt dùng micro (ổ khóa cạnh địa chỉ web), kiểm tra micro tai nghe"],
  ["Video quá nhanh", "Bấm 1x để giảm tốc độ xuống 0.75x hoặc 0.5x"],
  ["Thầy báo không mở được link", "Đổi Quyền riêng tư hồ sơ sang Công khai, nộp lại form"],
  ["Học trên app và web khác tiến độ", "Đăng nhập cùng một tài khoản trên cả hai"],
];
const hdr = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 }, fontSize: 16 } });
s.addTable([[hdr("Vấn đề"), hdr("Cách xử lý")], ...rows.map((r, i) => r.map(t => ({ text: t, options: { fontSize: 15, color: C.text1, fill: { color: i % 2 ? C.background1 : C.background2 } } })))], {
  x: 0.5, y: 1.4, w: 12.3, colW: [4.3, 8.0], rowH: 0.75, valign: "middle", border: { type: "solid", pt: 0.75, color: "D3D8EA" }, margin: [0.08, 0.15, 0.08, 0.15],
});

(async () => {
  await pres.writeFile({ fileName: "Huong-dan-Parroto.pptx" });
  await applyTheme("Huong-dan-Parroto.pptx", THEME);
  console.log("ok");
})();
