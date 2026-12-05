# Kiểm kê và rà tự động annotation

Kết quả đọc các XML hiện có; các bước nhảy là **ứng viên cần xem video**, không tự kết luận lỗi QCV-23. Flicker null nghĩa là còn chuyển tiếp chưa đối chiếu.

**Lưu ý phiên bản:** bảng inventory phía dưới là các XML official/v0/v1 gốc, không phải trạng thái working mới nhất. Kết quả cập nhật 05/12/2026 nằm ở cuối file và trong `cvat_export/working/manifest.json`, `ket_qua/cvat_roundtrip_summary.json`, `ket_qua/QC_TONG_HOP_116.md`.

| File | SHA-256 (12 ký tự đầu) | Tracks | Chuyển tiếp chưa rà | Ứng viên nhảy >10 px |
| --- | --- | ---: | ---: | ---: |
| `cvat_export/official/day20_c01_ann1.xml` | `819193a3ca3c` | 5 | 0 | 15 |
| `cvat_export/official/day20_c02_ann1.xml` | `914e5f29f985` | 4 | 0 | 27 |
| `cvat_export/official/day20_c03_ann1.xml` | `cace2c8ad7b2` | 6 | 0 | 24 |
| `cvat_export/official/day20_c04_ann1.xml` | `f351563ceed9` | 1 | 0 | 4 |
| `cvat_export/v0/day20_c01_ann2.xml` | `3e85a20c7924` | 6 | 0 | 15 |
| `cvat_export/v0/day20_c01_ann3.xml` | `ccdcf51c0788` | 5 | 0 | 5 |
| `cvat_export/v0/day20_c02_ann2.xml` | `87d8e0c93fa0` | 4 | 0 | 38 |
| `cvat_export/v0/day20_c03_ann2.xml` | `d23a1fb89d30` | 6 | 0 | 22 |
| `cvat_export/v0/day20_c03_ann3.xml` | `3de372d3c154` | 6 | 0 | 29 |
| `cvat_export/v0/day20_c05_ann2.xml` | `9654081f955d` | 2 | 0 | 2 |
| `cvat_export/v0/day20_c06_ann2.xml` | `69cc9d534337` | 8 | 0 | 45 |
| `cvat_export/v0/day20_c07_ann3.xml` | `f5e368033359` | 4 | 0 | 36 |
| `cvat_export/v0/day20_c08_ann3.xml` | `3458e96a00b3` | 8 | 0 | 19 |
| `cvat_export/v0/day20_c09_reviewer.xml` | `d2e4973fc2a8` | 12 | 0 | 34 |
| `cvat_export/v1/day20_c01_ann2.xml` | `d2bc30796c49` | 6 | 0 | 15 |
| `cvat_export/v1/day20_c03_ann1.xml` | `92b7eb78ee66` | 6 | 0 | 24 |
| `cvat_export/v1/day20_c03_ann2.xml` | `fd3facc5bebb` | 6 | 0 | 20 |
| `cvat_export/v1/day20_c09_reviewer.xml` | `48e657b06b7a` | 12 | 0 | 19 |

## Ứng viên cần rà ưu tiên

Sắp theo độ nhảy lớn nhất; số frame là frame XML (ảnh JPG tương ứng cộng 1). Độ nhảy có thể do chuyển động camera hoặc thay đổi hình học, cần đối chiếu video.

| File | Frame XML | Track | Lớp | Độ nhảy px |
| --- | ---: | ---: | --- | ---: |
| `cvat_export/official/day20_c02_ann1.xml` | 15 | 0 | drivable | 377.20 |
| `cvat_export/official/day20_c02_ann1.xml` | 19 | 0 | drivable | 376.60 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 3 | 8 | lane | 256.94 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 8 | 8 | lane | 251.68 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 19 | 8 | lane | 205.53 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 14 | 8 | lane | 193.22 |
| `cvat_export/v0/day20_c07_ann3.xml` | 5 | 1 | lane | 120.51 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 6 | 8 | lane | 120.10 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 11 | 8 | lane | 115.60 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 16 | 8 | lane | 99.76 |
| `cvat_export/v0/day20_c06_ann2.xml` | 11 | 2 | lane | 90.80 |
| `cvat_export/v0/day20_c06_ann2.xml` | 13 | 2 | lane | 90.80 |
| `cvat_export/v0/day20_c06_ann2.xml` | 15 | 2 | lane | 90.80 |
| `cvat_export/v0/day20_c06_ann2.xml` | 14 | 2 | lane | 90.80 |
| `cvat_export/v0/day20_c06_ann2.xml` | 12 | 2 | lane | 90.80 |
| `cvat_export/v0/day20_c09_reviewer.xml` | 1 | 8 | lane | 89.59 |
| `cvat_export/v0/day20_c06_ann2.xml` | 1 | 2 | lane | 82.12 |
| `cvat_export/v0/day20_c06_ann2.xml` | 5 | 2 | lane | 82.12 |
| `cvat_export/v0/day20_c06_ann2.xml` | 2 | 2 | lane | 82.12 |
| `cvat_export/v0/day20_c06_ann2.xml` | 3 | 2 | lane | 82.12 |

## Pre-label c06

Lệnh: `python code/measure.py prelabel cvat_export/day20_c06_model.xml cvat_export/draft/day20_c06_draft.xml --track-map cvat_export/c06_track_map.csv`. Kết quả 10 track đầu: giữ 0, sửa 3, xóa 7; 4 track không được ghép ở bản draft. Các con số phụ thuộc bảng ghép và bản draft, không chứng minh kết quả sau sửa CVAT. File `day20_c06_reviewed.xml` chưa có trong cây tệp cục bộ.


## Rà overlay mẫu clip riêng

Đã xem overlay 4 frame XML `0, 5, 10, 15` cho các clip c02, c04–c10. Đây là xem tổng quan 32 ảnh thu nhỏ, không phải kiểm từng nhãn ở độ phân giải gốc. Ảnh overlay đặt cục bộ trong `raw/qc_cXX.jpg`, không đưa vào báo cáo công khai do có thể chứa thông tin riêng tư.

- c02: xe buýt và xe con che vùng đường; cần soi riêng giao điểm biên `drivable` và `lane` ở frame 5 và 15.
- c05: vùng đường ban đêm và mép gương/tay lái cần được rà gần ở frame 0–15.
- c06: các track lane và biên drivable chạy gần xe phía trước, cần rà từng frame, đặc biệt khi xe che vạch.
- c08: cần đối chiếu biên drivable tại vùng gạch chéo, frame 0, 5 và 10.
- c09: ảnh có tọa độ GPS; phải che trước khi chia sẻ. Cần rà lane và biển nhỏ trên ảnh gốc.
- c04, c07, c10: các đường bao hiển thị trong cả bốn ảnh mẫu; chưa đủ cơ sở xác nhận mọi đối tượng hoặc frame đã đúng.

Không suy ra lỗi xác nhận hay tỷ lệ lỗi từ các ảnh thu nhỏ này. Danh sách `ket_qua/mau_qc_working.csv` gồm 157 ứng viên lấy mẫu ở một lượt cũ; đây không phải 157 kết quả QC và không phải bảng mẫu tổng hợp mới nhất. Bảng dùng cho báo cáo hiện tại là `ket_qua/qc_tong_hop_116.csv`.


## Kiểm tra cấu trúc bộ working

Đã đọc 10 XML trong `cvat_export/working`, đối chiếu `cvat_labels.json`: 54 track gồm 12 drivable, 13 lane, 8 traffic_light, 20 traffic_sign và 1 crosswalk. Không phát hiện nhãn sai, kiểu shape sai, giá trị thuộc tính ngoài danh mục, frame ngoài 0–19 hoặc tọa độ vượt khung 1280 × 720. Mỗi XML có metadata 20 frame. Đây là kiểm tra máy, không xác nhận hình bám đúng vật hay nhãn có đầy đủ.

## Kết quả cập nhật 05/12/2026

- CVAT import/export trên 10 XML working/candidate khớp trong ngưỡng hình học 1 px theo `ket_qua/cvat_roundtrip_summary.json`; đây chỉ là kiểm tương thích.
- Bảng QC hiện tại có 116 nhãn-frame duy nhất: 86 `pass_sample`, 29 pending và 1 `fixed_pending_recheck`. Còn 30 dòng chưa kết luận; các mẫu đạt không đại diện toàn bộ dữ liệu.
- Hai ứng viên team-gold c01/c03 chưa được chốt. Xem `RA_SOAT_TEAM_GOLD.md`; không dùng phép đo với candidate làm kết quả so với gold chính thức.
