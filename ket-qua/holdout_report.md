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

## Nguồn và giới hạn nhật ký

Quan sát được người dùng báo lại trong hội thoại, lưu có cấu trúc tại `visual_review.json`. Các lượt track/frame ID3–8 trên cam03 được ghi trong audit_log.csv. Chỉ ghi thêm hai lượt cam01 khi biết ID xe thực sự đã xem; không tự gán ID1 hoặc ID7 thay người dùng.

Kết quả phát hiện thô giữ nguyên ở `flags_holdout_raw.csv`; mã SHA-256 trong `holdout_run.json` áp dụng cho bản này. `flags_holdout.csv` chỉ thêm đánh dấu xác nhận thủ công.

Bằng chứng số: camera_evidence.csv, track_evidence.csv, cusum_evidence.csv, track_health_05.csv. Không đưa ảnh hoặc point cloud vào bài nộp.

Ngân sách bảo thủ: 19 lượt đã ghi có track, cộng 2 lượt cam01 đã xem nhưng chờ ID = 21/30 lượt; còn 9 lượt toàn nhóm, tối đa 3 lượt mới cho sequence05. Chưa thể xác minh giới hạn mỗi track cho hai lượt chưa có ID.

## Kết luận về xe đỏ bên phải

Ảnh toàn cửa sổ người dùng gửi ở frame 0 cho thấy Object 1 có thuộc tính track_id 1 và biểu tượng con mắt gạch chéo: đối tượng đang bị ẩn trong giao diện CVAT. API đã xác nhận cuboid track 1 có đủ 20 frame, outside=false. Vì vậy hiện tượng xe đỏ không có đường viền không được tính là lỗi thiếu nhãn mới; không thêm hoặc sửa box dữ liệu cho hiện tượng này. Người dùng đã được hướng dẫn bật lại biểu tượng con mắt. Chưa có ảnh sau thao tác để xác minh hiển thị đã khôi phục.

Người dùng đã làm rõ cam01 lệch nhẹ từ frame 0; số liệu cho thấy đoạn vượt ngưỡng bắt đầu f12. Không còn dùng mô tả cũ f12 khớp tuyệt đối để giữ Hold đoạn f12–18. Nhật ký cam01 và tổng lượt xem vẫn cần đối chiếu theo ID/frame thực tế; không tự suy ra rằng mọi lượt xem trước đều là track 1.
