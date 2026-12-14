# Báo cáo nhóm · Day 27 · MinhMayMan

## 1. Thành viên và phạm vi

Lớp L2A, Nhánh C. Coach đã cho phép nhóm 3 người theo xác nhận của người dùng ngày 14/12/2026.

| Thành viên | MSSV | Vai trò |
| --- | --- | --- |
| Nguyễn Hồ Bắc | 2A202603351 | P1, ngưỡng và phân tích |
| Đinh Hữu Thái An | 2A202603283 | P2, bộ kiểm tra và sequence 02–03 |
| Nguyễn Nhật Minh | 2A202603210 | P3, nhật ký, QC, tổng hợp |

Phân công chi tiết: [TEAM.md](../../TEAM.md). Các phần ghi đóng góp cá nhân kế thừa hồ sơ import; AI không chứng nhận từng người đã trực tiếp thực hiện các thao tác đó.

## 2. Kết quả luyện tập đã đối chiếu lại

- Bốn bảng sức khỏe và tám cờ tái tính từ dữ liệu luyện tập khớp kết quả import.
- Ngưỡng có lý do từ dữ liệu, `calib_deg = 0.5`; xem [thresholds.yaml](../../ket-qua/thresholds.yaml).
- Hồ sơ import ghi 8/8 cờ đã xem và đúng, tương ứng 7 sự cố nhóm ghi nhận; đây là precision trên các cờ đã kiểm, không phải chứng minh toàn bộ dữ liệu không còn lỗi.
- Recall 7/7 trong báo cáo cũ chỉ là ước lượng trên các sự cố nhóm đã tìm thấy, không có nhãn chuẩn độc lập.
- Sequence 02 có 0 cờ, hai lượt kiểm trong nhật ký; không siết ngưỡng theo một frame nhiễu.
- Bảng xe đỗ/xe chạy, hồi quy và CUSUM được tái tính trong [camera_evidence.csv](../../ket-qua/camera_evidence.csv), [cusum_evidence.csv](../../ket-qua/cusum_evidence.csv).
- Cam03 sequence 01 f8–19: xe đỗ 18,71 px, xe chạy 20,53 px. Cam05 sequence 03 f0–9: xe đỗ 1,93 px, xe chạy 12,48 px; hồi quy toàn sequence `px = 1,9808·v + 1,2779`.

## 3. Hold-out sequence 05

- Tag lock-d27 đã push trước lần chạy duy nhất, giữ nguyên ngưỡng.
- Ba cờ: calibration cam01 f12–19 (0,75°), implied_speed track 3 và 8 f14–15 (95/91 m/s làm tròn).
- Người dùng xác nhận ID3–8 đổi ID trên cam03 giữa f14–15. Hai cờ ID đúng; Rework ID từ f15.
- Cam01: người dùng làm rõ lệch nhẹ từ f0. Số liệu f0–11 dưới 0,5°; f12–19 vượt 0,5°. Rework calibration f12–19; không mở rộng cờ máy về f0. ID 2 và ID 7 đã được xác nhận tại f12, f19; các lượt cam01 khác chưa được báo ID cụ thể.
- Đã thấy lỗi tương ứng 3/3 cờ; không khẳng định độ chính xác khoảng frame 100%. Không có nhãn chuẩn độc lập để đo recall.
- checked/correct=yes xác nhận sự hiện diện lỗi. Kết quả thô riêng trong flags_holdout_raw.csv; thông tin phản hồi trong visual_review.json. Không chạy lại bộ phát hiện.
- Chi tiết: [holdout_report.md](../../ket-qua/holdout_report.md).

## 4. QC và quyết định

- Sequence 01: Rework cam03 f8–19 và kích thước track 3 f10–19; Release phần sạch theo hồ sơ luyện tập.
- Sequence 02: Release theo hồ sơ luyện tập.
- Sequence 03: Rework cam05 f0–9, yaw track 2 f6–9 và ID swap 4–6 f11–12.
- Sequence 04: Rework chiều dài track 5 và box ma track 90 f4–11.
- Sequence 05: Rework calibration cam01 f12–19 và ID3–8 từ f15; phần chưa kiểm giữ Hold.
- Xem [qc6.csv](../../ket-qua/qc6.csv), [decision.md](../../ket-qua/decision.md). QC tổng hợp theo camera nên có thể Hold cả hàng camera; quyết định chi tiết ưu tiên đúng đoạn/track.

## 5. Báo cáo cá nhân và trình bày

- [Nguyễn Hồ Bắc](2A202603351_NguyenHoBac.md)
- [Đinh Hữu Thái An](2A202603283_DinhHuuThaiAn.md)
- [Nguyễn Nhật Minh](2A202603210_NguyenNhatMinh.md)
- [Bản trình bày 5 trang](../../ket-qua/present.pdf)
- Không thực hiện phần cộng điểm CVAT tùy chọn.

## 6. Cách sử dụng AI và tự kiểm

AI hỗ trợ chạy script trên dữ liệu synthetic, đối chiếu CSV, hồi quy/CUSUM, soạn báo cáo và PDF. Bốn bộ cờ luyện tập được so khớp theo toàn bộ trường phát hiện; ngưỡng hold-out đối chiếu mã băm tại tag khóa. AI mở một ảnh synthetic local; người dùng đã quan sát CVAT và báo lại các frame12/19 cam01 và14–15 cam03. Thành viên cần đối chiếu các đóng góp kế thừa trước khi chất vấn.

Lệnh soát hồ sơ: `python -m labkit --checkpoint submit --min-team-size 3`. Tùy chọn 3 chỉ dùng theo ngoại lệ Coach đã cho phép; mặc định công cụ vẫn là 4.

Việc nộp URL trên LMS bằng tài khoản từng người và buổi chất vấn chưa được thực hiện trong phiên này.

## Kết luận về xe đỏ bên phải

Ảnh toàn cửa sổ người dùng gửi ở frame 0 cho thấy Object 1 có thuộc tính track_id 1 và biểu tượng con mắt gạch chéo: đối tượng đang bị ẩn trong giao diện CVAT. API đã xác nhận cuboid track 1 có đủ 20 frame, outside=false. Vì vậy hiện tượng xe đỏ không có đường viền không được tính là lỗi thiếu nhãn mới; không thêm hoặc sửa box dữ liệu cho hiện tượng này. Người dùng đã được hướng dẫn bật lại biểu tượng con mắt. Chưa có ảnh sau thao tác để xác minh hiển thị đã khôi phục.

Cam01: người dùng làm rõ lệch nhẹ từ f0. Số liệu f0–11 dưới 0,5°; f12–19 vượt 0,5°. Rework calibration f12–19; không mở rộng cờ máy về f0. ID 2 và ID 7 đã được xác nhận tại f12, f19; các lượt cam01 khác chưa được báo ID cụ thể.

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
