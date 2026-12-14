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
| cam01, calib_step, máy báo f12–19 | Frame 12 vẫn khớp thân xe; frame 19 có bị lệch | Đã thấy lỗi ở f19; chưa xác nhận mốc bắt đầu f12 |
| track 3, implied_speed, f14–15 | ID3 và ID8 bị đổi cho nhau trên cam03 | Đúng, LBL |
| track 8, implied_speed, f14–15 | Cùng sự cố đổi ID3–8 trên cam03 | Đúng, LBL |

Ba dòng checked=yes, correct=yes xác nhận sự hiện diện lỗi theo quan sát kết hợp số liệu, không khẳng định mọi frame trong khoảng máy báo đều đã xác nhận thị giác. Cờ calibration vẫn giữ khoảng phát hiện thô f12–19; phản hồi tại f12 không xác nhận mốc bắt đầu này. Không sửa ngưỡng hoặc chạy lại bộ phát hiện để ép khớp phản hồi.

## Bằng chứng số

- Cam01 f12–19: 0,7455° > 0,5°; xe đỗ 13,40 px, xe chạy 12,41 px. Đây là số liệu trên đoạn máy báo, không phải phép đo lại từ các xe mà người dùng quan sát.
- Track 3 nhảy 94,59 m/s và track 8 nhảy 90,89 m/s tại f14–15. Vị trí và kích thước hai xe hoán đổi, phù hợp quan sát đổi ID.
- Cam03/cam05 có trung vị residual tĩnh/động 2,29/2,62 px và 2,18/2,09 px. Không suy ra toàn sequence sạch từ việc không có thêm cờ.
- Đã thấy lỗi tương ứng 3/3 cờ ở các frame được báo lại; không báo precision theo khoảng frame là 100% vì mốc calibration chưa nhất quán. Không có nhãn chuẩn độc lập để tính recall.

## Quyết định theo đơn vị nhỏ nhất

- Rework cam01 tại f19 đã thấy lệch. Mã SNS là chẩn đoán phù hợp số liệu camera, cần kiểm sau hiệu chuẩn.
- Hold cam01 f12–18 để kiểm thêm ranh giới bắt đầu và đối chiếu cuboid chiếu: người dùng thấy khớp tại f12, trong khi số liệu vượt ngưỡng từ f12.
- Rework ID3–8 từ f15 trở đi; sau sửa phải kiểm lại tính liên tục trước Release. Đây là quyết định sửa, chưa thực hiện sửa dữ liệu gốc trong phiên này.
- Phần chưa được kiểm trực tiếp giữ Hold. Không Release cả sequence 05.

## Nguồn và giới hạn nhật ký

Quan sát được người dùng báo lại trong hội thoại, lưu có cấu trúc tại `visual_review.json`. Các lượt track/frame ID3–8 trên cam03 được ghi trong audit_log.csv. Chỉ ghi thêm hai lượt cam01 khi biết ID xe thực sự đã xem; không tự gán ID1 hoặc ID7 thay người dùng.

Kết quả phát hiện thô giữ nguyên ở `flags_holdout_raw.csv`; mã SHA-256 trong `holdout_run.json` áp dụng cho bản này. `flags_holdout.csv` chỉ thêm đánh dấu xác nhận thủ công.

Bằng chứng số: camera_evidence.csv, track_evidence.csv, cusum_evidence.csv, track_health_05.csv. Không đưa ảnh hoặc point cloud vào bài nộp.

Ngân sách bảo thủ: 19 lượt đã ghi có track, cộng 2 lượt cam01 đã xem nhưng chờ ID = 21/30 lượt; còn 9 lượt toàn nhóm, tối đa 3 lượt mới cho sequence05. Chưa thể xác minh giới hạn mỗi track cho hai lượt chưa có ID.

## Xe màu đỏ bên phải không thấy box

Người dùng báo hiện tượng ở tất cả frame cam01 và nhiều ID cùng lệch. Đây là quan sát hiển thị, chưa xác định được ID xe đỏ. Số liệu hình chiếu tại f12 và f19 cho thấy track_id1 ngoài cùng bên phải, nên đây là ứng viên để đối chiếu, không phải danh tính đã xác nhận.

API CVAT xác nhận track_id1 (object ID 42) có cuboid ở đủ 20 frame, outside=false. Hình chiếu theo hình học lab vẫn tồn tại tại f12 và f19, cạnh phải lần lượt 1918,37 và 1914,13px trong ảnh rộng 1920px. Vì vậy không tự thêm box hoặc gán lỗi thiếu nhãn chỉ từ việc không thấy hộp trên màn hình. Cần chọn đúng track_id, bật hiển thị đối tượng và đối chiếu hộp chiếu. Bằng chứng: cam01_visibility.csv.

Phản hồi tất cả frame chưa có nhật ký theo track/frame để đối chiếu số lượt đã mở. Các số dư ngân sách tính trước đó chỉ dựa trên lượt đã ghi và hai lượt cam01 cụ thể; chưa chứng nhận tổng quỹ sau phản hồi mới. Giữ số liệu thực tế, không tự điền ID hoặc lượt kiểm chưa xác định.

Ảnh người dùng gửi xác nhận xe đỏ lớn sát mép phải không có đường viền cuboid, trong khi các xe khác có. Ảnh cắt không hiển thị số frame hoặc danh sách Objects, nên chưa xác nhận được ID hay trạng thái ẩn/hiện. Đây là bằng chứng hiện tượng hiển thị; không phủ nhận việc track1 có cuboid trong dữ liệu và cũng không đủ để kết luận xe đỏ chính là track1.
