"""Prepare the Day 20 frame sequences and check their format."""
import argparse
import csv
import hashlib
import re
import subprocess
from pathlib import Path
from uuid import uuid4

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
FRAMES = ROOT / "frames"
FRAME_COUNT = 20
WIDTH = 1280
SOURCE_TYPES = {"tu_quay", "dashcam_nguoi_than", "creative_commons"}
SCENES = {"giao_lo_co_den", "vach_ro", "hem_vach_mo", "nhieu_bien"}
TIME_PATTERN = r"\d+:[0-5]\d:[0-5]\d"


def read_sources():
    with (ROOT / "sources.csv").open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError("sources.csv has no clip rows.")
    seen = set()
    video_names = set()
    for row in rows:
        clip = row.get("clip_id") or ""
        video = row.get("video_file") or ""
        if not re.fullmatch(r"c(?:0[1-9]|10)", clip) or clip in seen:
            raise ValueError(f"Invalid or repeated clip_id: {clip}")
        if not re.fullmatch(r"v\d{2}\.mp4", video) or video in video_names:
            raise ValueError(f"{clip}: use one distinct vNN.mp4 per clip.")
        seen.add(clip)
        video_names.add(video)
        for field in ("url_or_owner", "licence_or_consent", "start_time", "scene"):
            if not (row.get(field) or "").strip():
                raise ValueError(f"{clip}: missing {field}.")
        if not re.fullmatch(TIME_PATTERN, row["start_time"]):
            raise ValueError(f"{clip}: start_time must use hh:mm:ss.")
        local_start = row.get("local_start_time") or ""
        if local_start and not re.fullmatch(TIME_PATTERN, local_start):
            raise ValueError(f"{clip}: local_start_time must use hh:mm:ss.")
        if row.get("source_type") not in SOURCE_TYPES:
            raise ValueError(f"{clip}: invalid source_type.")
        if row["scene"] not in SCENES:
            raise ValueError(f"{clip}: scene must be one of {', '.join(sorted(SCENES))}.")
    return rows


def frame_files(folder):
    return sorted(folder.glob("*.jpg"))


def extract(row, team, ffmpeg):
    clip = row["clip_id"]
    video = ROOT / "raw" / row["video_file"]
    if not video.is_file():
        raise ValueError(f"Missing input: {video}")
    folder = FRAMES / clip
    if frame_files(folder):
        raise ValueError(f"{folder} already contains frames. Move them before extracting again.")
    temp = FRAMES / f".extract-{uuid4().hex}"
    temp.mkdir()
    try:
        local_start = row.get("local_start_time") or row["start_time"]
        subprocess.run(
            [ffmpeg, "-hide_banner", "-loglevel", "error", "-ss", local_start,
             "-i", str(video), "-map", "0:v:0", "-vf", "fps=5,scale=1280:-2",
             "-frames:v", str(FRAME_COUNT), "-q:v", "2",
             str(temp / f"{team}_{clip}_%03d.jpg")],
            check=True,
        )
        files = frame_files(temp)
        if len(files) != FRAME_COUNT:
            raise ValueError(f"{clip}: extracted {len(files)} frames instead of 20.")
        folder.mkdir(exist_ok=True)
        for file in files:
            file.replace(folder / file.name)
    finally:
        for file in frame_files(temp):
            file.unlink()
        temp.rmdir()


def check_clip(clip, team):
    files = frame_files(FRAMES / clip)
    expected = [f"{team}_{clip}_{index:03d}.jpg" for index in range(1, FRAME_COUNT + 1)]
    if [file.name for file in files] != expected:
        return [f"{clip}: expected exactly 20 sequential JPGs named {team}_{clip}_001.jpg through _020.jpg."]
    problems = []
    hashes = set()
    for file in files:
        try:
            with Image.open(file) as picture:
                picture.load()
                if picture.width != WIDTH or picture.format != "JPEG":
                    problems.append(f"{file.name}: expected a JPEG {WIDTH}px wide.")
        except OSError:
            problems.append(f"{file.name}: unreadable image.")
        digest = hashlib.sha256(file.read_bytes()).digest()
        if digest in hashes:
            problems.append(f"{file.name}: exact duplicate of an earlier frame.")
        hashes.add(digest)
    return problems


def contact_sheet(rows):
    width, height, gap = 224, 126, 22
    sheet = Image.new("RGB", (width * 5, len(rows) * (height * 4 + gap)), "#161616")
    draw = ImageDraw.Draw(sheet)
    for index, row in enumerate(rows):
        clip = row["clip_id"]
        top = index * (height * 4 + gap)
        draw.text((6, top + 4), f"{clip} / {row['scene']}", fill="white")
        files = frame_files(FRAMES / clip)
        if len(files) != FRAME_COUNT:
            raise ValueError(f"{clip}: expected 20 frames for the contact sheet.")
        for position, file in enumerate(files):
            with Image.open(file) as picture:
                picture.thumbnail((width - 4, height - 4))
                x = (position % 5) * width
                y = top + gap + (position // 5) * height
                sheet.paste(picture, (x, y))
    sheet.save(ROOT / "contact_sheet.jpg", quality=88)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("extract", "check", "sheet"))
    parser.add_argument("--team", default="teamA")
    parser.add_argument("--clip", help="Select one clip, for example c01.")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]+", args.team):
        parser.error("--team must use letters, digits or hyphens.")
    try:
        rows = read_sources()
        if args.clip:
            rows = [row for row in rows if row["clip_id"] == args.clip]
            if not rows:
                raise ValueError(f"Unknown clip: {args.clip}")
        if args.action == "extract":
            for row in rows:
                extract(row, args.team, args.ffmpeg)
                print(f"{row['clip_id']}: 20 frames")
        elif args.action == "check":
            problems = []
            if not args.clip:
                if len(rows) != 10:
                    problems.append(f"Expected 10 clips, found {len(rows)}.")
                if sum(row.get("overlap") == "yes" for row in rows) != 2:
                    problems.append("Mark exactly 2 overlap clips as yes.")
                for scene in sorted(SCENES):
                    if sum(row["scene"] == scene for row in rows) < 2:
                        problems.append(f"Expected at least 2 clips for {scene}.")
            for row in rows:
                problems.extend(check_clip(row["clip_id"], args.team))
            if problems:
                raise ValueError("\n".join(problems))
            print(f"Checked {len(rows)} clip(s). Review source permissions and privacy manually.")
        else:
            contact_sheet(rows)
            print(ROOT / "contact_sheet.jpg")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
