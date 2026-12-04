# Báo cáo IAA tạm thời — vòng v0

**Trạng thái: TẠM THỜI.** Báo cáo này so sánh cặp ann2 ↔ ann3 hiện có; chưa phải IAA đầy đủ của ba annotator.

**Phạm vi đang dùng:** c01 và c03 theo bảng phân công chi tiết trong PHAN_CONG.md. README.md, sources.csv và bản báo cáo trước lại ghi c01/c02. Cần nhóm xác nhận cặp overlap trước khi chốt số liệu.

## Kết quả pairwise hiện có

| Clip | Cặp XML | Micro F1 | TP / FP / FN | F1 theo lớp | Độ lệch lane | Kappa | ID switch | Flicker |
| --- | --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| c01 | ann2 ↔ ann3 | 61.62% | 57 / 42 / 29 | crosswalk 0.0%; drivable 100%; traffic_light 37.8%; traffic_sign 100% | Không có cặp lane | traffic_light.color 1.00 (17 cặp); traffic_sign.group null (20 cặp) | 0 | 0 ở cả hai XML |
| c03 | ann2 ↔ ann3 | 41.67% | 25 / 36 / 34 | crosswalk 7.4%; drivable 100%; lane 40%; traffic_light 7.4%; traffic_sign 0% | 3.84 px (3 cặp) | lane.color/style null (3 cặp); traffic_light.color null (1 cặp) | 0 | 0 ở cả hai XML |

Các giá trị kappa trả về null được giữ nguyên như kết quả của measure.py; số cặp thuộc tính nhỏ nên không kết luận từ chúng. Công cụ ghi nhận 32 dòng bất đồng cho c01 và 45 cho c03; đây là các dòng unmatched theo frame/nhãn, không phải số ca đã xác nhận bằng quan sát video.

## Mục cần rà soát bằng hình ảnh

- c01: traffic_light có F1 thấp và crosswalk không có cặp khớp. Kiểm tra các frame XML 1 và 7–11 (ảnh _002, _008–_012) cùng các frame có track crosswalk bất đồng.
- c03: traffic_light, crosswalk và traffic_sign có F1 thấp. Sau lần export mới, crosswalk ở frame XML 13 đã được đặt outside; bước nhảy hình học lớn nhất còn lại trong ann3 là 64.38 px ở frame XML 6 (ảnh _007). Xác nhận trên ảnh/video trước khi ghi là lỗi.

Các frame trên là ứng viên rà soát, chưa phải danh sách ba bất đồng thấp nhất đã được xác nhận.

## Việc còn thiếu để chốt IAA

1. Bộ v0 hiện có ann2 và ann3 cho c01/c03; còn thiếu c01_ann1.xml và c03_ann1.xml.
2. v1 hiện chỉ có c03_ann1.xml. Chưa đủ XML tương ứng để đo v0 → v1 trên cùng cặp annotator và cùng clip.
3. Khi đủ dữ liệu và đã xác nhận cặp overlap, chạy các phép so sánh còn lại, chốt ba bất đồng bằng kiểm tra hình ảnh, rồi cập nhật Sheet lớp và báo cáo cuối.

## Nguồn kết quả

- c01: cvat_export/v0/day20_c01_ann2.xml và cvat_export/v0/day20_c01_ann3.xml.
- c03: cvat_export/v0/day20_c03_ann2.xml và bản ann3 vừa export lại từ task CVAT #31.
- Phép đo: code/measure.py compare. Kết quả là pairwise, tạm thời; không đại diện cho ba annotator đầy đủ.