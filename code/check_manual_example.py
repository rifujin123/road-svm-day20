"""Kiểm thử tính tay F1 và đếm chuyển tiếp flicker đã đối chiếu."""

from pathlib import Path
from tempfile import TemporaryDirectory

from cvat_tracks import Shape, Track
from measure import score, track_qc


def main():
    # TP=8, FP=2, FN=1: F1 = 2*8/(16+2+1) = 16/19.
    measured = score(8, 2, 1)
    assert abs(measured["f1"] - 16 / 19) < 1e-12

    # Một đèn thật không đổi; nhãn đỏ-xanh-đỏ tạo hai chuyển tiếp lỗi.
    track = Track("traffic_light")
    for frame, color in enumerate(("red", "green", "red")):
        track.frames[frame] = Shape("box", ((0, 0), (10, 10)), (("color", color),), False)
    unchecked = track_qc({0: track})
    assert unchecked["flicker_count"] is None and unchecked["transitions_pending"] == 2
    with TemporaryDirectory() as folder:
        review = Path(folder) / "review.csv"
        review.write_text("track_id,frame,attribute,status\n0,1,color,flicker\n0,2,color,flicker\n", encoding="utf-8")
        checked = track_qc({0: track}, review)
    assert checked["flicker_count"] == 2 and checked["transitions_pending"] == 0
    print(f"F1: {measured['f1']:.6f} (16/19)")
    print("Flicker: 2 chuyển tiếp đã xác nhận; trước đối chiếu là chưa xác định")


if __name__ == "__main__":
    main()
