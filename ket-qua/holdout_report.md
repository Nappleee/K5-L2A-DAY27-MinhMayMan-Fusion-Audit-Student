# Kết quả kiểm tra sequence 05

## Trình tự chạy

- Commit khóa: `03e1b13a5f9b29d9709fa36e9d2566b191a6c826` (tag `lock-d27`, đã push trước khi chạy).
- Chạy bộ phát hiện đúng một lần; thời điểm UTC: `2026-12-14T08:50:59.110467+00:00`.
- Ngưỡng giữ nguyên SHA-256 `c6848bc3054422d48f58c47590bc69c087e25e26bfe60df162deb5b26b23909d`.
- Lệnh và mã băm gói dữ liệu, kết quả thô: [holdout_run.json](holdout_run.json).
- Script `summarize_evidence.py` chỉ tính bằng chứng số, không chạy lại các luật phát hiện.

## Ba cờ phát hiện

| Cờ | Bằng chứng số | Kết luận kỹ thuật | Xác nhận trực tiếp CVAT |
| --- | --- | --- | --- |
| cam01, f12–19, calib_step | 0,7455° > 0,5°; xe đỗ 13,40 px, xe chạy 12,41 px | Lệch calibration, SNS | Chưa kiểm |
| track 3, f14–15, implied_speed | 94,59 m/s > 50 m/s | Nghi đổi ID với track 8, LBL | Chưa kiểm |
| track 8, f14–15, implied_speed | 90,89 m/s > 50 m/s | Nghi đổi ID với track 3, LBL | Chưa kiểm |

Track 3 đổi từ (18,9108; −6,0732) m sang (13,6263; 1,7723) m; track 8 đổi từ (14,2802; 1,7909) m sang (18,8838; −6,0466) m. Kích thước cũng hoán đổi: track 3 từ 4,4024 m về 4,3123 m, track 8 đổi ngược lại. Đây là bằng chứng số cho cùng một sự cố ID swap, tạo hai cờ.

Cam03 và cam05 có độ lệch trung vị xe đỗ/xe chạy lần lượt 2,29/2,62 px và 2,18/2,09 px. Không suy ra cả sequence sạch chỉ từ việc không có cờ.

## Quyết định và giới hạn

- Hold cam01 f12–19, chờ xác nhận cuboid chiếu trực tiếp trên CVAT; nếu xác nhận thì Rework hiệu chuẩn để góc lệch ≤ 0,5°.
- Hold cặp track 3–8 từ f14 đến hết sequence, chờ kiểm tính liên tục ID tại f14–15; nếu xác nhận thì Rework ID từ f15 trở đi.
- Các phần còn lại chưa có bằng chứng lỗi mới; chưa kết luận Release toàn bộ sequence 05.
- `checked` và `correct` của ba cờ giữ trống. Chưa tính precision/recall cho hold-out; không có nhãn chuẩn để khẳng định tổng số lỗi thật.
- Nhật ký hiện 15/30 lượt; 1 lượt mới là ảnh synthetic local do AI mở, không ghi thành lượt xác nhận CVAT của sinh viên. Còn 15 lượt; sequence 05 còn tối đa 9 lượt theo giới hạn 10 lượt/sequence.

## Kế hoạch kiểm CVAT (không chạy lại bộ phát hiện)

1. f12, cam01: đối chiếu một track xe đỗ và một track xe chạy, ghi riêng từng track vào nhật ký.
2. f14 và f15, cam03: đối chiếu track 3, track 8; mỗi track tối đa 3 lượt cho cả sequence.
3. Dùng lại các ảnh đã mở nếu cần. Chỉ sau khi xem mới cập nhật checked/correct và QC.

Bằng chứng: `camera_evidence.csv`, `track_evidence.csv`, `cusum_evidence.csv`, `track_health_05.csv`. Không có dữ liệu ảnh hoặc point cloud trong bài nộp.
