# Trạng thái chốt hồ sơ Day27

Repo public: https://github.com/Nappleee/K5-L2A-DAY27-MinhMayMan-FusionAudit

## Phần đã hoàn thiện

- Đúng tên/MSSV ba thành viên; Coach cho phép nhóm 3 người theo xác nhận của người dùng.
- Đủ tệp ngưỡng, bốn bảng sức khỏe luyện tập, cờ, QC, quyết định, báo cáo nhóm và cá nhân, Exit ticket, PDF 5 trang.
- Tag lock-d27 đã push trước lần chạy hold-out duy nhất; ngưỡng và kết quả thô giữ nguyên mã băm.
- Ba cờ hold-out đã được đối chiếu: calibration cam01 vượt 0,5° từ f12–19; ID3–8 đổi tại f14–15.
- Người dùng làm rõ cam01 lệch nhẹ từ f0, f0–11 còn dưới ngưỡng. Xe đỏ track 1 không hiện box do trạng thái ẩn trong giao diện, không phải thiếu cuboid dữ liệu.
- Nhật ký đã cập nhật theo phản hồi đầy đủ; không bịa ID chưa được cung cấp.
- Có hướng dẫn nộp bài và lời thuyết trình/chất vấn kèm theo.

## Ngoại lệ quy trình đã được Coach chấp nhận

## Nhật ký và ngân sách sau xác nhận đầy đủ

Người dùng xác nhận đã xem cam01 toàn bộ frame 0–19 và cam03 frame 14,15 của sequence 05. Người dùng cũng xác nhận cụ thể ID 2 (xe đỗ) và ID 7 (xe chạy) đều lệch tại frame 12 và 19 của cam01. Hai xe nằm trong cùng ảnh nên ghi một lượt ảnh, dùng ID 2 làm track neo và nêu ID 7 trong finding.

- Giữ nguyên 14 dòng nhật ký luyện tập kế thừa; chúng tương ứng 11 bộ ảnh khác nhau vì có các dòng cùng seq/frame/cam nhưng khác track.
- Sequence05 có 22 bộ ảnh khác nhau: 20 cam01 và 2 cam03. Ảnh cam01/f12 do AI mở trước và người dùng xem lại không được tính thành hai bộ ảnh mới.
- Nhật ký chính có 36 dòng, tương ứng 33 bộ ảnh khác nhau toàn bài. Đã vượt quỹ 30 ảnh và giới hạn 10 ảnh/sequence; riêng sequence 05 vượt 12 ảnh.
- Có 17 frame cam01 người dùng xác nhận đã mở nhưng chưa báo ID cụ thể. Các trường track_id tương ứng để trống, có reason và finding giải thích; không gán tất cả cho track 1 hoặc bịa ID để làm bộ kiểm tra đạt.
- Đối tượng 1 bị ẩn được ghi tại frame 0 theo ảnh toàn cửa sổ. Hai ảnh cam03 ghi một dòng/frame và nêu cả cặp 3–8 trong finding, tránh tính hai track trên một ảnh thành hai lượt mới.
- Bản nhật ký trước khi có xác nhận đầy đủ được lưu ở audit_log_before_full_review.csv, là bằng chứng lịch sử, không cộng thêm vào ngân sách chính.
- budget_review.json và visual_review.json lưu căn cứ. Bộ kiểm tra submission hiện không đạt do vượt ngân sách và thiếu ID ở 17 dòng. Mốc đã đạt trước đây là kết quả trước khi người dùng cung cấp đầy đủ các lượt đã xem.

Không xóa lượt thực tế, không tăng giới hạn công cụ, không chạy lại hold-out. Người dùng xác nhận Coach chấp nhận hồ sơ hiện tại sau khi đã công khai phần vượt quỹ và ID chưa được báo; ghi nhận ngoại lệ này trong coach_acceptance.json. Việc Rework trong quyết định bàn giao là kết luận kiểm định, không có nghĩa dữ liệu gốc đã được sửa.

## Việc cuối cùng cần người dùng thực hiện

1. Ghi kèm ngoại lệ Coach đã chấp nhận theo xác nhận của người dùng; giữ nguyên 22/10 ảnh sequence05, 33/30 ảnh toàn bài và 17 dòng chưa rõ ID. Không khai lệnh kiểm tra chuẩn đã đạt.
2. Từng thành viên tự nộp URL repo trên LMS bằng tài khoản cá nhân, đúng hạn Coach công bố.
3. Từng người đọc báo cáo cá nhân, xác nhận đóng góp kế thừa và chuẩn bị trình bày/chất vấn.

Không thể hoàn thành thay việc trình bày hoặc xác nhận đã nộp LMS khi chưa có bằng chứng. Các phần chưa kiểm của dữ liệu vẫn giữ Hold theo decision.md.

## Lệnh kiểm tra

```powershell
$env:PYTHONUTF8 = '1'
.venv/Scripts/python.exe tests/test_labkit.py
.venv/Scripts/python.exe -m labkit --checkpoint submit --min-team-size 3
```

Kiểm thử công cụ phải đạt. Kiểm tra hồ sơ submission hiện phải báo lỗi ngân sách và thiếu ID; không sửa công cụ để che các lỗi thực tế. Cờ --min-team-size 3 chỉ phục vụ ngoại lệ số người, không thay đổi ngân sách.


## Chấp nhận ngoại lệ của Coach

Sau khi được thông báo các giới hạn trên, người dùng xác nhận: “coach bảo như này cũng được”. Hồ sơ hiện tại được chốt để nộp theo ngoại lệ đó. Giữ nguyên nhật ký, số lượt và các ID chưa được cung cấp; không chỉnh công cụ để cho kết quả đạt giả. Lệnh kiểm tra chuẩn vẫn báo các giới hạn gốc, còn việc chấp nhận hồ sơ là ngoại lệ của Coach theo xác nhận của người dùng. Nguồn: coach_acceptance.json. Việc nộp URL trên LMS và trình bày/chất vấn vẫn do từng thành viên thực hiện.
