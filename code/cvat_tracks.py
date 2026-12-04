"""Read one CVAT for video 1.1 clip and compare supported Road geometries."""

import math
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from functools import lru_cache
from itertools import pairwise
from zipfile import ZipFile


@dataclass(frozen=True)
class Shape:
    kind: str
    points: tuple
    attributes: tuple
    occluded: bool


@dataclass
class Track:
    label: str
    frames: dict[int, Shape] = field(default_factory=dict)


def parse_shape(node, attributes):
    if node.tag == 'box':
        if float(node.get('rotation', '0')) % 360:
            raise ValueError('Lab Road dùng hộp chữ nhật không xoay.')
        left, top, right, bottom = (float(node.attrib[key]) for key in ('xtl', 'ytl', 'xbr', 'ybr'))
        points = ((left, top), (right, bottom))
        valid = left < right and top < bottom
    else:
        points = tuple(tuple(map(float, point.split(','))) for point in node.attrib['points'].split(';'))
        valid = len(set(points)) >= (3 if node.tag == 'polygon' else 2)
    if not valid or not all(len(point) == 2 and all(map(math.isfinite, point)) for point in points):
        raise ValueError(f'Hình {node.tag} không hợp lệ tại frame {node.attrib["frame"]}.')
    return Shape(node.tag, points, tuple(sorted(attributes.items())), node.get('occluded') == '1')


def load_tracks(path):
    if path.suffix.lower() == '.zip':
        with ZipFile(path) as archive:
            xml = [item for item in archive.namelist() if item.lower().endswith('.xml')]
            if len(xml) != 1:
                raise ValueError(f'{path.name}: ZIP phải có đúng một XML.')
            root = ET.fromstring(archive.read(xml[0]))
    else:
        root = ET.parse(path).getroot()
    if (root.tag != 'annotations' or root.find('image') is not None or root.find('meta/project') is not None
            or root.findtext('version', '1.1') != '1.1'):
        raise ValueError(f'{path.name}: cần bản CVAT for video 1.1 của một clip.')

    seen_ids = set()
    tracks = {}
    for node in root.findall('track'):
        track_id = int(node.attrib['id'])
        if track_id in seen_ids:
            raise ValueError(f'{path.name}: lặp ID track {track_id}.')
        seen_ids.add(track_id)
        track = Track(node.attrib['label'])
        shapes = sorted(node, key=lambda shape: int(shape.attrib['frame']))
        attributes = {}
        previous_frame = None
        previous_visible = False
        for shape in shapes:
            frame = int(shape.attrib['frame'])
            if shape.tag not in {'box', 'polyline', 'polygon'}:
                raise ValueError(f'{path.name}: track {track_id} có hình {shape.tag} ngoài phạm vi Lab.')
            if previous_frame is not None and frame == previous_frame:
                raise ValueError(f'{path.name}: track {track_id} lặp frame {frame}.')
            if previous_visible and frame > previous_frame + 1:
                raise ValueError(f'{path.name}: track {track_id} thiếu frame nội suy trước frame {frame}.')
            attributes.update((attr.attrib['name'], (attr.text or '').strip())
                              for attr in shape.findall('attribute'))
            previous_visible = shape.get('outside') != '1'
            if previous_visible:
                track.frames[frame] = parse_shape(shape, attributes)
            previous_frame = frame
        if track.frames:
            tracks[track_id] = track
    return tracks


def box_iou(a, b):
    (left_a, top_a), (right_a, bottom_a) = a
    (left_b, top_b), (right_b, bottom_b) = b
    intersection = max(0, min(right_a, right_b) - max(left_a, left_b)) * max(
        0, min(bottom_a, bottom_b) - max(top_a, top_b))
    union = (right_a - left_a) * (bottom_a - top_a) + (right_b - left_b) * (bottom_b - top_b) - intersection
    return intersection / union if union else 0


@lru_cache(maxsize=512)
def scanlines(points):
    """Approximate polygon area with horizontal strips one pixel high."""
    edges = list(pairwise((*points, points[0])))
    rows = {}
    for row in range(math.floor(min(y for _, y in points)), math.ceil(max(y for _, y in points))):
        y = row + 0.5
        cuts = sorted(x1 + (x2 - x1) * (y - y1) / (y2 - y1)
                      for (x1, y1), (x2, y2) in edges if min(y1, y2) <= y < max(y1, y2))
        if cuts:
            rows[row] = tuple(zip(cuts[::2], cuts[1::2]))
    area = sum(right - left for spans in rows.values() for left, right in spans)
    return rows, area


def polygon_iou(a, b):
    rows_a, area_a = scanlines(a)
    rows_b, area_b = scanlines(b)
    intersection = sum(max(0, min(right_a, right_b) - max(left_a, left_b))
                       for row in rows_a.keys() & rows_b.keys()
                       for left_a, right_a in rows_a[row] for left_b, right_b in rows_b[row])
    union = area_a + area_b - intersection
    return intersection / union if union else 0


@lru_cache(maxsize=512)
def sample_path(points):
    points = tuple(point for i, point in enumerate(points) if i == 0 or point != points[i - 1])
    lengths = [math.dist(a, b) for a, b in pairwise(points)]
    length = sum(lengths)
    segment = 0
    travelled = 0
    samples = []
    for i in range(24):
        target = length * i / 24
        while target > travelled + lengths[segment] and segment + 1 < len(lengths):
            travelled += lengths[segment]
            segment += 1
        start, end = points[segment:segment + 2]
        fraction = (target - travelled) / lengths[segment]
        samples.append(tuple(a + (b - a) * fraction for a, b in zip(start, end)))
    return (*samples, points[-1])


def point_segment_distance(point, start, end):
    dx, dy = end[0] - start[0], end[1] - start[1]
    length_sq = dx * dx + dy * dy
    if not length_sq:
        return math.dist(point, start)
    fraction = ((point[0] - start[0]) * dx + (point[1] - start[1]) * dy) / length_sq
    fraction = max(0, min(1, fraction))
    return math.dist(point, (start[0] + dx * fraction, start[1] + dy * fraction))


def path_distances(a, b):
    return [min(point_segment_distance(point, start, end) for start, end in pairwise(other))
            for path, other in ((a, b), (b, a)) for point in sample_path(path)]


def match_shapes(a, b, min_iou, max_line_distance):
    if a.kind != b.kind:
        return None
    if a.kind == 'polyline':
        distances = path_distances(a.points, b.points)
        distance = sum(distances) / len(distances)
        return (1 / (1 + distance), distance) if distance <= max_line_distance else None
    iou = box_iou(a.points, b.points) if a.kind == 'box' else polygon_iou(a.points, b.points)
    return (iou, None) if iou >= min_iou else None


def boundary_jump(previous, current):
    a, b = previous.points, current.points
    if previous.kind == 'polygon':
        a, b = (*a, a[0]), (*b, b[0])
    return max(path_distances(a, b))
