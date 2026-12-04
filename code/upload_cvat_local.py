"""Upload prepared Day 20 image tasks to a local CVAT server."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from cvat_sdk import make_client, models
from cvat_sdk.core.proxies.tasks import ResourceType


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = ROOT / "raw" / "cvat_ready"
DEFAULT_LABELS = ROOT / "cvat_labels.json"
CLIPS = ("c01", "c02", "c03", "c04")
FRAME_COUNT = 20


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--host",
        default="http://localhost:8080",
        help="CVAT server URL (default: %(default)s)",
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help="directory containing day20_cXX.zip files",
    )
    parser.add_argument(
        "--labels",
        type=Path,
        default=DEFAULT_LABELS,
        help="shared label schema JSON (default: cvat_labels.json in the repo)",
    )
    parser.add_argument(
        "--project-name",
        default="day20_ann1",
        help="project to create or reuse when --project-id is not given",
    )
    parser.add_argument(
        "--project-id",
        type=int,
        help="use an existing project; its labels must match the shared schema",
    )
    parser.add_argument(
        "--annotator",
        default="ann1",
        help="task name suffix, e.g. ann1 (default: %(default)s)",
    )
    parser.add_argument(
        "--clips",
        nargs="+",
        choices=CLIPS,
        default=list(CLIPS),
        metavar="CLIP",
        help="clips to upload (default: c01 c02 c03 c04)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="validate the archives and print the upload plan without connecting to CVAT",
    )
    return parser.parse_args()


def load_labels(path: Path) -> list[dict]:
    try:
        labels = json.loads(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise ValueError(f"Cannot read label schema {path}: {error}") from error
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in label schema {path}: {error}") from error

    if not isinstance(labels, list) or not labels:
        raise ValueError(f"{path} must contain a non-empty JSON list of labels")

    seen = set()
    for label in labels:
        if not isinstance(label, dict) or not label.get("name"):
            raise ValueError(f"Every label in {path} must have a name")
        if label["name"] in seen:
            raise ValueError(f"Duplicate label name {label['name']!r} in {path}")
        seen.add(label["name"])
        if label.get("type") not in {"rectangle", "polygon", "polyline", "points", "ellipse", "cuboid", "mask", "tag", "any"}:
            raise ValueError(f"Unsupported CVAT label type for {label['name']!r}: {label.get('type')!r}")
        for attribute in label.get("attributes", []):
            values = attribute.get("values", [])
            if attribute.get("input_type") == "select" and attribute.get("default_value") not in values:
                raise ValueError(
                    f"Default value for {label['name']}.{attribute.get('name')} must be in values"
                )
    return labels


def sdk_labels(labels: list[dict]) -> list:
    return [
        models.PatchedLabelRequest(
            name=label["name"],
            type=label["type"],
            color=label.get("color"),
            attributes=[
                models.AttributeRequest(
                    name=attribute["name"],
                    input_type=models.InputTypeEnum(attribute["input_type"]),
                    mutable=attribute.get("mutable", False),
                    default_value=attribute.get("default_value", ""),
                    values=attribute.get("values", []),
                )
                for attribute in label.get("attributes", [])
            ],
        )
        for label in labels
    ]


def enum_text(value) -> str | None:
    if value is None:
        return None
    return str(getattr(value, "value", value))


def expected_schema(labels: list[dict]) -> dict:
    return {
        label["name"]: {
            "type": label["type"],
            "color": (label.get("color") or "").upper(),
            "attributes": {
                attribute["name"]: {
                    "input_type": attribute["input_type"],
                    "mutable": bool(attribute.get("mutable", False)),
                    "default_value": attribute.get("default_value", ""),
                    "values": list(attribute.get("values", [])),
                }
                for attribute in label.get("attributes", [])
            },
        }
        for label in labels
    }


def project_schema(project) -> dict:
    actual = {}
    for label in project.get_labels():
        actual[label.name] = {
            "type": enum_text(getattr(label, "type", None)),
            "color": (getattr(label, "color", None) or "").upper(),
            "attributes": {
                attribute.name: {
                    "input_type": enum_text(getattr(attribute, "input_type", None)),
                    "mutable": bool(getattr(attribute, "mutable", False)),
                    "default_value": getattr(attribute, "default_value", "") or "",
                    "values": list(getattr(attribute, "values", []) or []),
                }
                for attribute in (getattr(label, "attributes", []) or [])
            },
        }
    return actual


def verify_project_schema(project, labels: list[dict], labels_path: Path) -> None:
    if project_schema(project) != expected_schema(labels):
        raise ValueError(
            f"Project {project.id} ({project.name!r}) does not match {labels_path.name}. "
            "Choose another project or align its labels and attributes first."
        )


def archive_names(archive_path: Path, clip: str) -> list[str]:
    expected = [f"day20_{clip}_{index:03d}.jpg" for index in range(1, FRAME_COUNT + 1)]
    if not archive_path.is_file():
        raise ValueError(f"Missing frame archive: {archive_path}")
    try:
        with zipfile.ZipFile(archive_path) as archive:
            names = archive.namelist()
            if any(
                not name
                or "\\" in name
                or PurePosixPath(name).is_absolute()
                or PurePosixPath(name).name != name
                for name in names
            ):
                raise ValueError(f"{archive_path} must contain files at its root, without subfolders")
            if sorted(names) != expected:
                raise ValueError(
                    f"{archive_path} must contain exactly {FRAME_COUNT} sequential frames "
                    f"named {expected[0]} through {expected[-1]}"
                )
            corrupt = archive.testzip()
            if corrupt:
                raise ValueError(f"Corrupt image in {archive_path}: {corrupt}")
    except zipfile.BadZipFile as error:
        raise ValueError(f"Invalid ZIP archive {archive_path}: {error}") from error
    return expected


def make_project(client, args: argparse.Namespace, labels: list[dict]):
    if args.project_id is not None:
        project = client.projects.retrieve(args.project_id)
        verify_project_schema(project, labels, args.labels)
        print(f"Using project {project.id}: {args.host.rstrip('/')}/projects/{project.id}")
        return project

    matches = [project for project in client.projects.list() if project.name == args.project_name]
    if len(matches) > 1:
        raise ValueError(
            f"More than one project is named {args.project_name!r}; specify --project-id"
        )
    if matches:
        project = client.projects.retrieve(matches[0].id)
        verify_project_schema(project, labels, args.labels)
        print(f"Reusing project {project.id}: {args.host.rstrip('/')}/projects/{project.id}")
        return project

    project = client.projects.create(
        models.ProjectWriteRequest(name=args.project_name, labels=sdk_labels(labels))
    )
    print(f"Created project {project.id}: {args.host.rstrip('/')}/projects/{project.id}")
    return project


def upload(args: argparse.Namespace, labels: list[dict], archives: dict[str, Path]) -> None:
    token = os.environ.get("CVAT_ACCESS_TOKEN")
    if not token:
        raise ValueError(
            "Set CVAT_ACCESS_TOKEN to a Personal Access Token from the local CVAT profile"
        )

    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.annotator):
        raise ValueError("--annotator may contain only letters, numbers, underscores, and hyphens")

    with make_client(args.host, access_token=token) as client:
        project = make_project(client, args, labels)
        tasks_by_name = {task.name: task for task in project.get_tasks()}
        task_names = {clip: f"day20_{clip}_{args.annotator}" for clip in args.clips}

        for clip, task_name in task_names.items():
            existing = tasks_by_name.get(task_name)
            if existing and existing.size != FRAME_COUNT:
                raise ValueError(
                    f"Task {task_name!r} already exists with {existing.size} frames; "
                    f"expected {FRAME_COUNT}. The script will not replace task data."
                )

        for clip, task_name in task_names.items():
            existing = tasks_by_name.get(task_name)
            if existing:
                print(
                    f"Skipping existing task {existing.id} {task_name!r} "
                    f"({existing.size} frames): {args.host.rstrip('/')}/tasks/{existing.id}"
                )
                continue

            with tempfile.TemporaryDirectory(prefix=f"day20_{clip}_") as temp_dir:
                with zipfile.ZipFile(archives[clip]) as archive:
                    archive.extractall(temp_dir)
                image_paths = [
                    str(Path(temp_dir) / name)
                    for name in archive_names(archives[clip], clip)
                ]
                task = client.tasks.create_from_data(
                    spec=models.TaskWriteRequest(
                        name=task_name,
                        project_id=project.id,
                        segment_size=FRAME_COUNT,
                        overlap=0,
                    ),
                    resource_type=ResourceType.LOCAL,
                    resources=image_paths,
                    data_params={"sorting_method": "lexicographical"},
                )
            if task.size != FRAME_COUNT:
                raise ValueError(
                    f"CVAT created task {task.id} with {task.size} frames; "
                    f"expected {FRAME_COUNT}. Inspect it before retrying."
                )
            print(
                f"Created task {task.id} {task_name!r} ({task.size} frames): "
                f"{args.host.rstrip('/')}/tasks/{task.id}"
            )


def main() -> int:
    args = parse_args()
    if len(set(args.clips)) != len(args.clips):
        print("Error: --clips contains a duplicate clip", file=sys.stderr)
        return 2

    try:
        labels = load_labels(args.labels)
        if not re.fullmatch(r"[A-Za-z0-9_-]+", args.annotator):
            raise ValueError("--annotator may contain only letters, numbers, underscores, and hyphens")
        archives = {
            clip: args.data_dir / f"day20_{clip}.zip"
            for clip in args.clips
        }
        for clip, archive in archives.items():
            archive_names(archive, clip)

        print(f"Validated {len(archives)} archive(s), {FRAME_COUNT} images each")
        if args.dry_run:
            print(f"Would create or reuse project {args.project_name!r}")
            for clip in args.clips:
                print(f"  day20_{clip}_{args.annotator} <- {archives[clip]}")
            return 0

        upload(args, labels, archives)
    except Exception as error:
        print(f"Upload stopped: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
