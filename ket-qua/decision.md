# Quyết định bàn giao · Day 27

Quyết định được chốt theo **đơn vị nhỏ nhất đúng** (camera từ frame k, từng track cụ thể, hoặc cả sequence sạch) để tránh giữ lại phần dữ liệu đạt chuẩn.

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| `sequence_01` | `cam03`, frame 8–19 | **Rework (`SNS`)** | Góc lệch trung vị 1,10° (> 0,5°); xe đỗ lệch 18,8 px, xe chạy lệch 20,4 px; CUSUM nhảy tại f8 (`14,7` → `163,0`) | Hiệu chuẩn lại ngoại tham số `cam03` từ frame 8–19 để độ lệch trung vị ≤ 0,5° (≤ 9 px) |
| `sequence_01` | Track 3, frame 10–19 | **Rework (`LBL`)** | `l` tăng 4,35 m → 5,44 m (+25%), `size_cv = 0,1111` (> 0,05) | Khóa kích thước cuboid track 3 về chuẩn 4,35 m (`size_cv ≤ 0,05`) và kiểm tra lại |
| `sequence_01` | `cam01`, `cam05` & các track còn lại (trừ track 3 f10–19) | **Release** | `cam01` tĩnh/động 2,41/2,01 px; `cam05` 2,44/2,15 px; không có cờ lỗi khác | — |
| `sequence_02` | Toàn bộ sequence (`cam01`, `cam03`, `cam05`, 10 track) | **Release** | 0/0 cờ; mọi track `size_cv = 0,0`, `yaw_jump = 0,0°`, độ lệch trung vị mọi camera ≤ 3,06 px; 2 lượt kiểm CVAT khớp | — |
| `sequence_03` | `cam05`, frame 0–9 | **Rework (`SNS`/`PRC`)** | Xe đỗ khớp 2,08 px, xe chạy lệch 9,59 px (f0–9: hiệu moving−static trung vị 9,7 px); hồi quy `px = 1,981·v + 1,28` | Hiệu chỉnh đồng bộ timestamp `cam05` để hiệu moving−static ≤ 6,0 px và hệ số dốc hồi quy ≈ 0 |
| `sequence_03` | Track 2, frame 6–9 | **Rework (`LBL`)** | `max_yaw_jump_deg = 180,0°` (> 120°) khi xe đang đỗ (`0,48 m/s`) | Quay lại hướng heading cuboid track 2 đúng chiều xe từ frame 6–9 |
| `sequence_03` | Cặp Track 4 & Track 6, frame 11–12 | **Rework (`LBL`)** | `implied_speed = 84 m/s` (> 50 m/s); vị trí hoán đổi giữa `x=23,0 m` và `x=31,5 m` tại frame 12 | Tách và gán đúng track ID liên tục cho cặp track 4–6 từ frame 12 trở đi |
| `sequence_03` | `cam01`, `cam03` (cảm biến) & các track còn lại | **Release** | `cam01` 2,19/1,71 px, `cam03` 2,05/2,23 px; độ lệch trong ngưỡng | — |
| `sequence_04` | Track 5, frame 0–19 | **Rework (`LBL`)** | Chiều dài `l = 9,50 m` vượt ngưỡng xe con `[3,0; 6,0] m`, `median_residual_px = 8,5 px` | Chỉnh lại chiều dài cuboid track 5 khớp thân xe con (`3,0–6,0 m`) |
| `sequence_04` | Track 90, frame 4–11 | **Rework (`MDL`/`LBL`)** | `0` điểm LiDAR trong box suốt 8 frame liên tiếp, mặt đường trống trên `cam01` và `cam05` | Xóa box ma track 90 và rà soát ngưỡng lọc điểm LiDAR của mô hình tiền gán nhãn |
| `sequence_04` | `cam01`, `cam03`, `cam05` (cảm biến) & các track còn lại | **Release** | Độ lệch trung vị mọi camera 1,79–3,08 px; không có dấu hiệu lệch calib hay đồng bộ | — |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).

## Sequence 05 sau xác nhận trực tiếp

| Đơn vị | Quyết định | Bằng chứng | Điều kiện |
| --- | --- | --- | --- |
| cam01 f19 | Rework, SNS phù hợp số liệu | Người dùng thấy lệch tại f19; máy báo trung vị 0,75° trên f12–19 | Hiệu chuẩn và kiểm lại cuboid chiếu, góc lệch ≤ 0,5° |
| cam01 f12–18 | Hold | Người dùng thấy khớp tại f12, chưa nhất quán với mốc máy báo | Rà ranh giới bắt đầu, đối chiếu đúng cuboid và camera trước khi chốt đoạn sửa |
| Cặp track 3–8 từ f15 | Rework, LBL | Người dùng xác nhận đổi ID giữa f14–15 trên cam03 | Gán lại ID đúng từ f15; kiểm tính liên tục cả hai track trước Release |
| Phần chưa kiểm khác | Hold | Chưa có xác nhận trực tiếp đầy đủ | Kiểm bổ sung trong ngân sách, không suy ra sạch từ không có cờ |

Các quyết định Rework chưa đồng nghĩa dữ liệu gốc đã được sửa. Không chạy lại hold-out; giữ kết quả thô và mã băm. Chi tiết: [holdout_report.md](holdout_report.md).
