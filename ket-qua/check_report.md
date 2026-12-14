# Bảng đúng/sai của bộ kiểm tra · Day 27

## 1. Tổng hợp Precision theo từng luật (seq 01–04)

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `calib_step` | `sequence_01` | 1 | 1 | 1 | 0 | 1/1 | `cam03` f8–19, góc lệch trung vị 1,10° (> 0,5°), mã `SNS` |
| `moving_only` | `sequence_03` | 1 | 1 | 1 | 0 | 1/1 | `cam05` f0–9, hiệu moving−static trung vị 9,7 px, mã `SNS` (hoặc `PRC`) |
| `size_plausible` | `sequence_04` | 1 | 1 | 1 | 0 | 1/1 | Track 5 f0–19, chiều dài `l = 9,50 m` vượt ngưỡng [3,0; 6,0] m, mã `LBL` |
| `size_drift` | `sequence_01` | 1 | 1 | 1 | 0 | 1/1 | Track 3 f10–19, `l` tăng từ 4,35 m lên 5,44 m (+25%), `size_cv = 0,1111`, mã `LBL` |
| `yaw_flip` (trong `size_drift`) | `sequence_03` | 1 | 1 | 1 | 0 | 1/1 | Track 2 f6–9, yaw lật 180,0°, mã `LBL` |
| `implied_speed` | `sequence_03` | 2 | 2 | 2 | 0 | 2/2 | Track 4 và Track 6 f11–12 nhảy 84 m/s do hoán đổi ID (ID swap), mã `LBL` |
| `no_support` | `sequence_04` | 1 | 1 | 1 | 0 | 1/1 | Track 90 f4–11 có 0 điểm LiDAR/frame, không có xe trên ảnh (box ma), mã `MDL` (hoặc `LBL`) |
| **Tổng cộng** | **seq 01–04** | **8** | **8** | **8** | **0** | **8/8** | Luyện tập có 14 dòng/11 bộ ảnh khác nhau; kết luận ngân sách cuối bài nằm ở mục nhật ký cập nhật |

## 2. Xử lý sequence sạch (`sequence_02`) và điều chỉnh ngưỡng

- **`sequence_02`** có **0 cờ báo**. Nhóm đã kiểm tra ngẫu nhiên 2 lượt (f1 `cam03` track 8 nơi có hiệu moving−static cao nhất 4,5 px và f10 `cam01` track 1) và kiểm tra bảng `track_health_02.csv`: toàn bộ 10 track có `size_cv = 0,0`, `max_yaw_jump_deg = 0,0°`, `l_mean ∈ [4,21; 4,63] m`, độ lệch trung vị mọi camera ≤ 3,06 px.
- **Quyết định ngưỡng:** Không siết `moving_px` xuống dưới 4,5 px và giữ `calib_min_frames = 3` để tránh báo động giả trên `sequence_02` (vốn chỉ có nhiễu đơn frame 4,3–4,5 px ở f1).

## 3. Phân biệt đồng bộ và calibration (Nhánh B & Nhánh C)

- **Calibration (`sequence_01`, `cam03`, frame 8–19):** Xe đỗ (track 2, 4, 5, 6) lệch trung vị **18,8 px** (f8: 19,1 px), xe chạy (track 7–10) lệch trung vị **20,4 px** (f8: 22,2 px) — cả hai nhóm lệch gần như bằng nhau và xuất hiện dạng bước nhảy từ frame 8.
- **Đồng bộ thời gian (`sequence_03`, `cam05`, frame 0–9):** Xe đỗ (track 1, 3–6) khớp ảnh với độ lệch trung vị **2,08 px** (f0: 1,6 px), nhưng xe chạy (track 7–10) lệch trung vị **9,59 px** (f0–4: 14,6–15,5 px) và tăng tuyến tính theo tốc độ.

### Bảng độ lệch trung vị xe đỗ / xe chạy và hồi quy theo tốc độ (Nhánh B & C)

| Sequence | Camera | Trung vị xe đỗ (px) | Trung vị xe chạy (px) | Hồi quy `px = a·v + b` | Chẩn đoán |
| --- | --- | ---: | ---: | --- | --- |
| `sequence_01` | `cam01` | 2,41 | 2,01 | `px = -0,005·v + 2,82` | Bình thường |
| `sequence_01` | `cam03` | **15,84** *(f8–19: 18,8)* | **13,28** *(f8–19: 20,4)* | `px = -0,127·v + 13,21` *(hệ số chặn cao, dốc ≈ 0)* | **Lệch Calibration (`SNS`) từ f8** |
| `sequence_01` | `cam05` | 2,44 | 2,15 | `px = +0,003·v + 2,71` | Bình thường |
| `sequence_02` | `cam01` | 1,70 | 2,31 | `px = +0,061·v + 2,10` | Sạch |
| `sequence_02` | `cam03` | 1,60 | 3,06 | `px = +0,111·v + 2,06` | Sạch |
| `sequence_02` | `cam05` | 2,07 | 2,50 | `px = +0,032·v + 2,50` | Sạch |
| `sequence_03` | `cam01` | 2,19 | 1,71 | `px = -0,041·v + 2,81` | Bình thường |
| `sequence_03` | `cam03` | 2,05 | 2,23 | `px = +0,042·v + 2,16` | Bình thường |
| `sequence_03` | `cam05` | **2,08** | **9,59** *(f0–9: 12,6)* | `px = +1,981·v + 1,28` *(hệ số dốc lớn, chặn thấp)* | **Lệch Đồng bộ (`SNS`/`PRC`) f0–9** |
| `sequence_04` | `cam01` | 2,58 | 2,09 | `px = -0,084·v + 4,10` | Bình thường |
| `sequence_04` | `cam03` | 1,79 | 2,92 | `px = +0,089·v + 2,34` | Bình thường |
| `sequence_04` | `cam05` | 3,08 | 2,31 | `px = -0,115·v + 4,03` | Bình thường |

### Ước lượng điểm nhảy Calibration bằng CUSUM (Nhánh C)

Trên chuỗi độ lệch trung vị theo frame của `sequence_01 / cam03` (mốc nền `μ₀ = 2,6 px` từ 5 frame đầu, độ rộng cho phép `k = 3,0 px`):
- Frame 0–7: độ lệch trung vị `1,2–3,0 px`, `CUSUM = 0,0`.
- **Frame 8:** độ lệch nhảy lên `20,3 px`, `CUSUM` vọt lên `14,7` và tăng tuyến tính tới `163,0` tại frame 19.
- Kết luận CUSUM: điểm bắt đầu lệch calibration chính xác tại **frame 8** (`cam03`, `sequence_01`).

## 4. Recall ước lượng (Nhánh C)

- **Recall = 7/7** sự cố lỗi nhóm xác nhận được trên `sequence_01..04` (tương ứng 8/8 cờ vì sự cố ID swap giữa track 4 và track 6 tạo 2 cờ `implied_speed`). Mẫu số = tổng số lỗi thật nhóm tìm thấy qua kết hợp phân bố `track_health` và 14 lượt kiểm tra trên CVAT.

## 5. Đối chiếu tự động trên dữ liệu đã import

Bốn bảng sức khỏe và 8 cờ tái tính khớp bộ kết quả import. Trạng thái checked/correct của luyện tập là ghi nhận kế thừa, không phải tám lượt CVAT mới trong phiên tự động. Các con số xấp xỉ ở phần trên giữ theo báo cáo import; số liệu tính lại chính xác nằm trong camera_evidence.csv và cusum_evidence.csv.

CUSUM tính lại: nền median tất cả residual cam03 trong f0–4 = 2,1904 px, k=3 px; f8 = 15,0829, f19 = 168,0781. Calibration seq01 f8–19: xe đỗ/xe chạy 18,7073/20,5277 px; đồng bộ seq03 f0–9: 1,9301/12,4804 px. Không trộn trung vị toàn sequence với trung vị đoạn lỗi.

Cam01: người dùng làm rõ lệch nhẹ từ f0. Số liệu f0–11 dưới 0,5°; f12–19 vượt 0,5°. Rework calibration f12–19; không mở rộng cờ máy về f0. Nhật ký cam01 còn cần đối chiếu ID/frame thực tế.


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


## Chấp nhận ngoại lệ của Coach

Sau khi được thông báo các giới hạn trên, người dùng xác nhận: “coach bảo như này cũng được”. Hồ sơ hiện tại được chốt để nộp theo ngoại lệ đó. Giữ nguyên nhật ký, số lượt và các ID chưa được cung cấp; không chỉnh công cụ để cho kết quả đạt giả. Lệnh kiểm tra chuẩn vẫn báo các giới hạn gốc, còn việc chấp nhận hồ sơ là ngoại lệ của Coach theo xác nhận của người dùng. Nguồn: coach_acceptance.json. Việc nộp URL trên LMS và trình bày/chất vấn vẫn do từng thành viên thực hiện.
