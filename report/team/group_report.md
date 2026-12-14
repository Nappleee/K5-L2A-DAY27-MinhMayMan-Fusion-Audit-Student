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
- Cam01: người dùng thấy khớp f12, nhưng lệch f19. Đã thấy lỗi tại f19, chưa xác nhận mốc bắt đầu f12. Rework f19, Hold đoạn f12–18 để đối chiếu ranh giới.
- Đã thấy lỗi tương ứng 3/3 cờ; không khẳng định độ chính xác khoảng frame 100%. Không có nhãn chuẩn độc lập để đo recall.
- checked/correct=yes xác nhận sự hiện diện lỗi. Kết quả thô riêng trong flags_holdout_raw.csv; thông tin phản hồi trong visual_review.json. Không chạy lại bộ phát hiện.
- Chi tiết: [holdout_report.md](../../ket-qua/holdout_report.md).

## 4. QC và quyết định

- Sequence 01: Rework cam03 f8–19 và kích thước track 3 f10–19; Release phần sạch theo hồ sơ luyện tập.
- Sequence 02: Release theo hồ sơ luyện tập.
- Sequence 03: Rework cam05 f0–9, yaw track 2 f6–9 và ID swap 4–6 f11–12.
- Sequence 04: Rework chiều dài track 5 và box ma track 90 f4–11.
- Sequence 05: Rework ID3–8 từ f15, Rework cam01 f19; Hold đoạn cam01 chưa rõ onset và phần chưa kiểm.
- Xem [qc6.csv](../../ket-qua/qc6.csv), [decision.md](../../ket-qua/decision.md). QC tổng hợp theo camera nên có thể Hold cả hàng camera; quyết định chi tiết ưu tiên đúng đoạn/track.
- Nhật ký 19/30 lượt, gồm 14 lượt luyện tập, 1 ảnh local AI mở và 4 lượt track/frame kiểm ID theo phản hồi người dùng. Hai lượt cam01 chờ biết ID xe để ghi đúng nhật ký.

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

## Xe màu đỏ bên phải không thấy box

Người dùng báo hiện tượng ở tất cả frame cam01 và nhiều ID cùng lệch. Đây là quan sát hiển thị, chưa xác định được ID xe đỏ. Số liệu hình chiếu tại f12 và f19 cho thấy track_id1 ngoài cùng bên phải, nên đây là ứng viên để đối chiếu, không phải danh tính đã xác nhận.

API CVAT xác nhận track_id1 (object ID 42) có cuboid ở đủ 20 frame, outside=false. Hình chiếu theo hình học lab vẫn tồn tại tại f12 và f19, cạnh phải lần lượt 1918,37 và 1914,13px trong ảnh rộng 1920px. Vì vậy không tự thêm box hoặc gán lỗi thiếu nhãn chỉ từ việc không thấy hộp trên màn hình. Cần chọn đúng track_id, bật hiển thị đối tượng và đối chiếu hộp chiếu. Bằng chứng: cam01_visibility.csv.

Phản hồi tất cả frame chưa có nhật ký theo track/frame để đối chiếu số lượt đã mở. Các số dư ngân sách tính trước đó chỉ dựa trên lượt đã ghi và hai lượt cam01 cụ thể; chưa chứng nhận tổng quỹ sau phản hồi mới. Giữ số liệu thực tế, không tự điền ID hoặc lượt kiểm chưa xác định.
