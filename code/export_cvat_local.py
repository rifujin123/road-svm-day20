"""Export the saved ann1 tasks from local CVAT Docker to cvat_export/official."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile


ROOT = Path(__file__).resolve().parents[1]
FORMAT = "CVAT for video 1.1"
MARKER = "DAY20_EXPORT_RESULT="

# Runs in the installed CVAT server environment, using its native exporter.
SERVER_SCRIPT = r'''
import json
from pathlib import Path
import tempfile
from cvat.apps.engine.models import Task
from cvat.apps.dataset_manager.task import export_task, get_task_data

matches = []
for name in config['names']:
    tasks = list(Task.objects.filter(name=name, project__name=config['project'],
                                     owner__username=config['owner']))
    if len(tasks) != 1:
        raise ValueError(f'{name}: expected one matching task, found {len(tasks)}')
    task = tasks[0]
    clip = name.split('_')[1]
    if task.data.size != 20:
        raise ValueError(f'{name}: expected 20 frames, found {task.data.size}')
    images = list(task.data.images.order_by('frame'))
    if images and [(i.frame, Path(i.path).name) for i in images] != [
        (i, f'day20_{clip}_{i+1:03d}.jpg') for i in range(20)
    ]:
        raise ValueError(f'{name}: frame order does not match the clip')
    matches.append(task)

folder = Path(tempfile.mkdtemp(prefix='day20_export_'))
results = []
for task in matches:
    before = get_task_data(task.id)
    filename = task.name + '.zip'
    with tempfile.TemporaryDirectory(prefix='day20_export_work_') as work:
        export_task(task.id, str(folder / filename), format_name=config['format'],
                    server_url=config['host'], save_images=False, temp_dir=work)
    if get_task_data(task.id) != before:
        raise ValueError(f'{task.name}: annotations changed during export; run again after Save')
    results.append(dict(task_id=task.id, name=task.name, archive=filename,
                        frames=task.data.size, tracks=len(before['tracks']),
                        shapes=len(before['shapes']), tags=len(before['tags']),
                        updated_date=task.updated_date.isoformat()))
print('DAY20_EXPORT_RESULT=' + json.dumps(dict(directory=str(folder), tasks=results)))
'''


def run(command, **kwargs):
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                            errors="replace", **kwargs)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or result.stdout.strip())
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--container", help="CVAT server Docker container (otherwise auto-detect)")
    parser.add_argument("--project", default="day20_ann1")
    parser.add_argument("--owner", default="letuankhoi", help="CVAT local username")
    parser.add_argument("--annotator", default="ann1")
    parser.add_argument("--clips", nargs="+", choices=[f"c{i:02d}" for i in range(1, 11)],
                        default=["c01", "c02", "c03", "c04"])
    parser.add_argument("--host", default="http://localhost:8080")
    parser.add_argument("--output", type=Path, default=ROOT / "cvat_export" / "official")
    args = parser.parse_args()
    if len(set(args.clips)) != len(args.clips):
        parser.error("--clips must not contain duplicates")
    if not args.annotator.isalnum():
        parser.error("--annotator must contain letters and numbers only")

    container = args.container
    if not container:
        candidates = run(["docker", "ps", "--filter", "name=cvat_server",
                          "--format", "{{.Names}}"]).splitlines()
        if len(candidates) != 1:
            parser.error("Specify --container: expected exactly one running cvat_server")
        container = candidates[0]
    config = dict(names=[f"day20_{clip}_{args.annotator}" for clip in args.clips],
                  project=args.project, owner=args.owner, host=args.host, format=FORMAT)
    print(f"Exporting {len(config['names'])} tasks from {container}...", flush=True)
    # subprocess passes arguments directly; task names and configuration are data, not shell code.
    program = "config = " + repr(config) + "\n" + SERVER_SCRIPT
    stdout = run(["docker", "exec", "-i", container, "python", "manage.py", "shell"],
                 input=program)
    result_lines = [line[len(MARKER):] for line in stdout.splitlines() if line.startswith(MARKER)]
    if len(result_lines) != 1:
        raise RuntimeError("CVAT did not return an export result: " + stdout)
    result = json.loads(result_lines[0])
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    with tempfile.TemporaryDirectory(prefix="day20_official_") as temp:
        staging = Path(temp)
        run(["docker", "cp", f"{container}:{result['directory']}/.", str(staging)])
        for task in result["tasks"]:
            with zipfile.ZipFile(staging / task["archive"]) as archive:
                xml_names = [name for name in archive.namelist()
                             if Path(name).name == "annotations.xml"]
                if len(xml_names) != 1:
                    raise ValueError(f"{task['name']}: expected one annotations.xml")
                data = archive.read(xml_names[0])
            root = ET.fromstring(data)
            if root.tag != "annotations" or root.findtext("version") != "1.1":
                raise ValueError(f"{task['name']}: unexpected XML format")
            if root.findtext("meta/task/name") != task["name"]:
                raise ValueError(f"{task['name']}: XML task name mismatch")
            if root.findtext("meta/task/size") != str(task["frames"]):
                raise ValueError(f"{task['name']}: XML frame count mismatch")
            # The video exporter also turns standalone shapes into single-frame tracks.
            if len(root.findall("track")) != task["tracks"] + task["shapes"]:
                raise ValueError(f"{task['name']}: exported track count mismatch")
            filename = task["name"] + ".xml"
            (staging / filename).write_bytes(data)
            task.update(file=filename, sha256=hashlib.sha256(data).hexdigest(),
                        exported_tracks=len(root.findall("track")),
                        url=f"{args.host.rstrip('/')}/tasks/{task['task_id']}")
        manifest = dict(exported_at_utc=stamp, format=FORMAT, project=args.project,
                        owner=args.owner, container=container, tasks=result["tasks"])
        (staging / "export_manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

        args.output.mkdir(parents=True, exist_ok=True)
        filenames = [task["file"] for task in result["tasks"]] + ["export_manifest.json"]
        previous = [name for name in filenames if (args.output / name).exists()]
        if previous:
            history = args.output / ".history" / stamp
            history.mkdir(parents=True)
            for name in previous:
                shutil.copy2(args.output / name, history / name)
        for name in filenames:
            # Stage on the same filesystem, then atomically replace each destination file.
            temporary = args.output / (name + ".tmp")
            shutil.copyfile(staging / name, temporary)
            os.replace(temporary, args.output / name)
        for task in result["tasks"]:
            print(f"{task['file']}: {task['frames']} frames, {task['exported_tracks']} tracks")
    print(f"Saved to {args.output.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, zipfile.BadZipFile, ET.ParseError) as error:
        raise SystemExit(f"Export failed: {error}")
