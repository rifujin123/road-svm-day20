"""Task 0 and QCD-25/27. Run with Python 3.10+, FFmpeg and FFprobe."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit


COLUMNS = (
    'clip_id', 'video_file', 'source_type', 'url_or_owner', 'licence_or_consent',
    'recorded_date', 'location', 'start_time', 'scene', 'conditions', 'overlap', 'note',
)
SCENES = {'giao_lo_co_den', 'vach_ro', 'hem_vach_mo', 'nhieu_bien'}
SOURCES = {'tu_quay', 'dashcam_nguoi_than', 'creative_commons'}
CLIPS = [f'c{i:02d}' for i in range(1, 11)]
TIME_PATTERN = r'\d+:[0-5]\d:[0-5]\d'


def read_sources(path, expected_count):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        missing = set(COLUMNS) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f'QCD-25: thiếu cột {", ".join(sorted(missing))}')
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f'QCD-25: sai số cột ở dòng {reader.line_num}')
            row = {key: value.strip() for key, value in row.items()}
            if any(row[key] for key in COLUMNS if key != 'clip_id'):
                rows.append(row)

    errors = []
    clip_ids = [row['clip_id'] for row in rows]
    videos = [row['video_file'].casefold() for row in rows]
    urls = [row['url_or_owner'] for row in rows if row['source_type'] == 'creative_commons']
    if len(rows) != expected_count:
        errors.append(f'Cần {expected_count} clip có thông tin, hiện có {len(rows)}.')
    if len(set(clip_ids)) != len(clip_ids) or set(clip_ids) - set(CLIPS):
        errors.append('clip_id phải duy nhất và nằm trong c01–c10.')
    if len(set(videos)) != len(videos) or len(set(urls)) != len(urls):
        errors.append('Mỗi dòng phải dùng một video gốc khác nhau.')

    counts = dict.fromkeys(sorted(SCENES), 0)
    overlap_scenes = []
    for row in rows:
        clip = row['clip_id']
        required = {'video_file', 'source_type', 'url_or_owner', 'licence_or_consent',
                    'location', 'start_time', 'scene', 'conditions', 'overlap'}
        if row['source_type'] == 'tu_quay':
            required.add('recorded_date')
        missing = sorted(key for key in required if not row[key])
        if missing:
            errors.append(f'{clip}: thiếu {", ".join(missing)}.')
        if row['source_type'] not in SOURCES:
            errors.append(f'{clip}: source_type không hợp lệ.')
        if row['source_type'] == 'creative_commons':
            url = urlsplit(row['url_or_owner'])
            if url.scheme not in {'http', 'https'} or not url.hostname:
                errors.append(f'{clip}: cần URL của video Creative Commons.')
            if 'standard youtube' in row['licence_or_consent'].casefold():
                errors.append(f'{clip}: Standard YouTube License bị loại.')
        if not re.fullmatch(r'v\d{2}\.mp4', row['video_file'], re.IGNORECASE):
            errors.append(f'{clip}: video_file phải theo mẫu v01.mp4.')
        if not re.fullmatch(TIME_PATTERN, row['start_time']):
            errors.append(f'{clip}: start_time phải theo mẫu hh:mm:ss.')
        local_start = row.get('local_start_time')
        if local_start and not re.fullmatch(TIME_PATTERN, local_start):
            errors.append(f'{clip}: local_start_time phải theo mẫu hh:mm:ss.')
        scene = row['scene']
        if scene in SCENES:
            counts[scene] += 1
        else:
            errors.append(f'{clip}: scene phải là một trong {", ".join(sorted(SCENES))}.')
        if row['overlap'] == 'yes':
            overlap_scenes.append(scene)
        elif row['overlap'] != 'no':
            errors.append(f'{clip}: overlap phải là yes hoặc no.')

    if any(count < 2 for count in counts.values()):
        errors.append(f'Mỗi loại cảnh cần ít nhất 2 clip. Hiện có {counts}.')
    # scene is the primary scene, not a list of all difficulties in a clip.
    # c03 is an intersection which also contains faded/occluded markings.
    if len(overlap_scenes) != 2 or 'giao_lo_co_den' not in overlap_scenes:
        errors.append('Chọn đúng 2 overlap clip, có ít nhất một giao lộ có đèn. '
                      'Đối chiếu frame để xác nhận cảnh vạch mờ/che.')
    if errors:
        raise ValueError('QCD-25 / cơ cấu nguồn:\n  ' + '\n  '.join(errors))
    return sorted(rows, key=lambda row: row['clip_id'])


def run(executable, *args):
    try:
        completed = subprocess.run([executable, *map(str, args)], check=True,
                                   capture_output=True, encoding='utf-8', errors='replace')
    except FileNotFoundError as exc:
        raise ValueError(f'Không tìm thấy {executable}. Kiểm tra PATH hoặc chỉ định đường dẫn.') from exc
    except subprocess.CalledProcessError as exc:
        raise ValueError(f'{executable}: {exc.stderr.strip()}') from exc
    return completed.stdout


def probe(executable, path):
    result = json.loads(run(executable, '-v', 'error', '-select_streams', 'v:0',
                            '-show_streams', '-show_format', '-of', 'json', path))
    if not result.get('streams'):
        raise ValueError(f'{path.name}: không đọc được luồng hình.')
    return result['streams'][0], result.get('format', {})


def frame_pattern(team, clip):
    return f'{team}_{clip}_%03d.jpg'


def check_frames(folder, team, clip, ffprobe):
    pattern = frame_pattern(team, clip)
    expected = {pattern % i for i in range(1, 21)}
    found = {file.name for file in folder.iterdir() if file.is_file()} if folder.is_dir() else set()
    errors = []
    if found != expected:
        errors.append(f'{clip}: thiếu {sorted(expected - found)}. Tệp dư {sorted(found - expected)}.')
    hashes = {}
    for name in sorted(found & expected):
        path = folder / name
        try:
            image, _ = probe(ffprobe, path)
        except ValueError as exc:
            errors.append(f'{clip}: {name}: {exc}')
            continue
        if image.get('width') != 1280 or image.get('codec_name') != 'mjpeg':
            errors.append(f'{clip}: {name} phải là JPEG rộng 1280 px.')
        digest = hashlib.sha256(path.read_bytes()).digest()
        if digest in hashes:
            errors.append(f'{clip}: {name} trùng {hashes[digest]}.')
        else:
            hashes[digest] = name
    return errors


def extract_clip(root, row, output, args):
    video = root / 'raw' / row['video_file']
    if not video.is_file():
        raise ValueError(f'{row["clip_id"]}: thiếu {video}.')
    stream, metadata = probe(args.ffprobe, video)
    width, height = stream['width'], stream['height']
    if any(abs(item.get('rotation', 0)) % 180 == 90 for item in stream.get('side_data_list', [])):
        width, height = height, width
    if height < 720 or width <= height:
        raise ValueError(f'{video.name}: cần video ngang, cao ít nhất 720 px.')
    local_start = row.get('local_start_time') or row['start_time']
    hours, minutes, seconds = map(int, local_start.split(':'))
    start = hours * 3600 + minutes * 60 + seconds
    duration = stream.get('duration') or metadata.get('duration')
    if duration not in {None, 'N/A'} and float(duration) < start + 4:
        raise ValueError(f'{video.name}: đoạn đã chọn không đủ 4 giây.')
    output.mkdir()
    run(args.ffmpeg, '-v', 'error', '-nostdin', '-ss', local_start, '-i', video,
        '-map', '0:v:0', '-vf', 'fps=5,scale=1280:-2', '-t', '4', '-frames:v', '20',
        '-start_number', '1', '-q:v', '2', output / frame_pattern(args.team, row['clip_id']))


def contact_sheet(stage, rows, args):
    inputs = []
    layout = []
    for index, row in enumerate(rows):
        clip = row['clip_id']
        tile = stage / f'{clip}.jpg'
        run(args.ffmpeg, '-v', 'error', '-nostdin', '-framerate', '5', '-start_number', '1',
            '-i', stage / clip / frame_pattern(args.team, clip), '-vf',
            'scale=240:136:force_original_aspect_ratio=decrease:force_divisible_by=2,'
            'pad=240:136:(ow-iw)/2:(oh-ih)/2,setsar=1,tile=5x4:padding=2:margin=6',
            '-frames:v', '1', '-q:v', '3', '-update', '1', tile)
        inputs.extend(['-i', tile])
        layout.append(f'{index % 2 * 1220}_{index // 2 * 564}')
    run(args.ffmpeg, '-v', 'error', '-nostdin', *inputs, '-filter_complex',
        f'xstack=inputs={len(rows)}:layout={"|".join(layout)}:fill=black', '-frames:v', '1',
        '-q:v', '3', '-update', '1', stage / 'contact_sheet.jpg')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('sources', 'prepare', 'check'))
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--team', help='Tiền tố nhóm trong tên frame')
    parser.add_argument('--expected-clips', type=int, choices=(8, 9, 10), default=10)
    parser.add_argument('--ffmpeg', default='ffmpeg')
    parser.add_argument('--ffprobe', default='ffprobe')
    args = parser.parse_args()
    if args.command != 'sources' and not re.fullmatch(r'[A-Za-z0-9-]+', args.team or ''):
        parser.error('--team cần dùng chữ ASCII, số hoặc dấu gạch ngang.')

    try:
        root = args.root.resolve()
        rows = read_sources(root / 'sources.csv', args.expected_clips)
        if args.command == 'sources':
            print(f'{len(rows)} dòng đúng cấu trúc. Xác minh nguồn và giấy phép với từng chủ nguồn.')
            return
        frames = root / 'frames'
        if args.command == 'check':
            expected = {row['clip_id'] for row in rows}
            extra = {path.name for path in frames.iterdir() if path.is_dir()} - expected if frames.exists() else set()
            failures = [f'Clip ngoài sources.csv: {", ".join(sorted(extra))}.'] if extra else []
            for row in rows:
                failures.extend(check_frames(frames / row['clip_id'], args.team, row['clip_id'], args.ffprobe))
        else:
            if (root / 'contact_sheet.jpg').exists() or (frames.exists() and any(frames.iterdir())):
                raise ValueError('Đầu ra đã có. Dùng check để kiểm, hoặc chuyển bộ cũ trước khi cắt lại.')
            run(args.ffprobe, '-version')
            run(args.ffmpeg, '-version')
            failures = []
            with tempfile.TemporaryDirectory(prefix='.day20-', dir=root) as directory:
                stage = Path(directory)
                for row in rows:
                    clip = row['clip_id']
                    extract_clip(root, row, stage / clip, args)
                    failures.extend(check_frames(stage / clip, args.team, clip, args.ffprobe))
                if not failures:
                    contact_sheet(stage, rows, args)
                    frames.mkdir(exist_ok=True)
                    for row in rows:
                        clip = row['clip_id']
                        (stage / clip).rename(frames / clip)
                    (stage / 'contact_sheet.jpg').rename(root / 'contact_sheet.jpg')
        if failures:
            raise ValueError('QCD-27:\n  ' + '\n  '.join(failures))
        print(f'{len(rows)} clip / {len(rows) * 20} frame đúng tên, kích thước và không trùng trong từng clip.')
    except (ValueError, OSError) as exc:
        parser.exit(2, f'{exc}\n')


if __name__ == '__main__':
    main()
