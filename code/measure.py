"""Pre-label counts, inter-annotator agreement and video QC for a CVAT clip."""

import argparse
import csv
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from itertools import pairwise
from pathlib import Path
from statistics import mean
from zipfile import BadZipFile

from cvat_tracks import boundary_jump, load_tracks, match_shapes


KAPPA_ATTRIBUTES = {'lane': ('style', 'color'), 'traffic_light': ('color',), 'traffic_sign': ('group',)}


def read_rows(path, fields):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        if set(fields) - set(reader.fieldnames or []):
            raise ValueError(f'{path.name}: cần các cột {", ".join(fields)}.')
        for row in reader:
            if any(not row.get(key) or not row[key].strip() for key in fields):
                raise ValueError(f'{path.name}: thiếu giá trị ở dòng {reader.line_num}.')
            yield tuple(row[key].strip() for key in fields)


def prelabel(before, after, track_map, limit):
    if track_map:
        rows = [(int(a), int(b)) for a, b in read_rows(track_map, ('pre_id', 'reviewed_id'))]
        ids = dict(rows)
        if (len(ids) != len(rows) or len(set(ids.values())) != len(rows)
                or set(ids) - before.keys() or set(ids.values()) - after.keys()):
            raise ValueError('Bảng ID phải ghép một–một và dùng ID có trong hai bản XML.')
    else:
        ids = {i: i for i in before.keys() & after.keys()}
    details = {'accept': [], 'edit': [], 'delete': [], 'missed': sorted(after.keys() - set(ids.values()))}
    selected = sorted(before)[:limit]
    for track_id in selected:
        reviewed_id = ids.get(track_id)
        if reviewed_id is None:
            details['delete'].append(track_id)
        else:
            category = 'accept' if before[track_id] == after[reviewed_id] else 'edit'
            details[category].append({'pre_id': track_id, 'reviewed_id': reviewed_id})
    counts = {name: len(items) for name, items in details.items()}
    return {'reviewed_model_tracks': len(selected), 'counts': counts,
            'rates': {name: counts[name] / len(selected) if selected else None
                      for name in ('accept', 'edit', 'delete')}, 'track_ids': details,
            'missed_locations': [{'track_id': i, 'label': after[i].label,
                                  'first_frame': min(after[i].frames)} for i in details['missed']]}


def cohen_kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    left, right = map(Counter, zip(*pairs))
    expected = sum(count * right[value] for value, count in left.items())
    if expected == n * n:
        return None
    observed = sum(a == b for a, b in pairs)
    return (observed * n - expected) / (n * n - expected)


def score(tp, fp, fn):
    return {'tp': tp, 'fp': fp, 'fn': fn, 'precision': tp / (tp + fp) if tp + fp else None,
            'recall': tp / (tp + fn) if tp + fn else None,
            'f1': 2 * tp / (2 * tp + fp + fn) if tp + fp + fn else None}


def by_frame(tracks):
    index = defaultdict(dict)
    for track_id, track in tracks.items():
        for frame, shape in track.frames.items():
            index[frame, track.label][track_id] = shape
    return index


def compare(a, b, min_iou, max_line_distance):
    by_a, by_b = by_frame(a), by_frame(b)
    counts = defaultdict(lambda: [0, 0, 0])
    lane_distances = []
    attribute_pairs = defaultdict(list)
    attribute_missing = Counter()
    previous_a, previous_b = {}, {}
    id_switches = []
    disagreements = []
    for frame, label in sorted(by_a.keys() | by_b.keys()):
        shapes_a, shapes_b = by_a[frame, label], by_b[frame, label]
        candidates = []
        for a_id, a_shape in shapes_a.items():
            for b_id, b_shape in shapes_b.items():
                match = match_shapes(a_shape, b_shape, min_iou, max_line_distance)
                if match is not None:
                    strength, distance = match
                    candidates.append((-strength, a_id, b_id, distance))

        used_a, used_b = set(), set()
        for _, a_id, b_id, distance in sorted(candidates):
            if a_id in used_a or b_id in used_b:
                continue
            used_a.add(a_id)
            used_b.add(b_id)
            if label == 'lane' and distance is not None:
                lane_distances.append(distance)
            attrs_a = dict(shapes_a[a_id].attributes)
            attrs_b = dict(shapes_b[b_id].attributes)
            for attribute in KAPPA_ATTRIBUTES.get(label, ()):
                key = f'{label}.{attribute}'
                value_a, value_b = attrs_a.get(attribute), attrs_b.get(attribute)
                if value_a and value_b:
                    attribute_pairs[key].append((value_a, value_b))
                else:
                    attribute_missing[key] += 1
                if value_a != value_b or not value_a or not value_b:
                    disagreements.append({'frame': frame, 'label': label, 'a_id': a_id, 'b_id': b_id,
                                          'attribute': attribute, 'a': value_a, 'b': value_b})

            switched = []
            if a_id in previous_a and previous_a[a_id] != b_id:
                switched.append('B')
            if b_id in previous_b and previous_b[b_id] != a_id:
                switched.append('A')
            if switched:
                id_switches.append({'frame': frame, 'label': label, 'a_id': a_id, 'b_id': b_id,
                                    'previous_a_id': previous_b.get(b_id), 'previous_b_id': previous_a.get(a_id),
                                    'changed_side': switched})
            previous_a[a_id], previous_b[b_id] = b_id, a_id

        missing_a = sorted(shapes_a.keys() - used_a)
        missing_b = sorted(shapes_b.keys() - used_b)
        if missing_a or missing_b:
            disagreements.append({'frame': frame, 'label': label, 'unmatched_a': missing_a,
                                  'unmatched_b': missing_b})
        total = counts[label]
        total[0] += len(used_a)
        total[1] += len(missing_a)
        total[2] += len(missing_b)

    kappa = {}
    for key in sorted(attribute_pairs.keys() | attribute_missing.keys()):
        pairs = attribute_pairs[key]
        kappa[key] = {'kappa': cohen_kappa(pairs), 'n_pairs': len(pairs), 'missing': attribute_missing[key]}
    return {'micro': score(*(sum(row[i] for row in counts.values()) for i in range(3))),
            'by_class': {label: score(*counts[label]) for label in sorted(counts)},
            'mean_lane_distance_px': mean(lane_distances) if lane_distances else None,
            'lane_pairs': len(lane_distances), 'kappa': kappa, 'id_switch_count': len(id_switches),
            'id_switches': id_switches, 'disagreements': disagreements}


def track_qc(tracks, review_path=None):
    reviews = {}
    if review_path:
        for track, frame, attr, status in read_rows(review_path, ('track_id', 'frame', 'attribute', 'status')):
            key = int(track), int(frame), attr
            if status not in {'real', 'flicker'} or key in reviews:
                raise ValueError(f'Sai hoặc lặp kết quả đối chiếu flicker: {key}.')
            reviews[key] = status

    transitions = {}
    jumps = []
    for track_id, track in sorted(tracks.items()):
        for (previous_frame, previous), (frame, current) in pairwise(sorted(track.frames.items())):
            if frame != previous_frame + 1:
                continue
            old_attributes = dict(previous.attributes)
            for attribute, value in current.attributes:
                old = old_attributes.get(attribute)
                if old and value and old != value:
                    transitions[track_id, frame, attribute] = {
                        'track_id': track_id, 'frame': frame, 'attribute': attribute, 'before': old, 'after': value,
                        'status': reviews.get((track_id, frame, attribute), 'unreviewed'), 'short_reversal': False,
                    }
            if current.kind == previous.kind and current.kind in {'polygon', 'polyline'}:
                distance = boundary_jump(previous, current)
                if distance > 10:
                    jumps.append({'code': 'QCV-23', 'track_id': track_id, 'frame': frame,
                                  'label': track.label, 'jump_px': distance})

    invalid = reviews.keys() - transitions.keys()
    if invalid:
        raise ValueError(f'Bảng đối chiếu có mục không khớp lần đổi thuộc tính: {sorted(invalid)}.')
    for (track_id, frame, attr), transition in transitions.items():
        following = transitions.get((track_id, frame + 1, attr))
        if following and transition['before'] == following['after']:
            transition['short_reversal'] = following['short_reversal'] = True
    states = Counter(row['status'] for row in transitions.values())
    return {'flicker_count': None if states['unreviewed'] else states['flicker'],
            'flicker_confirmed': states['flicker'], 'transitions_pending': states['unreviewed'],
            'reversal_transitions': sum(row['short_reversal'] for row in transitions.values()),
            'attribute_transitions': list(transitions.values()), 'geometry_jump_candidates': jumps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Ghi JSON UTF-8 thay cho stdout')
    commands = parser.add_subparsers(dest='command', required=True)
    pre = commands.add_parser('prelabel')
    pre.add_argument('before', type=Path)
    pre.add_argument('after', type=Path)
    match_id = pre.add_mutually_exclusive_group(required=True)
    match_id.add_argument('--track-map', type=Path)
    match_id.add_argument('--same-ids', action='store_true')
    pre.add_argument('--limit', type=int, default=10)
    agreement = commands.add_parser('compare')
    agreement.add_argument('a', type=Path)
    agreement.add_argument('b', type=Path)
    agreement.add_argument('--iou', type=float, default=0.5)
    agreement.add_argument('--line-px', type=float, default=5)
    agreement.add_argument('--review-a', type=Path)
    agreement.add_argument('--review-b', type=Path)
    qc = commands.add_parser('qc')
    qc.add_argument('xml', type=Path)
    qc.add_argument('--review', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'prelabel':
            if args.limit < 1:
                raise ValueError('--limit phải lớn hơn 0.')
            report = prelabel(load_tracks(args.before), load_tracks(args.after), args.track_map, args.limit)
        elif args.command == 'compare':
            if not 0 < args.iou <= 1 or not 0 < args.line_px < float('inf'):
                raise ValueError('Cần 0 < --iou ≤ 1 và --line-px là số dương hữu hạn.')
            a, b = load_tracks(args.a), load_tracks(args.b)
            report = compare(a, b, args.iou, args.line_px)
            report['files'] = {'a': args.a.name, 'b': args.b.name}
            report['a_qc'], report['b_qc'] = track_qc(a, args.review_a), track_qc(b, args.review_b)
        else:
            report = track_qc(load_tracks(args.xml), args.review)
        result = json.dumps(report, ensure_ascii=False, indent=2) + '\n'
        if args.output:
            args.output.write_text(result, encoding='utf-8')
        else:
            sys.stdout.write(result)
    except (ValueError, OSError, KeyError, ET.ParseError, BadZipFile) as exc:
        parser.exit(2, f'{exc}\n')


if __name__ == '__main__':
    main()
