# Export bản đã sửa từ CVAT local

Sau khi bấm **Save** trong các job, chạy tại thư mục repo:

```powershell
python code/export_cvat_local.py
```

Script dùng Docker CLI và exporter có sẵn trong CVAT server trên máy này, không
cần cài SDK hoặc nhập token. Docker và CVAT phải đang chạy. Mặc định tìm project
`day20_ann1`, chủ task `letuankhoi`, bốn task `day20_c01_ann1` đến `day20_c04_ann1`.

Kết quả trong `cvat_export/official/` gồm bốn XML theo tên task và
`export_manifest.json` ghi thời điểm export UTC, task ID, số frame, số track và
SHA-256. Định dạng **CVAT for video 1.1**, chỉ xuất annotation. Các nhãn phải được
lưu trên server trước khi chạy; script không lấy thay đổi chưa Save trong trình duyệt.

Trước khi cập nhật kết quả, script kiểm tên task, số frame và số track trong XML.
Nếu đã có bản official, file cũ được sao lưu vào `.history/<thời điểm UTC>/`.
Git nhận các XML và manifest trong `official/`; `.history/` vẫn được ignore
để giữ các bản sao lưu ở local.

Nếu có nhiều CVAT server hoặc dùng tài khoản khác:

```powershell
python code/export_cvat_local.py --container TEN_CVAT_SERVER --owner TEN_DANG_NHAP
```

Có thể chọn task với `--clips c01 c03`, đổi project bằng `--project` và đổi hậu tố
task bằng `--annotator`. Chạy lại sẽ lấy dữ liệu hiện tại trên CVAT. Script dùng
API nội bộ của phiên bản CVAT trong container; cần kiểm lại khi nâng cấp server.
