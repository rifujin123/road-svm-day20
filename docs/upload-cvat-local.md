# Upload prepared frames to local CVAT

`code/upload_cvat_local.py` creates CVAT tasks from the ZIP files in
`raw/cvat_ready/`. It creates or reuses a project and uses the label definitions
in `cvat_labels.json`.

## Prepare CVAT and Python

1. Start the local CVAT server and note its URL. The default is
   `http://localhost:8080`.
2. In CVAT, create a Personal Access Token from your profile's security settings.
3. From the repository folder, install the Python requirements and set the token
   in PowerShell:

   ```powershell
   python -m pip install -r requirements.txt
   $env:CVAT_ACCESS_TOKEN = "YOUR_LOCAL_CVAT_TOKEN"
   ```

## Upload

Upload all four clips to a project named `day20_ann1`:

```powershell
python code/upload_cvat_local.py
```

Choose a different annotator suffix and upload only selected clips:

```powershell
python code/upload_cvat_local.py --project-name day20_ann2 --annotator ann2 --clips c01 c03
```

Use an existing project by ID (the project's labels and attributes must match
`cvat_labels.json`):

```powershell
python code/upload_cvat_local.py --project-id 12 --annotator ann1 --clips c03 c04
```

For a CVAT server on another address, pass its URL:

```powershell
python code/upload_cvat_local.py --host http://localhost:8090
```

Run `python code/upload_cvat_local.py --dry-run` to validate the local ZIP files
and display the task names without connecting to CVAT.

Each archive must contain exactly 20 sequential JPG frames. Tasks are named
`day20_c01_ann1` through `day20_c04_ann1` by default, and each task gets one job
containing all 20 frames. Existing complete tasks with the same name are skipped.
If a task exists with a different frame count, the script stops rather than
replacing its data. If an upload stops partway through, it leaves the project and
completed tasks in CVAT; inspect those objects before rerunning.
