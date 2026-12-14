# Kết quả kiểm tra sequence 05

## Trình tự chạy

- Commit khóa: `03e1b13a5f9b29d9709fa36e9d2566b191a6c826` (tag `lock-d27`, đã push trước khi chạy).
- Chạy bộ phát hiện đúng một lần; thời điểm UTC: `2026-12-14T08:50:59.110467+00:00`.
- Ngưỡng giữ nguyên SHA-256 `c6848bc3054422d48f58c47590bc69c087e25e26bfe60df162deb5b26b23909d`.
- Lệnh và mã băm gói dữ liệu, kết quả thô: [holdout_run.json](holdout_run.json).
- Script `summarize_evidence.py` chỉ tính bằng chứng số, không chạy lại các luật phát hiện.

## Xác nhận trực tiếp của người dùng

| Cờ | Kết quả quan sát trên CVAT | Trạng thái |
| --- | --- | --- |
| cam01, calib_step, máy báo f12–19 | Người dùng làm rõ: lệch nhẹ nhìn thấy từ f0; đã thấy lệch tại f19 | Lệch nhìn thấy từ f0; vượt ngưỡng số từ f12 |
| track 3, implied_speed, f14–15 | ID3 và ID8 bị đổi cho nhau trên cam03 | Đúng, LBL |
| track 8, implied_speed, f14–15 | Cùng sự cố đổi ID3–8 trên cam03 | Đúng, LBL |

Ba dòng checked=yes, correct=yes xác nhận sự hiện diện lỗi theo quan sát kết hợp số liệu. Phản hồi mới nhất làm rõ cam01 đã có độ lệch nhẹ từ frame 0, thay cho mô tả trước đó là khớp tại f12. Mốc bắt đầu nhìn thấy độ lệch là f0; mốc bắt đầu vượt tiêu chí lô 0,5° là f12. Hai mốc có ý nghĩa khác nhau. Giữ nguyên cờ máy f12–19, ngưỡng đã khóa và lần chạy hold-out duy nhất.

## Bằng chứng số

- Cam01 f12–19: 0,7455° > 0,5°; xe đỗ 13,40 px, xe chạy 12,41 px. Đây là số liệu trên đoạn máy báo, không phải phép đo lại từ các xe mà người dùng quan sát.
- Track 3 nhảy 94,59 m/s và track 8 nhảy 90,89 m/s tại f14–15. Vị trí và kích thước hai xe hoán đổi, phù hợp quan sát đổi ID.
- Cam03/cam05 có trung vị residual tĩnh/động 2,29/2,62 px và 2,18/2,09 px. Không suy ra toàn sequence sạch từ việc không có thêm cờ.
- Đã xác nhận sự hiện diện lỗi tương ứng 3/3 cờ. Không có nhãn chuẩn độc lập để tính recall hoặc chứng nhận độ chính xác từng frame chỉ từ quan sát người dùng.
- Cam01 f0–11: residual trung vị mỗi frame 1,5510–2,8959 px, góc quy đổi 0,0889–0,1659°; f12–19: 12,3659–14,5528 px, 0,7085–0,8338°. Bảng cam01_frame_evidence.csv tính từ residual đã lưu, không chạy lại bộ phát hiện. Góc quy đổi là đại lượng kiểm tra từ residual và tiêu cự, không phải phép đo góc xoay ngoại tham số độc lập.

## Quyết định theo đơn vị nhỏ nhất

- Rework calibration cam01 f12–19 (SNS), đưa đại lượng kiểm tra về ≤ 0,5° và kiểm lại sau sửa.
- Cam01 f0–11 đạt tiêu chí calibration theo số liệu; lệch nhẹ nhìn thấy không tự động là lỗi vượt chuẩn. Không yêu cầu residual bằng 0, không mở rộng đoạn sửa về f0 chỉ vì thấy độ lệch nhỏ.
- Rework ID3–8 từ f15 trở đi; sau sửa phải kiểm lại tính liên tục trước Release. Đây là quyết định sửa, chưa thực hiện sửa dữ liệu gốc trong phiên này.
- Phần chưa được kiểm trực tiếp giữ Hold. Không Release cả sequence 05.

## Nhật ký và ngân sách sau xác nhận đầy đủ

Người dùng xác nhận đã xem cam01 toàn bộ frame 0–19 và cam03 frame 14,15 của sequence 05. Người dùng cũng xác nhận cụ thể ID 2 (xe đỗ) và ID 7 (xe chạy) đều lệch tại frame 12 và 19 của cam01. Hai xe nằm trong cùng ảnh nên ghi một lượt ảnh, dùng ID 2 làm track neo và nêu ID 7 trong finding.

- Giữ nguyên 14 dòng nhật ký luyện tập kế thừa; chúng tương ứng 11 bộ ảnh khác nhau vì có các dòng cùng seq/frame/cam nhưng khác track.
- Sequence05 có 22 bộ ảnh khác nhau: 20 cam01 và 2 cam03. Ảnh cam01/f12 do AI mở trước và người dùng xem lại không được tính thành hai bộ ảnh mới.
- Nhật ký chính có 36 dòng, tương ứng 33 bộ ảnh khác nhau toàn bài. Đã vượt quỹ 30 ảnh và giới hạn 10 ảnh/sequence; riêng sequence 05 vượt 12 ảnh.
- Có 17 frame cam01 người dùng xác nhận đã mở nhưng chưa báo ID cụ thể. Các trường track_id tương ứng để trống, có reason và finding giải thích; không gán tất cả cho track1 hoặc bịa ID để làm bộ kiểm tra đạt.
- Đối tượng 1 bị ẩn được ghi tại frame 0 theo ảnh toàn cửa sổ. Hai ảnh cam03 ghi một dòng/frame và nêu cả cặp 3–8 trong finding, tránh tính hai track trên một ảnh thành hai lượt mới.
- Bản nhật ký trước khi có xác nhận đầy đủ được lưu ở audit_log_before_full_review.csv, là bằng chứng lịch sử, không cộng thêm vào ngân sách chính.
- budget_review.json và visual_review.json lưu căn cứ. Bộ kiểm tra submission hiện không đạt do vượt ngân sách và thiếu ID ở 17 dòng. Mốc đã đạt trước đây là kết quả trước khi người dùng cung cấp đầy đủ các lượt đã xem.

Không xóa lượt thực tế, không tăng giới hạn công cụ, không chạy lại hold-out. Người dùng xác nhận Coach chấp nhận hồ sơ hiện tại sau khi đã công khai phần vượt quỹ và ID chưa được báo; ghi nhận ngoại lệ này trong coach_acceptance.json. Việc Rework trong quyết định bàn giao là kết luận kiểm định, không có nghĩa dữ liệu gốc đã được sửa.

## Kết luận về xe đỏ bên phải

Ảnh toàn cửa sổ người dùng gửi ở frame 0 cho thấy Object 1 có thuộc tính track_id 1 và biểu tượng con mắt gạch chéo: đối tượng đang bị ẩn trong giao diện CVAT. API đã xác nhận cuboid track 1 có đủ 20 frame, outside=false. Vì vậy hiện tượng xe đỏ không có đường viền không được tính là lỗi thiếu nhãn mới; không thêm hoặc sửa box dữ liệu cho hiện tượng này. Người dùng đã được hướng dẫn bật lại biểu tượng con mắt. Chưa có ảnh sau thao tác để xác minh hiển thị đã khôi phục.

Người dùng đã làm rõ cam01 lệch nhẹ từ frame 0; số liệu cho thấy đoạn vượt ngưỡng bắt đầu f12. Không còn dùng mô tả cũ f12 khớp tuyệt đối để giữ Hold đoạn f12–18. Nhật ký đã ghi các lượt theo xác nhận mới, giữ trống ID chưa được báo; kết luận vượt ngân sách được công khai ở trên.


## Chấp nhận ngoại lệ của Coach

Sau khi được thông báo các giới hạn trên, người dùng xác nhận: “coach bảo như này cũng được”. Hồ sơ hiện tại được chốt để nộp theo ngoại lệ đó. Giữ nguyên nhật ký, số lượt và các ID chưa được cung cấp; không chỉnh công cụ để cho kết quả đạt giả. Lệnh kiểm tra chuẩn vẫn báo các giới hạn gốc, còn việc chấp nhận hồ sơ là ngoại lệ của Coach theo xác nhận của người dùng. Nguồn: coach_acceptance.json. Việc nộp URL trên LMS và trình bày/chất vấn vẫn do từng thành viên thực hiện.
