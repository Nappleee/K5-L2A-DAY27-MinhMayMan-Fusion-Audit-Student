# Báo cáo cá nhân — NguyenHoBac-2A202603351

## 1. Thông tin thành viên

- Họ tên: Nguyễn Hồ Bắc
- MSSV: 2A202603351
- Bí danh & vai trò trong nhóm: P1 — Trưởng guideline (chốt ngưỡng `thresholds.yaml`, phân tích phân bố `track_health_01..04.csv`, CUSUM & hồi quy Nhánh C, phụ trách kiểm `sequence_01`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:** Đề xuất `size_cv = 0.05` và `calib_min_frames = 3` (giữ nguyên `calib_deg = 0.5`). Căn cứ: 38/41 track có `size_cv = 0.0`, 2 track bị ID swap ở mức `0.021`, chỉ có track 3 (`sequence_01`) vọt lên `0.1111`; đồng thời `calib_min_frames = 3` lọc sạch nhiễu đơn frame ở `sequence_02` (chỉ lệch 1 frame ≤ 4,5 px) trong khi vẫn bắt trọn lỗi calibration kéo dài 12 frame (f8–19) ở `sequence_01 / cam03`.
- **Một cờ đã xem trên CVAT:** `sequence_01` / frame 8 / track 2 và track 7 / `cam03` — **Đúng**. Cả xe đỗ (track 2, lệch ~19,1 px) và xe chạy (track 7, lệch ~22,2 px) đều dời cùng một khoảng từ frame 8; kết hợp CUSUM nhảy từ `0,0` lên `15,08` tại frame 8 xác nhận đây là lỗi calibration (`SNS`).
- **Một lần đổi ý khi thấy số liệu mới:** Ban đầu dự định hạ `moving_px` xuống `4.0 px` để bắt nhạy hơn, nhưng khi kiểm tra `sequence_02` thấy `cam03` và `cam05` có nhiễu đơn frame tới `4,5 px` ở frame 1 dù dữ liệu sạch. Nhóm quyết định giữ `moving_px = 6.0` và `calib_min_frames = 3` để tránh báo động giả.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** So sánh trực tiếp độ lệch trung vị giữa nhóm xe đỗ và nhóm xe chạy kết hợp hệ số hồi quy `px = a·v + b`: calibration có hệ số chặn `b` lớn (`13,21 px`) và độ dốc `a ≈ 0` (xe đỗ cũng lệch), còn đồng bộ có độ dốc `a` lớn (`+1,981 px/(m/s)`) và hệ số chặn `b` nhỏ (`1,28 px`, xe đỗ khớp).

## 3. Bằng chứng

- Đóng góp trực tiếp vào `ket-qua/thresholds.yaml`, phân tích CUSUM & hồi quy trong `ket-qua/check_report.md`, và 4 dòng kiểm tra `sequence_01` (`reviewer = P1`) trong `ket-qua/audit_log.csv`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi nằm ở **đồng bộ thời gian (time-sync)** giữa camera và LiDAR. Vì xe đỗ không di chuyển trong khoảng trễ Δt nên hình chiếu vẫn khớp, còn xe chạy đã đi thêm một đoạn `v·Δt` nên cuboid trượt khỏi thân xe. Mã nguyên nhân: **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để tránh hiện tượng rò rỉ dữ liệu / quá khớp vào tập kiểm tra (overfitting to hold-out). Khóa ngưỡng tại tag `lock-d27` đảm bảo kết quả trên `sequence_05` phản ánh trung thực khả năng tổng quát hóa của bộ quy tắc trên dữ liệu chưa từng thấy.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể: (1) **Hoán đổi ID (ID swap)** giữa hai xe ở hai vị trí khác nhau giữa hai frame liền kề (như cặp track 4–6 nhảy 84 m/s ở `sequence_03`), hoặc (2) **Lệch tâm cuboid / nhảy vị trí nhãn đột ngột (teleportation / box ma gán nhầm ID)** của cùng một track. Một lượt mở ảnh tại frame chuyển tiếp (trên camera thấy toàn cảnh track đó) sẽ phân biệt ngay: nếu có hai xe thật đổi nhãn cho nhau là ID swap, còn nếu cuboid bay sang khoảng trống hoặc lệch hẳn khỏi thân xe duy nhất là lỗi dịch chuyển nhãn.

## 5. Ghi chú đối chiếu

Phân công và các thao tác cá nhân ở trên kế thừa bộ hồ sơ import, không được AI chứng nhận là thao tác thực tế của từng người. Các bảng luyện tập đã được tái tính khớp với dữ liệu mới. CUSUM tái tính dùng trung vị tất cả residual trong 5 frame đầu làm nền; seq01/cam03 nền 2,1904 px, k=3 px, CUSUM f8=15,0829 và f19=168,0781. Các kết quả hold-out và giới hạn xác nhận trực tiếp nằm trong `ket-qua/holdout_report.md`.
