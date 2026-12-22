/**
 * Tạo Google Form "Nộp link profile Parroto" + Google Sheet tổng hợp câu trả lời.
 *
 * Cách dùng:
 * 1. Vào https://script.google.com, bấm "Dự án mới" (New project).
 * 2. Xóa hết code mẫu, dán toàn bộ file này vào. Sửa danh sách lớp ở dòng LOP bên dưới, bấm Lưu.
 * 3. Chọn hàm taoFormParroto ở thanh trên, bấm Chạy (Run).
 * 4. Lần đầu Google hỏi quyền: chọn tài khoản, Advanced > Go to project > Allow.
 * 5. Mở "Execution log" (Nhật ký thực thi) để lấy 3 link:
 *    link gửi học sinh, link chỉnh sửa form, link Google Sheet.
 */
// Sửa tên lớp ở đây (giữ dấu nháy và dấu phẩy)
var LOP = ['Lớp 1', 'Lớp 2', 'Lớp 3'];

function taoFormParroto() {
  var form = FormApp.create('Nộp link profile Parroto');
  form.setDescription(
    'Điền họ tên, chọn lớp và dán link hồ sơ Parroto của em.\n' +
    'Nhớ để Quyền riêng tư hồ sơ ở chế độ Công khai trước khi nộp.'
  );
  form.setCollectEmail(false);
  form.setLimitOneResponsePerUser(false);
  form.setAllowResponseEdits(true);
  form.setConfirmationMessage('Đã nộp. Giáo viên sẽ kiểm tra hồ sơ Parroto của em.');

  // 1. Họ và tên
  form.addTextItem()
    .setTitle('Họ và tên')
    .setHelpText('Ghi đầy đủ, có dấu. Ví dụ: Nguyễn Văn An')
    .setRequired(true);

  // 2. Lớp
  form.addMultipleChoiceItem()
    .setTitle('Lớp')
    .setChoiceValues(LOP)
    .setRequired(true);

  // 3. Link profile, bắt buộc chứa parroto.app
  var linkValidation = FormApp.createTextValidation()
    .setHelpText('Link phải là link hồ sơ Parroto (có chữ parroto.app).')
    .requireTextContainsPattern('parroto.app')
    .build();

  form.addTextItem()
    .setTitle('Link profile Parroto')
    .setHelpText('Trang hồ sơ > bấm Chia sẻ để sao chép link, rồi dán vào đây.')
    .setValidation(linkValidation)
    .setRequired(true);

  // Sheet tổng hợp câu trả lời
  var sheet = SpreadsheetApp.create('Parroto - danh sách nộp link');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  Logger.log('Link gửi học sinh: ' + form.getPublishedUrl());
  Logger.log('Link chỉnh sửa form: ' + form.getEditUrl());
  Logger.log('Google Sheet câu trả lời: ' + sheet.getUrl());
}
