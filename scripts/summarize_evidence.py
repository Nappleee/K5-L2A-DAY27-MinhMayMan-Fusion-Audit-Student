"""Recompute numeric evidence without executing detection rules or changing flags."""
import csv
import math
from pathlib import Path

import numpy as np
import yaml

from fusion_checks_l2 import DEFAULTS, load_context, track_health
from day27_geometry import points_in_box, read_pcd_xyz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ket-qua"


def save(name, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    th = {**DEFAULTS, **yaml.safe_load((OUT / "thresholds.yaml").read_text(encoding="utf-8"))}
    cameras, tracks, cusums = [], [], []
    for i in range(1, 6):
        seq = f"sequence_{i:02}"
        ctx = load_context(ROOT / "data" / seq, th)
        if i == 5:
            track_health(ctx, OUT / "track_health_05.csv")
        for cam in ctx["calib"]["intrinsic"]:
            intervals = [(0, 19)]
            if (i, cam) in {(1, "cam03"), (3, "cam05"), (5, "cam01")}:
                intervals.append({1: (8, 19), 3: (0, 9), 5: (12, 19)}[i])
            for start, end in intervals:
                rows = [r for r in ctx["residuals"] if r["cam"] == cam and start <= r["frame"] <= end]
                static = [r["px"] for r in rows if not r["moving"]]
                moving = [r["px"] for r in rows if r["moving"]]
                v = np.array([ctx["speeds"][r["track_id"]] for r in rows])
                px = np.array([r["px"] for r in rows])
                slope, intercept = np.polyfit(v, px, 1)
                gaps, angles = [], []
                s = 0.0
                base = float(np.median([r["px"] for r in ctx["residuals"] if r["cam"] == cam and r["frame"] < 5]))
                for frame in range(start, end + 1):
                    frame_rows = [r for r in rows if r["frame"] == frame]
                    a = [r["px"] for r in frame_rows if not r["moving"]]
                    b = [r["px"] for r in frame_rows if r["moving"]]
                    if a and b:
                        gaps.append(float(np.median(b) - np.median(a)))
                    med = float(np.median([r["px"] for r in frame_rows]))
                    angles.append(math.degrees(math.atan(med / ctx["calib"]["intrinsic"][cam][0][0])))
                    if start == 0 and end == 19:
                        s = max(0.0, s + med - base - 3.0)
                        cusums.append(dict(seq=seq, cam=cam, frame=frame, median_px=round(med, 4), baseline_px=round(base, 4), k_px=3.0, cusum=round(s, 4)))
                cameras.append(dict(seq=seq, cam=cam, frame_from=start, frame_to=end, static_px=round(float(np.median(static)), 4), moving_px=round(float(np.median(moving)), 4), gap_px=round(float(np.median(gaps)), 4), angle_deg=round(float(np.median(angles)), 4), slope=round(float(slope), 4), intercept=round(float(intercept), 4), samples=len(rows)))
        cloud_cache = {}
        for tid, rows in sorted(ctx["tracks"].items()):
            for row in rows:
                frame = row["frame"]
                if frame not in cloud_cache:
                    cloud_cache[frame] = read_pcd_xyz(ctx["dir"] / f"lidar/{frame:06d}.pcd")
                cloud = cloud_cache[frame]
                above = cloud[cloud[:, 2] > row["z"] - row["h"] / 2 + 0.2]
                prev = next((r for r in rows if r["frame"] == frame - 1), None)
                speed = math.hypot(row["x"] - prev["x"], row["y"] - prev["y"]) / (row["t"] - prev["t"]) if prev else 0
                tracks.append(dict(seq=seq, frame=frame, track_id=tid, x=round(row["x"], 4), y=round(row["y"], 4), length=round(row["l"], 4), yaw_deg=round(math.degrees(row["yaw"]), 3), step_speed_ms=round(speed, 4), support_points=points_in_box(above, row)))
    save("camera_evidence.csv", cameras)
    save("track_evidence.csv", tracks)
    save("cusum_evidence.csv", cusums)
    print("Wrote numeric camera, track, CUSUM evidence; detection rules were not executed.")


if __name__ == "__main__":
    main()
