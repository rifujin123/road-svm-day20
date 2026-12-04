"""Task 2 pre-label: COCO YOLO + greedy IoU tracker on one 20-frame clip -> CVAT for video 1.1 XML.

Only `traffic_light` (COCO 9) and `traffic_sign` from STOP signs (COCO 11) can come from a COCO
model. Attributes are left at `unknown` for the reviewer to set in CVAT.

    python code/prelabel_yolo.py frames/c06 cvat_export/day20_c06_model.xml --preview cvat_export/c06_preview
"""

import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

from ultralytics import YOLO

COCO_TO_LABEL = {9: ('traffic_light', 'color'), 11: ('traffic_sign', 'group')}


def run(frames_dir, model_name, conf, imgsz, min_iou=0.2, max_gap=2):
    model = YOLO(model_name)
    images = sorted(Path(frames_dir).glob('*.jpg'))
    if not images:
        raise SystemExit(f'Không có JPG trong {frames_dir}')
    tracks = {}
    size = None
    for frame, image in enumerate(images):
        result = model.predict(str(image), conf=conf, imgsz=imgsz, classes=list(COCO_TO_LABEL), verbose=False)[0]
        size = result.orig_shape
        detections = list(zip(result.boxes.xyxy.tolist(), result.boxes.cls.tolist(), result.boxes.conf.tolist()))
        # Greedy tracker for small objects: same class, seen in the last `max_gap` frames, matched by IoU
        # or, when boxes are too small to overlap, by centre distance within 2 box sizes.
        candidates = []
        for d, (box, cls, _) in enumerate(detections):
            for tid, track in tracks.items():
                last = max(track['frames'])
                if track['cls'] == int(cls) and frame - last <= max_gap:
                    other = track['frames'][last][0]
                    iou = box_iou(box, other)
                    dist = ((box[0] + box[2] - other[0] - other[2]) ** 2
                            + (box[1] + box[3] - other[1] - other[3]) ** 2) ** 0.5 / 2
                    reach = 2 * max(box[2] - box[0], box[3] - box[1], other[2] - other[0], other[3] - other[1])
                    if iou >= min_iou or dist <= reach:
                        candidates.append((iou + 1 - dist / max(reach, 1), d, tid))
        used_d, used_t = set(), set()
        for _, d, tid in sorted(candidates, reverse=True):
            if d not in used_d and tid not in used_t:
                used_d.add(d)
                used_t.add(tid)
                tracks[tid]['frames'][frame] = (detections[d][0], detections[d][2])
        for d, (box, cls, score) in enumerate(detections):
            if d not in used_d:
                tracks[len(tracks)] = {'cls': int(cls), 'frames': {frame: (box, score)}}
    return images, size, tracks


def box_iou(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = w * h
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union else 0


def write_xml(images, size, tracks, output):
    root = ET.Element('annotations')
    ET.SubElement(root, 'version').text = '1.1'
    meta = ET.SubElement(ET.SubElement(root, 'meta'), 'task')
    ET.SubElement(meta, 'size').text = str(len(images))
    ET.SubElement(meta, 'start_frame').text = '0'
    ET.SubElement(meta, 'stop_frame').text = str(len(images) - 1)
    original = ET.SubElement(meta, 'original_size')
    ET.SubElement(original, 'width').text = str(size[1])
    ET.SubElement(original, 'height').text = str(size[0])
    last = len(images) - 1
    for new_id, (_, track) in enumerate(sorted(tracks.items())):
        label, attribute = COCO_TO_LABEL[track['cls']]
        node = ET.SubElement(root, 'track', id=str(new_id), label=label, source='auto')
        frames = track['frames']
        previous = None
        for frame in range(min(frames), max(frames) + 1):
            if frame in frames:
                (x1, y1, x2, y2), _ = frames[frame]
                previous = (x1, y1, x2, y2)
                outside = '0'
            elif previous is not None and frame - 1 in frames:
                outside = '1'  # gap: object lost, close track until it reappears
            else:
                continue
            x1, y1, x2, y2 = previous
            box = ET.SubElement(node, 'box', frame=str(frame), keyframe='1', outside=outside, occluded='0',
                                xtl=f'{x1:.2f}', ytl=f'{y1:.2f}', xbr=f'{x2:.2f}', ybr=f'{y2:.2f}', z_order='0')
            ET.SubElement(box, 'attribute', name=attribute).text = 'unknown'
        end = max(frames)
        if end < last:
            x1, y1, x2, y2 = (frames[end][0])
            box = ET.SubElement(node, 'box', frame=str(end + 1), keyframe='1', outside='1', occluded='0',
                                xtl=f'{x1:.2f}', ytl=f'{y1:.2f}', xbr=f'{x2:.2f}', ybr=f'{y2:.2f}', z_order='0')
            ET.SubElement(box, 'attribute', name=attribute).text = 'unknown'
    ET.indent(root)
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(root).write(output, encoding='utf-8', xml_declaration=True)


def write_preview(images, tracks, folder):
    import cv2
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    ids = {tid: i for i, tid in enumerate(sorted(tracks))}
    for frame, image in enumerate(images):
        canvas = cv2.imread(str(image))
        for tid, track in tracks.items():
            if frame in track['frames']:
                (x1, y1, x2, y2), score = track['frames'][frame]
                color = (0, 200, 0) if track['cls'] == 9 else (0, 0, 255)
                cv2.rectangle(canvas, (int(x1), int(y1)), (int(x2), int(y2)), color, 2)
                cv2.putText(canvas, f'#{ids[tid]} {score:.2f}', (int(x1), max(12, int(y1) - 4)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
        cv2.imwrite(str(folder / image.name), canvas)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('frames_dir', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--model', default='yolo11n.pt')
    parser.add_argument('--conf', type=float, default=0.25)
    parser.add_argument('--imgsz', type=int, default=1280)
    parser.add_argument('--preview', type=Path, help='Thư mục ghi ảnh có vẽ box để duyệt')
    args = parser.parse_args()
    images, size, tracks = run(args.frames_dir, args.model, args.conf, args.imgsz)
    write_xml(images, size, tracks, args.output)
    if args.preview:
        write_preview(images, tracks, args.preview)
    for i, (tid, track) in enumerate(sorted(tracks.items())):
        frames = sorted(track['frames'])
        scores = [s for _, s in track['frames'].values()]
        print(f'track {i}: {COCO_TO_LABEL[track["cls"]][0]} frames {frames[0]}-{frames[-1]} '
              f'({len(frames)} seen) conf {min(scores):.2f}-{max(scores):.2f}')


if __name__ == '__main__':
    main()
