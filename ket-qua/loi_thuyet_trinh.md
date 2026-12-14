# Lời thuyết trình và chuẩn bị chất vấn

Thời lượng dự kiến: sáu phút cho năm trang. Đây là tài liệu chuẩn bị; chưa chứng nhận các thành viên đã trình bày.

## Trang 1 · Phạm vi và nhóm (45 giây)

Nhóm MinhMayMan gồm Nguyễn Hồ Bắc, Đinh Hữu Thái An và Nguyễn Nhật Minh, thực hiện Nhánh C. Nhóm dùng bộ kiểm tra camera–LiDAR và cuboid trên bốn sequence luyện tập, khóa ngưỡng ở tag lock-d27 rồi chạy sequence 05 đúng một lần. Bộ hồ sơ có tám cờ luyện tập và ba cờ hold-out. Các giới hạn về ngân sách xem ảnh được công khai ở trang cuối và báo cáo, nêu rõ Coach chấp nhận ngoại lệ theo xác nhận của nhóm.

## Trang 2 · Kết quả luyện tập (60 giây)

Sequence01 có calibration cam03 và size drift track 3. Sequence02 có không cờ, giúp nhóm giữ ngưỡng tránh báo động giả do nhiễu đơn frame. Sequence03 có đồng bộ cam05, yaw flip track 2 và ID swap cặp 4–6. Sequence04 có track 5 quá dài và box ma track 90. Tám cờ tương ứng bảy sự cố vì một lần đổi ID tạo hai cờ. Precision 8/8 và recall 7/7 trong hồ sơ luyện tập là ghi nhận kế thừa; recall chỉ dùng các sự cố nhóm tìm thấy làm mẫu số, không có nhãn chuẩn độc lập.

## Trang 3 · Calibration và đồng bộ (75 giây)

Ở sequence 01/cam03 trong f8–19, xe đỗ và xe chạy cùng lệch khoảng 18,71 và 20,53 px: dấu hiệu calibration. CUSUM nhảy tại frame 8. Ở sequence 03/cam05 trong f0–9, xe đỗ lệch 1,93 px nhưng xe chạy lệch 12,48 px: dấu hiệu đồng bộ. Hồi quy toàn sequence này có dốc 1,9808 và chặn 1,2779. Phải nói rõ số liệu nào đo toàn sequence, số liệu nào đo riêng đoạn lỗi.

## Trang 4 · Hold-out và xác nhận (75 giây)

Lần chạy duy nhất phát hiện cam01 vượt tiêu chí từ frame 12–19 và implied_speed track 3,8 ở frame 14–15. Người dùng xác nhận cặp 3–8 đổi ID, đồng thời ID 2 xe đỗ và ID 7 xe chạy cùng lệch tại f12, f19. Cam01 có lệch nhẹ từ frame 0; f0–11 có residual khoảng 1,55–2,90 px, còn f12–19 lên12,37–14,55 px. Nhìn thấy lệch nhẹ từ frame 0 không đồng nghĩa vượt 0,5° từ frame 0. Xe đỏ bên phải không có đường viền do đối tượng1 bị ẩn trong giao diện; dữ liệu có cuboid nên không tự thêm nhãn mới.

## Trang 5 · Quyết định và giới hạn (105 giây)

Rework calibration cam01 f12–19 và ID 3–8 từ f15. Các đơn vị khác thực hiện theo decision.md; phần chưa kiểm giữ Hold. Rework là quyết định yêu cầu sửa, không có nghĩa nhóm đã sửa xong dữ liệu gốc.

Nhóm đã vượt ngân sách: sequence 05 xem 22 bộ ảnh thay vì tối đa 10; toàn bài có 33 bộ ảnh khác nhau, 36 dòng nhật ký. Có 17 dòng chưa báo ID cụ thể. Nhóm giữ toàn bộ lượt đã xem và ghi rõ nguồn; bước kiểm tra submission hiện báo lỗi tương ứng. Coach đã chấp nhận hồ sơ hiện tại theo xác nhận của người dùng; nhóm vẫn công khai các số liệu và ID chưa rõ. Việc tự nộp URL trên LMS và chất vấn là trách nhiệm của từng thành viên.

## Câu hỏi có thể gặp

1. **Vì sao không đổi cờ calibration về frame 0?** Vì cờ dựa trên ngưỡng khóa 0,5° và chuỗi đủ số frame; số liệu chỉ vượt từ frame 12. Độ lệch nhìn thấy nhỏ hơn ngưỡng không bị coi là vượt chuẩn.
2. **Góc 0,75° có phải đo trực tiếp góc xoay camera?** Không. Đây là góc quy đổi từ residual và tiêu cự trong bộ kiểm tra, không phải phép đo ngoại tham số độc lập.
3. **Vì sao một ID swap có hai cờ?** Mỗi track bị nhảy vị trí có một implied_speed; cả hai thuộc cùng một sự cố đổi ID.
4. **Vì sao xe đỏ không có box không được tính là thiếu nhãn?** Ảnh toàn cửa sổ cho thấy track_id 1 có mắt gạch chéo; API xác nhận cuboid tồn tại đủ 20 frame, outside=false. Cần bật hiển thị, không tự thêm box trùng.
5. **Có khẳng định tìm được mọi lỗi không?** Không có nhãn chuẩn độc lập nên không khẳng định recall toàn dữ liệu 100%.
6. **Đã tuân thủ ngân sách xem ảnh chưa?** Chưa. Nêu số 22/10 cho sequence 05, 33/30 bộ ảnh toàn bài và 17 dòng thiếu ID; không sửa nhật ký để khai đạt. Coach đã chấp nhận hồ sơ hiện tại theo xác nhận của nhóm, nên trình bày đây là ngoại lệ được chấp nhận.
7. **Vì sao lệnh mặc định yêu cầu bốn người?** Đó là quy định gốc; tùy chọn --min-team-size 3 chỉ áp dụng vì Coach đã cho phép nhóm ba người, không thay đổi quỹ xem ảnh.
8. **Làm sao chứng minh không chỉnh ngưỡng theo hold-out?** Đối chiếu thresholds.yaml với tag lock-d27 và SHA-256 trong holdout_run.json; kết quả thô được giữ riêng ở flags_holdout_raw.csv.
