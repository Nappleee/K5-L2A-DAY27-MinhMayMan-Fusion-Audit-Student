# Hướng dẫn nộp và bàn giao

## URL dùng chung để nộp LMS

https://github.com/Nappleee/K5-L2A-DAY27-MinhMayMan-FusionAudit

Ba thành viên tự nộp URL này bằng tài khoản LMS của mình:

| Thành viên | MSSV | Trạng thái nộp đã được xác minh |
| --- | --- | --- |
| Nguyễn Hồ Bắc | 2A202603351 | Chưa có bằng chứng đã nộp |
| Đinh Hữu Thái An | 2A202603283 | Chưa có bằng chứng đã nộp |
| Nguyễn Nhật Minh | 2A202603210 | Chưa có bằng chứng đã nộp |

Không nộp mật khẩu CVAT, ảnh dữ liệu, zip hoặc thư mục data. PDF nằm tại ket-qua/present.pdf. Đối chiếu hạn nộp do Coach công bố; không tự suy ra hạn mới từ thời điểm cập nhật hồ sơ.

## Nội dung có thể dán vào phần mô tả bài nộp

Nhóm MinhMayMan, lớp L2A, Day27 Fusion Audit, Nhánh C. Thành viên: Nguyễn Hồ Bắc (2A202603351), Đinh Hữu Thái An (2A202603283), Nguyễn Nhật Minh (2A202603210). Coach đã cho phép nhóm ba người theo xác nhận của nhóm.

Repo có báo cáo nhóm/cá nhân, ngưỡng có lý do, kết quả luyện tập, lần chạy hold-out duy nhất sau tag lock-d27, QC, quyết định bàn giao và bản trình bày năm trang. Cờ hold-out gồm calibration cam01 f12–19 và hai cờ ID swap cặp 3–8 f14–15. Ngưỡng khóa và kết quả thô được giữ nguyên, có mã băm kiểm chứng.

Nhóm công khai việc vượt ngân sách xem ảnh: sequence 05 có 22 bộ ảnh khác nhau; toàn bài có 33 bộ ảnh khác nhau, tương ứng 36 dòng nhật ký do các dòng luyện tập cùng ảnh nhưng khác track. Có 17 dòng cam01 chưa được ghi lại ID cụ thể. Chi tiết tại ket-qua/submission_status.md và budget_review.json. Nhóm không khai đã đạt bước kiểm tra submission hiện tại và không xóa lượt xem để làm đạt quỹ.

## Mẫu báo Coach về phần vượt quỹ

Thưa Coach, nhóm em đã xem toàn bộ frame 0–19 của cam01 và frame 14–15 của cam03 trên sequence 05, tổng cộng 22 bộ ảnh, vượt giới hạn 10 lượt/sequence. Tính cả luyện tập, hồ sơ có 33 bộ ảnh khác nhau, vượt quỹ 30 lượt. Nhật ký giữ nguyên các lượt đã xem; 17 dòng cam01 chưa ghi được ID cụ thể nên nhóm để trống và giải thích, không tự điền. Nhóm đã giữ nguyên ngưỡng khóa và chỉ chạy bộ phát hiện hold-out một lần. Nhờ Coach xem xét phần quy trình và hướng dẫn cách đánh giá phần vượt quỹ/thiếu ID này.

Đây là bản nháp để người dùng tự gửi; hệ thống chưa gửi cho Coach.

## Kiểm tra trước khi bấm nộp

- Mở URL repo và bản PDF năm trang.
- Đọc rõ phần giới hạn ngân sách, không đánh dấu checklist ngân sách là đạt.
- Xác nhận báo cáo cá nhân đúng đóng góp thực tế của từng người.
- Từng người tự nộp URL trong LMS, giữ lại biên nhận hoặc trạng thái đã nộp.
- Không chạy lại hold-out, không thay ngưỡng sau tag khóa.
