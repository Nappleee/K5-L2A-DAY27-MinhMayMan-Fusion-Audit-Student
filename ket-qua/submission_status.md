# Trạng thái hồ sơ nộp bài · 14/12/2026

## Đã hoàn thành

- Repo là fork public, tên đã chuẩn hóa thành `K5-L2A-DAY27-MinhMayMan-FusionAudit`.
- URL bài: https://github.com/Nappleee/K5-L2A-DAY27-MinhMayMan-FusionAudit
- Đúng ba cặp tên/MSSV theo người dùng; ngoại lệ nhóm ba người được Coach cho phép theo xác nhận trong phiên.
- Bảng sức khỏe, ngưỡng có lý do, cờ luyện tập và nhật ký đã đối chiếu lại với dữ liệu mới.
- Commit `03e1b13`, tag `lock-d27` đã push trước khi chạy hold-out; không chỉnh ngưỡng sau khóa.
- Hold-out chạy đúng một lần, phát hiện ba cờ; có biên bản lệnh, thời gian UTC và SHA-256 trong `holdout_run.json`.
- Có đủ báo cáo nhóm, ba báo cáo cá nhân với Exit ticket, QC, quyết định và PDF 5 trang.
- PDF đã render kiểm tra cả 5 trang, không có chữ vượt khổ trang.
- CVAT local tại http://localhost:8080 đã chạy và nạp năm task kèm cuboid; task và job được liệt kê trong `cvat_tasks.csv`.
- Tài khoản local dùng để nạp task được lưu trong `local/day27_access.json` (bị Git bỏ qua); không đưa mật khẩu vào bài nộp.

## Tự kiểm

```powershell
$env:PYTHONUTF8 = '1'
.venv/Scripts/python.exe -m labkit --checkpoint submit --min-team-size 3
.venv/Scripts/python.exe tests/test_labkit.py
.venv/Scripts/python.exe check_setup.py --data data --cvat-url http://localhost:8080
```

Tùy chọn `--min-team-size 3` là ngoại lệ Coach đã cho phép. Lệnh mặc định vẫn yêu cầu ít nhất bốn người, không được trình bày như mặc định đã qua.

## Cần thao tác trực tiếp trước khi chốt bàn giao

1. Đã nhận phản hồi trực tiếp cho ba cờ: ID3–8 đổi tại f14–15; cam01 khớp f12, lệch f19. Các cờ xác nhận sự hiện diện lỗi. Còn cần rà mốc bắt đầu calibration và xác định ID xe đã xem tại cam01 để hoàn thiện nhật ký. Rework theo quyết định; phần chưa rõ giữ Hold.
2. Các thành viên đối chiếu đóng góp cá nhân kế thừa từ bộ hồ sơ import và tự trình bày câu trả lời khi chất vấn.
3. Mỗi người tự nộp URL repo public trên LMS bằng tài khoản cá nhân và hoàn thành phần trình bày/chất vấn.

Không chạy lại bộ phát hiện hold-out. Lệnh `summarize_evidence.py` chỉ tổng hợp số liệu; lệnh `build_submission.py` chỉ tạo tài liệu, không thay thế việc kiểm CVAT.

Phần cộng điểm CVAT là tùy chọn, chưa thực hiện. Hồ sơ đủ cấu trúc không đồng nghĩa Coach đã xác nhận chất lượng hoặc đủ điểm.

## Xe màu đỏ bên phải không thấy box

Người dùng báo hiện tượng ở tất cả frame cam01 và nhiều ID cùng lệch. Đây là quan sát hiển thị, chưa xác định được ID xe đỏ. Số liệu hình chiếu tại f12 và f19 cho thấy track_id1 ngoài cùng bên phải, nên đây là ứng viên để đối chiếu, không phải danh tính đã xác nhận.

API CVAT xác nhận track_id1 (object ID 42) có cuboid ở đủ 20 frame, outside=false. Hình chiếu theo hình học lab vẫn tồn tại tại f12 và f19, cạnh phải lần lượt 1918,37 và 1914,13px trong ảnh rộng 1920px. Vì vậy không tự thêm box hoặc gán lỗi thiếu nhãn chỉ từ việc không thấy hộp trên màn hình. Cần chọn đúng track_id, bật hiển thị đối tượng và đối chiếu hộp chiếu. Bằng chứng: cam01_visibility.csv.

Phản hồi tất cả frame chưa có nhật ký theo track/frame để đối chiếu số lượt đã mở. Các số dư ngân sách tính trước đó chỉ dựa trên lượt đã ghi và hai lượt cam01 cụ thể; chưa chứng nhận tổng quỹ sau phản hồi mới. Giữ số liệu thực tế, không tự điền ID hoặc lượt kiểm chưa xác định.
