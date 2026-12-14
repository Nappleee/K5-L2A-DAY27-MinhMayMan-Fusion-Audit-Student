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

## Kết luận về xe đỏ bên phải

Ảnh toàn cửa sổ người dùng gửi ở frame 0 cho thấy Object 1 có thuộc tính track_id 1 và biểu tượng con mắt gạch chéo: đối tượng đang bị ẩn trong giao diện CVAT. API đã xác nhận cuboid track 1 có đủ 20 frame, outside=false. Vì vậy hiện tượng xe đỏ không có đường viền không được tính là lỗi thiếu nhãn mới; không thêm hoặc sửa box dữ liệu cho hiện tượng này. Người dùng đã được hướng dẫn bật lại biểu tượng con mắt. Chưa có ảnh sau thao tác để xác minh hiển thị đã khôi phục.

Ảnh frame 0 không giải quyết mốc calibration f12–19: giữ nguyên hai quan sát trước đó là f12 khớp và f19 lệch, chưa xác nhận frame bắt đầu. Nhật ký cam01 và tổng lượt xem vẫn cần đối chiếu theo ID/frame thực tế; không tự suy ra rằng mọi lượt xem trước đều là track 1.
