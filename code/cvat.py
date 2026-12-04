"""Compare CVAT Video 1.1 exports for the same clip."""
import argparse
import json
import math
import statistics
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from dataclasses import dataclass
from numbers import Real

from PIL import Image, ImageChops, ImageDraw


@dataclass(frozen=True)
class Shape:
    track: str
    label: str
    frame: int
    kind: str
    points: tuple
    attrs: tuple
    occluded: bool


def load(path):
    root = ET.parse(path).getroot()
    tracks = {}
    for track in root.findall("track"):
        track_id = track.attrib["id"]
        label = track.attrib["label"]
        shapes = []
        attrs = {}
        for item in sorted(track, key=lambda node: int(node.get("frame", -1))):
            if item.tag not in ("box", "polyline", "polygon"):
                continue
            attrs.update((attr.attrib["name"], attr.text or "") for attr in item.findall("attribute"))
            if item.get("outside") == "1":
                continue
            if item.tag == "box":
                left, top, right, bottom = (float(item.attrib[name]) for name in ("xtl", "ytl", "xbr", "ybr"))
                points = ((left, top), (right, bottom))
            else:
                points = tuple(tuple(map(float, pair.split(","))) for pair in item.attrib["points"].split(";"))
            shapes.append(Shape(track_id, label, int(item.attrib["frame"]), item.tag,
                                points, tuple(sorted(attrs.items())), item.get("occluded") == "1"))
        if shapes:
            tracks[track_id] = tuple(shapes)
    if not tracks and root.findall("image"):
        raise ValueError(f"{path}: image annotations found. Export tracks as CVAT for video 1.1.")
    return tracks


def box_iou(first, second):
    (a_left, a_top), (a_right, a_bottom) = first
    (b_left, b_top), (b_right, b_bottom) = second
    overlap = max(0, min(a_right, b_right) - max(a_left, b_left))
    overlap *= max(0, min(a_bottom, b_bottom) - max(a_top, b_top))
    union = (a_right - a_left) * (a_bottom - a_top) + (b_right - b_left) * (b_bottom - b_top) - overlap
    return overlap / union if union > 0 else 0


def polygon_iou(first, second):
    left = math.floor(min(x for x, _ in first + second))
    top = math.floor(min(y for _, y in first + second))
    right = math.ceil(max(x for x, _ in first + second))
    bottom = math.ceil(max(y for _, y in first + second))
    masks = []
    for points in (first, second):
        mask = Image.new("1", (right - left + 1, bottom - top + 1))
        ImageDraw.Draw(mask).polygon([(x - left, y - top) for x, y in points], fill=1)
        masks.append(mask)
    intersection = ImageChops.logical_and(*masks).histogram()[255]
    union = ImageChops.logical_or(*masks).histogram()[255]
    return intersection / union if union else 0


def row_samples(points):
    samples = defaultdict(list)
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        if y1 == y2:
            continue
        for y in range(math.ceil(min(y1, y2)), math.floor(max(y1, y2)) + 1):
            samples[y].append(x1 + (x2 - x1) * (y - y1) / (y2 - y1))
    return {y: statistics.mean(values) for y, values in samples.items()}


def line_deviation(first, second):
    a, b = row_samples(first), row_samples(second)
    shared = a.keys() & b.keys()
    if not shared or len(shared) < 0.5 * max(len(a), len(b)):
        return None
    return statistics.mean(abs(a[y] - b[y]) for y in shared)


def match_score(a, b):
    if a.kind == "polyline":
        distance = line_deviation(a.points, b.points)
        return distance if distance is not None and distance <= 5 else None
    iou = box_iou(a.points, b.points) if a.kind == "box" else polygon_iou(a.points, b.points)
    return 1 - iou if iou >= 0.5 else None


def f1(matches, reference, compared):
    return 2 * matches / (reference + compared) if reference + compared else None


def kappa(pairs):
    count = len(pairs)
    if count == 0:
        return None
    first, second = map(Counter, zip(*pairs))
    observed = sum(a == b for a, b in pairs) / count
    expected = sum(first[label] * second[label] for label in first) / count**2
    return (observed - expected) / (1 - expected) if expected < 1 else None


def compare(reference, compared):
    groups = [defaultdict(list), defaultdict(list)]
    for tracks, grouped in zip((reference, compared), groups):
        for shapes in tracks.values():
            for shape in shapes:
                grouped[shape.frame, shape.label, shape.kind].append(shape)
    totals = defaultdict(Counter)
    attributes = defaultdict(list)
    deviations = defaultdict(list)
    last_match = {}
    switches = []
    for frame, label, kind in sorted(groups[0].keys() | groups[1].keys()):
        a = groups[0].get((frame, label, kind), [])
        b = groups[1].get((frame, label, kind), [])
        key = f"{label}/{kind}"
        counts = totals[key]
        counts.update(reference=len(a), compared=len(b))
        candidates = []
        for i, first in enumerate(a):
            for j, second in enumerate(b):
                score = match_score(first, second)
                if score is not None:
                    candidates.append((score, i, j))
        used_a, used_b = set(), set()
        for score, i, j in sorted(candidates):
            if i in used_a or j in used_b:
                continue
            used_a.add(i)
            used_b.add(j)
            counts["matches"] += 1
            if kind == "polyline":
                deviations[key].append(score)
            attrs_a, attrs_b = dict(a[i].attrs), dict(b[j].attrs)
            for name in attrs_a.keys() & attrs_b.keys():
                attributes[f"{key}/{name}"].append((attrs_a[name], attrs_b[name]))
            previous = last_match.get(a[i].track)
            if previous and previous[0] == frame - 1 and previous[1] != b[j].track:
                switches.append({"frame": frame, "reference_track": a[i].track,
                                 "compared_before": previous[1], "compared_after": b[j].track})
            last_match[a[i].track] = (frame, b[j].track)
    for key, counts in totals.items():
        if key.endswith("/polyline"):
            counts["mean_matched_deviation_px"] = statistics.mean(deviations[key]) if deviations[key] else None
        else:
            matched = counts["matches"]
            counts["precision"] = matched / counts["compared"] if counts["compared"] else None
            counts["recall"] = matched / counts["reference"] if counts["reference"] else None
            counts["f1"] = f1(matched, counts["reference"], counts["compared"])
    return {"by_class_and_shape": totals,
            "kappa": {name: {"pairs": len(pairs), "value": kappa(pairs)}
                      for name, pairs in sorted(attributes.items())},
            "id_switch_candidates": switches}


def acceptance(before, after, limit):
    ids = list(before)[:limit]
    counts = Counter(accept=0, edit=0, delete=0, missed=len(after.keys() - before.keys()))
    for track in ids:
        if track not in after:
            counts["delete"] += 1
        elif before[track] == after[track]:
            counts["accept"] += 1
        else:
            counts["edit"] += 1
    return counts


def qa(tracks):
    candidates = []
    for track, shapes in tracks.items():
        for a, b in zip(shapes, shapes[1:]):
            if b.frame != a.frame + 1 or a.occluded or b.occluded:
                continue
            attrs_a, attrs_b = dict(a.attrs), dict(b.attrs)
            for name in sorted(attrs_a.keys() & attrs_b.keys()):
                if attrs_a[name] != attrs_b[name]:
                    candidates.append({"code": "QCV-22", "track": track, "frame": b.frame,
                                       "attribute": name, "before": attrs_a[name], "after": attrs_b[name]})
            if a.kind == b.kind and len(a.points) == len(b.points) and a.kind in ("polygon", "polyline"):
                jump = max(math.dist(first, second) for first, second in zip(a.points, b.points))
                if jump > 10:
                    candidates.append({"code": "QCV-23", "track": track, "frame": b.frame, "jump_px": jump})
    return candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    comparison = commands.add_parser("compare")
    comparison.add_argument("reference")
    comparison.add_argument("compared")
    prelabel = commands.add_parser("acceptance")
    prelabel.add_argument("before")
    prelabel.add_argument("after")
    prelabel.add_argument("--limit", type=int, default=10)
    quality = commands.add_parser("qa")
    quality.add_argument("export")
    args = parser.parse_args()
    try:
        if args.action == "compare":
            result = compare(load(args.reference), load(args.compared))
        elif args.action == "acceptance":
            if args.limit < 1:
                parser.error("--limit must be positive.")
            result = acceptance(load(args.before), load(args.after), args.limit)
        else:
            result = qa(load(args.export))
    except (OSError, ET.ParseError, KeyError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2, ensure_ascii=True))


if __name__ == "__main__":
    main()
