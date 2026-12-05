# Báo cáo IAA — Ann1 official làm mốc; Ann2/Ann3 v0

**Cập nhật:** 2026-12-05
**Trạng thái:** Có đủ sáu phép so sánh đôi giữa mốc Ann1 official với Ann2/Ann3 v0, và giữa Ann2–Ann3 v0; có thêm một số snapshot v1. IAA v1 chưa hoàn chỉnh: thiếu bộ XML đúng vòng cho mọi cặp/clip. Manifest xác nhận Ann1 là export official, nhưng không đủ chứng cứ độc lập để xác định vòng của Ann1; báo cáo chỉ dùng nó làm mốc cố định.

## Phạm vi và giới hạn dữ liệu

| Vai trò | XML dùng | Trạng thái |
| --- | --- | --- |
| Ann1 official/reference | `cvat_export/official/day20_c01_ann1.xml`, `day20_c03_ann1.xml` | File nằm trong thư mục export official và được dùng làm mốc so sánh. Vòng gán của bản Ann1 chưa được xác minh độc lập; tài liệu ghi c01 khởi tạo từ draft, c03 từ XML v1 có sẵn. |
| Ann2 | `cvat_export/v0/day20_c01_ann2.xml`, `day20_c03_ann2.xml` | Bản đặt trong v0. |
| Ann3 | `cvat_export/v0/day20_c01_ann3.xml`, `day20_c03_ann3.xml` | Bản đặt trong v0. c03 đã được sửa rồi export lại; kết quả phản ánh XML mới nhất, không phải snapshot ban đầu chưa rà. |

Các dòng Ann1 official so với Ann2/Ann3 v0 là mức khớp với một mốc official; không gán Ann1 vào v0 khi chưa xác minh vòng. Ann2–Ann3 là IAA đôi giữa hai bộ v0. Ann1 official có nguồn khởi tạo được ghi từ draft/v1; XML Ann3 c03 cũng đã sửa sau lần đo trước. Chưa có file team-gold chính thức trong repo, nên không gọi các kết quả so với Ann1 là accuracy so với gold.

## Phương pháp

Chạy `code/measure.py compare` trên từng cặp cùng clip. Ghép một–một theo frame và lớp; box/polygon dùng IoU tối thiểu 0,5, polyline dùng khoảng cách trung bình hai chiều tối đa 5 px. F1 tính từ TP/FP/FN của các nhãn ghép được. Frame XML 0 tương ứng ảnh `_001.jpg`.

## Kết quả theo clip

| Clip | Cặp so sánh (A vs B) | TP / FP / FN | Micro F1 | F1 theo lớp |
| --- | --- | ---: | ---: | --- |
| c01 | Ann1 official vs Ann2 v0 | 73 / 13 / 26 | 78,92% | crosswalk 0%; drivable 100%; traffic_light 73,3%; traffic_sign 100% |
| c01 | Ann1 official vs Ann3 v0 | 83 / 3 / 3 | 96,51% | drivable 100%; traffic_light 93,5%; traffic_sign 100%; crosswalk không có ở cả hai |
| c01 | Ann2 v0 vs Ann3 v0 | 57 / 42 / 29 | 61,62% | crosswalk 0%; drivable 100%; traffic_light 37,8%; traffic_sign 100% |
| c03 | Ann1 official vs Ann2 v0 | 25 / 34 / 36 | 41,67% | crosswalk 7,4%; drivable 100%; lane 40%; traffic_light 7,1%; traffic_sign 0% |
| c03 | Ann1 official vs Ann3 v0 | 55 / 4 / 4 | 93,22% | crosswalk 100%; drivable 100%; lane 100%; traffic_light 100%; traffic_sign 60% |
| c03 | Ann2 v0 vs Ann3 v0 | 25 / 36 / 34 | 41,67% | crosswalk 7,4%; drivable 100%; lane 40%; traffic_light 7,1%; traffic_sign 0% |

Dấu “không có” nghĩa là lớp vắng ở cả hai XML nên không có F1 để tính; không được hiểu là 100%.

### Gộp hai clip

| Cặp | TP / FP / FN | Precision | Recall | Micro F1 |
| --- | ---: | ---: | ---: | ---: |
| Ann1 official vs Ann2 v0 | 98 / 47 / 62 | 67,59% | 61,25% | 64,26% |
| Ann1 official vs Ann3 v0 | 138 / 7 / 7 | 95,17% | 95,17% | 95,17% |
| Ann2 v0 vs Ann3 v0 | 82 / 78 / 63 | 51,25% | 56,55% | 53,77% |

Precision/recall theo đúng thứ tự A vs B trong bảng; F1 không phụ thuộc chiều so sánh. F1 gộp theo lớp:

| Cặp | crosswalk | drivable | lane | traffic_light | traffic_sign |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ann1 official vs Ann2 v0 | 4,8% | 100% | 40% | 57,6% | 80% |
| Ann1 official vs Ann3 v0 | 100% | 100% | 100% | 94,4% | 86,7% |
| Ann2 v0 vs Ann3 v0 | 4,8% | 100% | 40,0% | 30,5% | 80% |

## Thuộc tính và theo thời gian

- **Lane:** ở c03, khoảng cách trung bình của các cặp polyline khớp là 3,84 px cho official–Ann2 và Ann2–Ann3; official–Ann3 xấp xỉ 0 px. Mỗi kết quả dựa trên 3, 3 và 8 cặp tương ứng.
- **Cohen’s kappa:** c01 `traffic_light.color` là 1,00 (n=33 official–Ann2, n=43 official–Ann3, n=17 Ann2–Ann3). Kappa `traffic_sign.group` là null khi thuộc tính không biến thiên. Ở c03, các kappa thuộc tính là null với mẫu nhỏ/hằng; không diễn giải null thành đồng thuận cao.
- **ID switch:** công cụ ghi nhận 0 cho cả sáu cặp.
- **Flicker thuộc tính:** 0 chuyển tiếp chưa rà và 0 flicker đã xác nhận trong sáu XML theo `measure.py`. Đây chỉ là kết quả trên các chuyển tiếp thuộc tính có trong file, không thay thế QC hình học hoặc rà video.

## Ba vùng bất đồng ưu tiên rà ảnh

1. **c01 – crosswalk, F1 = 0% giữa Ann2–Ann3.** Ann2 có track ở ảnh `_006–_020`, Ann3 không có track khớp. Ảnh `_010` có vạch qua đường nhìn thấy rõ; rà phạm vi track và quy tắc duy trì/Outside trong cả đoạn.
2. **c03 – traffic_light, F1 = 7,1% giữa Ann2–Ann3.** Ngay ảnh `_001` có cụm đèn phía trên và đèn bên phải, nhưng hai XML không có shape ghép được ở frame này. Rà box, đối tượng được tính và ID theo chuỗi frame.
3. **c03 – traffic_sign, F1 = 0% giữa Ann2–Ann3.** Ann3 có các instance mà Ann2 không ghép được, chủ yếu ở ảnh `_011–_020`. Kiểm từng box theo guideline: chỉ biển giao thông, không gán biển quảng cáo/cửa hàng.

**Ca bổ sung:** c03 crosswalk F1 = 7,4%; ở ảnh `_014` Ann2 còn track trong khi Ann3 đã đặt Outside từ frame XML 13. Rà liên tục ảnh `_012–_014` để xác định thời điểm vạch khuất hoặc ra khỏi vùng nhìn.

Đây là các **ứng viên cần reviewer xác nhận**, không phải kết luận lỗi đã được chốt. Ảnh nguồn đã xem tại các frame nêu trên; cần bật annotation trong CVAT hoặc overlay hai XML để xác nhận chính xác box/polygon nào sai.

## Việc còn thiếu để chốt IAA

1. Nếu rubric yêu cầu IAA của ba annotator độc lập, xác nhận Ann1 official có được tính là một bản gán độc lập hay chỉ là mốc tham chiếu.
2. Rà ba bất đồng ưu tiên giữa Ann2/Ann3 cùng Reviewer trên video/CVAT; ghi kết luận và cập nhật `edge_cases.csv`/form được duyệt.
3. Muốn đo v0 → v1, cần các XML v1 của cùng annotator và clip c01/c03. Hiện có Ann2 v1 c01/c03 và Ann1 v1 c03; thiếu Ann1 v1 c01 và Ann3 v1 cả c01/c03.
4. Nếu nhóm dùng Ann1 official làm gold, Reviewer cần chốt chính thức và lưu rõ tên team-gold; sau đó mới diễn giải so sánh với official thành điểm so với gold.

## Nguồn và tái lập

- Ann1 official/reference (round unverified): `cvat_export/official/day20_c01_ann1.xml`, `cvat_export/official/day20_c03_ann1.xml`.
- Ann2/Ann3: `cvat_export/v0/day20_c01_ann{2,3}.xml`, `cvat_export/v0/day20_c03_ann{2,3}.xml`.
- Manifest Ann1: `cvat_export/official/export_manifest.json`.
- Lệnh ví dụ:

```powershell
python code/measure.py compare cvat_export/official/day20_c01_ann1.xml cvat_export/v0/day20_c01_ann2.xml
python code/measure.py compare cvat_export/official/day20_c01_ann1.xml cvat_export/v0/day20_c01_ann3.xml
python code/measure.py compare cvat_export/v0/day20_c01_ann2.xml cvat_export/v0/day20_c01_ann3.xml
```

Lặp lại ba lệnh trên với `c03`.


## Đối chiếu bổ sung ann2 v0 → v1 với mốc ann1 cố định

Chạy lại `measure.py compare` cho ann1 official và ann2 v0/v1 trên cùng clip, toàn bộ frame, cùng ngưỡng mặc định. Đây là so sánh với một mốc cố định, **chưa phải IAA v0 → v1 giữa các bản tương ứng của cả ba annotator**.

| Clip | Ann2 v0: TP / FP / FN; F1 | Ann2 v1: TP / FP / FN; F1 |
| --- | --- | --- |
| c01 | 73 / 13 / 26; 78,92% | 74 / 12 / 26; 79,57% |
| c03 | 25 / 34 / 36; 41,67% | 26 / 33 / 42; 40,94% |

Thứ tự A/B là ann1 official/ann2. Cả bốn phép so sánh trả về 0 ID switch; c03 có lệch lane trung bình 3,84 px ở cả hai vòng. Chưa suy ra chất lượng tuyệt đối hoặc chốt gold từ các số này.


## Phép đo bổ sung: hai file v1 c03 hiện có

So sánh `v1/day20_c03_ann1.xml` với `v1/day20_c03_ann2.xml` bằng `measure.py compare`: TP/FP/FN = 26/33/42, micro F1 **40,94%**. F1 theo lớp: crosswalk 7,69%; drivable 100%; lane 40%; traffic_light 25%; traffic_sign 0%. Độ lệch lane 3,84 px trên 3 cặp; kappa các thuộc tính trả về null; công cụ ghi 0 ID switch và không phát hiện chuyển tiếp flicker trong phạm vi hai XML. Chi tiết và hash: `ket_qua/iaa_c03_ann1_ann2_v1_snapshot.json`.

**Giới hạn:** file ann1 trong `v1/` có trước lần export official đang được dùng làm mốc; vòng của export official chưa được xác minh độc lập. Không suy ra thay đổi theo thời gian hoặc cải thiện sau một vòng nếu chưa xác minh xuất xứ/vòng. Thiếu các cặp/clip v1 còn lại.
