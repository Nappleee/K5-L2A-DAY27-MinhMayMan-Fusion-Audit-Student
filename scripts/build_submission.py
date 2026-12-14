"""Build the Day 27 reports and five-page PDF from the recorded audit evidence."""
import csv
import json
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua"
TEAM = ROOT / "report/team"


def write(path, text):
    path.write_text(text.strip() + "\n", encoding="utf-8", newline="\n")


def rows(name):
    with (OUT / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main():
    if any(r["checked"] for r in rows("flags_holdout.csv")):
        raise SystemExit("Hold-out đã được kiểm trực tiếp. Không ghi đè báo cáo đã xác nhận bằng bản nháp; chỉ gọi make_pdf khi cần cập nhật PDF.")
    receipt = json.loads((OUT / "holdout_run.json").read_text(encoding="utf-8"))
    assert receipt["exit_code"] == 0 and receipt["run_count"] == 1
    camera = rows("camera_evidence.csv")
    def cam(seq, name, start=0, end=19):
        return next(r for r in camera if r["seq"] == seq and r["cam"] == name and int(r["frame_from"]) == start and int(r["frame_to"]) == end)
    h = cam("sequence_05", "cam01", 12, 19)
    audit = rows("audit_log.csv")
    if not any(r["seq"] == "sequence_05" for r in audit):
        audit.append(dict(seq="sequence_05", frame="12", track_id="1", cam="cam01", reviewer="AI", reason="kiem anh synthetic local sau khi chay holdout; khong phai xac nhan CVAT", finding="anh local da mo; so lieu calibration 0.7455 deg; chua xem cuboid chieu trong CVAT nen giu checked/correct trong"))
        with (OUT / "audit_log.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(audit[0]), lineterminator="\n")
            writer.writeheader(); writer.writerows(audit)
    total = len(audit)
    write(OUT / "holdout_report.md", f"""
# Kết quả kiểm tra sequence 05

## Trình tự chạy

- Commit khóa: `{receipt['lock_commit']}` (tag `lock-d27`, đã push trước khi chạy).
- Chạy bộ phát hiện đúng một lần; thời điểm UTC: `{receipt['started_at_utc']}`.
- Ngưỡng giữ nguyên SHA-256 `{receipt['thresholds_sha256']}`.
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
- Nhật ký hiện {total}/30 lượt; 1 lượt mới là ảnh synthetic local do AI mở, không ghi thành lượt xác nhận CVAT của sinh viên. Còn {30-total} lượt; sequence 05 còn tối đa 9 lượt theo giới hạn 10 lượt/sequence.

## Kế hoạch kiểm CVAT (không chạy lại bộ phát hiện)

1. f12, cam01: đối chiếu một track xe đỗ và một track xe chạy, ghi riêng từng track vào nhật ký.
2. f14 và f15, cam03: đối chiếu track 3, track 8; mỗi track tối đa 3 lượt cho cả sequence.
3. Dùng lại các ảnh đã mở nếu cần. Chỉ sau khi xem mới cập nhật checked/correct và QC.

Bằng chứng: `camera_evidence.csv`, `track_evidence.csv`, `cusum_evidence.csv`, `track_health_05.csv`. Không có dữ liệu ảnh hoặc point cloud trong bài nộp.
""")
    qc = rows("qc6.csv")
    for r in qc:
        if r["seq"] == "sequence_05":
            r.update(calib_step_frame="12" if r["cam"] == "cam01" else "", sync_signature="chua_kiem", flags_confirmed="0", flags_false="0", main_root_cause="chua_kiem", verdict="Hold", condition="Da chay holdout 1 lan; 3 co chua xac nhan CVAT. Kiem cam01 f12-19 va cap ID 3-8 f14-15; khong chay lai bo phat hien")
    with (OUT / "qc6.csv").open("w", encoding="utf-8", newline="") as handle:
        w = csv.DictWriter(handle, fieldnames=list(qc[0]), lineterminator="\n"); w.writeheader(); w.writerows(qc)
    decision = (OUT / "decision.md").read_text(encoding="utf-8").split("## Bổ sung sequence 05 sau lần chạy hold-out")[0].rstrip()
    decision = "\n".join(line for line in decision.splitlines() if not line.startswith("| `sequence_05`"))
    decision += "\n\n## Bổ sung sequence 05 sau lần chạy hold-out\n\n"
    decision += "| Đơn vị | Quyết định | Bằng chứng | Điều kiện |\n| --- | --- | --- | --- |\n"
    decision += "| cam01 f12–19 | Hold, nghi SNS | 0,7455°; xe đỗ/xe chạy 13,40/12,41 px | Xem cuboid chiếu trong CVAT; nếu đúng thì hiệu chuẩn ≤ 0,5° |\n"
    decision += "| Cặp track 3–8 từ f14 | Hold, nghi LBL | 94,59/90,89 m/s tại f14–15; vị trí và kích thước hoán đổi | Xác nhận liên tục ID f14–15, sau đó sửa ID từ f15 nếu đúng |\n"
    decision += "| Phần còn lại | Hold phần chưa kiểm | Chưa có xác nhận trực tiếp CVAT cho sequence 05 | Kiểm bổ sung trong quỹ còn lại trước khi Release |\n\nBộ phát hiện đã chạy đúng một lần sau tag `lock-d27`; không còn chờ phát gói. Chi tiết: [holdout_report.md](holdout_report.md).\n"
    write(OUT / "decision.md", decision)
    write(TEAM / "group_report.md", f"""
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

- Tag `lock-d27` tại `{receipt['lock_commit'][:8]}` đã push trước lần chạy duy nhất.
- Ba cờ: calibration cam01 f12–19 (0,75°), implied_speed track 3 và 8 f14–15 (95 và 91 m/s sau làm tròn).
- Số liệu phù hợp hai sự cố: calibration SNS và đổi ID cặp 3–8 LBL. Chưa xác nhận trực tiếp trên CVAT nên để checked/correct trống, quyết định Hold.
- Chi tiết, bằng chứng và kế hoạch kiểm: [holdout_report.md](../../ket-qua/holdout_report.md). Không chạy lại bộ phát hiện và không đổi ngưỡng.

## 4. QC và quyết định

- Sequence 01: Rework cam03 f8–19 và kích thước track 3 f10–19; Release phần sạch theo hồ sơ luyện tập.
- Sequence 02: Release theo hồ sơ luyện tập.
- Sequence 03: Rework cam05 f0–9, yaw track 2 f6–9 và ID swap 4–6 f11–12.
- Sequence 04: Rework chiều dài track 5 và box ma track 90 f4–11.
- Sequence 05: Hold các phần cần kiểm như trên; chưa bàn giao toàn bộ sequence.
- Xem [qc6.csv](../../ket-qua/qc6.csv), [decision.md](../../ket-qua/decision.md). QC tổng hợp theo camera nên có thể Hold cả hàng camera; quyết định chi tiết ưu tiên đúng đoạn/track.
- Nhật ký {total}/30 lượt, trong đó 14 lượt kế thừa hồ sơ import và 1 ảnh synthetic local AI mở; chưa ghi thêm lượt CVAT không thực hiện.

## 5. Báo cáo cá nhân và trình bày

- [Nguyễn Hồ Bắc](2A202603351_NguyenHoBac.md)
- [Đinh Hữu Thái An](2A202603283_DinhHuuThaiAn.md)
- [Nguyễn Nhật Minh](2A202603210_NguyenNhatMinh.md)
- [Bản trình bày 5 trang](../../ket-qua/present.pdf)
- Không thực hiện phần cộng điểm CVAT tùy chọn.

## 6. Cách sử dụng AI và tự kiểm

AI hỗ trợ chạy script trên dữ liệu synthetic, đối chiếu CSV, hồi quy/CUSUM, soạn báo cáo và PDF. Bốn bộ cờ luyện tập được so khớp theo toàn bộ trường phát hiện; ngưỡng hold-out đối chiếu mã băm tại tag khóa. AI chỉ mở một ảnh synthetic local, chưa xác nhận cuboid chiếu trong CVAT. Thành viên cần đối chiếu các đóng góp kế thừa trước khi chất vấn.

Lệnh soát hồ sơ: `python -m labkit --checkpoint submit --min-team-size 3`. Tùy chọn 3 chỉ dùng theo ngoại lệ Coach đã cho phép; mặc định công cụ vẫn là 4.

Việc nộp URL trên LMS bằng tài khoản từng người và buổi chất vấn chưa được thực hiện trong phiên này.
""")
    write(TEAM / "2A202603283_DinhHuuThaiAn.md", """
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
""")
    for name in ["2A202603351_NguyenHoBac.md", "2A202603210_NguyenNhatMinh.md"]:
        p = TEAM / name
        text = p.read_text(encoding="utf-8")
        text = text.replace("18,8 px", "18,71 px").replace("20,4 px", "20,53 px")
        text = text.replace("`0,0` lên `14,7`", "`0,0` lên `15,08`")
        if "## 5. Ghi chú đối chiếu" not in text:
            text += "\n## 5. Ghi chú đối chiếu\n\nPhân công và các thao tác cá nhân ở trên kế thừa bộ hồ sơ import, không được AI chứng nhận là thao tác thực tế của từng người. Các bảng luyện tập đã được tái tính khớp với dữ liệu mới. CUSUM tái tính dùng trung vị tất cả residual trong 5 frame đầu làm nền; seq01/cam03 nền 2,1904 px, k=3 px, CUSUM f8=15,0829 và f19=168,0781. Các kết quả hold-out và giới hạn xác nhận trực tiếp nằm trong `ket-qua/holdout_report.md`.\n"
        write(p, text)
    check = (OUT / "check_report.md").read_text(encoding="utf-8")
    marker = "## 5. Đối chiếu tự động trên dữ liệu đã import"
    check = check.split(marker)[0]
    check += f"\n{marker}\n\nBốn bảng sức khỏe và 8 cờ tái tính khớp bộ kết quả import. Trạng thái checked/correct của luyện tập là ghi nhận kế thừa, không phải tám lượt CVAT mới trong phiên tự động. Các con số xấp xỉ ở phần trên giữ theo báo cáo import; số liệu tính lại chính xác nằm trong camera_evidence.csv và cusum_evidence.csv.\n\nCUSUM tính lại: nền median tất cả residual cam03 trong f0–4 = 2,1904 px, k=3 px; f8 = 15,0829, f19 = 168,0781. Calibration seq01 f8–19: xe đỗ/xe chạy 18,7073/20,5277 px; đồng bộ seq03 f0–9: 1,9301/12,4804 px. Không trộn trung vị toàn sequence với trung vị đoạn lỗi.\n\nNhật ký hiện {total}/30 lượt. Hold-out có 3 cờ chưa xác nhận CVAT; không tính gộp vào precision 8/8 của luyện tập. Xem holdout_report.md.\n"
    write(OUT / "check_report.md", check)
    make_pdf(total)


def make_pdf(total):
    flags = rows("flags_holdout.csv")
    review_path = OUT / "visual_review.json"
    review = json.loads(review_path.read_text(encoding="utf-8")) if review_path.exists() else {"observations": []}
    pending = sum(len(r["frames"]) for r in review["observations"] if r["track_ids"] is None)
    checked = sum(r["checked"] == "yes" for r in flags)
    correct = sum(r["checked"] == "yes" and r["correct"] == "yes" for r in flags)
    remaining = len(flags) - checked
    id_confirmed = all(r["correct"] == "yes" for r in flags if r["rule"] == "implied_speed")
    calibration = next(r for r in flags if r["rule"] == "calib_step")
    calib_status = "vượt chuẩn từ f12" if calibration["correct"] == "yes" else "chưa chốt"
    id_status = "đã xác nhận ID swap LBL" if id_confirmed else "nghi ID swap LBL"
    seq5_used = sum(r["seq"] == "sequence_05" for r in rows("audit_log.csv"))
    budget_review = review.get("budget_review")
    pdfmetrics.registerFont(TTFont("Arial", "C:/Windows/Fonts/arial.ttf"))
    pdfmetrics.registerFont(TTFont("ArialBold", "C:/Windows/Fonts/arialbd.ttf"))
    c = canvas.Canvas(str(OUT / "present.pdf"), pagesize=(960, 540))
    c.setTitle("MinhMayMan | Day 27 Fusion Audit")
    c.setAuthor("MinhMayMan")
    ink, muted, accent = HexColor("#12253B"), HexColor("#526477"), HexColor("#007D83")
    def text(x, y, s, size=19, bold=False, color=ink):
        c.setFillColor(color); c.setFont("ArialBold" if bold else "Arial", size); c.drawString(x, y, s)
    def base(n, title, source):
        c.setFillColor(HexColor("#F7F9FC")); c.rect(0, 0, 960, 540, fill=1, stroke=0)
        text(48, 501, "MINHMAYMAN  /  FUSION AUDIT  /  DAY 27", 11, True, accent)
        text(48, 447, title, 31, True)
        c.setStrokeColor(HexColor("#D4DEE8")); c.line(48, 69, 912, 69)
        text(48, 45, source, 11, color=muted); text(886, 45, f"{n}/5", 11, color=muted)
    base(1, "Kiểm định camera–LiDAR và cuboid 3D", "Nguồn: TEAM.md; flags_01..04.csv; flags_holdout.csv; audit_log.csv")
    text(48, 390, "L2A · Nhánh C · Nhóm 3 người được Coach cho phép", 20)
    for y, s in [(338,"Nguyễn Hồ Bắc · 2A202603351 · P1"),(303,"Đinh Hữu Thái An · 2A202603283 · P2"),(268,"Nguyễn Nhật Minh · 2A202603210 · P3")]: text(48,y,s,20)
    text(48, 190, "8 cờ luyện tập  |  3 cờ hold-out  |  1 lần chạy hold-out", 25, True, accent)
    summary = (f"Nhật ký {total} dòng / {budget_review['unique_images']} ảnh; Coach chấp nhận ngoại lệ theo nhóm."
               if review.get("coach_acceptance") else
               f"Nhật ký {total} dòng / {budget_review['unique_images']} ảnh khác nhau; vượt quỹ 30 ảnh."
               if budget_review else f"Đã ghi {total}/30 lượt; {pending} lượt cam01 chờ ID; đã xem {checked}/3 cờ hold-out.")
    text(48, 144, summary, 18)
    c.showPage()
    base(2, "Kết quả luyện tập: 8 cờ, 7 sự cố ghi nhận", "Nguồn: flags_01..04.csv; check_report.md; precision theo hồ sơ import")
    cols=[48,220,380,555]
    for x,s in zip(cols,["Sequence","Số cờ","Họ lỗi","Đơn vị cần sửa"]): text(x,382,s,17,True)
    data=[("01","2","Calibration, size","cam03; track 3"),("02","0","Chưa phát hiện","Không có cờ"),("03","4","Đồng bộ, yaw, ID","cam05; track 2, 4–6"),("04","2","Kích thước, ghost","track 5; track 90")]
    for j,row in enumerate(data):
        for x,s in zip(cols,row): text(x,335-j*47,s,17)
    text(48, 119, "Precision ghi nhận 8/8; recall 7/7 chỉ trên các sự cố nhóm tìm thấy.", 18, True)
    text(48, 91, "Đã tái tính khớp CSV; chưa có nhãn chuẩn độc lập để đo recall toàn dữ liệu.", 16, color=muted)
    c.showPage()
    base(3, "Calibration và đồng bộ: so sánh xe đỗ / xe chạy", "Nguồn: camera_evidence.csv (đoạn lỗi); cusum_evidence.csv")
    text(48,384,"Độ lệch trung vị (px)",18,True)
    labels=[("01 / cam03 · f8–19",18.7073,20.5277),("03 / cam05 · f0–9",1.9301,12.4804)]
    for j,(label,a,b) in enumerate(labels):
        y=325-j*119; text(48,y+20,label,18,True)
        for yy,value,color,label2 in [(y-12,a,"#007D83","Xe đỗ"),(y-44,b,"#DF8841","Xe chạy")]:
            text(48,yy,label2,15); c.setFillColor(HexColor(color)); c.rect(135,yy-3,value*16,18,fill=1,stroke=0); text(145+value*16,yy,f"{value:.2f}",16)
    text(570, 334, "Calibration: cả hai nhóm đều lệch.", 17, True)
    text(570, 302, "CUSUM nhảy tại frame 8.", 17)
    text(570, 270, "Nền 2,1904 px; k = 3 px.", 17)
    text(570, 207, "Đồng bộ: xe chạy lệch nhiều hơn.", 17, True)
    text(570, 175, "Hồi quy toàn seq03/cam05:", 17)
    text(570, 143, "px = 1,9808·v + 1,2779", 19, True, accent)
    c.showPage()
    base(4, f"Hold-out: đã kiểm {checked}/3 cờ trên CVAT", "Nguồn: flags_holdout.csv; holdout_run.json; track_evidence.csv; phản hồi người dùng")
    text(48,382,"lock-d27 đã push trước lần chạy duy nhất; giữ nguyên ngưỡng.",19,True)
    for y,s in [(327,f"cam01 · f12–19 · 0,75° > 0,5° → {calib_status}"),(281,f"Track 3 · f14–15 · 94,59 m/s → {id_status}"),(235,f"Track 8 · f14–15 · 90,89 m/s → {id_status}")]: text(48,y,s,20)
    text(48,173,"Xe đỏ track 1: box bị ẩn trong giao diện; dữ liệu có đủ cuboid.",18)
    text(48,127,"Cam01: lệch nhẹ từ f0; f0–11 dưới 0,5°, f12–19 vượt 0,5°.",18,True,accent)
    c.showPage()
    base(5, "Bàn giao theo camera, đoạn frame và track", "Nguồn: qc6.csv; decision.md; holdout_report.md; submission_status.md")
    bullets=["Seq01: sửa cam03 f8–19 và kích thước track 3 f10–19.","Seq02: Release theo hai lượt kiểm trong hồ sơ luyện tập.","Seq03: sửa cam05 f0–9, yaw track 2 và ID cặp 4–6.","Seq04: sửa chiều dài track 5, xóa box ma track 90.","Seq05: Rework ID 3–8 từ f15, calibration cam01 f12–19; phần chưa kiểm Hold."]
    for j,s in enumerate(bullets): text(48,382-j*43,s,18)
    budget = (f"Seq05: {budget_review['sequence_05_images']}/10 ảnh; toàn bài {budget_review['unique_images']}/30 ảnh. Coach chấp nhận theo nhóm."
              if review.get("coach_acceptance") else
              f"Seq05: {budget_review['sequence_05_images']}/10 ảnh; toàn bài {budget_review['unique_images']}/30 ảnh. Báo Coach việc vượt quỹ."
              if budget_review else f"Đã ghi {total} lượt; cần đối chiếu thêm số lượt cam01 và ID xe đã xem."
              if review.get("camera_budget_needs_reconciliation") else
              f"Tính cả lượt chờ ID: còn {30-total-pending} lượt; seq05 còn tối đa {10-seq5_used-pending} lượt.")
    text(48,132,budget,18,True,accent)
    text(48,96,"Mỗi thành viên tự nộp URL LMS và chuẩn bị chất vấn theo bằng chứng.",17)
    c.save()
    print("Built reports and present.pdf (5 pages).")


if __name__ == "__main__":
    main()
