# Báo cáo cá nhân — NguyenNhatMinh-2A202603210

## 1. Thông tin thành viên

- Họ tên: Nguyễn Nhật Minh
- MSSV: 2A202603210
- Bí danh & vai trò trong nhóm: P3 — Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt), Trưởng QC (`qc6.csv`, `decision.md`) & Điều phối (`present.pdf`, `group_report.md`, phụ trách kiểm `sequence_04`)

## 2. Phần việc phụ trách và đóng góp cụ thể

- **Ngưỡng đã đề xuất và con số làm căn cứ:** Đề xuất `no_support_frames = 3` (kết hợp `min_points = 10`) và kiểm tra `car_size_range: l ∈ [3.0, 6.0] m`. Căn cứ: tất cả track thật trên 4 sequence đều có ≥ 20 điểm LiDAR mỗi frame, còn track 90 (`sequence_04`) có `0` điểm liên tiếp 8 frame (f4–11); track 5 có `l = 9,50 m` tách biệt hoàn toàn khỏi phân bố xe con (`4,21–4,90 m`).
- **Một cờ đã xem trên CVAT:** `sequence_04` / frame 7 / track 90 / `cam01` và `cam05` — **Đúng**. Trên cả hai góc camera, vị trí chiếu cuboid track 90 là mặt đường trống, kết hợp `0` điểm LiDAR xác nhận đây là box ma từ mô hình tiền gán nhãn (`MDL`). Ngoài ra đã xem track 5 ở frame 10 (`cam01`) xác nhận cuboid kéo dài `9,50 m` thừa hẳn khỏi thân xe con (`LBL`).
- **Một lần đổi ý khi thấy số liệu mới:** Ban đầu định gộp quyết định `Rework` cho cả `sequence_01` và `sequence_04`, nhưng khi rà soát số liệu từng camera (`cam01`, `cam05` của `sequence_01` chỉ lệch 2,0–2,4 px; `cam03` của `sequence_04` sạch 0 cờ), nhóm đã thu hẹp quyết định về đúng **đơn vị nhỏ nhất** (tách riêng camera cảm biến với track bị lỗi nhãn) để không làm chậm bàn giao phần dữ liệu sạch.
- **Dấu hiệu tin nhất để phân biệt calibration và đồng bộ:** Bảng so sánh độ lệch trung vị xe đỗ vs xe chạy theo từng camera: xe đỗ là "mỏ neo" vì tốc độ bằng 0 nên không chịu ảnh hưởng trễ thời gian; hễ xe đỗ lệch theo bước nhảy là calibration, còn xe đỗ khớp mà chỉ xe chạy lệch là đồng bộ.

## 3. Bằng chứng

- Trực tiếp quản lý và ghi `ket-qua/audit_log.csv` (14/30 lượt, đúng giới hạn ≤ 3 lượt/track và ≤ 10 lượt/sequence), lập `ket-qua/qc6.csv`, `ket-qua/decision.md`, `report/team/group_report.md` và xuất 5 slide trình bày `ket-qua/present.pdf`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Nhiều khả năng là **lỗi đồng bộ thời gian (time-sync)** giữa ảnh camera và dữ liệu LiDAR (do độ lệch tỷ lệ với vận tốc, xe đỗ không bị ảnh hưởng). Mã nguyên nhân: **`SNS`** hoặc **`PRC`**.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì `sequence_05` là tập kiểm tra độc lập (hold-out). Nếu chỉnh ngưỡng sau khi xem kết quả trên `sequence_05` sẽ gây quá khớp (overfitting) và làm sai lệch đánh giá năng lực phát hiện lỗi thực tế của bộ ngưỡng trên các lô dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: Hai nguyên nhân có thể: (1) **Hoán đổi track ID (ID swap)** giữa hai xe ở vị trí khác nhau tại frame chuyển tiếp, hoặc (2) **Lỗi nhảy vị trí cuboid** (gán nhầm hộp 3D sang vị trí khác/box ma trong 1 frame). Chỉ cần 1 lượt mở ảnh đúng tại frame báo lỗi: nhìn xem hai xe thật có bị tráo ID cho nhau không (ID swap) hay cuboid bị nhảy lệch ra khỏi xe duy nhất (lỗi vị trí hộp).

## 5. Ghi chú đối chiếu

Phân công và các thao tác cá nhân ở trên kế thừa bộ hồ sơ import, không được AI chứng nhận là thao tác thực tế của từng người. Các bảng luyện tập đã được tái tính khớp với dữ liệu mới. CUSUM tái tính dùng trung vị tất cả residual trong 5 frame đầu làm nền; seq01/cam03 nền 2,1904 px, k=3 px, CUSUM f8=15,0829 và f19=168,0781. Các kết quả hold-out và giới hạn xác nhận trực tiếp nằm trong `ket-qua/holdout_report.md`.
