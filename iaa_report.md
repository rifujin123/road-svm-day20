# Báo cáo IAA tạm thời — vòng v0

**Trạng thái: TẠM THỜI.** Báo cáo này so sánh cặp ann2 ↔ ann3 hiện có; chưa phải IAA đầy đủ của ba annotator.

**Phạm vi đã chốt:** c01 và c03 là hai clip chung, thống nhất trong PHAN_CONG.md, README.md và sources.csv. c02 và c04 là clip riêng của ann1. File v0/day20_c02_ann2.xml được giữ lại như bản bổ sung; không tính vào IAA hai clip chung.

## Kết quả pairwise hiện có

| Clip | Cặp XML | Micro F1 | TP / FP / FN | F1 theo lớp | Độ lệch lane | Kappa | ID switch | Flicker |
| --- | --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| c01 | ann2 ↔ ann3 | 61.62% | 57 / 42 / 29 | crosswalk 0.0%; drivable 100%; traffic_light 37.8%; traffic_sign 100% | Không có cặp lane | traffic_light.color 1.00 (17 cặp); traffic_sign.group null (20 cặp) | 0 | 0 ở cả hai XML |
| c03 | ann2 ↔ ann3 | 41.67% | 25 / 36 / 34 | crosswalk 7.4%; drivable 100%; lane 40%; traffic_light 7.1%; traffic_sign 0% | 3.84 px (3 cặp) | lane.color/style null (3 cặp); traffic_light.color null (1 cặp) | 0 | 0 ở cả hai XML |

Các giá trị kappa trả về null được giữ nguyên như kết quả của measure.py; số cặp thuộc tính nhỏ nên không kết luận từ chúng. Công cụ ghi nhận 32 dòng bất đồng cho c01 và 45 cho c03; đây là các dòng unmatched theo frame/nhãn, không phải số ca đã xác nhận bằng quan sát video.

## Mục cần rà soát bằng hình ảnh

- c01: traffic_light có F1 thấp và crosswalk không có cặp khớp. Kiểm tra các frame XML 1 và 7–11 (ảnh _002, _008–_012) cùng các frame có track crosswalk bất đồng.
- c03: traffic_light, crosswalk và traffic_sign có F1 thấp. Sau lần export mới, crosswalk ở frame XML 13 đã được đặt outside; bước nhảy hình học lớn nhất còn lại trong ann3 là 64.38 px ở frame XML 6 (ảnh _007). Xác nhận trên ảnh/video trước khi ghi là lỗi.

Các frame trên là ứng viên rà soát, chưa phải danh sách ba bất đồng thấp nhất đã được xác nhận.

## Việc còn thiếu để chốt IAA

1. Bộ v0 hiện có ann2 và ann3 cho c01/c03. Bản ann1 đã rà sửa nằm ở official/day20_c01_ann1.xml và official/day20_c03_ann1.xml; cần xác nhận vòng trước khi đưa vào phép đo v0/v1.
2. v1 hiện chỉ có c03_ann1.xml. Chưa đủ XML tương ứng để đo v0 → v1 trên cùng cặp annotator và cùng clip.
3. Khi đủ dữ liệu đúng vòng, chạy các phép so sánh còn lại trên cùng cặp, clip và tập frame giữa v0/v1; chốt ba bất đồng bằng kiểm tra hình ảnh, rồi cập nhật Sheet lớp và báo cáo cuối. Nếu đo tay, dùng frame XML 0, 5, 10, 14, 19.
4. Sau khi thống nhất và lưu riêng v1, Reviewer chốt day20_c01_team_gold.xml và day20_c03_team_gold.xml.

## Nguồn kết quả

- c01: cvat_export/v0/day20_c01_ann2.xml và cvat_export/v0/day20_c01_ann3.xml.
- c03: cvat_export/v0/day20_c03_ann2.xml và bản ann3 vừa export lại từ task CVAT #31.
- Phép đo: code/measure.py compare. Kết quả là pairwise, tạm thời; không đại diện cho ba annotator đầy đủ.

## Bàn giao ann1

`official/` chứa bản ann1 vừa export sau khi người gán rà sửa. Không tự gán các file này vào v0/v1; cần giữ riêng bản của từng vòng. Bản `v1/day20_c03_ann1.xml` có trước lần export official, không tự coi hai file là cùng bản.

Ann1 được khởi tạo từ draft (c01) và XML v1 có sẵn (c03), rồi người gán rà sửa trên CVAT. Báo cáo phải ghi rõ nguồn khởi tạo; chưa đủ bằng chứng để mô tả ba bản là gán độc lập từ đầu. Kết quả ann2–ann3 phía trên được giữ nguyên; chưa bao gồm ann1.
