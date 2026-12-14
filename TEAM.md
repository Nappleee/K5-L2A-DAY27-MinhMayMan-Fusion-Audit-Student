# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): MinhMayMan
- Lớp / Level: L2A
- Nhánh thực hiện: C
- Ngoại lệ số thành viên: Coach đã cho phép nhóm 3 người, theo xác nhận của Nguyễn Hồ Bắc trong phiên làm bài ngày 14/12/2026. Tự kiểm bằng `python -m labkit --checkpoint submit --min-team-size 3`.
- Ngoại lệ hồ sơ kiểm ảnh: sau khi công khai số lượt vượt quỹ và các ID chưa được báo, người dùng xác nhận Coach chấp nhận hồ sơ hiện tại. Xem [ghi nhận ngoại lệ](ket-qua/coach_acceptance.json); giữ nguyên số liệu thực tế, không khai rằng lệnh kiểm tra ngân sách chuẩn đã đạt.
- Repo nhóm: `K5-L2A-DAY27-MinhMayMan-FusionAudit` — https://github.com/Nappleee/K5-L2A-DAY27-MinhMayMan-FusionAudit

## Thành viên

Nhóm gồm 3 thành viên (P3 kiêm Điều phối và Trưởng QC). Dùng cột `Bí danh` (`P1` … `P3`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Bí danh | Vai trò |
| --: | ------ | ---- | ------- | ------- |
|   1 | Nguyễn Hồ Bắc | 2A202603351 | P1 | Trưởng guideline (chốt ngưỡng `thresholds.yaml`, ghi lý do từ phân bố, CUSUM & hồi quy) |
|   2 | Đinh Hữu Thái An | 2A202603283 | P2 | Người chạy lệnh (`labkit`, `fusion_checks_l2.py`, giữ tên tệp, xác nhận cờ) |
|   3 | Nguyễn Nhật Minh | 2A202603210 | P3 | Trưởng nhật ký (`audit_log.csv`, giữ quỹ 30 lượt), Trưởng QC (`qc6.csv`) & Điều phối (5 slide) |

Chia sequence 01–04 cho các máy: P1 phụ trách `sequence_01`, P2 phụ trách `sequence_02` và `sequence_03`, P3 phụ trách `sequence_04` và tổng hợp `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: Track 1–6 (tốc độ 0.36–0.58 m/s; độ lệch hình chiếu 0.6–3.4 px)
- Xe chạy track: Track 7–10 (tốc độ 6.77–13.36 m/s; độ lệch hình chiếu 0.3–3.0 px)
- Nhân chứng đang bất đồng (nếu có): Không có ở frame 0. Cả 3 nhân chứng (điểm LiDAR, ảnh camera và cuboid 3D chiếu lên `cam01`, `cam03`, `cam05`) đều khớp nhau trong phạm vi nhiễu ~1–3 px.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

- `report/team/2A202603351_NguyenHoBac.md`
- `report/team/2A202603283_DinhHuuThaiAn.md`
- `report/team/2A202603210_NguyenNhatMinh.md`
