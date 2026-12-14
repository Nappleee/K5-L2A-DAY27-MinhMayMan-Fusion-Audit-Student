# Báo cáo cá nhân — DinhHuuThaiAn-2A202603283

## 1. Thông tin thành viên

- Họ tên: Đinh Hữu Thái An
- MSSV: 2A202603283
- Bí danh & vai trò: P2 — chạy bộ kiểm tra, phụ trách sequence 02 và 03 theo TEAM.md.

## 2. Phần việc và bằng chứng trong hồ sơ

- Nhật ký import ghi P2 phụ trách 7 lượt: sequence 02 có 2, sequence 03 có 5. Đây là phân công và ghi nhận kế thừa; báo cáo được AI hỗ trợ soạn từ hồ sơ.
- Ngưỡng đề xuất theo dữ liệu: giữ `moving_px = 6.0`, `calib_min_frames = 3`, `v_max_car_ms = 50`. Sequence 02 có nhiễu đơn frame nhưng không có chuỗi vượt ngưỡng; cặp track 4–6 sequence 03 nhảy 84 m/s.
- Cờ tiêu biểu trong nhật ký: sequence 03, f0, cam05, track 7 lệch khoảng 15 px trong khi track 1 xe đỗ khớp khoảng 1,6 px; dấu hiệu đồng bộ SNS/PRC.
- Điều chỉnh khi có dữ liệu mới: không hạ moving_px về 4 px vì có nhiễu đơn frame tới 4,5 px trên sequence 02.
- Dấu hiệu phân biệt: calibration làm cả xe đỗ và xe chạy lệch; đồng bộ làm độ lệch tăng theo vận tốc. Hồi quy toàn sequence 03 cam05 có dốc 1,9808 và chặn 1,2779 px.
- Tệp liên quan: `flags_02.csv`, `flags_03.csv`, `audit_log.csv`, `check_report.md`. Kết quả tái tính trên dữ liệu mới khớp tám cờ luyện tập của nhóm.

## 3. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px: nguyên nhân và mã?**
   - Khả năng cao là lệch đồng bộ camera–LiDAR, mã SNS hoặc PRC. Sai lệch tăng gần theo v·Δt; cần kiểm nhiều track và frame để loại nhiễu.
2. **Vì sao khóa ngưỡng trước sequence 05?**
   - Để giữ tập kiểm tra độc lập, tránh chỉnh ngưỡng theo kết quả hold-out. Nhóm đã push tag lock-d27 trước lần chạy duy nhất và lưu mã băm ngưỡng.
3. **Cờ implied_speed 80 m/s có hai nguyên nhân nào; kiểm một lượt ra sao?**
   - Có thể đổi ID giữa hai xe hoặc cuboid nhảy sai vị trí trên cùng một xe. Mở frame chuyển tiếp và đối chiếu ID, vị trí hai xe với frame liền trước đã có; hai xe đổi nhãn cho nhau là ID swap, hộp nhảy khỏi xe mà không có xe tương ứng là lỗi vị trí nhãn.

Các câu trả lời được hỗ trợ soạn từ bài làm; thành viên cần hiểu và tự trình bày khi chất vấn.
