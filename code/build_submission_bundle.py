"""Build and verify the private, review-only Day 20 HOLD handoff bundle."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "raw" / "day20_goi_noi_bo_HOLD.zip"

ROOT_FILES = [
    "README.md",
    "BAO_CAO_KIEM_TRA_XML.md",
    "BAO_CAO_LAB_DAY20.md",
    "CHECKLIST_NOP_BAI.md",
    "DOI_CHIEU_IAA_AGENT.md",
    "DU_THAO_FORM_COACH.md",
    "KIEM_CHUNG_TINH_TAY.md",
    "NGUON_VA_GHI_CONG.md",
    "PHAN_CONG.md",
    "QC_REVIEW_AGENT.md",
    "RA_SOAT_TEAM_GOLD.md",
    "TRANG_THAI_CONG_VIEC.md",
    "changelog.md",
    "cvat_labels.json",
    "decision.md",
    "edge_cases.csv",
    "guideline.md",
    "guideline_v0.md",
    "guideline_v0.pdf",
    "guideline_v1.md",
    "guideline_v1.pdf",
    "guideline_v1_draft.md",
    "iaa_report.md",
    "prelabel_report.md",
    "present.pdf",
    "qc2_sheet.csv",
    "requirements.txt",
    "sources.csv",
]

ALLOWED_TREE_SUFFIXES = {
    "cvat_export": {".xml", ".json", ".csv"},
    "ket_qua": {".csv", ".json", ".md"},
    "code": {".py"},
    "docs": {".md"},
    "templates": {".md", ".csv"},
}

PACKAGE_NOTE = """DAY 20 · GÓI NỘI BỘ ĐỂ REVIEW · TRẠNG THÁI HOLD

Ảnh chụp 05/12/2026. Đây là gói dữ liệu và hồ sơ để Reviewer/coach kiểm tiếp,
không phải xác nhận Release hoặc đã đủ mọi tiêu chí rubric.

Gói gồm sources.csv, contact_sheet.jpg, 200 frame, annotation XML, log QC,
báo cáo, code và PDF. Không kèm video nguồn gốc. Video gốc không gửi qua email.
Chỉ đặt ZIP trong Drive nhóm/lớp có quyền truy cập phù hợp. ZIP có hình ảnh giao
thông, biển số/mặt người hoặc GPS; không đưa ZIP, frames hay contact sheet lên
GitHub công khai. Hình đưa vào slide/form/bảng chung phải được che thông tin riêng tư.

QC hiện có: 116 nhãn-frame từ 8 clip riêng; 86 pass_sample, 29 pending,
1 fixed_pending_recheck. Không kết luận tỷ lệ lỗi chung. Hai XML team-gold c01/c03
là ứng viên. Guideline v1 là dự thảo; chưa có mã form, coach note hoặc Approve.
CVAT roundtrip thành công chỉ kiểm tương thích định dạng, không chứng nhận nhãn.

Việc phải có từ người thật: Reviewer kết luận các mẫu/QCD còn chờ; coach phản hồi
ít nhất ba form (trong đó ít nhất một Approve); nhóm cập nhật v1/changelog/IAA/memo;
mỗi thành viên tự nộp exit ticket và retro. Không tự tạo mã hoặc phê duyệt.

`cvat_export/official/.history/` lưu bản sao export cũ để truy nguyên; không coi đó
là XML official mới nhất. Bản đang dùng nằm trực tiếp trong `cvat_export/official/`.

Thành viên được ghi theo người chịu trách nhiệm trong PHAN_CONG.md; các lượt
tổng hợp/kiểm chéo cuối có AI hỗ trợ, không thay lời xác nhận của thành viên.
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def required_file(relative: str) -> Path:
    path = ROOT / relative
    if not path.is_file():
        raise FileNotFoundError(f"Thiếu tệp bắt buộc: {relative}")
    return path


def verify_inputs() -> list[Path]:
    sources_path = required_file("sources.csv")
    with sources_path.open(encoding="utf-8-sig", newline="") as stream:
        sources = list(csv.DictReader(stream))
    clip_ids = [row["clip_id"] for row in sources]
    if len(sources) != 10 or len(set(clip_ids)) != 10:
        raise ValueError(f"Cần đúng 10 clip nguồn duy nhất, thấy {len(sources)}")

    frame_paths: list[Path] = []
    for number in range(1, 11):
        clip = f"c{number:02d}"
        files = sorted((ROOT / "frames" / clip).glob("*.jpg"))
        if len(files) != 20:
            raise ValueError(f"{clip}: cần 20 JPG, thấy {len(files)}")
        content_hashes = set()
        for index, path in enumerate(files, 1):
            expected_name = f"day20_{clip}_{index:03d}.jpg"
            if path.name != expected_name:
                raise ValueError(f"Sai tên/thứ tự frame: {path.relative_to(ROOT)}")
            with Image.open(path) as image:
                if image.size != (1280, 720):
                    raise ValueError(f"Sai kích thước {path.relative_to(ROOT)}: {image.size}")
                image.verify()
            digest = sha256(path.read_bytes())
            if digest in content_hashes:
                raise ValueError(f"Trùng byte trong {clip}: {path.name}")
            content_hashes.add(digest)
            frame_paths.append(path)

    contact_sheet = required_file("contact_sheet.jpg")
    with Image.open(contact_sheet) as image:
        image.verify()

    working = sorted((ROOT / "cvat_export" / "working").glob("day20_c*_working.xml"))
    if len(working) != 10:
        raise ValueError(f"Cần 10 XML working, thấy {len(working)}")
    for path in working:
        root = ElementTree.parse(path).getroot()
        size = root.findtext("./meta/task/size")
        if size != "20":
            raise ValueError(f"{path.name}: metadata task size là {size!r}, không phải 20")

    qc_path = required_file("ket_qua/qc_tong_hop_116.csv")
    with qc_path.open(encoding="utf-8-sig", newline="") as stream:
        qc_rows = list(csv.DictReader(stream))
    statuses: dict[str, int] = {}
    seen = set()
    for row in qc_rows:
        key = (row["clip"], row["frame_xml"], row["track_id"])
        if key in seen:
            raise ValueError(f"QC key trùng: {key}")
        seen.add(key)
        statuses[row["result"]] = statuses.get(row["result"], 0) + 1
        xml_path = ROOT / "cvat_export" / "working" / f"day20_{row['clip']}_working.xml"
        if sha256(xml_path.read_bytes()) != row["current_hash"]:
            raise ValueError(f"QC current_hash lệch XML: {key}")
    expected = {"pass_sample": 86, "pending": 14, "pending_geometry": 11,
                "pending_boundary": 4, "fixed_pending_recheck": 1}
    if len(qc_rows) != 116 or statuses != expected:
        raise ValueError(f"QC không khớp snapshot đã báo cáo: {len(qc_rows)} rows, {statuses}")

    roundtrip = json.loads(required_file("ket_qua/cvat_roundtrip_summary.json").read_text(encoding="utf-8"))
    if len(roundtrip.get("clips", [])) != 10 or any(item.get("issues") for item in roundtrip["clips"]):
        raise ValueError("CVAT roundtrip summary thiếu clip hoặc còn issue")

    if len(PdfReader(required_file("present.pdf")).pages) != 5:
        raise ValueError("present.pdf cần đúng 5 trang")
    for pdf in ("guideline_v0.pdf", "guideline_v1.pdf"):
        pages = len(PdfReader(required_file(pdf)).pages)
        if pages != 1:
            raise ValueError(f"{pdf} cần 1 trang, nhận diện được {pages}")

    return frame_paths


def collect_files(frame_paths: list[Path]) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    for relative in ROOT_FILES:
        path = required_file(relative)
        files[path.relative_to(ROOT).as_posix()] = path.read_bytes()

    for tree, suffixes in ALLOWED_TREE_SUFFIXES.items():
        base = ROOT / tree
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix.lower() in suffixes:
                if ".git" in path.parts:
                    continue
                files[path.relative_to(ROOT).as_posix()] = path.read_bytes()

    for path in frame_paths:
        files[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    contact_sheet = required_file("contact_sheet.jpg")
    files[contact_sheet.relative_to(ROOT).as_posix()] = contact_sheet.read_bytes()
    files["00_DOC_TRUOC.txt"] = PACKAGE_NOTE.encode("utf-8")
    return dict(sorted(files.items()))


def build() -> Path:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    frame_paths = verify_inputs()
    files = collect_files(frame_paths)
    manifest = {
        "generated_for": "private group/class review only",
        "status": "HOLD",
        "snapshot_date": "2026-12-05",
        "files": [
            {"path": name, "size_bytes": len(content), "sha256": sha256(content)}
            for name, content in files.items()
        ],
    }
    manifest_bytes = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temporary = OUTPUT.with_suffix(".zip.tmp")
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, content in files.items():
            archive.writestr(name, content)
        archive.writestr("manifest_sha256.json", manifest_bytes)

    temporary.replace(OUTPUT)
    with zipfile.ZipFile(OUTPUT) as archive:
        damaged_member = archive.testzip()
        if damaged_member:
            raise ValueError(f"ZIP bị lỗi CRC ở: {damaged_member}")
        names = archive.namelist()
        if len([name for name in names if name.startswith("frames/") and name.endswith(".jpg")]) != 200:
            raise ValueError("ZIP không chứa đúng 200 frame")
        if any(name.lower().endswith((".mp4", ".mov", ".avi")) for name in names):
            raise ValueError("ZIP không được chứa video gốc")
        actual_manifest = json.loads(archive.read("manifest_sha256.json"))
        for entry in actual_manifest["files"]:
            data = archive.read(entry["path"])
            if len(data) != entry["size_bytes"] or sha256(data) != entry["sha256"]:
                raise ValueError(f"Hash trong ZIP không khớp: {entry['path']}")

    print(f"Đã tạo và kiểm tra: {OUTPUT.relative_to(ROOT)}")
    print(f"Tệp có manifest: {len(files)}; frames: {len(frame_paths)}; QC: 116 dòng; PDF: 5+1+1 trang")
    print(f"Kích thước ZIP: {OUTPUT.stat().st_size:,} bytes; video gốc: không kèm")
    return OUTPUT


if __name__ == "__main__":
    build()
